# Planning — *The Book of the Million* refinement

This folder runs the refinement of the manuscript on three fronts: **content**, **multimedia** and **illustrations**. It is the single place to see what is decided, what is open, and what is ready to work on.

The [2026-11-17 critique follow-up review](../../archive/editorial/status/critique-followup-review-2026-11-17.md) records the targeted fixes, remaining contradictions, and their task owners.

The [follow-up chat prompts](next-session-prompts.md#follow-up-after-the-v3-rollout) cover independent reader review, remaining apparatus checks, and supporting images with targeted research.

## How it works

```mermaid
flowchart LR
  P[Plan<br/>strategy docs] -->|open questions| S[Spikes]
  S -->|findings + decision| F[Feedback:<br/>update plan docs]
  F --> T[Tasks<br/>per chapter + cross-cutting]
  T -->|lint + human read| D[Done]
  T -.new questions.-> S
```

1. **Plan.** The strategy docs say *what* we want and *why*.
2. **Spikes.** A spike is a time-boxed investigation for each question the plan can't answer by assumption. A spike can be a prototype (the voice pilot), a measurement (the lint baseline), research (fact verification) or a decision (conventions).
3. **Feedback.** Closing a spike means writing its **Decision**, updating the plan docs listed in its *Feedback to plan* section, and recording what changed.
4. **Tasks.** Only then are tasks written into the files the spike gates. Until that point, chapter and area files hold a **backlog** of known findings, not tasks.
5. **Done.** A task is done when it meets its *done when* line, which is always the lint gate (S-02) plus a human read for prose.

New questions found during tasks become new spikes, never silent decisions.

## Layout

```
plans/
  README.md                  ← you are here: board, conventions, decisions
  content-revision-plan.md   ← strategy: content (W0–W6)
  multimedia-plan.md         ← delivered maps, timelines, diagrams, tables and glossaries
  illustration-style-guide.md← strategy: regional traditions, rules, tech spec
  illustration-plan.md       ← strategy: hero/secondary plates, pilot prompts
  visual-encyclopedia-plan.md← strategy: 201-slot hybrid visual expansion index & rules
  epub-plan.md               ← strategy: reflowable EPUB edition for phones and e-readers
  visuals/vol-{1,2,3}/*.md   ← per-chapter visual plans (40 files, context-scoped)
  critique/vol-{1,2,3}.md    ← evidence: the critique pass (source of backlogs)
  spikes/S-NN-*.md           ← open questions
  research/README.md         ← phase R: deep-research workflow, trust rules
  research/results/          ← raw deep-research output, pasted untouched
  tasks/chapters/vol-N/*.md  ← one file per manuscript file (49)
  tasks/cross/*.md           ← cross-cutting areas (12)
  registry/                  ← spike outputs: characters (+ cards), facts, PD sources, conventions,
                               bibliography, scholarship, enrichment, comparanda
  templates/                 ← spike, chapter, cross
```

## Spike board

| ID | Spike | Status | Depends on | Gates |
|---|---|---|---|---|
| [S-01](spikes/S-01-voice-standard.md) | Voice standard (pilot re-voice of II-2) | **closed** 2026-10-21 | S-03, S-06 (for II-2's facts), S-08 conventions | `.T3` in every narrative chapter |
| [S-02](spikes/S-02-acceptance-lint.md) | Acceptance lint and thresholds | **closed** 2026-10-21 (`tools/lint.py`; S-03/S-04 rules provisional) | — | `.T6` everywhere; the definition of done |
| [S-03](spikes/S-03-apparatus-conventions.md) | Apparatus conventions (markers, tags, Notes, Ramusio flags) | **closed** 2026-10-22 (`VOICE-GUIDE.md` § Apparatus conventions) | — | `.T2`, `.T4`; `APP` |
| [S-04](spikes/S-04-gazetteer-naming.md) | Gazetteer authority and naming | **closed** 2026-10-22 (`gazetteer.csv` v2, `tools/gazetteer.py`) | — | `GAZ.T5`–`T6`, `MAP`, naming items |
| [S-05](spikes/S-05-character-registry.md) | Character registry (text + visual) | **closed, finalized** 2026-10-22 (`registry/characters.yaml`, 19 cards, `tools/characters.py`; two research runs taken in; open facts → `CHR.T7`, family rows → S-15) | chapter backlogs, S-06 | `CHR`, `PLT`, character items |
| [S-06](spikes/S-06-fact-verification.md) | Fact verification sheet | **closed** 2026-11-03; updated by S-14 2026-11-11 (`registry/facts.md`, 44 rows; unresolved components remain hedged) | — | factual `.T1` items (40 files); `DIA.T1` timelines |
| [S-07](spikes/S-07-structure-length.md) | Structure and length (I-12 split, front/back roles, III-10 to III-12) | **closed** 2026-11-10 (I-12 not split, told as scenes; front/back role matrix; III-10 to III-12 section plans; length policy in `VOICE-GUIDE.md`) | S-01 ✓ | the affected files |
| [S-08](spikes/S-08-latex-pipeline.md) | LaTeX build pipeline and Markdown conventions | **closed** 2026-11-10 (`tools/build/`; `registry/markdown-conventions.md`; 6×9 in, Noto Serif, endnotes per chapter, one PDF per volume) | toolchain ✓ (installed 2026-11-10) | `BLD`; `.T5`; `TBL` |
| [S-09](spikes/S-09-map-diagram-pipeline.md) | Map and diagram pipeline | **closed** 2026-11-10 (`tools/media/`; pilots A1, A16, B5; visual system in `multimedia-plan.md`) | S-08 (fonts, trim); S-04 for full maps | `MAP`, `DIA` |
| [S-10](spikes/S-10-image-generation-pilot.md) | Image generation pilot | **closed** 2026-11-10 (Akool Flux Krea; Ilkhanid via Gemini chat; I-7, II-13, III-5 accepted; tasks in `PLT`) | generator choice; S-05 cards; S-08 sizes | `PLT` (GEN) |
| [S-11](spikes/S-11-public-domain-sourcing.md) | Public-domain sourcing and licensing | **closed** 2026-11-10 (`registry/pd-sources.md`, masters in `media/public-domain/`; 6 PD heroes, III-7 to GEN; no BnF licence, so I-2 and III-12 print from free facsimiles) | — | `PLT` (PD) |
| [S-24](spikes/S-24-citation-style.md) | Citation and bibliography style (Chicago author-date, base-text sigla, conversion of ~700 Notes) | **closed** 2026-11-11 (passes A and B applied; ambiguous modern names reviewed; print apparatus and citation lint in place) | S-12 (pass B), S-08 | source-by-source review: APP.T5–T6 and chapter `.T4`; preview/EPUB: BLD.T9 |
| [S-25](spikes/S-25-confirm-cited-works.md) | Confirm the four unconfirmed works already cited (de Rachewiltz 1997, Dutschke, Atwood, Nancun chuogeng lu) | **closed** 2026-11-13 (bibliographic records checked with stated limits; not a claim-level citation audit; claim check is `APP.T8`) | — | 12 citations (11 at close); bib status |
| [S-26](spikes/S-26-modern-locators.md) | Chapter locators in the five most-cited modern books (human reading) | **closed** 2026-11-16 (`registry/locators.md`: 65 rows; 44 confirmed, 18 corrected, 3 removed, 0 unresolved) | S-24 pass B ✓ | locators and misattributions in the Notes |
| [S-29](spikes/S-29-epub-reader-pilot.md) | EPUB reader pilot (popup Notes markup, image size budget, Kindle SVG maps, cover) | open (2026-12-07) | BLD.T9 ✓ (EPUB preview) | `EPB.T1`, `T2`, `T4`; budget and cover in `epub-plan.md` |

### Phase R — references and enrichment (deep research)

Twelve spikes whose research step runs **outside** this repo. Each holds a paste-ready prompt: run it in a deep-research tool, paste the raw output into `research/results/`, then run an intake session here. Workflow, trust rules and output contract: [research/README.md](../../research/investigations/README.md).

| ID | Spike | Status | Feeds | Gates |
|---|---|---|---|---|
| [S-12](spikes/S-12-bibliography-editions.md) | Master bibliography, editions, translations | **closed** 2026-11-10 (162 entries at close, 369 by 2026-11-17; `sources.md`; name map handed to S-24; *Further reading* open) | all R spikes (bib keys) | `registry/bibliography.bib`; citation policy; `BLD` biblatex |
| [S-13](spikes/S-13-scholarship-update.md) | State of the field 2013–2026 (incl. 2024 anniversary) | **closed** 2026-11-11 (`registry/scholarship.md`: 12 open questions marked, 3 new; 57 works added; five works still to read before III-12 is rewritten) | — | III-12, III-11, III-B1, I-01 |
| [S-14](spikes/S-14-fact-verification-sweep.md) | Fact verification sweep (25 claims) | **closed** 2026-11-11 (follow-up raw preserved; 25-claim trust intake; unresolved components recorded) | **S-06** | factual `.T1` tasks and `DIA` updated |
| [S-15](spikes/S-15-venice-genoa-family.md) | Venice, Genoa and the Polo family record | closed (best effort) 2026-11-11; archival follow-ups open | S-05 | I-01, I-02, III-10; `CHR` |
| [S-16](spikes/S-16-overland-route.md) | Overland route: archaeology, identifications (Vol. I) | closed (best effort) 2026-11-11 | S-04 | Vol. I enrichment; `MAP` A3–A6 |
| [S-17](spikes/S-17-yuan-china.md) | Yuan China: institutions, cities (Vol. II) | closed (best effort) 2026-11-11; substantive follow-ups open | S-04 | Vol. II enrichment; `GAZ`, `MAP`, `DIA`, `TBL` |
| [S-18](spikes/S-18-maritime-return.md) | Maritime Asia and the return voyage (Vol. III) | closed (best effort) 2026-11-12; follow-ups open | S-04 | Vol. III enrichment; `MAP` A15–A17; `DIA` |
| [S-19](spikes/S-19-primary-comparanda.md) | Comparative primary sources: translations, passages | closed best effort 2026-11-12 (direct checks done; lead rows open) | S-02 (lint corpus) | Comparative clauses; `refs/` additions |
| [S-20](spikes/S-20-reception-afterlives.md) | Reception, print, maps, myths | closed 2026-11-13 (qualified handoff) | S-11 ✓ (PD candidates) | III-11, all trivia files; `DIA` B5 |
| [S-21](spikes/S-21-natural-history-marvels.md) | Natural history, commodities, marvels | closed 2026-11-13 (qualified handoff; [closure](../../research/investigations/results/S-21-closure.md)) | — | asides, trivia, captions; `TBL` |
| [S-22](spikes/S-22-media-visual-references.md) | Visual references from modern media (manga, film, games, reconstruction art) | closed 2026-11-13, best effort ([follow-up prompt](../../research/investigations/S-22-follow-up-prompt.md) available) | S-05, S-10 | plate `[PERIOD]` cues; costume cards. Used for content, never for style |
| [S-23](spikes/S-23-media-scouting.md) | Scouting more media references: all languages, all media, by hero scene; plus a per-work deep-dive template | closed 2026-11-13 (best effort) | S-22, S-10 | shortlist for deep dives; scene coverage for the 35 GEN plates |

These are research-intake closures, not claims that all original questions or downstream work are complete. S-15–S-19 and S-22–S-23 have best-effort limits; S-20–S-21 have qualified handoffs. Consult the [spike audit](../../archive/editorial/status/spike-audit-2026-11-16.md) and each intake before using findings. The S-18 follow-up was run and taken in; its remaining source-specific checks should inform Vol. III's W4 re-voice, with the recorded fallbacks where sources remain unavailable. **Research is closed (2026-11-17):** the [final access check](../../research/investigations/results/FINAL-ACCESS-intake.md) took in the last access-dependent items; whatever it could not reach is closed as best effort, and the cautious wording already in the manuscript stands.

**Suggested waves**

| Wave | Spikes | Notes |
|---|---|---|
| 1 | S-02 ✓, S-03 ✓, S-04 ✓, S-06 ✓, S-11 ✓, S-08 ✓ | No dependencies; can run in parallel. Wave complete. |
| 2 | S-01 ✓, S-05 ✓, S-09 ✓ | S-01 is the most important spike: it unlocks the bulk of the work. Wave complete. |
| 3 | S-07 ✓, S-10 ✓ | |

## Ready now (no spike needed)

These are reader-facing errors with concrete fixes already in the critique. Safe to do before any spike closes:

| Task | What |
|---|---|
| `MED.T1` | **Done 2026-11-17.** Correct the mis-captioned images in I-F2, II-F2, III-F2 ([MED](tasks/cross/MED-existing-media.md)) |
| `DOC.T1` | **Done 2026-11-17.** Replace `/workspace/...` paths ([DOC](tasks/cross/DOC-status-docs.md)) |
| `HOT.1` | **Done** (verified 2026-11-17: all 13 epigraphs in the listed files are verbatim Yule–Cordier, checked against `refs/`). Replace the invented or misquoted epigraphs. The critique gives verified Yule replacements with line numbers (content plan W1.1). **Check each replacement against the existing chapter epigraphs.** Three of the Vol. II suggestions duplicate the ch-01, ch-10 and ch-13 epigraphs, so pick other verified lines for those. After fixing a quotation, run `python3 tools/local/cite_convert.py --pass A --apply <file>`: the credit is set from where the quotation sits in Yule (S-24). |
| `HOT.2` | **Done 2026-11-17** (lint `scaffolding` check now 0 in all 49 files). Strip the scaffolding leaks: "Soft …:" labels, instructions to self, pasted outline lists, meta lines (W1.3) |
| `HOT.3` | **Done 2026-11-17** (II-05 body and Note [7], III-12 open question 5 and Note [13]; II-11 had no Po-lo claim left). Fix "Po-lo" = Bolad in II-5, II-11 and III-12. The correction is in Yule–Cordier's own addenda, so S-06 is not needed (W1.2). |

The re-voice will later rewrite these chapters anyway. The hotfixes are worth it because they remove errors a reader could quote, and they keep later diffs clean.

## Task index

### Chapters (49 files)

| Vol. | Files |
|---|---|
| I | [tasks/chapters/vol-1/](tasks/chapters/vol-1/): I-F1, I-F2, I-01 … I-13, I-B1 |
| II | [tasks/chapters/vol-2/](tasks/chapters/vol-2/): II-F1, II-F2, II-01 … II-15, II-B1 |
| III | [tasks/chapters/vol-3/](tasks/chapters/vol-3/): III-F1, III-F2, III-01 … III-12, III-B1 |

Each chapter file holds: header metrics, the backlog by category (with critique refs), media hooks (plates, maps, diagrams, tables, characters), the spikes that gate it, and its tasks once they are created. Standard task shapes: `.T1` facts and criticals · `.T2` Ramusio and disputes · `.T3` re-voice · `.T4` Notes and apparatus · `.T5` media placement · `.T6` lint and human read.

### Cross-cutting areas (12 files)

| Code | Area | Main gate |
|---|---|---|
| [MAP](tasks/cross/MAP-maps.md) | Maps A1–A18 (A8 → C17) | **Done 2026-11-25.** Reviewed all 17 maps and 21 placements. |
| [CHR](tasks/cross/CHR-characters.md) | Characters: registry + visual cards | **Done 2026-11-24.** Glossary coverage verified, naming lint enforced, T7 closed best effort. |
| [PLT](tasks/cross/PLT-plates.md) | Drawings: 35 GEN + 6 PD heroes, secondaries, legacy retirement | S-10 ✓, S-11 ✓ |
| [DIA](tasks/cross/DIA-timelines-diagrams.md) | Timelines B1–B6, diagrams C1–C17 · **done** 2026-11-24 | S-09 ✓ |
| [TBL](tasks/cross/TBL-tables.md) | Comparison tables D | **Done 2026-11-25.** Verified the 14 comparison topics in all three formats. |
| [GAZ](tasks/cross/GAZ-gazetteer.md) | Gazetteer | S-04 |
| [APP](tasks/cross/APP-apparatus.md) | Markers, tags, how-to-read box | S-03 |
| [GLO](tasks/cross/GLO-glossary.md) | Names and pronunciation glossary | **Done 2026-11-24.** Pronunciation approved and all three proofs checked. |
| [BLD](tasks/cross/BLD-build-tooling.md) | Lint, LaTeX build, media scripts | S-02 ✓, S-08 ✓, S-09 ✓ (`BLD.T2`, `T6` ready) |
| [MED](tasks/cross/MED-existing-media.md) | Existing media triage | **Done 2026-11-21** |
| [DOC](tasks/cross/DOC-status-docs.md) | Status and project docs | **Done 2026-11-21** (DOC.T4 reconciliation) |
| [EPB](tasks/cross/EPB-epub-edition.md) | EPUB edition: popup Notes, zoomable figures, book shell, release | S-29 (`EPB.T3` ready now) |

## Conventions

**IDs**
- Spikes: `S-NN`.
- Chapter files: `I-07`, `II-F1`, `III-B1`. Their tasks: `I-07.T3`.
- Cross areas: `MAP`, `CHR`…; their tasks: `MAP.T05`, `PLT.II-13`.
- Hotfixes: `HOT.n`.

**Statuses**
- Spikes: `open → in-progress → closed`.
- Files and tasks: `backlog → ready → in-progress → review → done`.
- A chapter file becomes `ready` when all its gating spikes are closed and its tasks are written.

**Writing a task** (inside its chapter or area file, under `## Tasks`):

```markdown
### I-07.T3 — Re-voice
- **Status:** ready · **Depends:** S-01, I-07.T1
- **Do:** <specific targets: worst blocks, recaps to cut, length target>
- **Done when:** lint green (S-02 thresholds) + human voice read
```

**Commits**
- One task per commit where practical, with the task ID first: `I-07.T3: re-voice Kerman–Hormos chapter`.
- Spike closures: `S-04: close — gazetteer naming policy`.

**Closing a spike** (checklist):
1. Fill in **Findings** and **Decision**, with the date.
2. Edit every plan doc listed under *Feedback to plan*, and record the change in the spike.
3. Write or update the downstream tasks or handoffs in every gated file. Set a file to `ready` only when its other dependencies are satisfied; record unresolved research and safe fallbacks explicitly.
4. Update the spike board above and the decision log below.

## Definition of done (S-02)

A manuscript file is **done** when:
- **the lint is green:** `python3 tools/lint.py <file>` (run from the repository root) exits 0, with no errors. The thresholds below are the values in [`editorial/rules.yaml`](../rules.yaml):

  | Check | Narrative | Essay (III-12) | Front/back |
  |---|---|---|---|
  | Verbatim Yule, 7-gram, incl. epigraph and marked quotes | ≤ 15% | ≤ 15% | ≤ 15% |
  | Book first person / archaisms / "You must know", outside quotes | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
  | "Anyway" / formula hinges / any single attribution verb | ≤ 1 / ≤ 3 / ≤ 4 | — | — |
  | Asides: words each / per chapter; no exit formula, no announced return | ≤ 80 / ≤ 4 | — | — |
  | Marked quotations: words each / per paragraph / per chapter | ≤ 25 / ≤ 2 / ≤ 8 | — | — |
  | Epigraph found in `refs/` (segments split at "…"), or marked *(adapted)* | yes | yes | yes |
  | Marked quotations found in `refs/` | error | warning | warning |
  | Opening recap / closing-recap phrases | 0 / 0 | — | — |
  | Narrative words | 1,800–3,200 | ≤ 3,500 | — |
  | Scaffolding strings (Soft labels, `/workspace`, outline/drafter/SERIES-STATUS refs, placeholders, gazetteer labels, drafting notes) | 0 | 0 | 0 |
  | Citations: body sequential 1..n, Notes 1:1, no duplicates | yes | yes | yes |
  | Retired marker ★ in Notes; every Note opens with a marker; no "Dispute:" label *(S-03)* | 0 | 0 | 0 |
  | Tag line: exactly one of `**[V]**` `**[R]**` `**[M]**` `**[reception]**` in Vol. II–III narrative/essay files; none elsewhere *(S-03)* | yes | yes | none |
  | Ramusio passage reproduced in a paragraph → inline "Ramus…" flag + "Ramusio-only." label in a cited Note *(S-03)* | yes | — | — |
  | Place names: book form from `gazetteer.csv`, modern/alternate form only as a first-mention gloss (`name_policy`) *(S-04)* | error | — | — |
  | People's names: the same rule against `registry/characters.yaml` (`name_policy`, tagged *(S-05)*) | error | — | — |

- **every lint warning has been looked at during the human read.** Warnings are heuristics for "So/Thus" restatements, repeated paragraph openers, stub Notes, average sentence > 25 words, fewer Ramusio flags than the first draft carried (`tools/local/ramusio-manifest.json`), and spellings close to a gazetteer name. Marked quotations in the essay and front/back may cite non-Yule sources, so the lint warns about a missing match in those files.
- every backlog item is resolved or explicitly deferred with a reason;
- its media hooks are placed or deferred;
- a human has read it for voice.

## Decision log

| Date | Decision | Source |
|---|---|---|
| 2026-12-07 | Release a reflowable EPUB 3 per volume beside the PDF, for phones and e-readers: popup Notes, tap-to-zoom figures, reader bookmarks; same Markdown, build-only changes; PDF stays the edition of record. Plan in `epub-plan.md`, open questions in S-29 | user |
| 2026-11-16 | Modern-work citation locators: S-26 checked 65 original citations, corrected misattributions and locators, and removed unsupported references. Retain checked scope when Notes are rewritten; chapter `.T4` tasks and the locator registry carry the handoff. Columbus’s annotated copy does not establish pre-1492 use. | [S-26](spikes/S-26-modern-locators.md) |
| 2026-11-13 | Natural history (S-21): the Book's claim is told in the witness that carries it; identifications are attributed and hedged per the closure table; no efficacy claims. Carajan “serpents” are usually identified as a crocodilian (none among the 20 records tabulated by Iijima et al.; Wen 1980 unread); the Kerman turquoise mine is Yule's probable identification; the Socotra whale hunt is Ramusio's (1559 II fol. 57v); shark-charmers were abolished in the mid-1880s per Kunz and Smith, with no single ban year. Fallbacks stand for the rest; Twynam, Wen 1980 and Weisgerber stay optional library checks | S-21 |
| 2026-11-13 | Modern media (manga, anime, film, games, reconstruction art) are viewing aids for content only: style-guide rules 8–12. Plate cues are worded from period objects that have been looked at; eight cues (C1–C8) are in the illustration plan; reference images live in `media/reference/s22/` and are never generator inputs. Armour, ger-cart, Dadu, South China, ships, Venice, Southeast Asia and South India wait on the S-22 follow-up prompt | S-22 |
| 2026-10-21 | Markdown now, LaTeX for the final print version; multimedia is static | user |
| 2026-10-21 | Illustrations in regional period styles; real public-domain artworks preferred over generated imitations | user; illustration plan |
| 2026-10-21 | Edition lives in tracked `book/`; `input/` stays the pristine original; branch `refine-edition` | user |
| 2026-10-21 | No nybo for this repo; plan in Markdown | user |
| 2026-10-21 | Scoped workflow: plan → spikes → feedback → tasks per chapter + cross-cutting areas | user |
| 2026-10-21 | Voice standard = `VOICE-GUIDE.md` v2 with II-2 as reference; verbatim ≤ 15%; re-voice before cutting length; W4 in batches of 3–4 | S-01 (pilot approved by user) |
| 2026-10-21 | Definition of done = `tools/lint.py` exits 0 (errors gate; warnings go to the human read); 7-gram verbatim confirmed; baseline 1/49 files pass | S-02 |
| 2026-10-22 | Phase R: references and enrichment via external deep research (S-12 … S-23); results are leads, verified at intake before use | user |
| 2026-10-22 | Citation style: Chicago author-date (18th ed.) in the Notes, Pandoc keys, base text cited as YC (1903/1920 print edition; Gutenberg is only the access route); epigraph credit `— Marco Polo, Book 2, ch. 12 (Yule–Cordier)`; Works cited per volume | user (S-24) |
| 2026-10-22 | People follow the S-04 naming rule: Yule's form where Polo names the person (*Cublay*, *Alaü*, *Argon*), else the modern form; gloss once per chapter; registry `registry/characters.yaml` + visual cards; plate prompts take figure lines from `tools/characters.py cue`; co-presence checked by `tools/characters.py ages` | S-05 |
| 2026-10-22 | S-05 finalized: two people-research runs taken in (run 1 leads only; run 2 checked against Yule, DOIs and Formentin–Schiavon 2024). Settled dates are in the registry; the facts still open need library checks and moved to `CHR.T7` (family rows to S-15) | S-05 |
| 2026-11-03 | Fact verification sheet = `registry/facts.md`: chapters state confirmed or corrected values plainly and still-open ones only in their hedge; a timeline prints only dates with a row there. Verdicts checked against `refs/`, the bibliography, the gazetteer and the CHR intakes, with no web research; the 8 open S-14 rows wait for library checks, not another search run | S-06 |
| 2026-11-17 | Final access check taken in (pass 1 + browser pass: 14 accessed, 8 partial, 8 blocked; spot check 11/11). II-03 Note [5] corrected; de Rachewiltz 2002 added to II-11 [5] and I-11 [17]; Maffeo's will settled (6 Feb 1310; Juliana and Clara are nuns); APP.T8 closed best effort. Blocked items closed as best effort; no further access passes. | user |
| 2026-11-12 | S-18 follow-up taken in. Pelliot's Basman/Semenat read (page locators were right; the run's scan-number "corrections" rejected). Rudrama = Ganapati's daughter (F-31 corrected). The Motupalli charter is Ganapati's (1244–45). The Trebizond story = a ~4,000-hyperpera loss in Maffeo's will. Fleet 13/14 and survivors 8/18 are labelled by witness. | S-18 |
| 2026-11-12 | S-18 intake closed best effort. The base text settles the footprint (a sepulchre), the fleet (13 ships), the dead (600/8 French vs 600 dead in Ramusio) and Yule's Abash chronology. No Vol. III gazetteer changes; five citations corrected; Motupalli and Abash leads wait for the follow-up. | S-18 |
| 2026-11-11 | S-17 intake closed best effort: use only checked Yuan-China findings; retain contested place names, unresolved Nayan/Burma/Book IV questions and pending Dadu map inputs. The targeted follow-up remains available. | S-17 |
| 2026-11-11 | State of the field: III-12 says the field has answered Wood and now asks which layer of the text is whose; each open question is marked moved / unchanged / new in `registry/scholarship.md`; sources known only by record or report are not quoted and get no page | S-13 |
| 2026-11-10 | Bibliography: modern editions cited beside YC are Eusebi–Burgio 2018 (F) and Burgio–Simion 2015 (Ramusio), both open access; Kinoshita 2016 for English. `registry/sources.md` is generated from the `.bib` (`tools/sources_index.py`); 3 orphan names left to the chapters' `.T4` | S-12 |
| 2026-11-10 | Print build: pandoc + Lua filter + LuaLaTeX/biber, one PDF per volume (`tools/build/build.sh`); 6×9 in trim, 4.5×7.2 in text block; Noto Serif (Debian Junicode has no italic; Junicode upstream is an open option, `BLD.T7`), DejaVu Sans markers, Noto Serif CJK; Notes print as endnotes per chapter; base text "(YC 2.8)". Markdown shapes in `registry/markdown-conventions.md`: captions inside the image brackets, no bracketed Note numbers in prose, PNG/JPEG with true extensions and ≥ 1,350 px | user (install, fonts) + S-08 |
