"""Nối dự đoán với nội dung đã chuẩn hóa cục bộ theo mã thư. Không ghi đè nhận xét cũ."""
import argparse
from pathlib import Path
import pandas as pd
from experiment import ROOT, MAIN, EXTERNAL


def export_errors(source, lang, split):
    key = (MAIN if split == "test" else EXTERNAL)[lang]
    text_file = ROOT / "local" / f"{key}.csv"
    if not text_file.exists():
        raise SystemExit("Run python prepare.py first.")
    mail = pd.read_csv(text_file, keep_default_na=False, dtype={"id": str})
    pred = pd.read_csv(source / f"{lang}_{split}_predictions.csv", dtype={"id": str},
                       keep_default_na=False)
    selected = pred[pred.outcome.isin(["FP", "FN", "NA"])].copy()
    cases = selected.merge(mail[["id", "subject", "body"]], on="id", how="inner", validate="1:1")
    if len(cases) != len(selected):
        raise ValueError("Mismatched dataset version")
    cases["reason_hypothesis"] = ""
    cases["notes"] = ""
    stem = f"errors_{lang}_{split}"
    target = ROOT / "local" / (stem + ".csv")
    k = 1
    while target.exists():
        k += 1
        target = ROOT / "local" / f"{stem}-{k}.csv"
    cases.to_csv(target, index=False, encoding="utf-8-sig")
    print("Saved", len(cases), "rows:", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "reference")
    parser.add_argument("--lang", choices=["en", "vi", "both"], default="both")
    parser.add_argument("--external", action="store_true")
    args = parser.parse_args()
    for language in (["en", "vi"] if args.lang == "both" else [args.lang]):
        export_errors(args.source, language, "external" if args.external else "test")
