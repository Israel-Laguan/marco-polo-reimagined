"""The text a book retells or quotes: normalised words, n-grams, quotation lookup.

The files are in research/refs/, named under `base_text` in editorial/rules.yaml.
"""
import re
from functools import lru_cache

from paths import RESEARCH
from rules import RULES

REFS = RESEARCH / "refs"
CORPUS = RULES.get("base_text", {}).get("files", [])


def norm(text):
    """Lower-case word list; folds curly quotes, drops {n} and [n] note markers."""
    text = text.replace("’", "'").replace("‘", "'")
    text = re.sub(r"\{\d+\}|\[\d+\]", "", text)
    return re.findall(r"[a-z]+", text.lower())


def grams(words, n):
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


@lru_cache(maxsize=None)
def _raw(name):
    return (REFS / name).read_text(encoding="utf-8").replace("\r", "")


@lru_cache(maxsize=None)
def words():
    return tuple(w for name in CORPUS for w in norm(_raw(name)))


@lru_cache(maxsize=None)
def ngrams(n):
    return frozenset(grams(words(), n))


@lru_cache(maxsize=None)
def joined():
    """Whole corpus as one space-separated normalised string, padded for word-boundary search."""
    return " " + " ".join(words()) + " "


def coverage(word_list, n):
    """Per-word flags: True where the word sits inside an n-gram shared with the base text."""
    Y = ngrams(n)
    cov = [False] * len(word_list)
    for i in range(len(word_list) - n + 1):
        if tuple(word_list[i:i + n]) in Y:
            cov[i:i + n] = [True] * n
    return cov


def find_quote(quote, min_words=4):
    """Check a quotation against the corpus.

    Strips [insertions], splits at ellipses, and requires every segment of at least
    `min_words` words to occur verbatim (after normalisation). Returns (verdict, missing, cov):
    verdict is "found", "missing", or "short" (no segment long enough to check); cov is the
    share of the quote's 5-grams found anywhere in the corpus (low = invented, high = misquoted).
    """
    quote = re.sub(r"\[[^\]]*\]", " ", quote)
    segs = [norm(s) for s in re.split(r"…|\.\.\.", quote)]
    segs = [s for s in segs if len(s) >= min_words]
    if not segs:
        return "short", [], 1.0
    corpus = joined()
    missing = [" ".join(s) for s in segs if " " + " ".join(s) + " " not in corpus]
    g = [t for s in segs for t in grams(s, 5)] or [tuple(s) for s in segs]
    cov = sum(t in ngrams(5) or len(t) < 5 and " " + " ".join(t) + " " in corpus for t in g) / len(g)
    return ("missing" if missing else "found"), missing, cov
