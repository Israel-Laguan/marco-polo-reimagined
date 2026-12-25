# Book tooling

Run builds from the repo root or invoke the script by its absolute path.

| Command | Output |
|---|---|
| `tools/build/build.sh vol1` | The PDF of volume 1, and its generated LaTeX, in `build/` |
| `tools/build/build.sh txt vol1` | UTF-8 text with notes and works cited |
| `tools/build/build.sh html vol1` | HTML preview |
| `tools/build/build.sh epub vol1` | EPUB: popup Notes, JPEG copies of the images (`epub_images.py`), `epub.css`; the front cover, and the back cover as the last page; at most 40 MB per volume |
| `tools/build/build.sh cover vol1` | Print cover (back, spine and front with 0.125 in bleed) from `manuscript/back-covers.md` and the author, image and colour in [edition.json](../../manuscript/edition.json). Build the volume first: its page count sets the spine width |
| `tools/build/build.sh endpapers vol1` | Endpapers for a hardcover: two 12 × 9 in spreads with 0.125 in bleed at 300 ppi. The two images are listed under `endpapers` in [edition.json](../../manuscript/edition.json) |
| `tools/build/build.sh NAME FILE.md...` | A proof of the files in the supplied order |
| `tools/build/build.sh media` | Refresh the manuscript’s maps and timelines |

Install Pandoc, latexmk, LuaLaTeX, Biber, biblatex-chicago, Noto Serif, Noto Serif CJK, and DejaVu Sans for a local build. The [CI Dockerfile](../ci/Dockerfile) pins the Debian distribution and package snapshot and also installs LanguageTool and ChkTeX. Run `tools/ci/run.sh proof` with Docker to use that environment locally. Set `BOOK_STRICT=1` on a local print build to require print-ready figures.

## Pre-commit checks

Use `tools/pre-commit` as the Git pre-commit hook, or run it directly from the repository root. To install alongside an existing hook, add an invocation to that hook. To install in the default hook location when it is free, run:

```sh
hook=$(git rev-parse --git-path hooks/pre-commit)
test ! -e "$hook" && test ! -L "$hook" && install -m 755 tools/pre-commit "$hook"
```

The hook checks staged manuscript changes in an isolated snapshot. It compares lint errors to the tracked baseline, if the book has one (`tools/lint.py --md > editorial/plans/status/lint-baseline.md`), always reports a new error of a check listed under `critical` in [`rules.yaml`](../../editorial/rules.yaml), and checks that the generated source index agrees with a staged bibliography. Run `python3 tools/sources_index.py` to regenerate the index and stage `research/registry/sources.md`.
