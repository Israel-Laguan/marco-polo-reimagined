# I-06 — Tauris, Persia of the Three Kings, and the Eight Kingdoms

**File:** `vol-1/ch-06-tauris-persia.md` · **Status:** completed (2026-11-24) · **Kind:** narrative

| Narrative words | Verbatim Yule | Tag | Citations | Over length? |
|---|---|---|---|---|
| 1,826 | 2% | — (n/a in Vol. I) | ok [1–27] | no |

**W4 voice pass (2026-11-23).** 1,816 words, 1% Yule overlap, zero errors and warnings. Notes 17–19 give the F-54 status, proposed copying error and Yule’s calculation.

## Backlog (from critique; not yet tasks)

Each item cites its critique ID (`vol-1.md` C1/M3/m4/nit) and `file:line`. It holds facts only; no fix is decided here unless the critique gave a concrete one.

**Status note:** scorecard "Good dispute work"; ch-06:13 and :39 are cited as models of flagging bracketed (Ramusian) text.

### Critical
- Transcription share 58%. Worst block: the Magi and fire tale. Fix: re-voice in the ch-01 manner, one or two short quoted lines per marvel; target ≤25%. W4 order: 5th in Vol. I (after I-5). — vol-1 C3 · ch-06:23–27

### Factual / fidelity
- "Istanit… half-legible through manuscript wear" in the body, but Note [12] gives the real reason (copyist *sf/st* confusion). Fix: align them. — vol-1 nit 3 · ch-06:33, :71
- Note [13] arithmetic: "livre tournois ≈ £1… → horse ~£193" (200 × £1 ≠ £193). Fix: cite Yule's £193 directly (Y:16596). — vol-1 nit 5 · ch-06:73

### Dispute handling and Ramusio flags
— none found

