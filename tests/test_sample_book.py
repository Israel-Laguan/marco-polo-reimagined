"""The engine works for a book that is not this one: lint, manifest, builds and release packaging."""

import json
import subprocess
import sys

import pytest
import yaml
from PIL import Image

BAD_CHAPTER = """# Harbour

> “The lamp was thrown into the sea by an angry king.”
> — Someone

---

So far the town has slept. The keeper of the lamp was a careful woman, and every night she climbed the hill with oil and a clean cloth, and every morning she wrote down the names of the ships that had passed. Suddenly it rained. Suddenly it stopped. We were gonna leave Porthaven and Newpport. TODO

So far nobody minds. Anna says yes. Anna says no. Anna says perhaps [1]. *“One two three four five six.”* *“Seven.”* *“Eight.”*

— An aside that runs on for far more than the ten words it is allowed to have. Anyway.

— Another aside.

![A map](../assets/maps/harbour.svg)

*Caption:* Outside the brackets.

And so the chapter has ended [3].

## Notes

[1] Reader disagrees [@nobody1900].

[2] ★ Dispute: no.
"""


def run(book, *command, check=True):
    return subprocess.run(command, cwd=book, check=check, capture_output=True, text=True)


def lint(book, *files):
    return run(book, sys.executable, "tools/lint.py", "--json", *files, check=False)


def test_clean_chapters_pass_without_the_local_checks(sample_book):
    result = lint(sample_book)
    report = json.loads(result.stdout)
    assert [f["file"] for f in report["files"]] == ["vol-1/ch-01-harbour.md", "vol-1/front-01-before.md"]
    assert [f["issues"] for f in report["files"]] == [[], []]
    assert result.returncode == 0


def test_every_engine_check_fires_from_the_books_own_rules(sample_book):
    chapter = sample_book / "manuscript/vol-1/ch-02-bad.md"
    chapter.write_text(BAD_CHAPTER, encoding="utf-8")
    result = lint(sample_book, str(chapter))
    assert result.returncode == 1, result.stderr
    issues = json.loads(result.stdout)["files"][0]["issues"]
    rules = yaml.safe_load((sample_book / "editorial/rules.yaml").read_text(encoding="utf-8"))
    assert {i["check"] for i in issues} == set(rules["checks"]["narrative"]) - {"length", "sentence"}
    messages = [i["message"] for i in issues]
    assert "slang: “gonna”" in messages
    assert "“Suddenly” ×2 (> 1) at L8, L8" in messages
    assert any(m.startswith("verbatim Old Book ") for m in messages)

    chapter.write_text("# Chapter I-2\n## Long\n\n**[B]**\n\n---\n\n" + "word " * 201 + "ends.\n", encoding="utf-8")
    issues = json.loads(lint(sample_book, str(chapter)).stdout)["files"][0]["issues"]
    assert [i["check"] for i in issues] == ["length", "sentence"]


def test_a_chapter_with_only_its_headings_can_be_allowed(sample_book):
    chapter = sample_book / "manuscript/vol-1/ch-02-later.md"
    chapter.write_text("# Chapter I-2\n## Later\n", encoding="utf-8")

    def length():
        issues = json.loads(lint(sample_book, str(chapter)).stdout)["files"][0]["issues"]
        return [(i["severity"], i["message"]) for i in issues if i["check"] == "length"]

    assert length() == [("error", "not written yet")]
    rules = sample_book / "editorial/rules.yaml"
    rules.write_text(rules.read_text(encoding="utf-8").replace("length:\n", "length:\n  unwritten: warning\n"), encoding="utf-8")
    assert length() == [("warning", "not written yet")]


def test_a_cast_needs_only_its_names(sample_book):
    def check():
        return run(sample_book, sys.executable, "tools/characters.py", "check", check=False)

    assert check().stdout == "1 people, 0 cards, 0 scenes, 0 problems\n"
    with (sample_book / "editorial/rules.yaml").open("a", encoding="utf-8") as rules:
        rules.write("characters: {groups: [keepers]}\n")
    assert "anna: fields differ from" in check().stdout


