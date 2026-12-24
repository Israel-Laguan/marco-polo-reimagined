# EPB — EPUB edition

**Status:** in progress · **Owner:** — · **Plan doc:** [`epub-plan.md`](../../epub-plan.md)

## Scope

Turn the existing EPUB preview (`build.sh epub volN`, from BLD.T9) into a releasable EPUB 3 per volume: Notes that pop up, zoomable figures within a size budget, a proper book shell, validation and release packaging.

Out of scope: manuscript changes, Kindle-native formats, store distribution, interactive media (see `epub-plan.md` § Non-goals). Citation parity is already done in BLD.T9.

## Backlog (known items; not yet tasks)

- Body `[n]` and `## Notes` are plain text in the EPUB, so nothing is linked and nothing pops up — source: build of Vol. I, 2026-12-07
- Vol. I EPUB is 55 MB, almost all of it print-master PNG plates at 5–6 MB each — source: same build
- No title, author, identifier, cover or stylesheet in the OPF — source: same build
- The EPUB has never been through `epubcheck` — source: BLD.T9 *Differences left*
- `build_edition.py release_files` packages only `pdf` and `txt` — source: `tools/ci/build_edition.py`
- Pandoc writes a timestamp and a random identifier, so two builds differ — source: `epub-plan.md` § Risks
- How Kindle converts the SVG maps is unknown — source: `epub-plan.md` § Open questions

## Gated by spikes

- [S-29](../../spikes/S-29-epub-reader-pilot.md): T1, T2, T4, plus the numbers in T3 and T5

## Tasks

Drafted here so the scope is visible. T1, T2 and T4 become `ready` only when S-29 closes; T3 can start now.

### EPB.T1 — Notes as popups
- **Status:** built 2026-12-14 (variant A; reader check pending in S-29) · **Depends:** S-29
- **Do:** add `tools/build/epub.lua`, run only for `epub`. Turn body `[n]` into noteref links and the Notes list into footnote asides (or native Notes), following the variant chosen in S-29. Mirror `book.lua`: the `is_notes` detection, the marker glyphs, no links inside the `howto` box. Use per-chapter IDs and add back-links.
- **Done when:** every `[n]` in all three volumes links to its Note and back; the S-29 reader checklist passes on the target readers; a test in `tests/` builds a fixture chapter and checks the noteref/footnote pairs.

### EPB.T2 — Derived images and size budget
- **Status:** done 2026-12-14 · **Depends:** S-29
- **Do:** add `tools/build/epub_images.py`. Write JPEG copies of the PNG and JPEG masters at the size and quality S-29 chose into `build/epub-assets/`, cached on the source hash, and point the EPUB build's resource path at them. Pass SVGs through, or add PNG fallbacks if S-29 says so. Copy the caption's first sentence into `alt`.
- **Done when:** every volume is within the budget; no file under `manuscript/assets/` changes; a test checks that the image step doesn't run again when nothing has changed.

### EPB.T3 — Book shell: metadata, CSS, navigation
- **Status:** built 2026-12-14 (author added 2026-12-24) · **Depends:** —
- **Do:** EPUB metadata from `edition.json` (title, volume, author line, `en`, version), a checked-in identifier per volume, and `SOURCE_DATE_EPOCH` for the dates. Write `tools/build/epub.css` per `epub-plan.md` § 3 (reader font, theme-safe colours, figure sizing, scrolling tables). Add landmarks for the start of text, *Works cited* and the glossary. Embed a glyph subset only if S-29 calls for one.
- **Done when:** two builds of the same tree are byte-identical; the OPF carries the full metadata; Vol. I reads correctly in Thorium in light and dark themes.

### EPB.T4 — Covers
- **Status:** built 2026-12-24 (`tools/build/cover.latex`: title over the volume's plate; library-view check pending in S-29) · **Depends:** S-29
- **Do:** produce one cover per volume in the option S-29 chose. Credit any plate used in `manuscript/assets/ATTRIBUTIONS.md`, and pass it as `--epub-cover-image`.
- **Done when:** the three covers can be told apart at library-thumbnail size, and each is credited.

### EPB.T5 — Validation in CI
- **Status:** built 2026-12-14 (epubcheck runs in the full image only; not run locally) · **Depends:** T1–T3
- **Do:** add `epubcheck` to `tools/ci/Dockerfile` and `docker/Dockerfile.tex`. Run it and the size budget in the LaTeX checks job whenever manuscript files or `tools/build/` change.
- **Done when:** CI fails on an epubcheck error or a volume over budget, and passes on `staging`.

### EPB.T6 — Release packaging and docs
- **Status:** built 2026-12-14 (release-asset list, tests; docs below) · **Depends:** T5
- **Do:** add `epub` to `release_files` and to the approval fingerprint in `tools/ci/build_edition.py`, and extend `tests/test_release_delivery.py`. Document `build.sh epub` and the release asset in `tools/build/README.md` and `editorial/PUBLISHING.md`, and add the device-read line to the release PR template.
- **Done when:** a dry-run release package contains `volN.epub` for all three volumes, listed in `SHA256SUMS`, and matches the approved proof on rebuild.

### EPB.T7 — Device read
- **Status:** backlog · **Depends:** T6
- **Do:** read one full chapter of each volume, plus all of its front matter, on one phone reader and one e-ink reader, using the S-29 checklist.
- **Done when:** every checklist item passes or is recorded as a known reader limit in `epub-plan.md`.

## Built 2026-12-14

- `tools/build/epub_images.py` (JPEG ≤ 1,600 px q80, SVG copied, cached on source hash), `epub.lua` (noteref and footnote asides, repo links dropped), `epub.css`, fixed `urn:uuid` per volume, `SOURCE_DATE_EPOCH` from the commit date, `--toc-depth=2`; `preview.lua` sets short alt text and `.png` → `.jpg`.
- `tools/ci/build_edition.py`: builds the EPUB per volume, fails over 40 MB, runs `epubcheck` when the full image is used; `release_files` and `github_release.py` ship `volN.epub`. The EPUB hash is recorded in the proof file but **not** compared at release, because the EPUB date follows the commit date and differs between the proof and the merge commit.
- Tests: `tests/test_epub_images.py`, `tests/test_epub_notes.py`; `test_release_delivery.py` expects 14 assets, including the covers.
- Open: S-29 device pass, `epubcheck` result, Kindle and Kobo popups, the T7 device read.
