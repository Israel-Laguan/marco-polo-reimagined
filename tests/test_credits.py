"""Image credits printed in each volume (tools/build/credits.py)."""

import sys
import unittest
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BOOK / "tools"), str(BOOK / "tools/build")]
import credits
from edition import load

TABLE = credits.rows(
    "| X-1 | `field-guide/a.jpg` | [File:A (1).jpg](https://example.org/A_(1).jpg) | Ann | CC BY-SA 3.0 rs |\n"
    "| [b.jpg](public-domain/b.jpg) | Library. [CC BY 4.0](https://example.org/by). Cropped. |\n"
)


class CreditsTest(unittest.TestCase):
    def test_numbers_count_every_figure_and_skip_the_editions_own(self):
        text = credits.credits("I", ["![Map](../assets/maps/m.svg)\n\n![A](../assets/field-guide/a.jpg){width=60%}\n",
                                     "![B](../assets/public-domain/b.jpg)\n\n![P](../assets/plates/p.png)\n"], TABLE,
                               ["public-domain/b.jpg", "field-guide/a.jpg"])
        self.assertNotIn("**I.1**", text)
        self.assertIn("with AI image tools. They are Plates I.4.", text)
        self.assertIn("**I.2** [A (1).jpg](https://example.org/A_(1).jpg). Ann. "
                      "[CC\u00a0BY-SA\u00a03.0\u00a0rs](https://creativecommons.org/licenses/by-sa/3.0/rs/).", text)
        self.assertIn("**I.3** Library. [CC BY 4.0](https://example.org/by). Cropped.", text)
        self.assertIn("Front: Library. [CC BY 4.0](https://example.org/by). Cropped. Back: [A (1).jpg]", text)

    def test_page_names_only_the_kinds_of_image_in_the_volume(self):
        self.assertEqual(credits.credits("I", ["No figures."], TABLE, []), "")
        text = credits.credits("I", ["![D](../assets/diagrams/d.svg)\n\n![T](../assets/timelines/t.svg)"], TABLE, [])
        self.assertEqual(text, "# Image credits\n\nThe timelines and diagrams were made for this edition.\n")

    def test_image_without_a_credit_stops_the_build(self):
        with self.assertRaisesRegex(ValueError, "field-guide/new.jpg"):
            credits.credits("I", ["![New](../assets/field-guide/new.jpg)"], TABLE, [])
        with self.assertRaisesRegex(ValueError, "public-domain/map.jpg"):
            credits.credits("I", [], TABLE, ["public-domain/map.jpg"])

    def test_every_placed_image_has_a_credit(self):
        table = credits.rows((credits.ASSETS / "ATTRIBUTIONS.md").read_text(encoding="utf-8"))
        for volume in load()["volumes"]:
            sources = [(credits.MANUSCRIPT / volume["directory"] / name).read_text(encoding="utf-8")
                       for name in volume["files"]]
            credits.credits(volume["number"], sources, table, [*volume["endpapers"].values()])


if __name__ == "__main__":
    unittest.main()
