"""The engine holds none of this book's names: they belong in its data or in tools/local/."""

import csv
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ("tools", "tests", "scripts", "docker", ".github/workflows", ".github/actions", "Makefile",
          ":!tools/local", ":!tests/local", ":!tests/sample-book")
OTHER = {"Java"}  # also a programming language


def test_engine_names_no_place_or_person_of_this_book():
    with (ROOT / "research/gazetteer.csv").open(encoding="utf-8", newline="") as f:
        names = {row["book_name"] for row in csv.DictReader(f)}
    people = yaml.safe_load((ROOT / "research/registry/characters.yaml").read_text(encoding="utf-8"))["people"]
    names |= {form for p in people for form in (p["book_name"], *p["aliases"])} | {"Polo", "Yule", "Ramusio"}
    pattern = re.compile(r"(?<!\w)(" + "|".join(re.escape(n) for n in names - OTHER if len(n) > 3) + r")(?!\w)")
    files = subprocess.run(["git", "ls-files", "-z", "--", *ENGINE], cwd=ROOT, check=True,
                           capture_output=True, text=True).stdout.split("\0")
    found = [f"{file}: {name}" for file in files if (ROOT / file).is_file()
             for name in pattern.findall((ROOT / file).read_text(encoding="utf-8"))]
    assert found == []
