"""This book's manifest, image credits and endpapers."""

import sys
import unittest
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(BOOK / "tools"), str(BOOK / "tools/build")]
import credits  # noqa: E402
import edition  # noqa: E402
import endpapers  # noqa: E402


class BookFilesTest(unittest.TestCase):
    def test_manifest_orders_every_manuscript_file(self):
        manifest = edition.load()
        self.assertRegex(manifest["version"], edition.VERSION)
        self.assertEqual([len(volume["files"]) for volume in manifest["volumes"]], [17, 19, 16])
        for volume in manifest["volumes"]:
            self.assertTrue(volume["files"][0].startswith("front-01-"))
            self.assertTrue(volume["files"][-1].startswith("back-02-"))

    def test_epub_identifier_never_changes(self):
        # Readers' bookmarks hang on it: a new title or version must not touch the slug.
        self.assertEqual(edition.load()["slug"], "the-book-of-the-million")

    def test_every_placed_image_has_a_credit(self):
        table = credits.rows((credits.ASSETS / "ATTRIBUTIONS.md").read_text(encoding="utf-8"))
        for volume in edition.load()["volumes"]:
            sources = [(credits.MANUSCRIPT / volume["directory"] / name).read_text(encoding="utf-8")
                       for name in volume["files"]]
            credits.credits(volume["number"], sources, table, [*volume["endpapers"].values()])

    def test_every_volume_has_both_spreads(self):
        for volume in edition.load()["volumes"]:
            for side in ("front", "back"):
                page = endpapers.spread(volume["endpapers"][side], volume["cover"]["colour"])
                self.assertEqual(page.size, endpapers.PAGE)
