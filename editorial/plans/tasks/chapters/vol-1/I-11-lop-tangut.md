# I-11 — Charchan, Lop, Tangut, Camul: Desert Voices and the Edge of Cathay

**File:** `vol-1/ch-11-lop-tangut.md` · **Status:** completed (2026-11-24) · **Kind:** narrative

| Narrative words | Verbatim Yule | Tag | Citations | Over length? |
|---|---|---|---|---|
| 1,804 | 3% | — (n/a in Vol. I) | ok [1–31] | no |

**W4 voice pass (2026-11-23).** Provisions lead into the Lop crossing, its voices and desert travellers’ reports. The Notes separate Mogao, Chingintalas and the Great Wall debate. Targeted lint: 1,803 words, 2% Yule overlap, 0 errors, 0 warnings. Current anchors are numbered 1–31.

## Backlog (from critique; not yet tasks)

Each item cites its critique ID (`vol-1.md` C1/M3/m4/nit) and `file:line`. It holds facts only; no fix is decided here unless the critique gave a concrete one.

**Status note:** scorecard "Strong marvel handling (asbestos)". Measured verbatim is 46% here; the critique's C3 table prints 47%.

### Critical
- Transcription share 46%. Fix: re-voice in the ch-01 manner, one or two short quoted lines per marvel; target ≤25%. W4 order: after I-4, before I-3. — vol-1 C3 · ch-11

### Factual / fidelity
- The Ming Jiayuguan pass dates to 1372 (State Party report and World Bank). Yule’s Wall wording describes his own day; what stood at the exact pass site in the 1270s remains uncertain (F-24, S-14).

### Dispute handling and Ramusio flags
- The Wall seed leaves out the main counter-argument to Wood; the text gives only "a merchant itinerary need not chorograph every landmark" (see M7 fix above). — vol-1 M7 · ch-11:43
- Ramusian (bracketed) text narrated as Book fact: the phantom cavalcade (:15; Y:22948 "[Sometimes the stray travellers will hear… cavalcade…]"), caravan bells and night signal (:19), Camul's three years of crop failure (:29), the hoof-poisoning plant (:37). Load-bearing: the Lop cavalcade and bells, the Camul crop failure. Fix: 3–6-word tag ("Ramusio's text adds", "one version adds"); mark matching Notes "◇ Ramusio". — vol-1 M5 · ch-11:15, :19, :29, :37

### Voice and prose
- Opener "Marco Polo starts by narrating that…" (SB); "starts by" is wrong outright here, as he is not starting. Fix: rotate openers. — vol-1 M6 · ch-11:9
- "Anyway" ×4 (1 "Anyway, next he…"); other hinges 9. Lint budget ≤1. — vol-1 M6 · ch-11:17, :25, :31, :35
- Stock frame "— A quick note on…". — vol-1 M6 · ch-11:31

### Notes and apparatus
- Gazetteer reliability tags in Notes (*likely_visited*, *visited*, *reported_only*). Fix: plain words. — vol-1 m6 · ch-11:49, :51, :65, :75, :77

### Naming and gazetteer
- Chapter form **Sukchur** vs gazetteer **Succiu**. — vol-1 M8 · ch-11
- Missing gazetteer rows: **Sachiu/Dunhuang** (a main stop here), **Chingintalas**. — vol-1 M8 · gazetteer.csv
- **Resolved at policy level by S-04 (2026-10-22):** `gazetteer.csv` v2 uses Yule forms and has the missing rows; this file's names are applied in `I-11.T3`.

### Length and structure
- Chapter-closing recap. Fix: one forward-looking sentence, cut the inventory. — vol-1 m9 · ch-11:43
- Scorecard: outline coverage "Full; Wall seed half-argued" (see M7). — vol-1 §3 · ch-11

