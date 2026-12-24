"""Lint checks that only this book needs; tools/lint.py loads every c_* function here.

usage: python3 tools/local/lint_rules.py    rebuild ramusio-manifest.json from the first draft
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import yule  # noqa: E402

MANIFEST = Path(__file__).with_name("ramusio-manifest.json")
BASELINE_COMMIT = "1204156"  # first-draft import; source for the Ramusio manifest
ROMAN_LOC = re.compile(r"\bBook (?:I{1,3}|IV)\.[ivxlc]+\b|\bPrologue [ivxlc]+\b")


def ramusio_hits(para, passages=None):
    """Ramusio passages a (near-verbatim) paragraph reproduces: >= 3 shared 8-grams,
    or the whole normalised passage as a substring for short (5-9 word) passages."""
    passages = passages or _passage_index()
    w = yule.norm(para)
    pg = yule.grams(w, 8)
    flat = " " + " ".join(w) + " "
    hits = []
    for idx, (text, pw, g8) in enumerate(passages):
        if (len(pw) >= 10 and len(g8 & pg) >= 3) or (5 <= len(pw) < 10 and " " + " ".join(pw) + " " in flat):
            hits.append(idx)
    return hits


_PI = None


def _passage_index():
    global _PI
    if _PI is None:
        _PI = [(t, yule.norm(t), yule.grams(yule.norm(t), 8)) for t in yule.ramusio_passages()]
    return _PI


def c_ramusio(doc, ctx):
    """Require note provenance for detectable borrowings, including witness corrections."""
    for ln, p in doc.paras:
        if not ramusio_hits(p):
            continue
        cites = [int(x) for x in re.findall(r"\[(\d+)\]", p)]
        if not cites:
            yield "warning", ln, "possible Ramusio passage without a note anchor"
        elif not any(re.search(r"\bRamusio-(?:only\b| and \w+-only\b)", t)
                     for c in cites for _, t in doc.notes.get(c, [])):
            yield "error", ln, "Ramusio passage needs a provenance label in an anchored Note"


def c_roman_locators(doc, ctx):
    for i, line in enumerate(doc.lines):
        for m in ROMAN_LOC.finditer(line):
            yield "error", i + 1, f"old locator “{m.group(0)}”: use [@yc, 1.61] / YC 1.61 (run tools/local/cite_convert.py --pass A)"


def build_manifest():
    """Per file: the Ramusio passages its first draft (BASELINE_COMMIT) reproduces."""
    import lint
    out = {}
    for path in lint.default_files():
        rel = str(path.relative_to(lint.BOOK))
        try:
            src = subprocess.run(["git", "show", f"{BASELINE_COMMIT}:book/{rel}"], cwd=lint.BOOK,
                                 capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError:
            continue
        doc = lint.Doc(rel, text=src)
        found = sorted({h for _, p in doc.paras for h in ramusio_hits(p)})
        if found:
            out[rel] = [yule.ramusio_passages()[h][:80] for h in found]
    MANIFEST.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{MANIFEST.name}: {sum(map(len, out.values()))} passages in {len(out)} files")


if __name__ == "__main__":
    build_manifest()