### Voice and prose
- Opener: "The Book…" then "Marco Polo starts by narrating…" (SB). Fix: rotate openers. — vol-1 M6 · ch-06:9
- "Anyway" ×2 (2 "Anyway, next he…"); other hinges 5; book-voice tags 5–7. Lint budget ≤1. — vol-1 M6 · ch-06:15, :31
- Stock frames: "— A quick note on…" (:15); "Thus Chapter I-6 holds…" (:43) reads as help-desk meta. — vol-1 M6 · ch-06:15, :43
- Pet phrases: "factor's" (:11, :43), "shrug" (:43). — vol-1 M6 · ch-06:11, :43
- Long dash-aside: 127 words. Fix: ~60–80 words, one key fact + Note cross-ref. — vol-1 M11 · ch-06:31
- Commentary paragraph embedded in narrative: a Rashid al-Din panegyric inside the Tauris paragraph (Yule's notes moved into narrative). Fix: move name lists to Notes, keep one key fact. — vol-1 M11 · ch-06:11

### Notes and apparatus
- Note [4] repeats [1]. Fix: merge or give it content. — vol-1 m7 · ch-06:49, :55
- "Gazetteer: *visited*" production tags in Notes (and "gazetteer marks Tauris as visited" in body :15). Fix: keep the reliability idea in plain words. — vol-1 m6 · ch-06:49, :79

### Naming and gazetteer
- Chapter form **Yasdi** vs gazetteer **Yazd**. — vol-1 M8 · ch-06
- **Resolved at policy level by S-04 (2026-10-22):** `gazetteer.csv` v2 uses Yule forms and has the missing rows; this file's names are applied in `I-06.T3`.

### Length and structure
- Chapter-closing recap. Fix: one forward-looking sentence, cut the inventory. — vol-1 m9 · ch-06:43

## Media hooks
- **Hero plate:** I-6 Marco questions the townsfolk at the Magi tombs of Saba — GEN, Ilkhanid (JT), L. Must get right: Ilkhanid brick domed tomb towers; Persian dress; puzzled townsmen. Caption: local tradition. Anchor ch-06:21.
- **Secondary plates:** none in `illustration-plan.md`. Critique-only: Fire falls into the well (ch-06:25; legend, illuminated-manuscript style); The Tabriz gem bazaar (ch-06:11; Ilkhanid Tabriz c. 1270s, Genoese merchants in the crowd).
- **Maps:** A4 Outbound: Ayas to Hormos (via-Tauris variant line, dashed).
- **Timelines / diagrams / tables:** D (I-6) Eight kingdoms of Persia: book name → identification → confidence (Yule's).
- **Characters appearing:** Marco Polo, the Three Magi (Jaspar, Melchior, Balthasar; legend), Hulagu (passing); the Ilkhan (unnamed)

### Period sources (gap-source ledger, 2026-11-13)
- Persian court and town c. 1280–1300: BSB Cod.arab. 464 (Qazwini, 1280; open IIIF, images not yet viewed); BnF Suppl. persan 205 (Juvaini, 8 Dec 1290, frontispiece ff. 1v–2, Gallica `btv1b84149955`); Morgan M.500 (1297–1300; **avoid** the restored folios listed in the register). Takht-i Sulayman: Naumann 1976 (free PDF, `naumann1976takht`).
- Register: `registry/visual-references.md § Gap-source ledger`.

## Gated by spikes
- S-01 Voice standard
- S-02 Acceptance lint and thresholds
- S-03 Apparatus conventions (Notes format)
- S-04 Gazetteer authority (Yasdi; A4)
- S-05 Character registry (Marco in hero plate)
- S-06 Fact verification sheet (nit 3 Istanit, nit 5 £193)
- S-08 LaTeX build pipeline (D table, plate)
- S-09 Map and diagram pipeline (A4)
- S-10 ✓ Image generation pilot (GEN hero)

## Tasks
_Created after the gating spikes close. Expected shapes:_
- `I-06.T5` Media placement (figures, tables, captions) · S-08 ✓: write figures and tables as `registry/markdown-conventions.md` says; done when `tools/build/build.sh` places this file's figures with no placeholder or size warning.
- `I-06.T6` Lint pass and human voice read

### I-06.T1 — Critical and factual fixes
- **Status:** done (2026-11-24; nit 3 and nit 5 applied in body and Notes [18]–[19]) · **Depends:** S-06 ✓, `I-06.T3` (W2: applied in the re-voice pass)
- **Do:**
  - **Facts (S-06 ✓, `registry/facts.md`):**
    - No claim here needed a verdict: each *Factual / fidelity* item cites its Yule line, so apply it as the backlog gives it.
  - Still-open rows use their hedge. When a library check settles one, update `registry/facts.md` first, then the chapter.
- **Done when:** every item under *Factual / fidelity* (and each *Critical* item not owned by `.T3` or a `HOT` task) is applied, or hedged as `registry/facts.md` says; each corrected Note cites the source key given there; a person has checked the changed sentences against the sheet.

### I-06.T3 — Re-voice to the S-01 standard
- **Status:** done (2026-11-24) · **Depends:** S-01 ✓, S-02 (lint), S-03 (flag wording) · **W4 order:** #19 (batch 5)
- **Current lint (2026-11-24):** 1,826 w · 2% verbatim · 0 quotes · 1 asides; 0 errors, 0 warnings. Measurements are automated; source, apparatus and human review remain separate. Literary pass sharpened Tauris gem-bazaar atmosphere, Magi fire-temple storytelling, horse-drive logistics, replaced the chapter-closing inventory recap (m9) on the Yasdi plain, and verified the outro into I-07.
- **Earlier baseline:** 2,702 words · 58% verbatim · "You must know" 1 · "Anyway" 2 · formula hinges 3 · archaisms 5 · Book first person 2 · asides 2
- **Do:**
  - Retell to ≤ 15% verbatim. Worst blocks: :23 (100%), :25 (100%), :27 (100%), :35 (74%), :37 (82%), :41 (96%).
  - Asides over 80 words: :31 (132). Trim; move traveller/scholar lists to Notes.
  - Cut any closing recap to ≤ 1 forward sentence.
  - Remove "So/Thus …" restatement paragraphs :43; merge any identification content into Notes.
  - Zero archaisms, Book first person and "You must know" outside marked quotes; "Anyway" ≤ 1; formula hinges ≤ 3; quotes ≤ 2 per scene.
  - Resolve every item under *Voice and prose* and *Length and structure* above, and fold in this file's T1/T2 items (W2 facts, W3 flags) in the same pass.
  - Re-measure length after the re-voice (pilot dropped 40%); apply a cut plan only if still over 3,200; floor 1,800.
  - **Naming (S-04 ✓):** Use the book form (`gazetteer.csv` `book_name`) throughout; give each place one gloss on first mention (book form + modern form, e.g. *Cascar (Kashgar)*); no bare modern or alternate forms outside quotations. Chapter-specific conflicts are listed under *Naming and gazetteer* above. Now: bare variants: Tabriz → Tauris ×5, Hormuz → Hormos ×2, Laias → Ayas ×1, Baghdad → Baudas ×1, Kish → Kisi ×1, Sava → Saba ×1, Yazd → Yasdi ×1, Dry Tree → Arbre Sec ×1 (+2 more); unglossed first mentions: Baudas, Kisi. `python3 tools/lint.py -v vol-1/ch-06-tauris-persia.md` lists them as `name_policy` warnings; the rule becomes an error once every chapter has had its pass.
  - **People (S-05 ✓):** Same rule for people (`plans/registry/characters.yaml`): the book form throughout (Yule's form where Polo names the person, e.g. *Cublay*, *Alaü*, *Argon*; the modern form where he does not, e.g. *Chabi*, *Bolad*), glossed once on first mention (*Cublay (Kublai)*); no bare variant outside quotations. Now: bare variants: Hulagu → Alaü ×1; unglossed first mentions: none. The lint lists them as `name_policy` warnings marked (S-05).
- **Done when:** lint green (S-02) + human voice read against II-2 (`VOICE-GUIDE.md` v2)

### I-06.T2 — Ramusio flags and labels to the S-03 convention
- **Status:** done (2026-11-24; Note [27] labelled `Ramusio-only.`, Notes [6] and [24] document shared V/Zelada/Ramusio) · **Depends:** S-03 ✓, `I-06.T3` (the flags are written during the re-voice pass)
- **Now:** 2 Ramusio-only passage(s) reproduced from the first draft (`tools/local/ramusio-manifest.json`; Yule brackets). The manifest catches only near-verbatim passages, so read the covered Yule range for brackets the re-voice has paraphrased.
- **Do:**
  - Every Ramusio-only (or Pipino-, Jacopo-, Zelada-only) passage gets a 3–6-word inline flag naming its source, one flag per contiguous passage; a wholly Ramusian paragraph opens by saying so.
  - Its Note carries the label "Ramusio-only." (or the matching name) straight after the lead marker. The label is provenance and sits beside a reliability marker; ◇ is not used for it.
- **Done when:** `python3 tools/lint.py -v vol-1/ch-06-tauris-persia.md` shows no `ramusio` errors, and the flag count matches the passages found.

### I-06.T4 — Notes and apparatus to the S-03 convention
- **Status:** done (2026-11-24; 27 Notes, 0 ★, lint green) · **Depends:** S-03 ✓, `APP.T2` (★ sweep), `I-06.T3` (re-voice renumbers Notes)
- **Now:** 27 Notes · 0 ★ · 0 without a lead marker
- **Do:**
  - "Dispute" label in Note(s) [11]: none remain — removed or merged 2026-11-17 (`APP.T2`/`APP.T9`).
  - Run `python3 tools/lint.py -v vol-1/ch-06-tauris-persia.md` and clear the `markers`, `tags` and `citations` errors; order markers per *Apparatus conventions* (one citation per anchor, ≤ 4 marker clauses per Note, `~` with a space).
  - Any chapter-specific Notes fixes from *Notes and apparatus* in the backlog above (orphans, swaps, renumbering) belong here too.
- **Done when:** the lint shows no `markers`, `tags` or `citations` errors for this file, and a person has read the Notes.

### I-06.T5 — Media placement (figures, tables, captions)
- **Status:** done (2026-11-24; hero plate `#fig-i-6-saba-magi-tombs` and D (I-6) eight-kingdoms table placed and proofed) · **Depends:** S-08 ✓, `I-06.T3` (re-voice establishes final anchors) · **W4 order:** with T5 batch
- **Do:**
  - **D (I-6) Eight kingdoms of Persia:** Create reference table listing the eight kingdoms/regions of Persia as described in the Book. Structure per TBL.T1: pipe table, header row, `|---|---|` separator, no caption line, `booktabs` style, small type. Include a verdict column with markers (✓, ~, ✗, ◇, ?) where appropriate.
  - **Table structure suggestion:**
    - Columns: Book name, Modern identification, Geographic extent, Polo's description, Status (verified/unverified/reconstructed)
    - Rows: Each of the eight kingdoms/regions
    - Verdict column: reliability assessment
  - **S-16 handoff:** S16-E18 notes later Genoese trade in Tabriz is not proof of a 1270s consulate or Polo visit. Ensure any claims about Polo's presence are properly hedged.
  - Anchor the table at the beginning of the chapter where Persia is introduced.
  - Write the table in Markdown pipe format as specified in `registry/markdown-conventions.md`.
  - Verify identifications against gazetteer and historical sources.
- **Done when:** `tools/build/build.sh` places the table without errors, and the table adheres to TBL.T1 style guidelines.

### I-06.T6 — Lint green and human read
- **Status:** done (2026-11-24; E0 · W0) · **Depends:** every other task in this file · S-02 ✓
- **Baseline (2026-10-22, `plans/status/lint-baseline.md`):** 18 errors · 4 warnings — failing: archaism, asides, budgets, first_person, ramusio, scaffolding, verbatim, you_must_know; warnings: names, openers, sentence
- **Do:** from `book/`, run `python3 tools/lint.py -v vol-1/ch-06-tauris-persia.md`; fix every error; take the warnings into the human read.
- **Done when:** the lint exits 0 for this file, its warnings have been reviewed, and a human has read it for voice against II-2.


## S-16 handoff — T4

- **Status:** done (2026-11-24; S16-E18 applied in body and Note [2], leaving the date of Polo's visit open). See [S-16 closeout](../../../../../research/investigations/results/S-16-closeout.md); choose within the chapter enrichment and aside budgets.

## U-3 source handoff (2026-11-17)

From the [U-3 intake](../../../../../research/investigations/results/U-3-intake.md) (10 checks, 10 hits). F-54. Note [12] holds. Optional: in Polo's day Great and Little Lur were ruled by local atabegs whom the Ilkhans confirmed, deposed or executed (`spuler1987atabakan`). These are inputs to the chapter's `.T1`/`.T4`/`.T3` work, not completed edits.
