#!/usr/bin/env python3
"""Illustrated endpaper maps: true geography and typeset names, with painted scenes from the project.

  tools/media/.venv/bin/python tools/local/endpaper_maps.py [E1 ...]   materials/figures/data/E*.yaml
      -> manuscript/assets/endpapers/<file>.jpg (10.6 x 7.8 in at 300 ppi, for tools/build/endpapers.py)

Data: centre [lon, lat] and width_km of the view, projection (plate | albers); places (gazetteer id or
at: [lat, lon]) with a name, a note and pos; regions, seas, mountains, areas; `from: A14` reuses the
sourced areas or routes of an existing map; scenes and figures sit at x, y, w in inches.
"""

import math
import random
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "media"))
import map as base

PPI, SIZE = 300, (3180, 2340)
S = 2  # line work is drawn at twice the size and reduced
OUT = base.BOOK / "manuscript/assets/endpapers"
FONTS = Path("/usr/share/fonts/truetype/noto")
INK, SOFT, RED, GOLD = "#2B2119", "#6B5640", "#9C2F1E", "#B98A2E"
LAND, SEA, PAPER = "#EFDDB4", "#B9CDC6", "#F6EACB"


def font(size, face="Regular"):
    return ImageFont.truetype(FONTS / f"NotoSerif-{face}.ttf", round(size * PPI / 72))


