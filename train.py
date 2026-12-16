"""Chọn bằng CV 5 phần. Thêm --final để đánh giá hai nguồn mỗi ngôn ngữ, xuất trọng số và web."""
import argparse
import json
import platform
from pathlib import Path
import time

import numpy as np
import pandas as pd
import sklearn
from threadpoolctl import threadpool_limits

from experiment import (DATA, ROOT, EXTERNAL, MAIN, digest, export_model, fit_language,
                        fit_selected, load_corpora, scores, validate, evaluate_auto, support_ablation)


def evaluate(frame, expected_lang, pipes, router, path):
    forced = pipes[expected_lang].predict(frame.text)
    picked, pred, known = evaluate_auto(pipes, router, frame)
    # Không che trường hợp thiếu từ. Báo độ phủ và điểm trên các mẫu trả được nhãn.
    # Báo thêm điểm toàn hệ thống, tính mọi spam không kết luận vào nhóm bỏ sót.
    result = scores(frame.label[known], pred[known])
    result["all_rows"] = scores(frame.label, np.where(known, pred, 0))
    result.update(total=len(frame), abstain=int((~known).sum()),
                  language_match=int((picked == expected_lang).sum()),
                  manual=scores(frame.label, forced),
                  always_ham=scores(frame.label, np.zeros(len(frame), dtype=int)))
    out = frame[["id", "lang", "source", "label", "group", "n_subject", "n_body"]].copy()
    out["selected_language"] = picked
    out["prediction"] = np.where(known, pred, -1)
    out["manual_prediction"] = forced
    out["outcome"] = np.select(
        [~known, (out.label == 0) & (pred == 1), (out.label == 1) & (pred == 0),
         (out.label == 1) & (pred == 1)], ["NA", "FP", "FN", "TP"], default="TN")
    out.to_csv(path, index=False, encoding="utf-8-sig")
    return result


def write_json(path, obj, compact=False):
    text = json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=None if compact else 2,
                      separators=(",", ":") if compact else None)
    path.write_text(text + "\n", encoding="utf-8")


def run(data, output, final):
    start = time.perf_counter()
    output.mkdir(parents=True, exist_ok=True)
    df = load_corpora(data)
    pool = df[df.split.isin(["dev", "augment"])]
    summary = {"python": platform.python_version(), "sklearn": sklearn.__version__,
               "seed": 42, "folds": 5, "models": {}, "data_sha256": {},
               "audit": json.loads((data / "audit.json").read_text(encoding="utf8"))}
    results = []
    for lang in ("en", "vi"):
        training = pool[pool.lang == lang]
        cv = validate(training)
        cv.to_csv(output / f"cv_{lang}.csv", index=False, encoding="utf-8-sig")
        results.append(cv)
        cfg = cv.loc[0, ["lang", "model", "max_ngram", "min_df", "param", "value"]].to_dict()
        summary["models"][lang] = {"selected": cfg, "dev_n": int((training.split == "dev").sum()),
                                   "augment_n": int((training.split == "augment").sum()),
                                   "cv_f1": float(cv.loc[0, "f1"]), "cv_std": float(cv.loc[0, "f1_std"])}
        print(lang, summary["models"][lang], flush=True)
    cv = pd.concat(results, ignore_index=True)
    cv.to_csv(output / "validation.csv", index=False, encoding="utf-8-sig")
    for name in list(MAIN.values()) + ["vi_support"] + (list(EXTERNAL.values()) if final else []):
        summary["data_sha256"][name] = digest(data / (name + ".csv.gz"))
    summary["short_examples_sha256"] = digest(ROOT / "short_examples.tsv")
    if final:
        for lang in MAIN:
            entry = summary["models"][lang]
            entry["without_support"] = support_ablation(pool[pool.lang == lang], entry["selected"])
        df = load_corpora(data, external=True)
        router = fit_language(pool)
        pipes = {lang: fit_selected(pool[pool.lang == lang], m["selected"])
                 for lang, m in summary["models"].items()}
        summary["evaluation"] = {}
        for lang in MAIN:
            summary["models"][lang]["features"] = len(pipes[lang][0].vocabulary_)
            for split in ("test", "external"):
                frame = df[(df.lang == lang) & (df.split == split)]
                key = f"{lang}_{split}"
                result = evaluate(frame, lang, pipes, router, output / f"{key}_predictions.csv")
                summary["evaluation"][key] = result
                print(key, {k: v for k, v in result.items() if not isinstance(v, dict)}, flush=True)
        bundle = {lang: export_model(pipe) for lang, pipe in pipes.items()}
        bundle["router"] = export_model(router)
        write_json(output / "models.json", bundle, True)
        summary["model_sha256"] = digest(output / "models.json")
    write_json(output / "summary.json", summary)
    if final:
        from build_web import build
        build(output, output / "MailScope.html")
    print(f"Completed in {time.perf_counter()-start:.1f}s. Results: {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--final", action="store_true", help="Evaluate frozen winners and build the app")
    args = parser.parse_args()
    destination = args.out or ROOT / "results" / ("final" if args.final else "cv")
    with threadpool_limits(limits=1):
        run(args.data, destination, args.final)
