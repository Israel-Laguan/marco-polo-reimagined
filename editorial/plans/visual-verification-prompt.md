# Next-Chat Prompt — Verify Placed Visuals (images vs. captions vs. sources)

**Context:** All 201 visual slots are placed in `manuscript/vol-{1,2,3}/ch-*.md`. Captions were written from plan notes, mostly without anyone viewing the images. This pass is read-only verification plus a report; it fixes nothing unless told to.

```text
Verify the 201 placed visuals of *The Book of the Million*. Report only; do not edit files.

Inputs: manuscript/vol-{1,2,3}/ch-*.md (figure lines `![caption](../assets/...){#fig-...}`),
editorial/plans/visuals/vol-*/*.md (slot briefs + cautions), research/registry/visual-sources.csv,
manuscript/assets/ATTRIBUTIONS.md, editorial/plans/illustration-style-guide.md.

For EACH figure in the manuscript (work chapter by chapter, view every image file with the Read tool):
1. Image vs. subject: does the picture actually show what the plan's Subject and the caption say
   (right monument/object/animal/museum piece, not a wrong or look-alike file)? Known risk: the CSV
   subject can differ from the plan subject (e.g. I-4d: CSV = Korna oil seep, plan = Bayburt Castle).
2. Caption claims: flag every specific claim (museum, date, place, photographer, "modern photograph",
   "likely source of…") not supported by the plan, the CSV, or the image itself. Known to check:
   I-1d, I-8b, II-4b, II-5d, II-7c, II-10b ("working methods may differ" hedge is unsourced),
   II-13b, II-14a, II-14e, II-15d, III-12a/c/d.
3. Historical cautions: every caution in the slot's "Sourcing / Style & Caution" line appears in
   the caption (Ramusio-only, legend vs. fact, post-Polo rebuilding, 15th-c. Omont miniatures not
   Polo-era, II-10b = 1914–16 reprint of Aobo tu, I-4d/Korňa). All 35 GEN captions end with the
   Rule 1 disclosure.
4. Anchor placement: figure sits right after the paragraph containing the plan's Anchor (or the
   nearest sensible paragraph); list slots whose anchor text was not found in the chapter.
5. Attribution: each placed file has a row in ATTRIBUTIONS.md with matching credit/licence;
   licences are print-compatible (PD, CC0, CC BY, CC BY-SA).
6. Image quality: I-13c is an 880x310 crop of a 1346 px painting (check it reads well at 65%);
   III-4a/III-6b crops include the miniature frame cleanly; no watermarks, page numbers or
   scanner edges left in crops; I-5a (3346x7908) is sensible at its placed width.
7. Build leftover: vol-1 has one overfull line >= 10pt — locate it (build/vol1.pdf or LaTeX log).

Output: a table per volume — slot | verdict (OK / FIX / REPLACE) | problem | suggested corrected
caption or replacement source. Group REPLACE items (wrong image) first. Keep the report under
~150 lines; spawn one subagent per volume if useful, and view images yourself rather than trusting
the plans.
```
