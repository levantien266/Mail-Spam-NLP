"""Huấn luyện hai bộ lọc và bộ tự chọn ngôn ngữ. Giới hạn fit ở dev và augment."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.naive_bayes import MultinomialNB, ComplementNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from text_utils import encode, fingerprint, words

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
SEED = 42
GRID = {
    "MultinomialNB": ("alpha", [1.0, 0.1, 0.01]),
    "ComplementNB": ("alpha", [1.0, 0.1, 0.01]),
    "LogisticRegression": ("C", [0.5, 2.0, 8.0]),
    "LinearSVC": ("C", [0.25, 1.0, 4.0]),
}
# Mỗi cấu hình biến đổi chỉ học trên phần huấn luyện trong từng fold.
VIEWS = [(1, 2), (2, 2), (3, 3)]  # (n-gram dài nhất, số văn bản tối thiểu)
METRICS = ["accuracy", "precision", "recall", "f1", "fpr"]
MAIN = {"en": "spamassassin", "vi": "vietnamese"}
EXTERNAL = {"en": "enron1", "vi": "vi_other"}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def read_data(path):
    df = pd.read_csv(path, keep_default_na=False, dtype={
        "id": str, "subject": str, "body": str, "group": str, "label": int, "fold": int})
    if not df.id.is_unique or set(df.label) != {0, 1}:
        raise ValueError("Duplicate IDs or invalid labels")
    if df.groupby("group")[["split", "fold"]].nunique().gt(1).any().any():
        raise ValueError("A group crosses partition boundaries")
    # Mọi trường metadata, kể cả ngôn ngữ và nguồn, đều nằm ngoài đầu vào của bộ lọc.
    df["text"] = (df.subject + " " + df.body).str.strip()
    if df.text.eq("").any() or not df.text.is_unique:
        raise ValueError("Empty or duplicate normalized email")
    return df


def short_examples():
    """48 cặp thư tự viết. Chỉ bổ sung vào phần fit để đại diện cho thư ngắn."""
    raw = pd.read_csv(ROOT / "short_examples.tsv", sep="\t", keep_default_na=False)
    rows = []
    for row in raw.itertuples(index=False):
        for lang in MAIN:
            tokens = words(getattr(row, lang))
            uid = fingerprint(" ".join(tokens))
            content = encode(tokens)
            rows.append(dict(id=uid, lang=lang, source="short_examples", label=row.label,
                             group=uid, split="augment", fold=-2, n_subject=0, n_body=len(tokens),
                             subject="", body=content, text=content))
    return pd.DataFrame(rows)


def load_corpora(folder=DATA, external=False):
    tables = {}
    for lang, name in MAIN.items():
        table = read_data(folder / (name + ".csv.gz"))
        dev = table[table.split == "dev"]
        test = table[table.split == "test"]
        if (len(dev) + len(test) != len(table) or set(dev.fold) != set(range(5))
                or set(test.fold) != {-1} or set(table.lang) != {lang}):
            raise ValueError(f"Invalid partition in {name}")
        tables[name] = table
    support = read_data(folder / "vi_support.csv.gz")
    if set(support.split) != {"augment"} or set(support.lang) != {"vi"} or set(support.fold) != {-2}:
        raise ValueError("Invalid training supplement")
    tables["vi_support"] = support
    tables["short_examples"] = short_examples()
    if external:
        for lang, name in EXTERNAL.items():
            table = read_data(folder / (name + ".csv.gz"))
            if set(table.split) != {"external"} or set(table.lang) != {lang}:
                raise ValueError(f"Invalid external partition: {name}")
            tables[name] = table
    combined = pd.concat(tables.values(), ignore_index=True)
    if not combined.id.is_unique or not combined.text.is_unique:
        raise ValueError("Cross-corpus duplicate")
    return combined


def assert_training(df):
    if df.empty or not set(df.split) <= {"dev", "augment"}:
        raise ValueError("Only dev and augment are permitted during model selection and fitting")


def vectorizer(n, min_df):
    return TfidfVectorizer(ngram_range=(1, int(n)), lowercase=False, sublinear_tf=True,
                           min_df=int(min_df), max_features=60000, norm="l2")


def classifier(name, value):
    if name == "MultinomialNB":
        return MultinomialNB(alpha=value)
    if name == "ComplementNB":
        return ComplementNB(alpha=value)
    if name == "LogisticRegression":
        return LogisticRegression(C=value, max_iter=1500, solver="liblinear", random_state=SEED)
    if name == "LinearSVC":
        return LinearSVC(C=value, dual="auto", max_iter=6000, random_state=SEED)
    raise ValueError(name)


def scores(y, pred):
    tn, fp, fn, tp = map(int, confusion_matrix(y, pred, labels=[0, 1]).ravel())
    return {"n": int(len(y)), "accuracy": float(accuracy_score(y, pred)),
            "precision": float(precision_score(y, pred, zero_division=0)),
            "recall": float(recall_score(y, pred, zero_division=0)),
            "f1": float(f1_score(y, pred, zero_division=0)),
            "fpr": fp / (tn + fp) if tn + fp else 0.0,
            "tn": tn, "fp": fp, "fn": fn, "tp": tp}


def validate(train_pool):
    assert_training(train_pool)
    lang, = train_pool.lang.unique()
    runs = defaultdict(list)
    for n, min_df in VIEWS:
        for k in range(5):
            print(f"{lang}: ngram=1..{n}  min_df={min_df}  fold {k+1}/5", flush=True)
            train = train_pool[train_pool.fold != k]
            valid = train_pool[train_pool.fold == k]
            if set(valid.split) != {"dev"} or not set(train.group).isdisjoint(valid.group):
                raise ValueError("Invalid validation fold")
            vec = vectorizer(n, min_df)
            X = vec.fit_transform(train.text)
            V = vec.transform(valid.text)
            for name, (param, values) in GRID.items():
                for value in values:
                    clf = classifier(name, value).fit(X, train.label)
                    runs[name, n, min_df, param, value].append(scores(valid.label, clf.predict(V)))
    rows = []
    for (name, n, min_df, p, v), results in runs.items():
        row = dict(lang=lang, model=name, max_ngram=n, min_df=min_df, param=p, value=v)
        row.update({m: float(np.mean([r[m] for r in results])) for m in METRICS})
        row.update({f"fold_{i}_f1": r["f1"] for i, r in enumerate(results)})
        row["f1_std"] = float(np.std([r["f1"] for r in results]))
        rows.append(row)
    return pd.DataFrame(rows).sort_values(["f1", "precision", "max_ngram"],
                                         ascending=[False, False, True], ignore_index=True)


def fit_selected(train_pool, config):
    assert_training(train_pool)
    if set(train_pool.lang) != {config["lang"]}:
        raise ValueError("Selected language and training corpus differ")
    pipe = Pipeline([("tfidf", vectorizer(config["max_ngram"], config["min_df"])),
                     ("model", classifier(config["model"], config["value"]))])
    return pipe.fit(train_pool.text, train_pool.label)


def fit_language(train_pool):
    """Chọn ngôn ngữ theo sự có mặt của các từ. Không dùng nhãn spam."""
    assert_training(train_pool)
    if set(train_pool.lang) != {"en", "vi"}:
        raise ValueError("Both languages are required")
    pipe = Pipeline([("counts", CountVectorizer(min_df=3, lowercase=False, binary=True)),
                     ("model", MultinomialNB(alpha=.5, fit_prior=False))])
    return pipe.fit(train_pool.text, train_pool.lang)


def linear_params(model):
    """Đổi 4 bộ phân loại nhị phân thành trọng số tuyến tính cho bản chạy offline."""
    if isinstance(model, (MultinomialNB, ComplementNB)):
        weights = model.feature_log_prob_[1] - model.feature_log_prob_[0]
        bias = 0.0 if isinstance(model, ComplementNB) else model.class_log_prior_[1] - model.class_log_prior_[0]
    else:
        weights, bias = model.coef_[0], model.intercept_[0]
    return weights, float(bias)


def export_model(pipe):
    vec, clf = pipe.steps[0][1], pipe.steps[1][1]
    weights, bias = linear_params(clf)
    if isinstance(vec, CountVectorizer) and not isinstance(vec, TfidfVectorizer):
        assert list(clf.classes_) == ["en", "vi"]
        return {"bias": bias, "vocab": {name: float(weights[i]) for name, i in vec.vocabulary_.items()}}
    assert list(clf.classes_) == [0, 1]
    idf = vec.idf_
    vocab = {name: [float(idf[i]), float(weights[i])] for name, i in vec.vocabulary_.items()}
    return {"bias": bias, "vocab": vocab, "n": vec.ngram_range[1], "model": type(clf).__name__}


def evaluate_auto(pipes, language_model, frame):
    """Đánh giá toàn bộ quy trình định tuyến, kể cả trường hợp sai ngôn ngữ."""
    picked = language_model.predict(frame.text)
    pred = np.zeros(len(frame), dtype=int)
    known = np.zeros(len(frame), dtype=bool)
    for lang, pipe in pipes.items():
        mask = picked == lang
        if mask.any():
            X = pipe[0].transform(frame.text[mask])
            pred[mask] = pipe[1].predict(X)
            known[mask] = X.getnnz(axis=1) > 0
    return picked, pred, known


def support_ablation(train_pool, config):
    """Thử bỏ toàn bộ mẫu bổ sung, giữ nguyên cấu hình đã chọn và cách chia."""
    assert_training(train_pool)
    dev = train_pool[train_pool.split == "dev"]
    values = []
    for k in range(5):
        model = fit_selected(dev[dev.fold != k], config)
        valid = dev[dev.fold == k]
        values.append(float(f1_score(valid.label, model.predict(valid.text), zero_division=0)))
    return {"folds": values, "mean": float(np.mean(values))}
