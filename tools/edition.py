"""Validate the edition manifest and bind the publisher's sign-off to a proof."""

import argparse
import json
import re
from pathlib import Path

from paths import MANUSCRIPT

MANIFEST = MANUSCRIPT / "edition.json"
VERSION = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-rc\.[1-9]\d*)?")
REVIEW_ITEMS = (
    "Literary editing and voice",
    "Grammar and copyediting",
    "Historical claims and citations",
    "Art and image rights",
    "Final pagination and layout",
)


def load(path=MANIFEST):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not manifest["author"].strip() or not manifest["author_url"].startswith("https://"):
        raise ValueError("The edition needs an author and an https author_url")
    if not VERSION.fullmatch(manifest["version"]) or not manifest["title"].strip():
        raise ValueError("The edition needs a title and a version such as 1.0.0-rc.1")
    expected = [(f"vol{i}", f"vol-{i}", "I" * i) for i in range(1, 4)]
    volumes = manifest["volumes"]
    if [(v["id"], v["directory"], v["number"]) for v in volumes] != expected:
        raise ValueError("List the three volumes in series order")
    for volume in volumes:
        directory = path.parent / volume["directory"]
        actual = {p.name for p in directory.glob("*.md") if p.name != "README.md"}
        files = volume["files"]
        if not files or not volume["title"].strip() or len(set(files)) != len(files) or set(files) != actual:
            raise ValueError(f"{directory}: list every manuscript file exactly once")
        if not (path.parent / "assets" / volume["cover"]["image"]).is_file():
            raise ValueError(f"{volume['id']}: the cover image is missing from the assets")
        if missing := [name for name in (volume["endpapers"]["front"], volume["endpapers"]["back"])
                       if not (path.parent / "assets" / name).is_file()]:
            raise ValueError(f"{volume['id']}: endpaper images missing from the assets: {', '.join(missing)}")
    return manifest


def version_key(version):
    numbers, sep, candidate = version.partition("-rc.")
    return (*map(int, numbers.split(".")), not sep, int(candidate or 0))


PROOF_LINE = re.compile(r"Proof: (\d+)\.\d+ (\S+)")


def approved(proof, owner, comments, approvals):
    required = {f"- [x] {item}" for item in REVIEW_ITEMS}
    for comment in reversed(comments):
        if comment["user"]["id"] != owner:
            continue
        lines = {line.strip() for line in comment["body"].splitlines()}
        proof_lines = [match for line in lines if (match := PROOF_LINE.fullmatch(line))]
        if not any(match.group(1) == proof["run"] and match.group(2) == proof["head"]
                   for match in proof_lines):
            continue
        if not required <= lines or not any(re.fullmatch(r"Findings: \S.*", line) for line in lines):
            return False
        break
    for review in reversed(approvals):
        if any(env["name"] == "book-signoff" for env in review["environments"]):
            return review["user"]["id"] == owner and review["state"] == "approved"
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("field", choices=["version", "arguments", "cover"])
    parser.add_argument("volume", nargs="?")
    args = parser.parse_args()
    manifest = load()
    if args.field == "version":
        print(manifest["version"])
        return
    volume = next((v for v in manifest["volumes"] if v["id"] == args.volume), None)
    if not volume:
        parser.error("Specify vol1, vol2, or vol3")
    metadata = {
        "title": volume["title"],
        "volume": f"Volume {volume['number']}",
        "volume-id": volume["number"],
        "series": manifest["title"],
        "author": manifest["author"],
        "author-url": manifest["author_url"],
        "rights": manifest["rights"],
        "author-link": manifest["author_url"].removeprefix("https://"),
    }
    if args.field == "cover":
        name, _, subtitle = manifest["title"].partition(": ")
        cover = volume["cover"]
        metadata |= {
            "series-name": name,
            "series-subtitle": subtitle,
            "cover-image": f"manuscript/assets/{cover['image']}",
            "cover-colour": cover["colour"],
            "cover-credit": cover["credit"],
        }
    for key, value in metadata.items():
        print("-M", f"{key}={value}", sep="\n")
    if args.field == "cover":
        print("manuscript/back-covers.md")
        return
    for name in volume["files"]:
        print(Path("manuscript") / volume["directory"] / name)


if __name__ == "__main__":
    main()
