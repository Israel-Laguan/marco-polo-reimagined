# S-29 — EPUB reader pilot

**Status:** open · **Owner:** — · **Timebox:** 1–2 sessions · **Gates:** [EPB](../tasks/cross/EPB-epub-edition.md) T1, T2, T4; the `epub-plan.md` budget and cover

## Question

What Notes markup, image size and cover give an EPUB where a tap on a Note opens a popup, figures zoom readably, and a volume stays inside its size budget on every target reader?

## Why it matters

Popup support, SVG handling and image limits differ between readers, and none of the build choices can be checked without a device. If we guess, we either build the Notes filter twice or ship maps that can't be read on Kindle.

## Inputs

- [`epub-plan.md`](../epub-plan.md): goal, approach, target readers, open questions
- `tools/build/build.sh` (`epub` path), `preview.lua`, `map-links.lua`, `book.lua` (Notes handling to mirror)
- `registry/markdown-conventions.md` (Notes, markers, how-to box)
- Vol. I baseline build from 2026-12-07: 55 MB, 21 XHTML files, no linked Notes
- Pilot chapters: **I-03** (map, plate, Notes with every marker), **I-F2** (map-heavy front matter), **II-02** (tag line, tables, II-2 voice reference)

## Method

1. **Notes prototype.** On the three pilot chapters, build variant A (Notes list kept, `epub:type="noteref"` links into `<aside epub:type="footnote">`, back-links) and variant B (native `pandoc.Note`). Keep it scratch-only: a throwaway filter, nothing committed to `tools/build/`.
2. **Image ladder.** Export each pilot plate as JPEG at 1,200, 1,600 and 2,000 px (q 80 and q 88). Record the file sizes and project the size of each volume from its plate count (I: 12, II: 14 + 4 C-series, III: 9, plus the public-domain and legacy rasters).
3. **Device pass.** Open each variant on every target reader in `epub-plan.md`. On each, run the checklist below and record the results in the table under *Findings*.
4. **Validation.** Run `epubcheck` on both variants and record the errors and warnings.
5. **Cover.** Make one mock-up of each cover option for Vol. I and look at it at thumbnail size in a reader's library view.
6. **Reproducibility.** Build the same variant twice with a fixed identifier and `SOURCE_DATE_EPOCH`, then compare the SHA-256 of the two files.

### Reader checklist

- [ ] Tapping `[n]` opens the Note in a popup (✓) or jumps to it (~); from a jump, the back-link returns to the same place
- [ ] Note markers ✓ ✗ ◇ ? ∼ render as glyphs
- [ ] A plate opens full screen and zooms; the zoomed detail is sharp
- [ ] Labels on map A1 and A4 can be read when zoomed
- [ ] Contents and landmarks work; links to a map in another chapter land on the map
- [ ] A table wider than the screen scrolls, or wraps without being cut off
- [ ] Dark and sepia themes: text, captions, the how-to box and SVGs all stay readable
- [ ] The reader's own font and size settings apply to the body text

## Output (definition of done)

- [ ] Notes decision: A or B, with the device table as evidence
- [ ] Raster size and quality; per-volume size budget
- [ ] Kindle SVG verdict: keep SVG, or add PNG fallbacks (with their size)
- [ ] Cover decision
- [ ] Glyph decision: system fonts, or an embedded subset
- [ ] epubcheck baseline for the chosen variant
- [ ] Reproducible-build recipe (flags and environment)

## Feedback to plan

- `epub-plan.md` § Approach 1–3: replace the "S-29 picks" wording with the decisions
- `epub-plan.md` § Validation and release: the final size budget
- `epub-plan.md` § Open questions: closed or moved to EPB
- `registry/markdown-conventions.md`: add an EPUB column (or a note) for Notes and figures
- `README.md`: spike board and decision log

## Findings

_(fill while working)_

| Reader | Version | Notes A | Notes B | Markers | Plate zoom | Map labels | Links | Tables | Dark mode |
|---|---|---|---|---|---|---|---|---|---|
| Apple Books | | | | | | | | | |
| Google Play Books | | | | | | | | | |
| Kobo | | | | | | | | | |
| Kindle (Send to Kindle) | | | | | | | | | |
| KOReader / Thorium | | | | | | | | | |

## Decision

_(fill when closing: the answer, in 1–5 lines, plus the date)_

## Tasks to create on close

- `EPB.T1` — Notes filter (chosen variant)
- `EPB.T2` — derived images, plus the Kindle map fallback if needed
- `EPB.T4` — cover (chosen option)
- Adjust `EPB.T3` (glyph subset) and `EPB.T5` (budget figure)
