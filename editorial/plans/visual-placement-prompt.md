# Next-Chat Prompt — Download Remaining Assets, Place All 201 Images, and Build

**Created:** 2026-12-08 · **Current state:** All 35 `GEN` vignettes + YAML sidecars are in `manuscript/assets/plates/` and `materials/plates/`; 4 `local-ready` and 162 `wiki-found` slots are tracked in `research/registry/visual-sources.csv`; 0/201 slots are placed in `manuscript/vol-{1,2,3}/ch-*.md`.

Paste this prompt into the next chat to complete the visual-encyclopedia rollout and verify the full build:

```text
Complete the 201-slot visual-encyclopedia rollout for *The Book of the Million* and verify the full print build:

1. **Fetch & prepare the remaining 166 image assets (from `research/registry/visual-sources.csv`):**
   - Write and run a Python helper (`tools/local/fetch_visuals.py`) to download all 162 `wiki-found` images into their exact target paths from `editorial/plans/visuals/vol-{1,2,3}/*.md` (`manuscript/assets/field-guide/` for `PHOTO`, `manuscript/assets/public-domain/` for `ARTIFACT`/`PD-ART`), converting/normalizing extensions so actual binary headers (`JPG`/`PNG`) match extensions (`book.lua` requirement) and verifying width ≥ 878 px (≥ 1350 px preferred).
   - Handle special post-processing noted in `research/registry/visual-sources.csv`:
     - `I-5a` and `II-3a` (`.tif` on Commons): convert to `.jpg` (sRGB).
     - `III-4a` and `III-6b` (Omont 1907 pls. 70 & 73, IA leaves `n174` & `n180`): rotate 90° clockwise and crop to the miniature.
     - `III-10d` (Yule–Cordier p. 120): keep full page or crop cleanly ≥ 878 px.
   - Prepare the 4 `local-ready` files (`I-1e`, `I-13c` cheetah-on-croup crop from `II-04_liu-guandao-khubilai-hunting.jpg`, `III-9a`, `III-10e`) at their target `manuscript/assets/public-domain/` paths.
   - Append full photographer/institution credits and licences (`PD`, `CC0`, `CC BY`, `CC BY-SA`) to `manuscript/assets/ATTRIBUTIONS.md`.

2. **Place all 201 images into the 40 chapters (start with Chapter I-4 as pilot, then Vol. I → Vol. II → Vol. III):**
   - For each chapter, read `editorial/plans/visuals/vol-N/<chapter>.md` (so context stays small) and insert each image near its **Anchor** using inline bracket captions only (`![Caption...](../assets/...){#fig-... width=65%}` — never `*Caption:*` paragraphs, per `tools/lint.py`).
   - Enforce every historical caution from the chapter plan and Notes (e.g., Rule 1 disclosure on all 35 `GEN` vignettes, Ramusio-only flags, `I-4d` explicitly captioned as Korňa, `II-10b` as 1914–16 reprint of *Aobo tu*, post-Polo Ming/Qing rebuildings).
   - Check off `[x]` in `editorial/plans/visuals/vol-{1,2,3}/*.md` as each chapter is completed.

3. **Verify & Build:**
   - Run `make lint` (must pass 52/52 with 0 errors) and `make test`.
   - Build all three volumes (`tools/build/build.sh vol1`, `vol2`, `vol3` or `make proof`) and check `book.lua` warnings + `pdfimages -list` to confirm zero missing files, zero format mismatches, and ≥ 300 effective ppi at placed sizes.
```