class View:
    def __init__(self, spec):
        import cartopy
        import cartopy.crs as ccrs
        cartopy.config["data_dir"] = str(base.CACHE / "natural_earth")
        self.pc = ccrs.PlateCarree()
        lon, lat = spec["centre"]
        self.crs = (ccrs.AlbersEqualArea(lon, lat, standard_parallels=spec.get("parallels", (lat - 15, lat + 15)))
                    if spec.get("projection") == "albers" else ccrs.Miller(central_longitude=lon))
        self.x0, self.y0 = self.crs.transform_point(lon, lat, self.pc)
        self.scale = SIZE[0] / (spec["width_km"] * 1000)

    def px(self, x, y):
        return SIZE[0] / 2 + (x - self.x0) * self.scale, SIZE[1] / 2 - (y - self.y0) * self.scale

    def at(self, lat, lon):
        return self.px(*self.crs.transform_point(lon, lat, self.pc))

    def rings(self, geometry):
        """Exterior and interior rings of a lon/lat geometry, in pixels."""
        shape = self.crs.project_geometry(geometry, self.pc)
        for part in getattr(shape, "geoms", [shape]):
            if part.geom_type == "Polygon":
                yield [self.px(*p[:2]) for p in part.exterior.coords], [[self.px(*p[:2]) for p in r.coords] for r in part.interiors]
            elif part.geom_type == "LineString":
                yield [self.px(*p[:2]) for p in part.coords], []

    def path(self, points):
        """A lat/lon path, densified so long legs follow the projection."""
        out = []
        for (a, b), (c, d) in zip(points, points[1:]):
            n = max(2, int(math.hypot(c - a, d - b)))
            out += [self.at(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
        return out + [self.at(*points[-1])]


def big(points):
    return [(x * S, y * S) for x, y in points]


def mask_of(view, geometries):
    mask = Image.new("L", (SIZE[0] * S, SIZE[1] * S))
    draw = ImageDraw.Draw(mask)
    for geometry in geometries:
        for outer, holes in view.rings(geometry):
            if len(outer) > 2:
                draw.polygon(big(outer), fill=255)
                for hole in holes:
                    draw.polygon(big(hole), fill=0)
    return mask


def smooth_noise(cells, seed):
    grid = np.random.default_rng(seed).random((cells, cells))
    return np.asarray(Image.fromarray((grid * 255).astype("uint8")).resize(SIZE, Image.Resampling.BICUBIC)) / 255


def parchment(image):
    shade = 1 - 0.07 * smooth_noise(7, 1) - 0.05 * smooth_noise(60, 2) - 0.04 * smooth_noise(500, 3)
    y, x = np.mgrid[-1:1:SIZE[1] * 1j, -1:1:SIZE[0] * 1j]
    shade -= 0.16 * np.clip(np.maximum(abs(x), abs(y)) - 0.8, 0, 1) / 0.2
    tint = np.stack([shade, shade ** 1.12, shade ** 1.5], axis=-1)
    return Image.fromarray((np.asarray(image) * tint).clip(0, 255).astype("uint8"))


def terrain(view, layers):
    """Soft washes of natural colour: each layer is a colour and one or more lat/lon outlines."""
    from shapely.geometry import Polygon
    quarter = (SIZE[0] // 2, SIZE[1] // 2)
    land = Image.new("RGB", quarter, layers[0]["colour"])
    for layer in layers[1:]:
        shapes = [Polygon([(lon, lat) for lat, lon in path]) for path in layer["paths"]]
        mask = mask_of(view, shapes).resize(quarter).filter(ImageFilter.GaussianBlur(layer.get("blur", 26)))
        land.paste(layer["colour"], (0, 0), mask)
    return land.resize((SIZE[0] * S, SIZE[1] * S))


def rhumbs(draw, view, roses):
    for lat, lon in roses:
        x, y = view.at(lat, lon)
        for k in range(32):
            a = k * math.pi / 16
            draw.line(big([(x, y), (x + 4500 * math.cos(a), y + 4500 * math.sin(a))]), fill="#9DB4AC" if k % 4 else "#8AA59C", width=3)


def rose(draw, x, y, r):
    for turn, size, colour in ((math.pi / 4, 0.62, GOLD), (0, 1, RED)):
        for k in range(4):
            a = turn + k * math.pi / 2
            tip = (x + r * size * math.cos(a), y + r * size * math.sin(a))
            for side, fill in ((1, colour), (-1, PAPER)):
                b = a + side * math.pi / 4
                draw.polygon(big([(x, y), tip, (x + r * 0.2 * math.cos(b), y + r * 0.2 * math.sin(b))]), fill=fill, outline=INK, width=2)


def peaks(draw, view, ranges, snow=False):
    """Small hand-drawn hills in two loose rows along each range."""
    rng, hills = random.Random(4), []
    for line in ranges:
        gap = 0
        points = view.path(line)
        for a, b in zip(points, points[1:]):
            for i in range(20):
                gap += math.dist(a, b) / 20
                if gap > 24:
                    gap = 0
                    hills.append((a[1] + (b[1] - a[1]) * i / 20 + rng.uniform(-26, 26),
                                  a[0] + (b[0] - a[0]) * i / 20 + rng.uniform(-10, 10), rng.uniform(20, 44)))
    for y, x, h in sorted(hills):
        w = h * rng.uniform(0.62, 0.8)
        ridge = [(x - w, y), (x - w * 0.55, y - h * 0.5), (x - w * 0.12, y - h), (x + w * 0.1, y - h * 0.93),
                 (x + w * 0.5, y - h * 0.42), (x + w, y)]
        draw.polygon(big(ridge), fill="#E3CB98")
        draw.polygon(big([ridge[2], ridge[3], ridge[4], ridge[5], (x + w * 0.2, y), (x + w * 0.28, y - h * 0.45)]), fill="#C2A06A")
        if snow and h > 30:
            draw.polygon(big([(x - w * 0.36, y - h * 0.72), ridge[2], ridge[3], (x + w * 0.32, y - h * 0.66), (x, y - h * 0.6)]), fill="#FBFAF4")
        draw.line(big(ridge), fill="#7D6243", width=5, joint="curve")


def route(draw, points, colour, style):
    width, on, off = 11 * S, {"stated": 1e9, "inferred": 34, "reported": 8}[style], 20
    walked, segment = 0.0, [points[0]]
    for a, b in zip(points, points[1:]):
        length = math.dist(a, b)
        steps = max(1, int(length / 3))
        for i in range(1, steps + 1):
            p = (a[0] + (b[0] - a[0]) * i / steps, a[1] + (b[1] - a[1]) * i / steps)
            walked += length / steps
            if walked % (on + off) < on:
                segment.append(p)
            else:
                if len(segment) > 1:
                    draw.line(big(segment), fill=colour, width=width, joint="curve")
                segment = [p]
    if len(segment) > 1:
        draw.line(big(segment), fill=colour, width=width, joint="curve")


def icon(draw, x, y, kind, k):
    """A small painted sign: city, castle, tent, or dot."""
    def poly(points, fill):
        draw.polygon(big([(x + a * k, y + b * k) for a, b in points]), fill=fill, outline=INK, width=max(3, round(2 * k * S)))
    if kind == "city":
        for a, h in ((-9, 15), (9, 15), (0, 24)):
            poly([(a - 5, 6), (a - 5, 6 - h), (a + 5, 6 - h), (a + 5, 6)], "#F3E3C0")
            poly([(a - 7, 6 - h), (a, -4 - h), (a + 7, 6 - h)], RED)
    elif kind == "palace":
        poly([(-17, 8), (-17, -4), (17, -4), (17, 8)], "#F3E3C0")
        poly([(-25, -3), (-15, -12), (15, -12), (25, -3)], GOLD)
        poly([(-9, -12), (-9, -19), (9, -19), (9, -12)], "#F3E3C0")
        poly([(-16, -18), (-7, -27), (7, -27), (16, -18)], GOLD)
    elif kind == "tent":
        poly([(-14, 7), (-14, -3), (14, -3), (14, 7)], "#F7F0DF")
        poly([(-17, -3), (0, -17), (17, -3)], "#F7F0DF")
    elif kind == "battle":
        for s in (-1, 1):
            draw.line(big([(x - 14 * k * s, y + 12 * k), (x + 13 * k * s, y - 15 * k)]), fill=INK, width=round(5.5 * k * S))
            draw.line(big([(x - 13.5 * k * s, y + 11.5 * k), (x + 12.5 * k * s, y - 14.5 * k)]), fill="#D9D2C2", width=round(2.6 * k * S))
            draw.line(big([(x - 13 * k * s, y + 3 * k), (x - 4 * k * s, y + 11 * k)]), fill=RED, width=round(4 * k * S))
    else:
        draw.ellipse(big([(x - 7 * k, y - 7 * k), (x + 7 * k, y + 7 * k)]), fill=RED, outline=INK, width=4)


HALF = {"city": (22, 24), "palace": (28, 24), "tent": (20, 16), "battle": (17, 16), "dot": (10, 10)}


def label(draw, x, y, item, kind, k):
    big_name = item.get("size", 2)
    name_font = font({1: 11, 2: 8.6, 3: 7.4}[big_name], "Bold")
    note_font = font(6.6, "Italic")
    name, note = item["name"], item.get("note", "")
    rows = [(name, name_font, INK)] + [(row, note_font, "#5A2A1C") for row in note.split("\n") if row]
    widths = [draw.textlength(t, font=f) for t, f, _ in rows]
    heights = [f.size * 1.12 for _, f, _ in rows]
    heights[0] += 7 if note else 0
    boxes = []
    pos, (hw, hh) = item.get("pos", "e"), HALF[kind]
    hw, hh, total = hw * k + 6, hh * k, sum(heights)
    dx, dy = item.get("shift", (0, 0))
    top = {"n": y - hh - total - 6, "s": y + 12 * k + 2}.get(pos[0], y - heights[0] * 0.62)
    if len(pos) == 2:
        hw *= 0.6
    for (text, f, fill), w, h in zip(rows, widths, heights):
        left = x + hw if "e" in pos else x - hw - w if "w" in pos else x - w / 2
        draw.text((left + dx, top + dy), text, font=f, fill=fill, stroke_width=5, stroke_fill="#F1E1BC")
        boxes.append((left + dx, top + dy + h * 0.15, left + dx + w, top + dy + h))
        top += h
    return boxes


def lettering(image, x, y, text, f, fill, rotate=0, spacing=0.0, halo=0):
    gap = f.size * spacing
    length = sum(f.getlength(c) + gap for c in text)
    tile = Image.new("RGBA", (int(length) + 40, int(f.size * 1.8)), (0, 0, 0, 0))
    draw, at = ImageDraw.Draw(tile), 20
    for c in text:
        draw.text((at, f.size * 0.2), c, font=f, fill=fill, stroke_width=halo, stroke_fill="#F1E1BC")
        at += f.getlength(c) + gap
    tile = tile.rotate(rotate, expand=True, resample=Image.Resampling.BICUBIC)
    image.paste(tile, (round(x - tile.width / 2), round(y - tile.height / 2)), tile)
    half_w, half_h = (length / 2, f.size * 0.45) if abs(rotate) < 45 else (f.size * 0.45, length / 2)
    return [(x - half_w, y - half_h, x + half_w, y + half_h)]


def cropped(item):
    with Image.open(base.BOOK / item["image"]) as source:
        w, h = source.size
        l, t, r, b = item.get("crop", (0, 0, 1, 1))
        return source.convert("RGB").crop((round(l * w), round(t * h), round(r * w), round(b * h)))


def scene(image, item):
    art = cropped(item)
    w = round(item["w"] * PPI)
    if art.width < w * 0.66:
        print(f"  {item['image']}: {art.width / item['w']:.0f} ppi", file=sys.stderr)
    art = art.resize((w, round(art.height * w / art.width)), Image.Resampling.LANCZOS)
    x, y = round(item["x"] * PPI), round(item["y"] * PPI)
    draw = ImageDraw.Draw(image)
    foot = 0
    note = font(6.8, "Italic")
    if item.get("caption"):
        foot = round(note.size * 1.9)
    shadow = Image.new("L", image.size)
    ImageDraw.Draw(shadow).rectangle((x - 14, y - 8, x + w + 30, y + art.height + foot + 30), fill=110)
    image.paste("#3B2A18", (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
    draw.rectangle((x - 22, y - 22, x + w + 21, y + art.height + foot + 21), fill=PAPER, outline=INK, width=4)
    draw.rectangle((x - 13, y - 13, x + w + 12, y + art.height + foot + 12), outline=GOLD, width=5)
    image.paste(art, (x, y))
    if foot:
        draw.text((x + w / 2, y + art.height + foot * 0.5 + 4), item["caption"], font=note, fill=INK, anchor="mm")
        if draw.textlength(item["caption"], font=note) > w:
            raise ValueError(f"caption too wide: {item['caption']}")
    return [(x - 22, y - 22, x + w + 21, y + art.height + foot + 21)]


def cut_out(item, w):
    """A character sheet with its plain ground lifted, and the mask of the figure."""
    art = cropped(item)
    art = art.resize((w, round(art.height * w / art.width)), Image.Resampling.LANCZOS)
    pixels = np.asarray(art).astype(float)
    edge = np.concatenate([pixels[:, :6].reshape(-1, 3), pixels[:, -6:].reshape(-1, 3), pixels[:6].reshape(-1, 3)])
    ground = np.median(edge, axis=0)
    distance = np.abs(pixels - ground).max(axis=2)
    solid = Image.fromarray((distance > item.get("cut", 20)).astype("uint8") * 255).filter(ImageFilter.MedianFilter(3))
    # Flood the ground from the edges with small gaps in the outline sealed, so pale clothes and faces stay.
    seal = item.get("seal", 13)
    sealed = ImageOps.expand(solid, seal, 0).filter(ImageFilter.MaxFilter(seal))
    ImageDraw.floodfill(sealed, (0, 0), 128)
    ground = ImageOps.crop(sealed.point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.MaxFilter(seal)), seal)
    alpha = ImageChops.lighter(ImageChops.invert(ground), solid)
    alpha = alpha.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    return art, alpha


def figure(image, item):
    art, alpha = cut_out(item, round(item["w"] * PPI))
    x, y = round(item["x"] * PPI), round(item["y"] * PPI)
    image.paste(art, (x, y), alpha)
    l, u, r, d = alpha.getbbox()
    if item.get("name"):
        ImageDraw.Draw(image).text((x + (l + r) / 2, y + d + 22), item["name"], font=font(7.4, "BoldItalic"), fill=INK,
                                   anchor="mm", stroke_width=5, stroke_fill="#F1E1BC")
    return [(x + l, y + u, x + r, y + d + 40)]


def cartouche(image, item):
    draw = ImageDraw.Draw(image)
    x, y, w = (round(item[k] * PPI) for k in "xyw")
    rows = [(item["title"], font(item.get("size", 17), "Bold"), RED)]
    rows += [(row, font(8.6, "Italic"), INK) for row in item.get("text", "").split("\n") if row]
    key = font(7.4)
    legend = item.get("legend", [])
    h = round(sum(f.size * 1.35 for _, f, _ in rows) + len(legend) * key.size * 1.5) + 76
    draw.rectangle((x, y, x + w, y + h), fill=PAPER, outline=INK, width=5)
    draw.rectangle((x + 12, y + 12, x + w - 12, y + h - 12), outline=GOLD, width=7)
    draw.rectangle((x + 24, y + 24, x + w - 24, y + h - 24), outline=INK, width=2)
    top = y + 34
    for text, f, fill in rows:
        if draw.textlength(text, font=f) > w - 60:
            raise ValueError(f"cartouche text too wide: {text}")
        draw.text((x + w / 2, top + f.size * 0.68), text, font=f, fill=fill, anchor="mm")
        top += f.size * 1.35
    top += 6
    for colour, style, text in legend:
        mid = top + key.size * 0.75
        if style == "note":
            draw.text((x + 60, mid), text, font=font(7, "Italic"), fill=INK, anchor="lm")
            top += key.size * 1.5
            continue
        if style == "area":
            draw.rectangle((x + 60, mid - 14, x + 150, mid + 14), fill=colour, outline=INK, width=3)
        else:
            on, off = {"stated": (90, 1), "inferred": (22, 12), "reported": (7, 12)}[style]
            for start in range(0, 90, on + off):
                draw.line((x + 60 + start, mid, x + 60 + min(90, start + on), mid), fill=colour, width=11)
        draw.text((x + 172, mid), text, font=key, fill=INK, anchor="lm")
        if 172 + draw.textlength(text, font=key) > w - 30:
            raise ValueError(f"legend text too wide: {text}")
        top += key.size * 1.5
    return [(x, y, x + w, y + h)]


def clashes(boxes):
    """Text or art that overlaps other text or art, or leaves the frame."""
    found = set()
    for i, (name, a) in enumerate(boxes):
        if min(a[0], a[1]) < 12 or a[2] > SIZE[0] - 12 or a[3] > SIZE[1] - 12:
            found.add(f"{name} leaves the frame")
        for other, b in boxes[i + 1:]:
            if name != other and min(a[2], b[2]) - max(a[0], b[0]) > 4 and min(a[3], b[3]) - max(a[1], b[1]) > 4:
                found.add(f"{name} overlaps {other}")
    return sorted(found)


def gallery(spec):
    """Character cards over a darkened collage of plates; the fold falls between two columns."""
    image, columns = Image.new("RGB", SIZE), 6
    cell = (SIZE[0] // columns, SIZE[1] // -(-len(spec["collage"]) // columns))
    for i, name in enumerate(spec["collage"]):
        art = ImageOps.fit(cropped({"image": name}), cell, Image.Resampling.LANCZOS)
        image.paste(art, (i % columns * cell[0], i // columns * cell[1]))
    image = parchment(Image.blend(image, Image.new("RGB", SIZE, "#4A3420"), 0.38))
    wide, high, left, top = 462, 975, 78, 262
    boxes, fold = [], 96
    name_font, note_font = font(8.8, "Bold"), font(7.4)
    for i, person in enumerate(spec["people"]):
        column, row = i % columns, i // columns
        x = left + column * (wide + 36) + (fold - 36 if column >= columns // 2 else 0)
        y = top + row * (high + 48)
        draw = ImageDraw.Draw(image)
        draw.rectangle((x, y, x + wide, y + high), fill=PAPER, outline=INK, width=4)
        draw.rectangle((x + 9, y + 9, x + wide - 9, y + high - 9), outline=GOLD, width=4)
        l, t, r, b = person.get("crop", (0, 0, 1, 1))
        with Image.open(base.BOOK / person["image"]) as source:
            ratio = (b - t) * source.height / ((r - l) * source.width)
        w = min(wide - 50, round(640 / ratio))
        art, alpha = cut_out(person, w)
        if person.get("tint"):  # match the sheet's ground to the card, so pale edges need no cutting
            pixels = np.asarray(art).astype(float)
            ground = np.median(np.concatenate([pixels[:, :6].reshape(-1, 3), pixels[:, -6:].reshape(-1, 3)]), axis=0)
            art = Image.fromarray(np.clip(pixels * ImageColor.getrgb(PAPER) / ground, 0, 255).astype("uint8"))
        image.paste(art, (x + (wide - w) // 2, y + 28 + 640 - art.height), alpha)
        at = y + 706
        for line in person["name"].split("\n"):
            if draw.textlength(line, font=name_font) > wide - 40:
                raise ValueError(f"name too wide: {line}")
            draw.text((x + wide / 2, at), line, font=name_font, fill=RED, anchor="mm")
            at += 40
        at += 6
        line = ""
        for word in [*person["note"].split(), None]:
            if word is None or draw.textlength(f"{line} {word}", font=note_font) > wide - 56:
                draw.text((x + wide / 2, at), line, font=note_font, fill=INK, anchor="mm")
                at += 38
                line = word or ""
            else:
                line = f"{line} {word}".strip()
        if at - 20 > y + high - 14:
            raise ValueError(f"brief too long: {person['name']}")
        boxes.append((person["name"], (x, y, x + wide, y + high)))
    boxes += [("cartouche", b) for b in cartouche(image, spec["cartouche"])]
    return image, boxes


def borrowed(items):
    """Expand {from: A14, kind: areas|routes, slice, colour} into that map's sourced areas or routes."""
    for item in items or []:
        if "from" in item:
            other = yaml.safe_load((base.DATA / f"{item['from']}.yaml").read_text())
            for found in other[item["kind"]][slice(*item.get("slice", (None,)))]:
                yield {**found, "colour": item["colour"]} if "colour" in item else found
        else:
            yield item


def render(spec, gaz):
    from shapely import union_all
    from shapely.geometry import MultiPolygon, Polygon

    view = View(spec)
    extent = spec["extent"]
    land = list(base.natural_earth("physical", "land", "10m", extent))
    land_mask = mask_of(view, land)
    canvas = Image.new("RGB", land_mask.size, SEA)
    draw = ImageDraw.Draw(canvas)
    rhumbs(draw, view, spec.get("roses", []))
    small = land_mask.resize(SIZE, Image.Resampling.LANCZOS)
    for radius, alpha in ((26, 60), (12, 90)):  # a darker wash along the shore
        glow = small.filter(ImageFilter.GaussianBlur(radius)).point(lambda v, a=alpha: min(255, v * 2) * a // 255)
        canvas.paste("#5F8983", (0, 0), glow.resize(canvas.size))
    canvas.paste(terrain(view, spec["terrain"]) if "terrain" in spec else LAND, (0, 0), land_mask)
    washes = {}
    for area in borrowed(spec.get("areas")):  # areas of one colour are one realm
        washes.setdefault(area["colour"], []).append(Polygon(base.sourced_path(area, "area")))
    for colour, shapes in washes.items():
        realm = union_all([shape.buffer(0.4) for shape in shapes])
        realm = MultiPolygon([Polygon(part.exterior) for part in getattr(realm, "geoms", [realm])])  # no slivers inside
        wash = ImageChops.darker(mask_of(view, [realm]), land_mask)
        if not spec.get("outline"):
            canvas.paste(colour, (0, 0), wash.point(lambda v: v * 80 // 255))
        inner = wash.resize(SIZE).filter(ImageFilter.GaussianBlur(12)).resize(wash.size).point(lambda v: 255 if v > 215 else 0)
        canvas.paste(colour, (0, 0), ImageChops.subtract(wash, inner).point(lambda v: v * 175 // 255))
    for geometry in base.natural_earth("physical", "lakes", "10m", extent, 2):
        for outer, _ in view.rings(geometry):
            draw.polygon(big(outer), fill=SEA, outline="#5F8983", width=4)
    for geometry in base.natural_earth("physical", "rivers_lake_centerlines", "10m", extent, spec.get("river_rank", 2)):
        for line, _ in view.rings(geometry):
            draw.line(big(line), fill="#7FA39C", width=6, joint="curve")
    for geometry in land:
        for outer, holes in view.rings(geometry):
            for ring in (outer, *holes):
                draw.line(big(ring), fill="#6B4F33", width=6, joint="curve")
    peaks(draw, view, spec.get("mountains", []), "terrain" in spec)
    for item in borrowed(spec.get("routes")):
        points = [p if isinstance(p, list) else [float(gaz[p]["latitude"]), float(gaz[p]["longitude"])] for p in item["path"]]
        route(draw, view.path(points), base.STYLE["volume"][item["vol"]], item["style"])
    places = []
    for item in spec.get("places", []):
        lat, lon = item["at"] if "at" in item else (float(gaz[item["id"]][k]) for k in ("latitude", "longitude"))
        kind, k = item.get("icon", "dot"), {1: 1.7, 2: 1.25, 3: 1.0}[item.get("size", 2)]
        x, y = view.at(lat, lon)
        icon(draw, x, y, kind, k)
        places.append((x, y, item, kind, k))
    if spec.get("rose"):
        x, y = view.at(*spec["roses"][0])
        rose(draw, x, y, spec["rose"] * PPI)
    image = parchment(canvas.resize(SIZE, Image.Resampling.LANCZOS))
    boxes = []
    for kind, face, colour, size, spacing in (("regions", "Regular", "#7A4B2A", 11, 0.25), ("seas", "Italic", "#2F5C5A", 10, 0.12)):
        for item in spec.get(kind, []):
            name = item["name"].upper() if kind == "regions" else item["name"]
            box = lettering(image, *view.at(*item["at"]), name, font(item.get("size", size), face), item.get("colour", colour),
                            item.get("rotate", 0), item.get("spacing", spacing), 4 if "colour" in item else 0)
            boxes += [(name, b) for b in box]
    for item in spec.get("figures", []):
        boxes += [(Path(item["image"]).stem, b) for b in figure(image, item)]
    for item in spec.get("scenes", []):
        boxes += [(item.get("caption", item["image"]), b) for b in scene(image, item)]
    draw = ImageDraw.Draw(image)
    for x, y, item, kind, k in places:
        half = HALF[kind][0] * k * 0.8
        boxes += [(item["name"], b) for b in [(x - half, y - half, x + half, y + 8 * k), *label(draw, x, y, item, kind, k)]]
    boxes += [("cartouche", b) for b in cartouche(image, spec["cartouche"])]
    return image, boxes


def main():
    gaz = base.gazetteer()
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or [p.stem for p in sorted(base.DATA.glob("E*.yaml"))]:
        spec = yaml.safe_load((base.DATA / f"{name}.yaml").read_text())
        image, boxes = gallery(spec) if "people" in spec else render(spec, gaz)
        if found := clashes(boxes):
            print(f"{name}: " + "; ".join(found), file=sys.stderr)
        image.save(OUT / f"{spec['file']}.jpg", quality=93, dpi=(PPI, PPI))
        print(OUT / f"{spec['file']}.jpg")


if __name__ == "__main__":
    main()
