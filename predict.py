"""Dự đoán cục bộ từ JSON, không cần nạp pickle. Chỉ dùng thư viện chuẩn Python."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse
import json
import math
from text_utils import fields, token_id

ROOT = Path(__file__).resolve().parent


@lru_cache(maxsize=2)
def load(path=ROOT / "reference" / "models.json"):
    return json.loads(Path(path).read_text(encoding="utf8"))


def classify(models, ids, tokens=None, choice="auto"):
    if choice not in {"auto", "vi", "en"}:
        raise ValueError("Language must be auto, vi, or en")
    tokens = ids if tokens is None else tokens
    router = models["router"]
    diff = router["bias"] + sum(router["vocab"].get(word, 0.) for word in dict.fromkeys(ids))
    detected = "vi" if diff > 0 else "en"
    lang = detected if choice == "auto" else choice
    model = models[lang]
    vocab, counts, names = model["vocab"], Counter(), {}
    for n in range(1, model["n"] + 1):
        for i in range(len(ids) - n + 1):
            key = " ".join(ids[i:i+n])
            if key in vocab:
                counts[key] += 1
                names.setdefault(key, " ".join(tokens[i:i+n]))
    base = dict(lang=lang, detected=detected, model=model["model"], size=len(ids),
                known=sum(t in vocab for t in ids))
    if not counts:
        return dict(**base, label=None)
    unscaled = {key: (1 + math.log(freq)) * vocab[key][0] for key, freq in counts.items()}
    norm = math.sqrt(sum(x*x for x in unscaled.values()))
    contributions = [(names[k], (x/norm) * vocab[k][1]) for k, x in unscaled.items()]
    score = model["bias"] + sum(x[1] for x in contributions)
    return dict(**base, label=int(score > 0), score=score, bias=model["bias"],
                factors=sorted(contributions, key=lambda p: -abs(p[1])))


def predict(subject, body, language="auto", models=None):
    s, b = fields(subject, body)
    return classify(load() if models is None else models, [token_id(t) for t in s+b], s+b, language)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lang", choices=["auto","vi","en"], default="auto")
    ap.add_argument("--subject", default="")
    ap.add_argument("--body", default="")
    ap.add_argument("--models", type=Path, default=ROOT / "reference" / "models.json")
    args = ap.parse_args()
    result = predict(args.subject, args.body, args.lang, load(args.models))
    if result["label"] is not None:
        result["factors"] = result["factors"][:8]
    print(json.dumps(result, ensure_ascii=False, indent=2))
