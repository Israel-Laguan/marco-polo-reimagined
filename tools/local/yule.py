"""Yule–Cordier: where the main text sits in the two files, and its Ramusio passages.

usage: python3 tools/local/yule.py --ramusio > archive/tools/seed/ramusio-brackets.txt
"""
import re
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from base_text import CORPUS, REFS, _raw, coverage, find_quote, grams, joined, ngrams, norm, words  # noqa: E402, F401
from paths import MANUSCRIPT as BOOK  # noqa: E402, F401

# Main text of the Book (prologue to the end of Book IV), excluding Yule's
# introduction, its sidenotes, and the appendices. 1-based line numbers.
MAIN_TEXT = {"yule-vol1.txt": (12451, None), "yule-vol2.txt": (1351, 26929)}


@lru_cache(maxsize=None)
def ramusio_passages():
    """Text of every square-bracketed passage in Yule's main text (Ramusio-only additions).

    Main text is the column-0 prose; notes are indented. Drops illustration captions,
    bare numbers, Cordier's editorial brackets ("—H. C.") and passages under 3 words.
    """
    out = []
    for name, (start, end) in MAIN_TEXT.items():
        lines = _raw(name).split("\n")[start - 1:end]
        paras, buf = [], []
        for line in lines + [""]:
            if line and not line[0].isspace():
                buf.append(line)
            elif buf:
                paras.append(" ".join(buf))
                buf = []
        for p in paras:
            for m in re.finditer(r"\[([^\[\]]+)\]", p):
                s = re.sub(r"\{\d+\}", "", m.group(1)).strip()
                if s.startswith(("Illustration", "Sidenote")) or "—H. C." in s:
                    continue
                if len(s.split()) >= 3:
                    out.append(s)
    return tuple(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["--ramusio"]:
        print("\n".join(ramusio_passages()))
    else:
        sys.exit(__doc__)
