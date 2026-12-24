# II-09 — Caugigu, Anin, Coloman, Cuiju — and Back

**File:** `vol-2/ch-09-caugigu-cuiju.md` · **Status:** v3 pass complete (2026-11-23) · **Kind:** narrative

> **Voice Guide v3 pass (2026-11-23):** Re-voiced southwest circuit scenes with sensory detail and expanded all 26 Notes to 2–3 readable single-verdict sentences while keeping Yule–Pelliot splits and epigraph fidelity intact; cleared the `1,800` word floor. Targeted lint passes (`1,821 w`, `2%` Yule overlap, `E0 W0`).

| Narrative words | Verbatim Yule | Tag | Citations | Over length? |
|---|---|---|---|---|
| 1,821 (pre-v3: 2,050) | 2% (pre-v3: 55%) | [R] | ok (26/26 Notes, single verdicts) | no |

## Backlog (from critique; not yet tasks)

Each item cites its critique ID (`vol-2.md` C1/M3/m4/nit) and `file:line`. It holds facts only; no fix is decided here unless the critique gave a concrete one. Severity prefix: **[C]** critical · **[M]** major · **[m]** minor · **[N]** nit.

### Critical
- **[C]** Near-transcription of Yule: 55%. Scorecard: 6 hinges, "You must know" ×3. Keep Yule only as short marked quotations, one or two per scene. — vol-2 C2, §3 · ch-09 (whole)

### Factual / fidelity
- **[N]** Epigraph wording drift: "seventy days" where Yule has "70 days" (and "which have been already particularly spoken of in our Book"). Fix: quote exactly or mark "(adapted)". — vol-2 N5 · ch-09:4

### Dispute handling and Ramusio flags
- — none found

### Voice and prose
- **[M]** Outline text pasted as the closing paragraph: "What Book II.lvi–lix promised after Bangala is done: mainland Southeast ethnography of the Laos–Guizhou orbit; natural fortresses; cloths; tigers; dogs; silk…", the outline beat list almost verbatim. Fix: one forward-looking sentence, or nothing. — vol-2 M3, M4 · ch-09:49; content plan W1.3
- **[M]** Mid-chapter "So/Thus [place]…" restatements re-list the previous paragraph. Fix: merge their identification content into the Notes. — vol-2 M4 · ch-09:15, :21, :29
- **[M]** Aside-exit tic "Anyway, next he mentions X"; cap one per chapter, vary exits. Grep count of "Anyway" in file: 1. — vol-2 M4 · ch-09 (whole)
- **[N]** Missing subject: "All these provinces that have been speaking of". Fix: "that the Book has been speaking of". — vol-2 N1 · ch-09:27

### Notes and apparatus
- **[M]** Outline star legend in Notes: Note [1] "★ / ★★". Fix: convert to ✓/~/✗/◇/?. — vol-2 M7 · ch-09:55
- **[M]** Note [1] leaks tooling ("Gazetteer: Caugigu, Anin, Coloman, Cuiju all *uncertain*"). — vol-2 M3 · ch-09:55

### Naming and gazetteer
- **[M]** No modern gloss on first mention for Caugigu, Anin, Coloman, Cuiju, Fungul, Cacanfu. — vol-2 M11 · ch-09 (first mentions)
- **[M]** Conflicting identification: gazetteer and front-02 say Caugigu = Tonkin; ch-09:15 and `map-caugigu.jpg` put it at Kiang Hung, on the Lao side. Resolve to one authority. — vol-2 M11 · ch-09:15; content plan W5
- **Resolved at policy level by S-04 (2026-10-22):** `gazetteer.csv` v2 uses Yule forms and has the missing rows; this file's names are applied in `II-09.T3`.

### Length and structure
- **[m]** Momentum: three 100–130-word interpretive paragraphs (:15, :21, :29) in a 2,050-word chapter retell the ethnography a second time; recaps total about 435 words. Fix: fold the IDs (Kiang Hung, Ho-nhi, Kolo-man) into Notes [3]–[6]. "The chapter can stay short." — vol-2 m14, §3 · ch-09:15, :21, :29
- W4 re-voice order: Vol. II batch position 10 of 14 after the II-2 pilot. — content plan W4

