# EPUB edition plan

**Status:** build steps T1–T3, T5, T6 implemented 2026-12-14; device pilot (S-29) open · **Spike:** [S-29](spikes/S-29-epub-reader-pilot.md) · **Tasks:** [EPB](tasks/cross/EPB-epub-edition.md)

## Goal

Release a reflowable EPUB 3 of each volume next to the PDF. The EPUB is for reading on phones and e-readers:

- text reflows to the screen, with no pages or fixed margins;
- the reader's own bookmarks, highlights, contents and resume work;
- **a tap on a Note number opens the Note in a popup**, and closing the popup returns the reader to the same place;
- **a tap on a plate, map or diagram opens it full screen**, where the reader can pinch to zoom on the map labels;
- the volume downloads and opens quickly on a phone.

The PDF stays the edition of record for print and for page citations. The EPUB carries the same text, Notes, figures and *Works cited*, without page numbers.

## Where we are

**Update 2026-12-14.** PR #18 placed about 180 more photos, artifacts and plates and 15 new maps and diagrams. Unconverted, the rasters a volume references weigh 215 MB (I), 237 MB (II) and 144 MB (III). The build now makes small JPEG copies, popup Notes, a stylesheet and a fixed identifier, and checks the size budget: **29.8 MB (I), 33.4 MB (II), 26.7 MB (III)**, 399 / 566 / 477 notes linked, no broken local links. The provisional budget is **40 MB per volume** (the earlier 25 MB was not reachable with 75–95 rasters per volume). Not yet done: a device check (S-29), `epubcheck` (not installed locally; CI runs it in the full image), covers, author metadata.

The table below is the state on 2026-12-07, before the build work.

`tools/build/build.sh epub vol1` already builds an EPUB. It is a preview format from [BLD.T9](tasks/cross/BLD-build-tooling.md), checked for citation parity only.

| Area | Current state | Gap |
|---|---|---|
| Structure | One XHTML file per chapter (21 for Vol. I), with a navigation document and NCX contents | none |
| Citations | Same author-date forms and YC sigla as the PDF (`preview.lua`) | none |
| Cross-references | `map-links.lua` and `preview.lua` resolve chapter, map and figure links | not checked on a device |
| Notes | `[n]` in the body and `## Notes` paragraphs are plain text. Nothing is linked. | **no popups and no links** |
| Images | Print masters are copied as they are: 39 PNG plates (149 MB in total, 5–6 MB each), 9 public-domain JPEGs (28 MB), 41 SVG maps, timelines and diagrams with text as paths (39 MB) | **Vol. I is 55 MB.** Send to Kindle by email rejects files over 50 MB, and phones open it slowly. |
| Book shell | No title, author, identifier, cover or stylesheet. Pandoc's default CSS. | not a releasable book |
| Validation | `epubcheck` not run (BLD.T9 notes this); not opened on a real reader | unknown |
| Release | `build_edition.py` packages `pdf` and `txt` only | EPUB not shipped |

The manuscript needs no changes. Every gap is in the build.

## Approach

The EPUB uses the same Markdown, manifest and Pandoc front end as the other outputs. An EPUB-only Lua filter and an image step are added to the existing `build.sh epub` path.

```mermaid
flowchart LR
  M[manuscript/*.md<br/>edition.json] --> P[pandoc -t epub3]
  F1[map-links.lua<br/>preview.lua] --> P
  F2[epub.lua<br/>Notes → noterefs, figures] --> P
  A[manuscript/assets] --> R[epub_images.py<br/>derived JPEG copies] --> P
  S[epub.css, metadata, cover] --> P
  P --> E[build/volN.epub]
  E --> C[epubcheck<br/>size budget]
  C --> REL[release package<br/>pdf + txt + epub]
```

### 1. Notes as popups

The Markdown convention stays the same: `[n]` in the body, and `## Notes` with one paragraph per Note that opens `[n] ` + marker (`registry/markdown-conventions.md`). The lint already guarantees that body citations run 1..n and match the Notes one to one, so the mapping is unambiguous.

Two ways to emit the Notes. S-29 picks one after testing on readers:

- **A. Keep the Notes list and add popup markup (preferred).** Each body `[n]` becomes a superscript link with `epub:type="noteref"` that points to an `<aside epub:type="footnote" id="…">` wrapping Note n. The *Notes* heading, the order and the ✓ ✗ ◇ ? ∼ markers stay where they are now. A back-link from each Note returns to its noteref for readers without popups.
- **B. Use native Pandoc footnotes.** The filter moves each Note's content into a `pandoc.Note` at its `[n]`. Pandoc writes standard footnote markup, but it decides placement and numbering, and the *Notes* heading disappears.

Either way the filter mirrors `book.lua`'s Notes handling (`is_notes`, marker glyphs, `linked = false` inside the how-to box, where `[3]` is an example), and IDs are scoped per chapter (`ch-03-n12`) so that they stay unique across a volume.

### 2. Images that zoom without the weight

- An EPUB-only derived copy of every raster: JPEG, about 1,600 px on the long edge (S-29 settles the size against the budget), sRGB, stripped of metadata. The print masters in `manuscript/assets/` are never touched. The copies are generated into `build/epub-assets/` and cached on the file hash, as the release fingerprints are.
- SVG maps, timelines and diagrams go in as SVG. Their text is already paths, so no fonts need embedding. They stay sharp at any zoom on Apple Books, Kobo, Thorium and KOReader. Kindle rasterizes SVG when it converts. S-29 checks whether the result can still be read and whether we need a PNG fallback for Kindle.
- Each figure is its own block: `<figure>` with the image and its `<figcaption>`, and `max-width: 100%; max-height: 95vh` in CSS. Readers then give the image their full-screen viewer (a double tap or long press, depending on the reader). Long map captions stay in the figcaption under the image, never inside the image.
- Alt text: the first sentence of the caption, already written as part of `MED`/`PLT`. The filter copies it into `alt`, and it is never left empty.

