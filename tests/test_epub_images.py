"""EPB.T2: EPUB image copies are small JPEGs, built once (tools/build/epub_images.py)."""

import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "build"))
import epub_images


class EpubImagesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        assets = self.tmp / "assets"
        (assets / "plates").mkdir(parents=True)
        (assets / "maps").mkdir()
        Image.new("RGBA", (3200, 2400), (200, 30, 30, 0)).save(assets / "plates" / "p.png")
        (assets / "maps" / "m.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>")
        self.chapter = self.tmp / "vol-1" / "ch.md"
        self.chapter.parent.mkdir()
        self.chapter.write_text(
            "![A plate.](../assets/plates/p.png){#a}\n\n![A map.](../assets/maps/m.svg)\n\n"
            "[credits](../assets/ATTRIBUTIONS.md)\n"
        )
        self.out = self.tmp / "out"

    def test_png_becomes_small_jpeg_and_svg_is_copied(self):
        epub_images.build(self.out, [self.chapter], self.tmp / "assets")
        with Image.open(self.out / "assets" / "plates" / "p.jpg") as im:
            self.assertEqual(im.format, "JPEG")
            self.assertEqual(max(im.size), epub_images.LONG_EDGE)
        self.assertTrue((self.out / "assets" / "maps" / "m.svg").exists())
        self.assertFalse((self.out / "assets" / "ATTRIBUTIONS.md").exists())

    def test_unchanged_images_are_not_rewritten(self):
        epub_images.build(self.out, [self.chapter], self.tmp / "assets")
        jpg = self.out / "assets" / "plates" / "p.jpg"
        before = jpg.stat().st_mtime_ns
        epub_images.build(self.out, [self.chapter], self.tmp / "assets")
        self.assertEqual(jpg.stat().st_mtime_ns, before)

    def test_missing_image_fails(self):
        self.chapter.write_text("![x](../assets/plates/nope.png)\n")
        with self.assertRaises(FileNotFoundError):
            epub_images.build(self.out, [self.chapter], self.tmp / "assets")


if __name__ == "__main__":
    unittest.main()
