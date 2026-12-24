"""Endpaper spreads (tools/build/endpapers.py)."""

import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PIL import Image

BOOK = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BOOK / "tools"), str(BOOK / "tools/build")]
import endpapers  # noqa: E402


class EndpapersTest(unittest.TestCase):
    def test_spread_has_the_print_size_and_small_images_stop_the_build(self):
        with TemporaryDirectory() as tmp, patch.object(endpapers, "ASSETS", Path(tmp)):
            Image.new("RGB", endpapers.WINDOW).save(Path(tmp, "map.png"))
            Image.new("RGB", (800, 600)).save(Path(tmp, "small.png"))
            self.assertEqual(endpapers.spread("map.png", "8A6414").size, endpapers.PAGE)
            with self.assertRaisesRegex(ValueError, "too small"):
                endpapers.spread("small.png", "8A6414")


if __name__ == "__main__":
    unittest.main()
