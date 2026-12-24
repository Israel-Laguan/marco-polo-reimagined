"""Citation-style checks for the lint, loaded by tools/lint.py.

Each check takes (doc, ctx) and yields (severity, line, message), like the checks in lint.py.
"""
import csv
import re
from functools import lru_cache
from pathlib import Path

from paths import BIBLIOGRAPHY as BIB, REGISTRY
from rules import RULES

NAME_MAP = REGISTRY / "name-keys.csv"

KEY = re.compile(r"(?<![\w.])-?@([A-Za-z][\w:.#$%&+?<>~/-]*\w)")


@lru_cache(maxsize=None)
def bib_keys():
    if not BIB.exists():
        return frozenset()
    return frozenset(re.findall(r"^@\w+\{([^,\s]+),", BIB.read_text(encoding="utf-8"), re.M))


def c_cite_keys(doc, ctx):
    keys = bib_keys()
    for i, line in enumerate(doc.lines):
        for m in KEY.finditer(line):
            if m.group(1) not in keys:
                yield "error", i + 1, f"citation key @{m.group(1)} is not in manuscript/bibliography.bib"


def c_epigraph_credit(doc, ctx):
    rule = RULES["epigraph_credit"]
    for ln, line in doc.epigraph:
        m = re.match(r"^[—–-]\s*(.*)$", line)
        if m and not any(re.search(form, m.group(1)) for form in rule["forms"]):
            yield "error", ln, rule["message"]


@lru_cache(maxsize=None)
def modern_scholars():
    """Map modern names and candidate works; exclude common-word surnames."""
    with NAME_MAP.open(encoding="utf-8", newline="") as f:
        rows = csv.DictReader(f)
        return [(row["name_as_cited"], frozenset(filter(None, row["keys"].split(";"))), row["rule"],
                 re.compile(r"(?<![\w–-])" + re.escape(row["name_as_cited"]) + r"(?![\w–-])"))
                for row in rows if row["group"] == "A" and row["rule"] in ("key", "context", "needs-edition")
                and row["name_as_cited"] not in RULES["names"].get("ambiguous_scholars", [])]


def c_unkeyed_scholars(doc, ctx):
    for entries in doc.notes.values():
        for ln, note in entries:
            keys = {match.group(1) for match in KEY.finditer(note)}
            prose = re.sub(r"\[[^\]]*@[\s\S]*?\]", " ", note)
            missing = []
            for name, candidates, rule, pattern in modern_scholars():
                match = pattern.search(prose)
                if match and not candidates.intersection(keys):
                    missing.append((match.start(), name, candidates, rule))
            for _, name, candidates, rule in sorted(missing):
                if rule == "key" and len(candidates) == 1:
                    detail = f"no matching citation @{next(iter(candidates))} in this Note"
                else:
                    detail = "no identified matching work in this Note"
                yield "error", ln, f"{name}: {detail}; review the source"
