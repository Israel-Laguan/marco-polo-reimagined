"""EPUB-only image copies: raster masters become small JPEGs, SVGs pass through.

Usage: epub_images.py OUT_DIR FILE.md...
Writes OUT_DIR/assets/<path under manuscript/assets>, plus an empty OUT_DIR/vol-N next to it so
Markdown's `../assets/...` resolves there when OUT_DIR/vol-N is on pandoc's resource path.
The print masters are never touched. Converted rasters change extension to .jpg (epub.lua
rewrites the reference).
"""

import hashlib
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

LONG_EDGE = 1600
QUALITY = 80
REF = re.compile(r"\]\(\.\./assets/([^)\s]+\.(?:png|jpe?g|svg))\)", re.I)  # images only, not links to ATTRIBUTIONS.md


def derived_name(rel):
    return rel if rel.lower().endswith(".svg") else str(Path(rel).with_suffix(".jpg"))


def convert(src, dst):
    with Image.open(src) as im:
        im.thumbnail((LONG_EDGE, LONG_EDGE))
        if im.mode in ("RGBA", "LA", "P"):  # JPEG has no alpha: flatten onto white
            im = im.convert("RGBA")
            flat = Image.new("RGB", im.size, "white")
            flat.paste(im, mask=im.getchannel("A"))
            im = flat
        im.convert("RGB").save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)


def build(out, files, assets):
    out, assets = Path(out), Path(assets)
    refs = sorted({m for f in files for m in REF.findall(Path(f).read_text(encoding="utf-8"))})
    missing = [r for r in refs if not (assets / r).is_file()]
    if missing:
        raise FileNotFoundError(f"image not found under {assets}: {missing}")
    stamp = out / ".sources"  # one line per image: source hash, so unchanged images are skipped
    done = dict(l.split("  ", 1)[::-1] for l in stamp.read_text().splitlines()) if stamp.exists() else {}
    for rel in refs:
        src, dst = assets / rel, out / "assets" / derived_name(rel)
        digest = hashlib.sha256(src.read_bytes()).hexdigest()
        if not (dst.exists() and done.get(rel) == digest):
            dst.parent.mkdir(parents=True, exist_ok=True)
            if rel.lower().endswith(".svg"):
                shutil.copyfile(src, dst)
            else:
                convert(src, dst)
        done[rel] = digest
    out.mkdir(parents=True, exist_ok=True)
    stamp.write_text("".join(f"{d}  {r}\n" for r, d in sorted(done.items())))
    return len(refs)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from paths import ASSETS

    out, files = sys.argv[1], sys.argv[2:]
    (Path(out) / Path(files[0]).parent.name).mkdir(parents=True, exist_ok=True)
    print(f"{build(out, files, ASSETS)} images -> {out}", file=sys.stderr)
