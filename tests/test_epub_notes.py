"""EPB.T1: Notes pop up in the EPUB (tools/build/epub.lua)."""

import io
import re
import subprocess
import unittest
from pathlib import Path
from zipfile import ZipFile

import pytest

pytestmark = pytest.mark.toolchain

BOOK = Path(__file__).resolve().parents[1]
SOURCE = """# One

A claim [1]. Another claim [2]. See [credits](../assets/ATTRIBUTIONS.md).

::: howto
An example [3] is not a citation.
:::

---

## Notes

[1] ~ First note.

[2] ✓ Second note.

# Two

Again [1].

## Notes

[1] ◇ Same number, other chapter.
"""


def build(source):
    result = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "epub", "-M", "title=Notes",
         "--lua-filter", "tools/build/epub.lua"],
        input=source.encode(), cwd=BOOK, check=True, capture_output=True,
    )
    with ZipFile(io.BytesIO(result.stdout)) as epub:
        return [epub.read(f"EPUB/text/ch00{i}.xhtml").decode() for i in (1, 2)]


class EpubNotesTest(unittest.TestCase):
    def test_every_citation_links_to_its_note_and_back(self):
        one, two = build(SOURCE)
        for n in (1, 2):
            self.assertIn(f'<a href="ch001.xhtml#c01-n{n}" id="r-c01-n{n}" epub:type="noteref">', one)
            self.assertIn(f'<aside epub:type="footnote" id="c01-n{n}">', one)
            self.assertIn(f'href="ch001.xhtml#r-c01-n{n}"', one)
        self.assertIn("∼ First note.", one)  # the print glyph, not a raised tilde

    def test_ids_are_scoped_per_chapter(self):
        _, two = build(SOURCE)
        self.assertIn('id="c02-n1"', two)
        self.assertNotIn("c01-", two)

    def test_howto_example_and_repo_links_stay_unlinked(self):
        one, _ = build(SOURCE)
        self.assertEqual(len(re.findall('epub:type="noteref"', one)), 2)
        self.assertIn("An example [3] is not a citation.", one)
        self.assertNotIn("ATTRIBUTIONS.md", one)


if __name__ == "__main__":
    unittest.main()
