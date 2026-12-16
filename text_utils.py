"""Tiền xử lý thống nhất. Tệp web/app.js có bản tương đương cho trình duyệt."""
from functools import lru_cache
from hashlib import sha256
import re
import unicodedata

LINK = re.compile(r"(?i)\b(?:https?://|ftp://|www\.)\S+")
EMAIL = re.compile(r"(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}")
NUMBER = re.compile(r"\d+")
WORD = re.compile(r"(?u)[^\W\d_]{2,}")
REPLY = re.compile(r"(?i)^\s*(?:(?:re|fw|fwd|aw|trả lời|chuyển tiếp)(?:\[\d+\])?\s*:\s*)+")
PREFIX = re.compile(r"(?i)^\s*(?:\[spam\]|\*+spam\*+)\s*")


def words(text):
    text = unicodedata.normalize("NFKC", text or "").lower()
    text = LINK.sub(" urltoken ", text)
    text = EMAIL.sub(" mailtoken ", text)
    text = NUMBER.sub(" numtoken ", text)
    return WORD.findall(text)


def fields(subject, body):
    return words(PREFIX.sub("", subject or "")), words(body)


def fold(text):
    """Đưa thư có dấu và không dấu về cùng dạng. Giữ chữ gốc riêng để hiển thị."""
    return "".join(c for c in unicodedata.normalize("NFD", text.replace("đ", "d"))
                   if unicodedata.category(c) != "Mn")


@lru_cache(maxsize=150_000)
def token_id(word):
    return sha256(fold(word).encode("utf-8")).hexdigest()[:16]


def encode(tokens):
    return " ".join(token_id(w) for w in tokens)


def fingerprint(text):
    return sha256(fold(text).encode("utf-8")).hexdigest()[:24]
