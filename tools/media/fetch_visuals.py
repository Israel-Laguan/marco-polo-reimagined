#!/usr/bin/env python3
"""Download the wiki-found / local-ready visual slots to their plan target paths.

Reads research/registry/visual-sources.csv + targets from
editorial/plans/visuals/vol-*/*.md, downloads, normalises the binary format to the
target extension (book.lua requires header == extension), checks width >= 878 px,
and appends credits to manuscript/assets/ATTRIBUTIONS.md (idempotent).

Usage: python3 tools/media/fetch_visuals.py [--slot I-4a ...] [--no-attrib]
"""
from __future__ import annotations
import http.client, argparse, csv, glob, io, re, shutil, sys, time, urllib.request, urllib.error
from pathlib import Path
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "research/registry/visual-sources.csv"
ATTR = ROOT / "manuscript/assets/ATTRIBUTIONS.md"
UA = "MarcoPoloReimaginedBookPipeline/1.1 (https://github.com/Israel-Laguan/marco-polo-reimagined; scholarly open-source book)"
MIN_W, MAX_EDGE = 878, 3600
# local-ready rows carry their source path in the wiki_file column; I-13c is cropped by hand (see CROP).
CROP = {"I-13c": (180, 1080, 1060, 1390)}  # lower rider group; cheetah on croup at centre (source is only 1346 px wide)
# Omont plates are sideways scans: rotate 90 deg clockwise (PIL rotate is CCW).
ROTATE_CW = {"III-4a", "III-6b"}
# Already cropped to the miniature frame by hand (3000px-wide IA leaves): re-running with --force would undo that crop.


def targets() -> dict[str, tuple[Path, str]]:
    out = {}
    for f in sorted(glob.glob(str(ROOT / "editorial/plans/visuals/vol-*/*.md"))):
        for line in open(f, encoding="utf-8"):
            m = re.match(r"\| \[.\] \| `([^`]+)` \|.*\| `(manuscript/[^`]+)` \|", line)
            if m:
                out[m[1]] = (ROOT / m[2], f)
    return out


def get(url: str) -> bytes:
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503, 504):
                raise
        except (urllib.error.URLError, TimeoutError, http.client.IncompleteRead):
            pass
        time.sleep(5 * (i + 1))
    raise RuntimeError(f"download failed: {url}")


def save(img: Image.Image, dest: Path) -> int:
    img = img.convert("RGB") if dest.suffix.lower() in (".jpg", ".jpeg") else img
    if img.mode not in ("RGB", "RGBA", "L"):
        img = img.convert("RGB")
    if max(img.size) > MAX_EDGE:
        img.thumbnail((MAX_EDGE, MAX_EDGE), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.suffix.lower() in (".jpg", ".jpeg"):
        img.save(dest, "JPEG", quality=92, optimize=True)
    else:
        img.save(dest, "PNG", optimize=True)
    return img.size[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", nargs="*")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--no-attrib", action="store_true")
    a = ap.parse_args()
    tg = targets()
    rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8")) if r["status"] in ("wiki-found", "local-ready")]
    fails, done = [], []
    for r in rows:
        s = r["slot_id"]
        if a.slot and s not in a.slot:
            continue
        if s not in tg:
            fails.append((s, "no target in plans")); continue
        dest = tg[s][0]
        if dest.exists() and not a.force:
            done.append(r); continue
        try:
            if r["status"] == "local-ready":
                im = Image.open(ROOT / r["wiki_file"]); im.load()
                if s in CROP and CROP[s]:
                    im = im.crop(CROP[s])
            else:
                im = Image.open(io.BytesIO(get(r["image_url"]))); im.load()
                time.sleep(1.0)
            if s in ROTATE_CW:
                im = im.rotate(-90, expand=True)
            w = save(im, dest)
            if w < MIN_W:
                fails.append((s, f"width {w} < {MIN_W}"))
            done.append(r)
            print("ok", s, im.size, dest.name, flush=True)
        except Exception as e:  # noqa: BLE001 - report and continue
            fails.append((s, repr(e)))
    if not a.no_attrib:
        attribute(done, tg)
    for s, why in fails:
        print("FAIL", s, why, file=sys.stderr)
    return 1 if fails else 0


def attribute(rows, tg) -> None:
    text = ATTR.read_text(encoding="utf-8")
    hdr = "## Placed visual slots (photographs, artefacts, public-domain art)"
    if hdr not in text:
        text = text.rstrip() + f"\n\n{hdr}\n\n| Slot | Local file | Source | Credit | Licence |\n|---|---|---|---|---|\n"
    for r in rows:
        dest = tg[r["slot_id"]][0].relative_to(ROOT / "manuscript/assets")
        if f"`{dest}`" in text:
            continue
        src = r["page_url"] or r["notes"]
        src = f"[{r['wiki_file'] or 'source'}]({src})" if r["page_url"] else src
        row = lambda v: v.replace("|", "/").replace("\n", " ")
        text = text.rstrip() + f"\n| {r['slot_id']} | `{dest}` | {row(src)} | {row(r['credit'])} | {row(r['license'])} |\n"
    ATTR.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