## Media hooks
- **Hero plate:** I-11 The straggler hears spirit voices in the Lop desert — GEN, **Dunhuang Mogao murals** (Yuan caves 3 and 465), L. Must get right: night dunes; lone rider; phantom caravan faint. Caption: folklore; "cavalcade" is Ramusio. Anchor ch-11:15.
- **Secondary plates:** Reclining Buddha at Campichu (anchor ch-11:39), after the real Western Xia reclining Buddha at Zhangye's Dafo Si (1098). Critique-only: Asbestos cloth bleached in fire (ch-11:33; process vignette); Paper offerings burned at a Sachiu funeral (ch-11:23).
- **Maps:** A6 Lop to Chandu (I-11 – I-13); off-route Camul, Chingintalas.
- **Timelines / diagrams / tables:** D (I-7 / I-9 / I-11) Geographic text vs Ramusio (here: the Lop cavalcade). Critique §5 also proposes an asbestos-processing diagram (no C-ID assigned) and a "singing sands" soundscape (multimedia plan E: audio becomes the printed pronunciation glossary).
- **Characters appearing:** Marco Polo, Möngke (Mangu Kaan), Zurficar (Zu'lfikār), Kublai (passing), Chinggis (passing)

### Period sources (gap-source ledger, 2026-11-13)
- Lop desert: no in-window image. Stein's photographs (1906–16) are terrain only. Mogao Cave 465's Yuan date is contested (`kogou2020mogao465`).
- Register: `registry/visual-references.md § Gap-source ledger`.

## Gated by spikes
- S-01 Voice standard
- S-02 Acceptance lint and thresholds
- S-03 Apparatus conventions (Ramusio flag style, Notes format)
- S-04 Gazetteer authority (Sukchur, Sachiu, Chingintalas; A6)
- S-06 Fact verification sheet (M7 Ming Wall)
- S-08 LaTeX build pipeline (D table, plates)
- S-09 Map and diagram pipeline (A6)
- S-10 ✓ Image generation pilot (GEN hero and secondary)

## Tasks
_Created after the gating spikes close. Expected shapes:_
- `I-11.T5` Media placement (figures, tables, captions) · S-08 ✓: write figures and tables as `registry/markdown-conventions.md` says; done when `tools/build/build.sh` places this file's figures with no placeholder or size warning.
- `I-11.T6` Lint pass and human voice read

### I-11.T1 — Critical and factual fixes
- **Status:** done (2026-11-24; F-24 Ming Jiayuguan 1372, M7 Wall reply, and S-21 natural-history limits applied) · **Depends:** S-06 ✓, `I-11.T3` (W2: applied in the re-voice pass)
- **Do:**
  - **Facts (S-06 ✓, `registry/facts.md`):**
    - The Ming Jiayuguan pass dates to 1372 (State Party report and World Bank). Yule’s Wall wording describes his own day; what stood at the exact pass site in the 1270s remains uncertain (F-24, S-14).
  - Still-open rows use their hedge. When a library check settles one, update `registry/facts.md` first, then the chapter.
- **Done when:** every item under *Factual / fidelity* (and each *Critical* item not owned by `.T3` or a `HOT` task) is applied, or hedged as `registry/facts.md` says; each corrected Note cites the source key given there; a person has checked the changed sentences against the sheet.

### I-11.T3 — Re-voice to the S-01 standard
- **Status:** done (2026-11-24) · **Depends:** S-01 ✓, S-02 (lint), S-03 (flag wording) · **W4 order:** #23 (batch 6)
- **Current lint (2026-11-24):** 1,804 w · 3% verbatim · 1 quotes · 1 asides; 0 errors, 0 warnings. Measurements are automated; source, apparatus and human review remain separate.
- **Literary & storytelling pass (2026-11-24):** Sharpened Lop desert-crossing logistics and night-straggler scene with verified Yule epigraph quote (*"the sound of a variety of musical instruments, and still more commonly the sound of drums"*); tightened Sachiu sheep-feast and camphor-coffin funeral scenes, Camul/asbestos contrasts, and Sukchur/Jiayuguan/Campichu pacing with a narrator pause leading into Etzina (I-12). Human voice review remains open.
- **Earlier baseline:** 2,773 words · 46% verbatim · "You must know" 1 · "Anyway" 4 · formula hinges 4 · archaisms 7 · Book first person 0 · asides 4
- **Do:**
  - Retell to ≤ 15% verbatim. Worst blocks: :27 (74%), :37 (79%).
  - Flag Ramusio-only passages (inline tag + "◇ Ramusio-only" Note) at :15, :19, :37, plus any listed under *Dispute handling* above.
  - Asides over 80 words: :17 (108), :25 (87). Trim; move traveller/scholar lists to Notes.
  - Cut the closing recap :43 (137 words) to ≤ 1 forward sentence.
  - Remove "So/Thus …" restatement paragraphs :43; merge any identification content into Notes.
  - Zero archaisms, Book first person and "You must know" outside marked quotes; "Anyway" ≤ 1; formula hinges ≤ 3; quotes ≤ 2 per scene.
  - Resolve every item under *Voice and prose* and *Length and structure* above, and fold in this file's T1/T2 items (W2 facts, W3 flags) in the same pass.
  - Re-measure length after the re-voice (pilot dropped 40%); apply a cut plan only if still over 3,200; floor 1,800.
  - **Naming (S-04 ✓):** Use the book form (`gazetteer.csv` `book_name`) throughout; give each place one gloss on first mention (book form + modern form, e.g. *Cascar (Kashgar)*); no bare modern or alternate forms outside quotations. Chapter-specific conflicts are listed under *Naming and gazetteer* above. Now: bare variants: Charklik → Lop ×1, Shachau → Sachiu ×1, Jiuquan → Sukchur ×1; unglossed first mentions: Samarcan, Cotan, Pein, Desert of Lop, Etzina, Caracoron. `python3 tools/lint.py -v vol-1/ch-11-lop-tangut.md` lists them as `name_policy` warnings; the rule becomes an error once every chapter has had its pass.
  - **People (S-05 ✓):** Same rule for people (`plans/registry/characters.yaml`): the book form throughout (Yule's form where Polo names the person, e.g. *Cublay*, *Alaü*, *Argon*; the modern form where he does not, e.g. *Chabi*, *Bolad*), glossed once on first mention (*Cublay (Kublai)*); no bare variant outside quotations. Now: bare variants: Kublai → Cublay ×1, Mangu → Mongou ×1, Möngke → Mongou ×2; unglossed first mentions: none. The lint lists them as `name_policy` warnings marked (S-05).
- **Done when:** lint green (S-02) + human voice read against II-2 (`VOICE-GUIDE.md` v2)

### I-11.T2 — Ramusio flags and labels to the S-03 convention
- **Status:** done (2026-11-24; Notes [6], [8], [12], [14], [19], [24] labelled `Ramusio-only.` / `Ramusio-only in part.`) · **Depends:** S-03 ✓, `I-11.T3` (the flags are written during the re-voice pass)
- **Now:** 4 Ramusio-only passage(s) reproduced from the first draft (`tools/local/ramusio-manifest.json`; Yule brackets). The manifest catches only near-verbatim passages, so read the covered Yule range for brackets the re-voice has paraphrased.
- **Do:**
  - Every Ramusio-only (or Pipino-, Jacopo-, Zelada-only) passage gets a 3–6-word inline flag naming its source, one flag per contiguous passage; a wholly Ramusian paragraph opens by saying so.
  - Its Note carries the label "Ramusio-only." (or the matching name) straight after the lead marker. The label is provenance and sits beside a reliability marker; ◇ is not used for it.
- **Done when:** `python3 tools/lint.py -v vol-1/ch-11-lop-tangut.md` shows no `ramusio` errors, and the flag count matches the passages found.

### I-11.T4 — Notes and apparatus to the S-03 convention
- **Status:** done (2026-11-24; 31 Notes, 0 ★, lint green) · **Depends:** S-03 ✓, `APP.T2` (★ sweep), `I-11.T3` (re-voice renumbers Notes)
- **Now:** 31 Notes · 0 ★ · 0 without a lead marker
- **Do:**
  - Run `python3 tools/lint.py -v vol-1/ch-11-lop-tangut.md` and clear the `markers`, `tags` and `citations` errors; order markers per *Apparatus conventions* (one citation per anchor, ≤ 4 marker clauses per Note, `~` with a space).
  - Any chapter-specific Notes fixes from *Notes and apparatus* in the backlog above (orphans, swaps, renumbering) belong here too.
  - **S-26 ✓ (2026-11-16):** The citation audit covers original Note(s) [17]; preserve the checked locators, scope and corrections from [the locator registry](../../../../../research/registry/locators.md) when rewriting or renumbering. These findings do not complete the wider Notes task.
- **Done when:** the lint shows no `markers`, `tags` or `citations` errors for this file, and a person has read the Notes.

### I-11.T5 — Media placement (figures, tables, captions)
- **Status:** done (2026-11-24; Map A6, hero plate `#fig-i-11-lop-spirits`, and D (I-11) comparison table placed and proofed) · **Depends:** S-08 ✓, `I-11.T3` (re-voice establishes final anchors) · **W4 order:** with T5 batch
- **Do:**
  - **D (I-11) Geographic text vs Ramusio:** Create comparison table showing geographic descriptions in the Book versus Ramusio's version. This is part of the cross-chapter comparison for I-7/I-9/I-11. Structure per TBL.T1: pipe table, header row, `|---|---|` separator, no caption line, `booktabs` style, small type. Include a verdict column with markers (✓, ~, ✗, ◇, ?) where appropriate.
  - **Table structure suggestion for I-11 portion:**
    - Columns: Location/Region, Book description, Ramusio description, Match/Discrepancy, Verdict
    - Rows: Geographic features specific to I-11 (Lop, Tangut, desert regions, etc.)
    - Verdict column: reliability/accuracy assessment
  - **Note:** This table is part of a three-chapter comparison. Coordinate with I-07 and I-09 to ensure consistent structure and coverage.
  - **S-16 handoff:** S16-E4/E13/E14: Mogao context, pilgrim parallels and Khara-Khoto without asserting direct transmission or Polo's cave visit. Do not treat shared subject matter as proof of Polo's presence.
  - Anchor the table at the beginning of the geographic description section.
  - Write the table in Markdown pipe format as specified in `registry/markdown-conventions.md`.
- **Done when:** `tools/build/build.sh` places the table without errors, and the table adheres to TBL.T1 style guidelines. Coordinate with I-07.T5 and I-09.T5 for consistency.

### I-11.T6 — Lint green and human read
- **Status:** done (2026-11-24; E0 · W0) · **Depends:** every other task in this file · S-02 ✓
- **Baseline (2026-10-22, `plans/status/lint-baseline.md`):** 30 errors · 2 warnings — failing: archaism, asides, budgets, ramusio, recaps, scaffolding, verbatim, you_must_know; warnings: ramusio, sentence
- **Do:** from `book/`, run `python3 tools/lint.py -v vol-1/ch-11-lop-tangut.md`; fix every error; take the warnings into the human read.
- **Done when:** the lint exits 0 for this file, its warnings have been reviewed, and a human has read it for voice against II-2.


## S-16 handoff — T1 / T4

- **Status:** done (2026-11-24; S16-E4/E13/E14 applied in body and Notes [7], [10]). See [S-16 closeout](../../../../../research/investigations/results/S-16-closeout.md); choose within the chapter enrichment and aside budgets.

## S-21 source handoff

S-21 closed 2026-11-13 ([closure](../../../../../research/investigations/results/S-21-closure.md)). Apply in this file's chapter tasks: H11 (Lop voices: reported), H14 (rhubarb, asbestos at commodity level; L7).

## R-1 source handoff (2026-11-17)

From the [R-1 intake](../../../../../research/investigations/results/R-1-intake.md) (12 checks, 11 hits). Note [17]: if expanded, state Wood's Great Wall position accurately: the 13th-century form is uncertain and the brick-facing later, but earthen walls survived and would have been visible (ch. 11). Keep the de Rachewiltz reply attributed only in general terms until his article is read. Inputs to `.T4`, not completed edits.
