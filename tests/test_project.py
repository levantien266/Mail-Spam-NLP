import base64
import csv
from email.message import EmailMessage
import gzip
import hashlib
import json
from pathlib import Path
import re
import unittest
import unicodedata

import numpy as np
import pandas as pd

from experiment import (ROOT, DATA, MAIN, EXTERNAL, GRID, classifier, digest, export_model,
                        fit_language, fit_selected, load_corpora, scores, validate, vectorizer)
from predict import load, predict, classify
from prepare import clean_rows, read_message, similar_pairs
from text_utils import words, fields, encode, token_id

REF = ROOT / "reference"
SUMMARY = json.loads((REF / "summary.json").read_text(encoding="utf8"))
SAMPLES = json.loads((ROOT / "web/samples.json").read_text(encoding="utf8"))


class CleaningTest(unittest.TestCase):
    def test_tokens(self):
        self.assertEqual(words("HELLO, user@example.org https://example.org 2026!"),
                         ["hello", "mailtoken", "urltoken", "numtoken"])
        self.assertEqual(fields("[SPAM] OFFER", "abc")[0], ["offer"])

    def test_unicode(self):
        t = "Thông báo đổi lịch học và địa điểm thi"
        self.assertEqual(encode(words(t)), encode(words("Thong bao doi lich hoc va dia diem thi")))
        self.assertEqual(encode(words(t)), encode(words(unicodedata.normalize("NFD", t))))

    def test_metadata_and_attachments(self):
        msg = EmailMessage()
        msg["From"] = "hidden@example.com"
        msg["X-Spam-Flag"] = "YES"
        msg["Subject"] = "Meeting notes"
        msg.set_content("See you tomorrow")
        msg.add_attachment("Never use this data", filename="sample.txt")
        self.assertEqual(tuple(s.strip() for s in read_message(msg.as_bytes())),
                         ("Meeting notes", "See you tomorrow"))

    def test_visible_html_only(self):
        msg = EmailMessage()
        msg.set_content("<head>hidden</head><body><style>hidden</style><script>hidden</script>"
                        "<p>Hello &amp; welcome</p></body>", subtype="html")
        self.assertEqual(read_message(msg.as_bytes())[1].strip(), "Hello & welcome")

    def test_duplicates_and_conflicts(self):
        sample = [("a", 0, "", ""), ("a", 0, "News", "Test"), ("b", 0, "NEWS", "test!"),
                  ("a", 0, "Đổi", "lịch"), ("b", 1, "Doi", "lich")]
        out, stats = clean_rows(sample)
        self.assertEqual((len(out), stats["empty"], stats["duplicates"], stats["conflicting_rows"]),
                         (1, 1, 1, 2))

    def test_near_duplicate_groups(self):
        common = "cả lớp sẽ tham gia buổi học bù vào sáng thứ bảy tuần này tại giảng đường"
        items = [dict(subject="", body=x) for x in [common+" lớn", common+" cũ", "chào tất cả mọi người"]]
        self.assertEqual(list(similar_pairs(items)), [(0, 1)])


class TrainingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = load_corpora(external=True)
        cls.pool = cls.df[cls.df.split.isin(["dev", "augment"])]

    def test_source_counts_and_hashes(self):
        for name, expected in SUMMARY["data_sha256"].items():
            self.assertEqual(digest(DATA / (name + ".csv.gz")), expected)
            audit = SUMMARY["audit"][name]
            self.assertEqual(audit["raw"], sum(audit.get(key, 0) for key in [
                "kept", "duplicates", "empty", "conflicting_rows", "cross_corpus_overlap", "near_overlap"]))
        self.assertEqual(digest(ROOT / "short_examples.tsv"), SUMMARY["short_examples_sha256"])
        self.assertEqual(digest(REF / "models.json"), SUMMARY["model_sha256"])

    def test_splits_disjoint(self):
        self.assertTrue(self.df.id.is_unique and self.df.text.is_unique)
        self.assertEqual(self.df.groupby("group").fold.nunique().max(), 1)
        self.assertEqual(self.df.groupby("group").split.nunique().max(), 1)
        self.assertEqual(set(self.df[self.df.split == "dev"].fold), set(range(5)))
        self.assertEqual(set(self.df[self.df.split == "augment"].fold), {-2})

    def test_no_training_on_test(self):
        test = self.df[self.df.split == "test"]
        for fun in (fit_language, validate):
            with self.assertRaises(ValueError):
                fun(test)
        with self.assertRaises(ValueError):
            fit_selected(test, SUMMARY["models"]["vi"]["selected"])
        v = vectorizer(1, 2).fit(["seen train", "seen train"])
        self.assertEqual(v.transform(["unseen"]).nnz, 0)

    def test_grid_and_winner(self):
        cv = pd.read_csv(REF / "validation.csv")
        for lang in MAIN:
            run = cv[cv.lang == lang]
            self.assertEqual(len(run), 36)
            self.assertEqual(len(run.drop_duplicates(["model", "max_ngram", "min_df", "value"])), 36)
            self.assertEqual(set(run.model), set(GRID))
            self.assertTrue(np.allclose(run[[f"fold_{k}_f1" for k in range(5)]].mean(axis=1), run.f1))
            self.assertAlmostEqual(SUMMARY["models"][lang]["cv_f1"], run.f1.max())

    def test_synthetic_used_only_for_training(self):
        aug = self.df[self.df.source.isin(["vi_synthetic", "short_examples"])]
        self.assertEqual(set(aug.split), {"augment"})
        self.assertEqual(len(aug), 1824)
        self.assertTrue((self.df[self.df.split == "test"].groupby("lang").size()
                         == pd.Series({"en": 1169, "vi": 878})).all())

    def test_demo_kept_apart(self):
        for sample in SAMPLES:
            a, b = fields(sample["subject"], sample["body"])
            self.assertNotIn(encode(a+b), set(self.df.text))

    def test_all_classifiers_export_correctly(self):
        docs = ["team agenda notes", "meeting agenda team", "lottery prize free", "win free prize"]
        vec = vectorizer(1, 1)
        x = vec.fit_transform(docs)
        from sklearn.pipeline import Pipeline
        for name, (_, values) in GRID.items():
            model = classifier(name, values[0]).fit(x, [0, 0, 1, 1])
            weights = export_model(Pipeline([("vec", vec), ("model", model)]))
            bundle = dict(en=weights, router={"bias": 0., "vocab": {}})
            predicted = [classify(bundle, doc.split(), choice="en")["label"] for doc in docs]
            self.assertListEqual(predicted, model.predict(x).tolist())

    def test_recomputed_metrics(self):
        for k, result in SUMMARY["evaluation"].items():
            frame = pd.read_csv(REF / (k + "_predictions.csv"), keep_default_na=False)
            self.assertEqual(len(frame), result["total"])
            self.assertEqual(int((frame.prediction == -1).sum()), result["abstain"])
            self.assertEqual(int((frame.lang == frame.selected_language).sum()), result["language_match"])
            recomputed = scores(frame.label, np.maximum(frame.prediction, 0))
            for key, value in recomputed.items():
                self.assertAlmostEqual(value, result["all_rows"][key])

    def test_predict_all_held_out_rows(self):
        model = load()
        check = self.df[self.df.split.isin(["test", "external"])].set_index("id")
        verified = set()
        for key in SUMMARY["evaluation"]:
            df = pd.read_csv(REF / (key + "_predictions.csv"), keep_default_na=False)
            for row in df.itertuples(index=False):
                ids = check.at[row.id, "text"].split()
                actual = classify(model, ids)
                self.assertEqual(row.selected_language, actual["lang"])
                self.assertEqual(row.prediction, -1 if actual["label"] is None else actual["label"])
                verified.add(row.id)
        self.assertEqual(verified, set(check.index))


class InferenceTest(unittest.TestCase):
    def test_english_and_vietnamese(self):
        for sample, expected in zip(SAMPLES, [0, 1, 0, 1, 0]):
            item = predict(sample["subject"],sample["body"])
            self.assertEqual((item["lang"],item["label"]), (sample["lang"],expected))
            self.assertAlmostEqual(item["score"], item["bias"] + sum(x[1] for x in item["factors"]))

    def test_manual_override(self):
        out = predict("Please check the report", "Thanks, we will meet tomorrow", "vi")
        self.assertEqual(out["lang"], "vi")
        with self.assertRaises(ValueError):
            predict("wrong", "language", "fr")

    def test_unknown(self):
        for text in ("", " ??? ", "zzqxnvkxhjzz"):
            self.assertIsNone(predict("", text)["label"])

    def test_accents_and_decomposed_text(self):
        original = SAMPLES[1]["body"]
        self.assertAlmostEqual(predict("", original)["score"],
                               predict("", unicodedata.normalize("NFD", original))["score"])
        marked = predict("Đổi lịch học", "Cả nhóm gặp tại thư viện để thảo luận báo cáo nhé.")
        plain = predict("Doi lich hoc", "Ca nhom gap tai thu vien de thao luan bao cao nhe.")
        self.assertEqual((marked["lang"],plain["lang"]), ("vi","vi"))
        self.assertAlmostEqual(marked["score"], plain["score"])

    def test_html_embeds_verified_weights(self):
        html = (ROOT / "MailScope.html").read_text(encoding="utf8")
        payload = re.search(r'id="weights">([^<]+)</script>', html).group(1)
        recovered = gzip.decompress(base64.b64decode(payload))
        self.assertEqual(hashlib.sha256(recovered).hexdigest(), SUMMARY["model_sha256"])
        self.assertNotIn("<script src=", html)
        self.assertIn("connect-src 'none'", html)
        self.assertIn((ROOT / "web/engine.js").read_text(encoding="utf8"), html)


if __name__ == "__main__":
    unittest.main()
