"""Build every volume and report proof details or package a release."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from edition import file_suffixes, load
from paths import ASSETS, BIBLIOGRAPHY, ROOT

OUTPUT = ROOT / "build"
BUILD = ROOT / "tools/build/build.sh"
EPUB_BUDGET = 40 * 1024 * 1024  # bytes per volume; Send to Kindle refuses files over 50 MB


def command(*args, **kwargs):
    return subprocess.run(args, cwd=ROOT, check=True, **kwargs)


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def fingerprint(pdf):
    digest = hashlib.sha256()
    with TemporaryDirectory() as temporary:
        prefix = Path(temporary) / "page"
        command("pdftoppm", "-r", "96", pdf, prefix)
        pages = sorted(prefix.parent.glob("page-*.ppm"), key=lambda p: int(p.stem.split("-")[-1]))
        if not pages:
            raise ValueError(f"{pdf}: no PDF pages rendered")
        for page in pages:
            digest.update(bytes.fromhex(sha256(page)))
    text = command("pdftotext", "-layout", pdf, "-", stdout=subprocess.PIPE).stdout
    return {"pages": len(pages), "visual_sha256": digest.hexdigest(),
            "text_sha256": hashlib.sha256(text).hexdigest()}


def check_grammar(name, text):
    with (OUTPUT / f"{name}.grammar.json").open("w") as report:
        command("java", "-Xmx768m", "-jar", os.environ["LANGUAGETOOL_JAR"],
                "--json", "-l", "en-GB", "--encoding", "UTF-8", text, stdout=report)
    data = json.loads((OUTPUT / f"{name}.grammar.json").read_text())
    return len(data["matches"])


def check_latex(name):
    with (OUTPUT / f"{name}.chktex.log").open("w") as report:
        result = subprocess.run(["chktex", "-q", str(OUTPUT / f"{name}.tex")],
                                cwd=ROOT, stdout=report, stderr=subprocess.STDOUT)
    if result.returncode not in (0, 1, 2, 3):
        result.check_returncode()
    return sum(line.startswith(("Warning ", "Error ", "Message "))
               for line in (OUTPUT / f"{name}.chktex.log").read_text().splitlines())


def check_fonts(pdf):
    rows = command("pdffonts", pdf, text=True, stdout=subprocess.PIPE).stdout.splitlines()[2:]
    # columns end: emb sub uni object-number generation
    loose = [row.split()[0] for row in rows if row.split()[-5] != "yes"]
    if not rows or loose:
        raise ValueError(f"{pdf}: fonts not embedded: {', '.join(loose) or 'no fonts found'}")


def build_epub(name, check):
    command(BUILD, "epub", name)
    epub = OUTPUT / f"{name}.epub"
    if epub.stat().st_size > EPUB_BUDGET:
        raise ValueError(f"{epub}: {epub.stat().st_size / 2**20:.1f} MB is over the {EPUB_BUDGET >> 20} MB budget")
    if check:  # the full image has Java; the slim TeX image does not
        command("epubcheck", epub)
    return sha256(epub)


def build_volume(volume, grammar):
    name = volume["id"]
    command(BUILD, name, env={**os.environ, "BOOK_STRICT": "1"})
    command(BUILD, "txt", name)
    pdf = OUTPUT / f"{name}.pdf"
    check_fonts(pdf)
    text = OUTPUT / f"{name}.txt"
    result = fingerprint(pdf)
    page_info = command("pdfinfo", pdf, text=True, stdout=subprocess.PIPE).stdout
    if "432 x 648 pts" not in page_info:
        raise ValueError(f"{pdf}: expected 6 × 9 inch trim")
    result["txt_sha256"] = sha256(text)
    if "cover" in volume:
        command(BUILD, "cover", name)
        cover = OUTPUT / f"{name}-cover.pdf"
        check_fonts(cover)
        result["cover_visual_sha256"] = fingerprint(cover)["visual_sha256"]
    if "endpapers" in volume:
        command(BUILD, "endpapers", name)
        result["endpapers_visual_sha256"] = fingerprint(OUTPUT / f"{name}-endpapers.pdf")["visual_sha256"]
    result["epub_sha256"] = build_epub(name, check=grammar)
    result["layout_warnings"] = sum(
        "Overfull " in line for line in (OUTPUT / f"{name}.log").read_text(errors="replace").splitlines()
    )
    if grammar:
        result["grammar_findings"] = check_grammar(name, text)
        result["latex_findings"] = check_latex(name)
    else:
        result["grammar_findings"] = 0
        result["latex_findings"] = 0
    return name, result


def recorded_assets(name):
    directory = ROOT
    for line in (OUTPUT / f"{name}.fls").read_text().splitlines():
        if line.startswith("PWD "):
            directory = Path(line.removeprefix("PWD "))
        elif line.startswith("INPUT "):
            path = (directory / line.removeprefix("INPUT ")).resolve()
            if path.is_relative_to(ASSETS):
                yield path


def pack_latex(destination, manifest):
    names = [f"{volume['id']}{part}" for volume in manifest["volumes"]
             for part in ("", "-cover") if not part or "cover" in volume]
    files = {
        str(path.relative_to(ROOT)): path
        for path in {BIBLIOGRAPHY, ASSETS / "ATTRIBUTIONS.md", ROOT / "LICENSE"}
        | {path for name in names for path in recorded_assets(name)}
    }
    files.update({f"{name}.tex": OUTPUT / f"{name}.tex" for name in names})
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        for name, source in sorted(files.items()):
            entry = ZipInfo(name)
            entry.compress_type = ZIP_DEFLATED
            archive.writestr(entry, source.read_bytes())
        readme = ZipInfo("README.txt")
        readme.compress_type = ZIP_DEFLATED
        archive.writestr(
            readme,
            "Build from this directory with latexmk -lualatex -halt-on-error vol1.tex.\n"
            "Repeat for each .tex file. The build uses LuaLaTeX, latexmk, Biber,\n"
            "biblatex-chicago, Noto Serif, Noto Serif CJK SC and DejaVu Sans.\n"
            f"{manifest['rights']}\n"
            "Image credits are in manuscript/assets/ATTRIBUTIONS.md. LICENSE covers the code.\n",
        )


def build(checks, grammar):
    manifest = load()
    OUTPUT.mkdir(exist_ok=True)
    if checks:
        for log, arguments in (
            ("manuscript-lint.log", ("python3", "tools/lint.py", "-v")),
            ("tests.log", ("python3", "-m", "unittest", "discover", "-s", "tests", "-q")),
        ):
            report = OUTPUT / log
            with report.open("w") as stream:
                result = subprocess.run(arguments, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
            print(report.read_text(), end="", flush=True)
            result.check_returncode()
    # Limit parallel builds because both LuaLaTeX and LanguageTool use substantial memory.
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = dict(pool.map(lambda volume: build_volume(volume, grammar), manifest["volumes"]))
    return manifest, results


def release_files(manifest):
    directory = OUTPUT / "release"
    directory.mkdir(exist_ok=True)
    prefix = f"{manifest['slug']}-v{manifest['version']}"
    for volume in manifest["volumes"]:
        for suffix in file_suffixes(volume):
            shutil.copyfile(OUTPUT / f"{volume['id']}{suffix}", directory / f"{prefix}-{volume['id']}{suffix}")
    pack_latex(directory / f"{prefix}-latex.zip", manifest)
    assets = sorted(p for p in directory.iterdir() if p.name != "SHA256SUMS")
    (directory / "SHA256SUMS").write_text("".join(f"{sha256(p)}  {p.name}\n" for p in assets))


def build_tex():
    manifest = load()
    OUTPUT.mkdir(exist_ok=True)
    names = [volume["id"] for volume in manifest["volumes"]]
    for name in names:
        command(BUILD, name, env={**os.environ, "BOOK_TEX_ONLY": "1"})
    report = OUTPUT / "chktex.log"
    with report.open("w") as stream:
        subprocess.run(["chktex", "-q", *[str(OUTPUT / f"{name}.tex") for name in names]],
                       stdout=stream, stderr=subprocess.STDOUT)
    print(report.read_text(), end="", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["proof", "build", "tex", "release"])
    parser.add_argument("--approved", type=Path)
    parser.add_argument("--no-checks", action="store_true",
                        help="skip the manuscript lint and unit tests (already run in earlier stages)")
    parser.add_argument("--no-grammar", action="store_true",
                        help="skip LanguageTool and chktex (editorial stage runs them report-only)")
    args = parser.parse_args()
    if args.mode == "tex":
        build_tex()
        return
    checks = args.mode == "proof" and not args.no_checks
    grammar = args.mode == "proof" and not args.no_grammar
    manifest, results = build(checks, grammar)
    if args.mode in ("proof", "build"):
        (OUTPUT / "proof-files.json").write_text(json.dumps(results, indent=2) + "\n")
        return
    if not args.approved:
        parser.error("Release packaging requires verified proof metadata")
    proof = json.loads(args.approved.read_text())
    if "volumes" not in proof:
        for sibling in ("proof.json", "proof-files.json"):
            candidate = args.approved.with_name(sibling)
            if candidate.is_file():
                data = json.loads(candidate.read_text())
                if "volumes" in data:
                    proof["volumes"] = data["volumes"]
                    break
    for name, result in results.items():
        metrics = ("pages", "visual_sha256", "text_sha256", "txt_sha256", "cover_visual_sha256",
                   "endpapers_visual_sha256")
        if any(result.get(key) != proof["volumes"][name].get(key) for key in metrics):
            raise SystemExit(f"{name}: release build differs from the approved proof")
    if manifest["version"] != proof["version"]:
        raise SystemExit("The release version differs from the approved proof")
    release_files(manifest)


if __name__ == "__main__":
    main()