def test_unknown_check_is_named(sample_book):
    rules = sample_book / "editorial/rules.yaml"
    rules.write_text(rules.read_text(encoding="utf-8").replace("essay: [slang,", "essay: [slnag,"), encoding="utf-8")
    result = lint(sample_book)
    assert result.returncode == 1
    assert "unknown checks: slnag" in result.stderr


def test_place_and_name_checks_need_no_registry(sample_book):
    (sample_book / "research/gazetteer.csv").unlink()
    (sample_book / "research/registry/characters.yaml").unlink()
    assert lint(sample_book).returncode == 0


def test_place_tables_come_from_the_books_own_groups(sample_book):
    def tables():
        return run(sample_book, sys.executable, "tools/gazetteer.py", "tables", "1").stdout

    assert "### Place table — places" in tables()
    with (sample_book / "editorial/rules.yaml").open("a", encoding="utf-8") as rules:
        rules.write("  place_tables: {1: [{heading: the hill, up_to: 0}, {heading: the shore}]}\n")
    assert "### Place table — the shore" in tables()
    assert "the hill" not in tables()


def test_pre_commit_stops_a_new_error_without_a_baseline(sample_book):
    run(sample_book, "git", "init", "-q")
    run(sample_book, sys.executable, "tools/sources_index.py")
    chapter = sample_book / "manuscript/vol-1/ch-01-harbour.md"
    run(sample_book, "git", "add", ".")
    assert run(sample_book, sys.executable, "tools/pre-commit", check=False).returncode == 0
    chapter.write_text(chapter.read_text(encoding="utf-8").replace("wakes before", "is gonna wake before"), encoding="utf-8")
    run(sample_book, "git", "add", ".")
    result = run(sample_book, sys.executable, "tools/pre-commit", check=False)
    assert result.returncode == 1
    assert "slang: “gonna”" in result.stdout


@pytest.mark.toolchain
def test_every_markdown_shape_reaches_its_macro(sample_book):
    run(sample_book, "tools/build/build.sh", "sheet", "conventions.md")
    tex = (sample_book / "build/sheet.tex").read_text(encoding="utf-8")
    for macro in ("bookchapter", "chaptertag{A}", "begin{epigraphq}", "begin{aside}", "begin{howto}", "scenebreak",
                  "notemark", "noteitem", "mk{", "figplaceholder", "includegraphics", "begin{longtable}", "autocite"):
        assert macro in tex, macro


@pytest.mark.toolchain
def test_volume_builds_in_every_format_without_a_cover(sample_book):
    for format in ((), ("txt",), ("html",), ("epub",)):
        run(sample_book, "tools/build/build.sh", *format, "vol1")
    for text in (run(sample_book, "pdftotext", "build/vol1.pdf", "-").stdout,
                 (sample_book / "build/vol1.txt").read_text(encoding="utf-8")):
        assert "OB 1.3" in text
        assert "Reader" in text
    result = run(sample_book, "tools/build/build.sh", "cover", "vol1", check=False)
    assert "no cover" in result.stderr


@pytest.mark.toolchain
def test_cover_takes_its_text_from_the_book(sample_book):
    manifest = sample_book / "manuscript/edition.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["volumes"][0]["cover"] = {"image": "cover.png", "colour": "335577", "credit": "A plain sample image."}
    manifest.write_text(json.dumps(data), encoding="utf-8")
    Image.new("RGB", (1200, 1600), "white").save(sample_book / "manuscript/assets/cover.png")
    (sample_book / "manuscript/back-covers.md").write_text(
        "# Back covers\n\n## Volume I\n\n**One lamp**\n\nA keeper climbs the hill.\n\n## Series\n\nThe series text.\n",
        encoding="utf-8")
    # any PDF stands in for the interior, which only supplies the page count
    (sample_book / "build").mkdir()
    (sample_book / "build/vol1.pdf").write_bytes((sample_book / "manuscript/assets/maps/harbour.pdf").read_bytes())
    run(sample_book, "tools/build/build.sh", "cover", "vol1")
    text = " ".join(run(sample_book, "pdftotext", "build/vol1-cover.pdf", "-").stdout.split())
    for expected in ("The Lamp", "Sample Author", "example.org/author", "A keeper climbs the hill.", "The series text."):
        assert expected in text
