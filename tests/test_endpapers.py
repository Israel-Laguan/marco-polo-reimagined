"""Endpaper spreads (tools/build/endpapers.py)."""

import sys
import unittest
from pathlib import Path

BOOK = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BOOK / "tools"), str(BOOK / "tools/build")]
import endpapers
from edition import load


class EndpapersTest(unittest.TestCase):
    def test_every_volume_has_both_spreads(self):
        for volume in load()["volumes"]:
            for side in ("front", "back"):
                page = endpapers.spread(volume["endpapers"][side], volume["cover"]["colour"])
                self.assertEqual(page.size, endpapers.PAGE)

    def test_small_image_stops_the_build(self):
        with self.assertRaisesRegex(ValueError, "too small"):
            endpapers.spread("public-domain/II-11a-latin-tombstone-of-caterina.jpg", "8A6414")


if __name__ == "__main__":
    unittest.main()
