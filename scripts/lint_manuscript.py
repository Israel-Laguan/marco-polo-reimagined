#!/usr/bin/env python3
"""Run the manuscript lint with a content-hash cache (stage 1: content).

Each chapter's result is cached by sha256(chapter bytes + linter code + data
files). Unchanged chapters are skipped on a cache hit while the full-book
report is still emitted. Errors decide pass/fail; warnings are informational.

usage: python3 scripts/lint_manuscript.py [--cache-dir DIR] [-v]
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import lint  # noqa: E402

# Inputs that change a chapter's verdict; bump the cache when any of these move.
CODE_INPUTS = [
    *sorted((ROOT / "tools").glob("*.py")),
    *sorted((ROOT / "tools" / "local").glob("*.py")),
    *sorted((ROOT / "research" / "refs").glob("*.txt")),
    ROOT / "editorial" / "rules.yaml",
    ROOT / "manuscript" / "bibliography.bib",
    ROOT / "research" / "gazetteer.csv",
    ROOT / "research" / "registry" / "characters.yaml",
    ROOT / "research" / "registry" / "name-keys.csv",
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def code_hash():
    parts = []
    for path in CODE_INPUTS:
        if path.is_file():
            parts.append(f"{path.name}:{digest(path)}")
    return hashlib.sha256("|".join(parts).encode()).hexdigest()


def cached_result(path, cache_dir, base):
    key = hashlib.sha256(f"{base}:{digest(path)}".encode()).hexdigest()
    entry = cache_dir / f"{key}.json"
    if entry.is_file():
        return json.loads(entry.read_text(encoding="utf-8"))
    result = lint.run([path])[0]
    entry.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cache-dir", type=Path, default=ROOT / ".cache" / "manuscript-lint")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()
    args.cache_dir.mkdir(parents=True, exist_ok=True)
    base = code_hash()
    results = [cached_result(path, args.cache_dir, base) for path in lint.default_files()]
    lint.print_text(results, args.verbose)
    return 1 if any(r["errors"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())