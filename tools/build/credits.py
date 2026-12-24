"""Print a volume's copyright page and image credits as Markdown.

Usage: credits.py vol1|vol2|...
The credits come from the tables in manuscript/assets/ATTRIBUTIONS.md. A photograph or historical
image without a row there stops the build. Plate numbers count the figures in reading order, as
LaTeX (book.latex) and preview.lua do.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from edition import load
from paths import ASSETS, MANUSCRIPT

FIGURE = re.compile(r"^!\[.*\]\(\.\./assets/([^)\s]+)\)", re.M)
OWN = ("maps", "timelines", "diagrams")  # drawn for this edition
AI = "plates"  # generated illustrations; ATTRIBUTIONS.md names the tool for each
CC = re.compile(r"(?<!\[)\bCC (BY(?:-SA)?) (\d\.\d)(?: ([a-z]{2})\b)?")
SOURCES = """The images below were resized for this edition, and some were cropped. File names are those of Wikimedia Commons (commons.wikimedia.org) unless another source is given. Licence texts are at creativecommons.org/licenses, followed by the type and version: CC BY-SA 4.0 is at creativecommons.org/licenses/by-sa/4.0. CC0 is at creativecommons.org/publicdomain/zero/1.0."""


def rows(text):
    """Map each local file to the cells that follow it in its table row."""
    found = {}
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        for i, cell in enumerate(cells[:-1]):
            if match := re.fullmatch(r"`([^`]+\.\w+)`|\[[^\]]+\]\(([^)]+\.\w+)\)", cell):
                found.setdefault(match[1] or match[2], cells[i + 1:])
    return found


def licence_link(match):
    kind, version, port = match.groups()
    label = match[0].replace(" ", "\u00a0")  # keep "CC BY 4.0" on one line
    return f"[{label}](https://creativecommons.org/licenses/{kind.lower()}/{version}/{port + '/' if port else ''})"


def credit(cells):
    text = ". ".join(cell.rstrip(".") for cell in cells if cell)
    return CC.sub(licence_link, text.replace("[File:", "[")) + "."


def introduction(ai, own, listed):
    """Describe only the kinds of image that the volume holds."""
    if ai:
        yield f"The modern illustrations were made for this edition with AI image tools. They are Plates {ai}."
    if own:
        kinds = " and ".join(filter(None, [", ".join(own[:-1]), own[-1]]))
        text = f"The {kinds} were {'also ' if ai else ''}made for this edition."
        # shortcut: assumes tools/media/map.py drew the maps, move this to ATTRIBUTIONS.md if a book uses other map data
        yield text + (" The maps use public-domain data from Natural Earth." if "maps" in own else "")
    if listed:
        yield SOURCES


def credits(number, sources, table, endpapers):
    figures = [path for source in sources for path in FIGURE.findall(source)]
    listed = [(n, path) for n, path in enumerate(figures, 1) if path.split("/")[0] not in (*OWN, AI)]
    ai = ", ".join(f"{number}.{n}" for n, path in enumerate(figures, 1) if path.split("/")[0] == AI)
    if missing := [path for _, path in listed if path not in table] + [path for path in endpapers if path not in table]:
        raise ValueError(f"no credit in ATTRIBUTIONS.md: {', '.join(missing)}")
    entries = [f"**{number}.{n}** {credit(table[path])}" for n, path in listed]
    if endpapers:
        entries.append(f"**Endpapers of the hardcover** Front: {credit(table[endpapers[0]])} "
                       f"Back: {credit(table[endpapers[1]])}")
    own = [kind for kind in OWN if any(path.split("/")[0] == kind for path in figures)]
    page = [*introduction(ai, own, entries)]
    if entries:
        page += ["::: imagecredits", *entries, ":::"]
    return "\n\n".join(["# Image credits", *page]) + "\n" if page else ""


def main():
    volume = next(v for v in load()["volumes"] if v["id"] == sys.argv[1])
    sources = [(MANUSCRIPT / volume["directory"] / name).read_text(encoding="utf-8") for name in volume["files"]]
    table = rows((ASSETS / "ATTRIBUTIONS.md").read_text(encoding="utf-8"))
    print((MANUSCRIPT / "copyright.md").read_text(encoding="utf-8"))
    print(credits(volume["number"], sources, table, [*volume.get("endpapers", {}).values()]))


if __name__ == "__main__":
    main()