## Media hooks
- **Hero plate:** Two great dogs hold a tiger at bay on the Cuiju road — GEN, Dali kingdom scroll, landscape 4:3; must get right: a **tiger** (the Book says "lion") — see `illustration-plan.md`. Anchor ch-09:37.
- **Secondary plates:** none in the plan's secondary list. Critique §4 candidates: Coloman cave burials (:25; cliff-hung burials of south-west China; ethnic identification uncertain); Caugigu tattooing (:13; Tai/Shan tattoo traditions).
- **Maps:** A11 South-west circuit (reported: Bangala, Caugigu, Anin, Coloman, Cuiju/Fungul → Sindafu). Existing `map-caugigu.jpg` (Yule Itinerary No. V) suggested for ch-07/09 (critique §5); kept as small facsimile, superseded by A11.
- **Timelines / diagrams / tables:** — none assigned
- **Characters appearing:** Marco Polo, Rustichello (as scribe)

## Gated by spikes
- S-01 Voice standard
- S-02 Acceptance lint and thresholds
- S-03 Apparatus conventions (★, Gazetteer label)
- S-04 Gazetteer authority and naming policy (glosses, Caugigu conflict)
- S-06 Fact verification sheet (epigraph wording)
- S-08 LaTeX build pipeline (plate, map)
- S-09 Map and diagram pipeline (A11)
- S-10 ✓ Image generation pilot (GEN hero)

## Tasks
_Created after the gating spikes close. Expected shapes:_
- `II-09.T5` Media placement (hero, A11 / facsimile) · S-08 ✓: write figures and tables as `registry/markdown-conventions.md` says; done when `tools/build/build.sh` places this file's figures with no placeholder or size warning.
- `II-09.T6` Lint pass and human voice read

### II-09.T1 — Critical and factual fixes
- **Status:** complete · **Depends:** S-06 ✓, `II-09.T3` (W2: applied in the re-voice pass)
- **Do:**
  - **Facts (S-06 ✓, `registry/facts.md`):**
    - No claim here needed a verdict: each *Factual / fidelity* item cites its Yule line, so apply it as the backlog gives it.
  - Still-open rows use their hedge. When a library check settles one, update `registry/facts.md` first, then the chapter.
- **Done when:** every item under *Factual / fidelity* (and each *Critical* item not owned by `.T3` or a `HOT` task) is applied, or hedged as `registry/facts.md` says; each corrected Note cites the source key given there; a person has checked the changed sentences against the sheet.

