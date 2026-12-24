"""Every volume's cover carries its text, the author and embedded fonts (tools/build/cover.latex)."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import pytest

pytestmark = pytest.mark.toolchain

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK / "tools/ci"))
from build_edition import check_fonts
from edition import load


class CoverTest(unittest.TestCase):
    def test_covers(self):
        manifest = load()
        with TemporaryDirectory() as directory:
            for volume in manifest["volumes"]:
                name = volume["id"]
                # any one-page PDF stands in for the interior, which only supplies the page count
                shutil.copyfile(BOOK / "manuscript/assets/maps/A12-canal-spine.pdf", Path(directory, f"{name}.pdf"))
                subprocess.run(["tools/build/build.sh", "cover", name], cwd=BOOK, check=True,
                               capture_output=True, env={**os.environ, "BOOK_OUTPUT_DIR": directory})
                cover = Path(directory, f"{name}-cover.pdf")
                check_fonts(cover)
                text = " ".join(subprocess.run(["pdftotext", str(cover), "-"], check=True,
                                               capture_output=True, text=True).stdout.split())
                for expected in (volume["title"], manifest["author"], "github.com/Israel-Laguan",
                                 volume["cover"]["credit"][:20], "accompany the journey."):
                    self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main()
