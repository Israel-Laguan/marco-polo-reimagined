"""Make a volume's endpapers for a hardcover printer: page 1 is the front pair, page 2 the back.

Usage: endpapers.py vol1|vol2|... OUT.pdf
Each page is a 12 x 9 in spread with 0.125 in bleed at 300 ppi: the map named under `endpapers` in
edition.json, framed in the volume's cover colour. tools/media/endpaper_maps.py draws the maps.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from edition import load
from paths import ASSETS

PPI = 300
PAGE = (3675, 2775)  # 12.25 x 9.25 in
WINDOW = (3180, 2340)  # 10.6 x 7.8 in


def spread(name, colour):
    left, top = (PAGE[0] - WINDOW[0]) // 2, (PAGE[1] - WINDOW[1]) // 2
    page = Image.new("RGB", PAGE, f"#{colour}")
    box = (left - 18, top - 18, left + WINDOW[0] + 17, top + WINDOW[1] + 17)
    ImageDraw.Draw(page).rectangle(box, outline="#FBF5E6", width=5)
    with Image.open(ASSETS / name) as image:
        if image.width < WINDOW[0] or image.height < WINDOW[1]:
            raise ValueError(f"{name}: {image.width} x {image.height} px is too small for an endpaper")
        page.paste(ImageOps.fit(image.convert("RGB"), WINDOW, Image.Resampling.LANCZOS), (left, top))
    return page


def main():
    name, out = sys.argv[1:]
    volume = next(v for v in load()["volumes"] if v["id"] == name)
    if "endpapers" not in volume:
        sys.exit(f"{name} has no endpapers in manuscript/edition.json")
    front, back = (spread(volume["endpapers"][side], volume["cover"]["colour"]) for side in ("front", "back"))
    front.save(out, "PDF", resolution=PPI, quality=92, save_all=True, append_images=[back])


if __name__ == "__main__":
    main()