### II-09.T3 — Re-voice to the S-01 standard
- **Status:** v3 draft recorded; independent human voice review pending · **Depends:** S-01 ✓, S-02 (lint), S-03 (flag wording) · **W4 order:** #10 (batch 3)
- **Current lint (2026-11-24):** 1,811 w · 4% verbatim · 0 quotes · 2 asides; 0 errors, 0 warnings. Literary pass (2026-11-24): removed invented/anachronistic props (e.g., chilli pods, tin broth bowls, cedar chests, tung oil jars, Shanxi cities) against `yule-ii-lvi-lix.txt`, trimmed adjective stacking, tightened the II-08 -> II-09 -> II-10 bridges, and expanded grounded commentary on overland freight, cliff burials, paper-money borders, and the 87-day/70-day return arc. Measurements are automated; source, apparatus and human review remain separate.
- **Earlier baseline:** 2,039 words · 55% verbatim · "You must know" 2 · "Anyway" 1 · formula hinges 5 · archaisms 4 · Book first person 0 · asides 1
- **Do:**
  - Retell to ≤ 15% verbatim. Worst blocks: :13 (95%), :17 (98%), :23 (94%), :27 (88%), :35 (100%), :37 (100%).
  - Asides over 80 words: :41 (138). Trim; move traveller/scholar lists to Notes.
  - Cut any closing recap to ≤ 1 forward sentence.
  - Remove "So/Thus …" restatement paragraphs :15, :21, :49; merge any identification content into Notes.
  - Zero archaisms, Book first person and "You must know" outside marked quotes; "Anyway" ≤ 1; formula hinges ≤ 3; quotes ≤ 2 per scene.
  - Resolve every item under *Voice and prose* and *Length and structure* above, and fold in this file's T1/T2 items (W2 facts, W3 flags) in the same pass.
  - Re-measure length after the re-voice (pilot dropped 40%); apply a cut plan only if still over 3,200; floor 1,800.
  - **Naming (S-04 ✓):** Use the book form (`gazetteer.csv` `book_name`) throughout; give each place one gloss on first mention (book form + modern form, e.g. *Cascar (Kashgar)*); no bare modern or alternate forms outside quotations. Chapter-specific conflicts are listed under *Naming and gazetteer* above. Now: bare variants: Guizhou → Cuiju ×4, Yunnan → Carajan ×2, Chengdu → Sindafu ×1, Burma → Mien ×1, Kiang Hung → Caugigu ×1, Tonkin → Caugigu ×1, Jiaozhi → Caugigu ×1, Lin-ngan → Anin ×1 (+3 more); unglossed first mentions: Cambaluc, Taianfu, Kenjanfu, Cuncun, Tebet, Caindu, Carajan, Zardandan, Mien, Caugigu, Anin, Cuiju, Fungul, Cacanfu. `python3 tools/lint.py -v vol-2/ch-09-caugigu-cuiju.md` lists them as `name_policy` warnings; the rule becomes an error once every chapter has had its pass.
  - **People (S-05 ✓):** Same rule for people (`plans/registry/characters.yaml`): the book form throughout (Yule's form where Polo names the person, e.g. *Cublay*, *Alaü*, *Argon*; the modern form where he does not, e.g. *Chabi*, *Bolad*), glossed once on first mention (*Cublay (Kublai)*); no bare variant outside quotations. Now: bare variants: none; unglossed first mentions: none. The lint lists them as `name_policy` warnings marked (S-05).
- **Done when:** lint green (S-02) + human voice read against II-2 (`VOICE-GUIDE.md` v2)

### II-09.T2 — Ramusio flags and labels to the S-03 convention
- **Status:** complete · **Depends:** S-03 ✓, `II-09.T3` (the flags are written during the re-voice pass)
- **Now:** 0 Ramusio-only passage(s) reproduced from the first draft (`tools/local/ramusio-manifest.json`; Yule brackets). The manifest catches only near-verbatim passages, so read the covered Yule range for brackets the re-voice has paraphrased.
- **Do:**
  - Every Ramusio-only (or Pipino-, Jacopo-, Zelada-only) passage gets a 3–6-word inline flag naming its source, one flag per contiguous passage; a wholly Ramusian paragraph opens by saying so.
  - Its Note carries the label "Ramusio-only." (or the matching name) straight after the lead marker. The label is provenance and sits beside a reliability marker; ◇ is not used for it.
- **Done when:** `python3 tools/lint.py -v vol-2/ch-09-caugigu-cuiju.md` shows no `ramusio` errors, and the flag count matches the passages found.

### II-09.T4 — Notes and apparatus to the S-03 convention
- **Status:** complete · **Depends:** S-03 ✓, `APP.T2` (★ sweep), `II-09.T3` (re-voice renumbers Notes)
- **Now:** 9 Notes · 3 ★ · 0 without a lead marker · tag [R]
- **Do:**
  - Tag line `**[R]**` is already correct; confirm it against the chapter's evidence (V = seen, R = heard, M = both).
  - 3 ★ rating(s): handled by the `APP.T2` sweep; here, check that none remain and that merged "★ Dispute:" text reads as a proper clause.
  - Run `python3 tools/lint.py -v vol-2/ch-09-caugigu-cuiju.md` and clear the `markers`, `tags` and `citations` errors; order markers per *Apparatus conventions* (one citation per anchor, ≤ 4 marker clauses per Note, `~` with a space).
  - Any chapter-specific Notes fixes from *Notes and apparatus* in the backlog above (orphans, swaps, renumbering) belong here too.
- **Done when:** the lint shows no `markers`, `tags` or `citations` errors for this file, and a person has read the Notes.

### II-09.T6 — Lint green and human read
- **Status:** complete · **Depends:** every other task in this file · S-02 ✓
- **Baseline (2026-10-22, `plans/status/lint-baseline.md`):** 13 errors · 4 warnings — failing: archaism, asides, budgets, markers, quote_verify, scaffolding, verbatim, you_must_know; warnings: names, recaps, sentence
- **Do:** from `book/`, run `python3 tools/lint.py -v vol-2/ch-09-caugigu-cuiju.md`; fix every error; take the warnings into the human read.
- **Done when:** the lint exits 0 for this file, its warnings have been reviewed, and a human has read it for voice against II-2.

## S-17 research handoff (2026-11-11)

S17-F4: preserve Yule versus Pelliot on Caugigu, Anin and Toloman; do not identify Cuiju conclusively with Guiyang or treat regional reference pins as exact sites. See the six-case table in S-17 intake. [Source audit and unresolved questions](../../../../../research/investigations/results/S-17-intake.md). Choose within the 2–3 enrichment-item budget; this is a backlog handoff, not a completed manuscript edit.

## S-21 source handoff

S-21 closed 2026-11-13 ([closure](../../../../../research/investigations/results/S-21-closure.md)). Apply in this file's chapter tasks: H4 (customs: state what the text alleges; no ethnic IDs).
