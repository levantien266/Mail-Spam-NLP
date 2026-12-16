"""Tải lại các kho công khai, kiểm tra, tạo bảng văn bản cục bộ và bản đặc trưng."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import tarfile
import time
from collections import Counter, defaultdict
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import StratifiedGroupKFold
from text_utils import fields, encode, fingerprint, REPLY, PREFIX, words, token_id, fold

ROOT = Path(__file__).resolve().parent
BASE = "https://spamassassin.apache.org/old/publiccorpus/"
AUEB = "https://www2.aueb.gr/users/ion/data/enron-spam/preprocessed/"
ARCHIVES = {
    "20030228_easy_ham.tar.bz2": "2b7b65904bcfcc31d2b5f51946f2d261370b257402cbbd62930b46ab83367438",
    "20030228_easy_ham_2.tar.bz2": "b4bd3dc5ae5b40f38e99a0e41ad7d16b428b56e818e3a6ffa07330d62004dd38",
    "20030228_hard_ham.tar.bz2": "ce2ce67880643dbde65ea7f85bffbfe4417349c4bd80b6b0de56262ae6b0a9c9",
    "20030228_spam.tar.bz2": "c08debc32413804949a866be45ef78195cec2cbafd1da744ed76cdb860589743",
    "20050311_spam_2.tar.bz2": "44280a0e28bf7645b2279e8e42659271ad82c6f40bf8d364dbda7f1df344a765",
    "enron1.tar.gz": "3d6a1fcced6c30b1701a3fd04c6b912d7046208f6ef6f4fdcf022f64bdc6c32f",
}
VI_FILES = {
    "train_data.csv": (
        "HienVuu/Detect-Spam-Email/45d477a63368155c0a34a8d12c609bd18fa518b4/train_data.csv",
        "cbc9b4606ce7f47dac6ffb4e98573704247ce7fd352fb6119899a8e4a884c178"),
    "scenarios_train.csv": (
        "tantaitu/email_detector/74302aa313c95a89014dec1a577826dedf39db78/data/train.csv",
        "bec65ed6e404b7be4d81264b21b3f541bfaedc64b47a5a1e9a0410a108ea1422"),
    "dataset.csv": (
        "megadiiiii/dss-naive-bayes/bcf6b0f4f569233358536bc5532a217ab8dd8b04/dataset.csv",
        "a60f4b76c72cdee3c1e8bb377f773ddb38c3febd1cc4acf271370665791a90dc")
}
SEED = 42
META = ["id", "lang", "source", "label", "group", "split", "fold", "n_subject", "n_body"]
COLS = META + ["subject", "body"]


def get_archive(folder, name):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    expected = VI_FILES[name][1] if name in VI_FILES else ARCHIVES[name]
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == expected:
        return path
    url = (AUEB if name.startswith("enron") else BASE) + name
    if name in VI_FILES:
        url = "https://raw.githubusercontent.com/" + VI_FILES[name][0]
    print("Downloading", url, flush=True)
    for attempt in range(3):
        try:
            with urlopen(url, timeout=60) as conn:
                content = conn.read(32_000_000)
            if hashlib.sha256(content).hexdigest() != expected:
                raise ValueError(f"SHA-256 mismatch at {url}. Check the source before continuing.")
            path.write_bytes(content)
            return path
        except OSError:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


class VisibleText(HTMLParser):
    """Chỉ đọc chữ từ HTML. Không chạy mã, không tải ảnh hoặc liên kết."""
    hidden = {"script", "style", "head", "noscript", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.hidden:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in self.hidden:
            self.depth = max(0, self.depth - 1)

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)


def read_message(raw):
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    try:
        subject = str(msg.get("Subject", ""))
    except (LookupError, UnicodeError, ValueError, IndexError):
        subject = ""
    part = msg.get_body(preferencelist=("plain", "html"))
    if part is None or part.is_attachment() or part.get_filename():
        return subject, ""
    payload = part.get_payload(decode=True) or b""
    try:
        body = payload.decode(part.get_content_charset() or "utf-8", errors="replace")
    except (LookupError, UnicodeError, ValueError):
        body = payload.decode("latin-1", errors="replace")
    if part.get_content_type() == "text/html" or re.search(r"(?i)<(?:html|body|div|table|br)\b", body):
        reader = VisibleText()
        reader.feed(body)
        reader.close()
        body = " ".join(reader.parts)
    return subject, body


def read_corpus(folder, external):
    for name in ARCHIVES:
        if name.startswith("enron") != external:
            continue
        path = get_archive(folder, name)
        print("Parsing", name, flush=True)
        with tarfile.open(path, "r:*") as tar:
            for m in sorted(tar.getmembers(), key=lambda el: el.name):
                if not m.isfile() or m.size > 2_000_000:
                    continue
                if external:
                    match = re.fullmatch(r"enron1/(ham|spam)/[^/]+\.txt", m.name)
                    if not match:
                        continue
                    source = "enron1"
                    label = int(match.group(1) == "spam")
                    raw = tar.extractfile(m).read().decode("latin-1")
                    head, _, body = raw.partition("\n")
                    subject = re.sub(r"(?i)^subject:\s*", "", head)
                else:
                    match = re.fullmatch(r"(easy_ham(?:_2)?|hard_ham|spam(?:_2)?)/\d+\.[a-f0-9]{32}", m.name)
                    if not match:
                        continue
                    source = match.group(1)
                    label = int(source.startswith("spam"))
                    subject, body = read_message(tar.extractfile(m).read())
                yield source, label, subject, body


def vietnamese_records(folder, name):
    """Chỉ lấy các trường chữ. Bỏ hoàn toàn các bản dịch của bộ tăng cường."""
    csv.field_size_limit(2_000_000)
    path = get_archive(folder, name)
    print("Parsing", name, flush=True)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if name == "train_data.csv":
                yield "vi_corpus", int(row["Label"]), "", row["Email"]
            elif name == "scenarios_train.csv":
                if row["source"] == "synthetic" and row["split"] == "train":
                    label = {"ham": 0, "spam": 1, "phishing": 1}[row["label"]]
                    yield "vi_synthetic", label, row["subject"], row["body"]
            elif name == "dataset.csv":
                label = {"ham": 0, "spam": 1}[row["label"]]
                yield "vi_other", label, row["subject"], row["body"]


def clean_rows(records, blocked=None, lang="en"):
    stats, sources, labels = Counter(), Counter(), Counter()
    buckets = defaultdict(list)
    blocked = blocked or set()
    for source, label, subject, body in records:
        stats["raw"] += 1
        sources[source] += 1
        labels[label] += 1
        sw, bw = fields(subject, body)
        if not (sw or bw):
            stats["empty"] += 1
            continue
        full = " ".join(sw + bw)
        uid = fingerprint(full)
        thread = words(REPLY.sub("", PREFIX.sub("", subject)))
        row = dict(id=uid, lang=lang, source=source, label=label, subject=" ".join(sw),
                   body=" ".join(bw), n_subject=len(sw), n_body=len(bw),
                   group=uid, split="external", fold=-1,
                   thread=(fold(" ".join(thread)) if len(thread) >= 2 else ""))
        buckets[uid].append(row)
    records = []
    for uid, group in buckets.items():
        if len({r["label"] for r in group}) > 1:
            stats["conflicting_rows"] += len(group)
        elif uid in blocked:
            stats["cross_corpus_overlap"] += len(group)
        else:
            records.append(group[0])
            stats["duplicates"] += len(group) - 1
    stats["kept"] = len(records)
    stats["ham"] = sum(r["label"] == 0 for r in records)
    stats["spam"] = sum(r["label"] == 1 for r in records)
    for k in ("empty", "conflicting_rows", "cross_corpus_overlap", "duplicates"):
        stats.setdefault(k, 0)
    return records, dict(**stats, raw_by_source=dict(sources), raw_ham=labels[0], raw_spam=labels[1])


def similar_pairs(rows, threshold=0.65):
    """Jaccard chính xác trên tập cụm 3 tiếng. Chỉ để chia nhóm, không làm đặc trưng học."""
    docs = [fold((r["subject"] + " " + r["body"]).strip()) for r in rows]
    counts = CountVectorizer(ngram_range=(3, 3), binary=True, lowercase=False,
                             dtype=np.int32).fit_transform(docs)
    numbers = counts.getnnz(axis=1)
    transpose = counts.T.tocsr()
    for start in range(0, len(rows), 160):
        overlap = (counts[start:start + 160] @ transpose).tocoo()
        a, b = overlap.row + start, overlap.col
        union = numbers[a] + numbers[b] - overlap.data
        good = (a < b) & (overlap.data >= threshold * union)
        yield from zip(a[good].tolist(), b[good].tolist())


def group_and_split(rows, near=False):
    # Các thư cùng tiêu đề sau khi bỏ Re/Fwd, hoặc cùng thân bài dài, ở chung nhóm.
    parent = list(range(len(rows)))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    seen = {}
    for i, r in enumerate(rows):
        for key in [("s", r["thread"]), ("b", fold(r["body"]) if r["n_body"] >= 12 else "")]:
            if key[1]:
                j = seen.setdefault(key, i)
                parent[root(i)] = root(j)
    if near:
        for a, b in similar_pairs(rows):
            parent[root(b)] = root(a)
    for i, r in enumerate(rows):
        r["group"] = rows[root(i)]["id"]
    y = np.array([r["label"] for r in rows])
    groups = np.array([r["group"] for r in rows])

    def folds(n):
        return StratifiedGroupKFold(n_splits=n, shuffle=True, random_state=SEED)

    dev, test = next(folds(5).split(np.zeros(len(y)), y, groups))
    for i in test:
        rows[i]["split"] = "test"
    for k, (_, valid) in enumerate(folds(5).split(dev, y[dev], groups[dev])):
        for i in dev[valid]:
            rows[i]["split"], rows[i]["fold"] = "dev", k
    assert set(groups[dev]).isdisjoint(groups[test])
    return {"groups": len(set(groups)), "largest_group": max(Counter(groups).values()),
            "split_counts": {part: dict(Counter(r["label"] for r in rows if r["split"] == part))
                             for part in ("dev", "test")},
            "dev_folds": {i: dict(Counter(r["label"] for r in rows if r["fold"] == i))
                          for i in range(5)}}


def save(rows, name, out, local):
    # CSV đọc được tại máy người dùng. Chỉ đóng gói mã từ và thống kê.
    with (local / f"{name}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with (out / f"{name}_index.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=META, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with gzip.GzipFile(filename=str(out / f"{name}.csv.gz"), mode="wb", mtime=0) as gz:
        with io.TextIOWrapper(gz, newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLS, extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow({**row, "subject": encode(row["subject"].split()),
                                 "body": encode(row["body"].split())})


def run(raw, local, out, include_external=True):
    local.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    summary = {"seed": SEED}
    used, vocab = set(), set()

    def record(key, rows, audit):
        save(rows, key, out, local)
        summary[key] = audit
        for r in rows:
            if r["id"] in used:
                raise ValueError("Duplicate between sources")
            used.add(r["id"])
            vocab.update(fold(r["subject"]).split())
            vocab.update(fold(r["body"]).split())
        print(key, audit, flush=True)

    en, en_stats = clean_rows(read_corpus(raw, False))
    en_stats.update(group_and_split(en))
    record("spamassassin", en, en_stats)
    vi, vi_stats = clean_rows(vietnamese_records(raw, "train_data.csv"), used, "vi")
    vi_stats.update(group_and_split(vi, near=True))
    record("vietnamese", vi, vi_stats)
    extra, extra_stats = clean_rows(vietnamese_records(raw, "scenarios_train.csv"), used, "vi")
    for r in extra:
        r.update(split="augment", fold=-2)
    # Các thư mô phỏng gần trùng với dữ liệu chính không được bổ sung vào tập học.
    bad = {j - len(vi) for i, j in similar_pairs(vi + extra) if i < len(vi) <= j}
    extra = [r for i, r in enumerate(extra) if i not in bad]
    extra_stats.update(near_overlap=len(bad), kept=len(extra),
                       ham=sum(r["label"] == 0 for r in extra), spam=sum(r["label"] for r in extra))
    record("vi_support", extra, extra_stats)
    if include_external:
        record("enron1", *clean_rows(read_corpus(raw, True), used))
        other, stats = clean_rows(vietnamese_records(raw, "dataset.csv"), used, "vi")
        n = len(vi) + len(extra)
        bad = {j - n for i, j in similar_pairs(vi + extra + other) if i < n <= j}
        other = [r for i, r in enumerate(other) if i not in bad]
        stats.update(near_overlap=len(bad), kept=len(other),
                     ham=sum(r["label"] == 0 for r in other), spam=sum(r["label"] for r in other))
        record("vi_other", other, stats)

    if len({token_id(t) for t in vocab}) != len(vocab):
        raise ValueError("Token hash collision")
    summary["unique_tokens_checked"] = len(vocab)
    (out / "audit.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf8")
    print("Readable text:", local, "\nTraining files:", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", default=ROOT / "local" / "archives", type=Path)
    parser.add_argument("--out", default=ROOT / "local" / "data", type=Path)
    parser.add_argument("--main-only", action="store_true", help="Skip the external corpora")
    args = parser.parse_args()
    run(args.raw, ROOT / "local", args.out, not args.main_only)