### 3. The book shell

- **Metadata** from `edition.json`: title, volume title and number, author line, language `en`, edition version, a stable `dc:identifier` (UUID per volume, checked in), and `dcterms:modified` from `SOURCE_DATE_EPOCH`. These fixed values keep rebuilds byte-identical.
- **Cover:** one per volume. The default is a typographic cover over the volume's lead hero plate (an open question for S-29; see below).
- **`tools/build/epub.css`:** body text in the reader's own font, at the reader's own size (no fixed `font-size` on body), small caps for the tag line, ruled how-to box, epigraph and aside styles matching `book.latex` in spirit, Notes in a smaller size, and tables that scroll on their own (`overflow-x: auto`) instead of overflowing the page. Dark mode and sepia must keep working, so use no hard-coded black text or white backgrounds, and plates sit without a frame.
- **Navigation:** contents to two levels, plus landmarks (cover, start of text, Works cited, glossary). No page list, because the EPUB has no pages.
- **Fonts:** none embedded by default. Readers use their own. If S-29 finds that a reader is missing the marker glyphs (✓ ✗ ◇ ∼), embed a subset of DejaVu Sans with only those glyphs.

### 4. Validation and release

- `epubcheck` (Debian package `epubcheck`; the CI image already has Java) gates the EPUB build: no errors, and warnings are reviewed.
- A size budget per volume, failing the build when exceeded. The provisional budget is **≤ 40 MB**, and S-29 sets the final figure.
- `build_edition.py`: add `epub` next to `pdf` and `txt` in `release_files`, record its SHA-256 in the approval fingerprint, and extend `tests/test_release_delivery.py`.
- `editorial/PUBLISHING.md` and the release PR template gain one checklist line: the EPUB was opened on one phone reader.

## Phases

| Phase | What | Gate |
|---|---|---|
| E0 | **S-29 reader pilot:** prototype Notes A vs B and the image sizes on one chapter, open the result on the target readers, and fix the budget and cover | — |
| E1 | Notes filter (`EPB.T1`) | S-29 |
| E2 | Derived images and the size budget (`EPB.T2`) | S-29 |
| E3 | Book shell: metadata, cover, CSS, landmarks (`EPB.T3`, `EPB.T4`) | S-29 for the cover; the rest can start at once |
| E4 | epubcheck and size gate in CI (`EPB.T5`) | E1–E3 |
| E5 | Release packaging and docs (`EPB.T6`) | E4 |
| E6 | Device read of all three volumes (`EPB.T7`) | E5 |

E1 and E2 are what make the EPUB worth reading on a phone. E3–E6 make it releasable.

## Target readers

The EPUB is tested on these, and "works" means it passes the reader checklist in S-29:

| Reader | Why |
|---|---|
| Apple Books (iOS) | the most common phone reader; full EPUB 3 popups |
| Google Play Books (Android) | the most common Android reader |
| Kobo (device or app) | the main e-ink reader that takes EPUB directly |
| Kindle via Send to Kindle | Kindle converts EPUB on upload. We do not build MOBI, AZW3 or KFX. |
| KOReader or Thorium | open-source reference readers; Thorium also stands in for desktop |

## Non-goals

- Fixed-layout EPUB, or any attempt to reproduce the PDF's pages.
- Interactive or panning maps, audio, video, or scripted content. The multimedia stays static (decision log, 2026-10-21).
- Separate Kindle-native builds (MOBI, AZW3, KFX).
- Store distribution: ISBNs, retailer metadata, DRM. The EPUB ships with the GitHub release, as the PDF does.
- Any Markdown change made only for the EPUB. If a convention can't be rendered, the filter is changed, not the manuscript.

## Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Popup support differs by reader (Kobo needs `epub:type` on an `aside`; some readers ignore it) | Notes open as a jump instead of a popup | Back-links on every Note, so a jump still returns; S-29 tests every target reader |
| Kindle rasterizes SVG maps at low resolution | Map labels unreadable on Kindle | S-29 measures it; fallback: PNG copies of maps at about 2,000 px for the EPUB only |
| Image budget vs. plate detail | Plates soften on large tablets | Size chosen on a tablet in S-29; quality setting in one place |
| Pandoc writes timestamps and random UUIDs | Release rebuild doesn't match the approved proof | Fixed identifier, `SOURCE_DATE_EPOCH`, test that two builds are identical |
| The CSS fights the reader's themes | Unreadable in dark mode | No hard-coded colours on text; test dark mode in S-29 |
| Cross-chapter links break when the EPUB splits files | Dead links to maps and glossary entries | `epubcheck` reports broken fragments; add a link test to `tests/` |

## Open questions (for S-29)

1. Notes A (keep the list, add popup markup) or B (native Pandoc footnotes)?
2. Raster size and JPEG quality that pass both the size budget and a tablet read.
3. Do Kindle-converted SVG maps stay readable, or do we need PNG fallbacks?
4. Cover: a typographic cover over a hero plate, a dedicated cover plate per volume, or text only?
5. Do all target readers show the Note marker glyphs, or do we embed a glyph subset?
