"""BLD.T9: HTML / EPUB citations print the sigla like the PDF (tools/build/preview.lua)."""

import io
import re
import subprocess
import unittest
from pathlib import Path
from zipfile import ZipFile

import pytest

pytestmark = pytest.mark.toolchain

BOOK = Path(__file__).resolve().parents[1]
SAMPLE = BOOK / "tests/sample-book"  # the filters read manuscript/ from the working directory


def render(md, format="plain"):
    out = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", format, "--wrap=none", "--lua-filter", f"{BOOK}/tools/build/preview.lua",
         "--bibliography", "manuscript/bibliography.bib", "-M", "reference-section-title=Works cited"],
        input=md, cwd=SAMPLE, check=True, capture_output=True, text=True)
    return out.stdout.replace("\xa0", " "), out.stderr


class PreviewCitationTest(unittest.TestCase):
    def test_sigla_locators_and_works_cited(self):
        text, err = render("A [@ob, 1.61]. B [@obadd, on 2.23]. C [see @ob, 2.8; @reader1999harbour, 12]. "
                           "D [@field1988lamps, ch. 6; @ob, 3.3].\n")
        self.assertEqual(err, "")
        for s in ("(OB 1.61)", "(OB Add. on 2.23)", "(see OB 2.8; Reader 1999, 12)",
                  "(Field 1988, ch. 6; OB 3.3)", "OB (Mason, Ada, and Peter of Oldport). 1903.",
                  "OB Add. (Mason, Ada). 1920."):
            self.assertIn(s, text)
        self.assertNotIn("Mason and Peter of Oldport 1903", text)
        self.assertLess(text.index("Abbreviations"), text.index("(OB 1.61)"))
        cited = text[text.index("Works cited"):]
        self.assertEqual(len(re.findall(r"^\S.*\d{4}\. ", cited, re.M)), 4)  # only what is cited

    def test_no_sigla_no_abbreviations_page(self):
        text, _ = render("A [@reader1999harbour, 12].\n")
        self.assertNotIn("Abbreviations", text)
        self.assertIn("(Reader 1999, 12)", text)

    def test_unknown_key_warns(self):
        _, err = render("A [@nosuchkey2099].\n")
        self.assertIn("not found", err)

    def test_comparative_quote_prints_without_source_attribute(self):
        text, err = render('[“Quoted words from another work”]{src=other} [@reader1999harbour].\n', "html")
        self.assertEqual(err, "")
        self.assertIn("“Quoted words from another work”", text)
        self.assertNotIn('src="other"', text)
        self.assertIn('id="ref-reader1999harbour"', text)

    def test_glossary_has_one_visible_heading(self):
        text, err = render(
            '# Back Matter II-2\n## Glossary {#names-and-pronunciation}\n\n'
            '::: glossary\n\n- [**Oldport**]{#place-oldport-1} · Newport.\n\n:::\n', "html")
        self.assertEqual(err, "")
        self.assertNotIn("Back Matter II-2", text)
        self.assertRegex(text, r'<h1[^>]+id="names-and-pronunciation">Glossary</h1>')
        self.assertIn('id="place-oldport-1"', text)


    def test_epub_link_reaches_figure_in_another_chapter(self):
        source = (
            '# Chapter One\n\n[See the timeline](second.md#fig-timeline).\n\n'
            '# Chapter Two\n\n'
            '![Timeline](manuscript/assets/maps/coast.svg){#fig-timeline}\n'
        )
        result = subprocess.run(
            ["pandoc", "-f", "markdown", "-t", "epub", "-M", "title=Figure links",
             "--lua-filter", f"{BOOK}/tools/build/map-links.lua", "--lua-filter", f"{BOOK}/tools/build/preview.lua"],
            input=source.encode(), cwd=SAMPLE, check=True, capture_output=True,
        )
        with ZipFile(io.BytesIO(result.stdout)) as epub:
            first = epub.read("EPUB/text/ch001.xhtml").decode()
            second = epub.read("EPUB/text/ch002.xhtml").decode()
        self.assertIn('href="ch002.xhtml#fig-timeline"', first)
        self.assertIn('id="fig-timeline"', second)


if __name__ == "__main__":
    unittest.main()
