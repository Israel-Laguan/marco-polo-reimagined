# II-08 — Mien and Bangala: Elephants, Battle, Towers of Gold and Silver

**File:** `vol-2/ch-08-mien-bangala.md` · **Status:** v3 voice pass recorded; reader review pending · **Kind:** narrative

**W4 v3 (2026-11-23):** The voice pass and chapter apparatus edit are in the manuscript, with 30 sequential Notes. Targeted lint: 1,841 words, 2% Yule overlap, 0 errors, 0 warnings. The disputed battle date is Note 2, the distinct Yuan engagements are Notes 13–14, the tomb plating is Note 22 and the regular invasion is Note 24. See W4 for the source handoff.

| Narrative words | Verbatim Yule | Tag | Citations | Over length? |
|---|---|---|---|---|
| 2,909 | 77% | [R/M] (undefined) | ok (11/11); "Gazetteer:" tooling in [1] | no |

## Backlog (from critique; not yet tasks)

Each item cites its critique ID (`vol-2.md` C1/M3/m4/nit) and `file:line`. It holds facts only; no fix is decided here unless the critique gave a concrete one. Severity prefix: **[C]** critical · **[M]** major · **[m]** minor · **[N]** nit.

### Critical
- **[C]** Near-transcription of Yule: 77%; "Battle is near-verbatim Yule". Example :29 "Then might you see swashing blows dealt and taken from sword and mace… God might have thundered". The battle is named among the catalogue passages to turn "into modern storyteller summary". Scorecard: 9 hinges, "You must know" ×4. — vol-2 C2, §3 · ch-08:29

### Factual / fidelity
- **[m]** Unflagged marvel: "great woods abounding in elephants and unicorns" has no gloss. Fix: add "(rhinoceroses, as Polo himself later realises in Java)" or move it to a Note. — vol-2 m5 · ch-08:37

### Dispute handling and Ramusio flags
- — none found (scorecard: "good Yuan/Burmese synchronism")

### Voice and prose
- **[m]** Clunky: "The ponies of the Mongol host, pitched and tied among the trees when the elephant-towers unhorsed the charge, become in the telling the hinge…" is hard to parse, and the camel digression answers an outline error, not the text. Fix: "The hinge of the day is the Tartars' choice to dismount and fight as archers; the elephants broke under the arrows, not under any trick of camels." — vol-2 m6 · ch-08:33
- **[M]** Outline-beat list pasted as the closing paragraph ("what Book II.li–lv promised after Zardandan:"). Fix: one forward-looking sentence, or nothing. — vol-2 M3, M4 · ch-08:51; content plan W1.3
- **[M]** Aside-exit tic "Anyway, next he mentions X"; cap one per chapter, vary exits. Grep count of "Anyway" in file: 1. — vol-2 M4 · ch-08 (whole)

### Notes and apparatus
- **[M]** Note [1] leaks tooling ("Gazetteer: Mien *reported_only*"). — vol-2 M3 · ch-08:57
- **[m]** Tag [R/M] undefined (README and outline define only [V], [R], [M]). Fix: use [M] with a one-line gloss, or define compounds in front-01. — vol-2 m10 · ch-08:7

### Naming and gazetteer
- **[M]** No modern gloss on first mention for Vochan, Mien (never glossed as Burma), Bangala. Fix: e.g. "Mien (Burma)". — vol-2 M11 · ch-08 (first mentions)
- **[M]** No gazetteer row for Vochan (also named in ch-07); blocks map A11. — vol-2 M11
- **Resolved at policy level by S-04 (2026-10-22):** `gazetteer.csv` v2 uses Yule forms and has the missing rows; this file's names are applied in `II-08.T3`.

### Length and structure
- W4 re-voice order: Vol. II batch position 2 of 14 after the II-2 pilot. — content plan W4

## Media hooks
- **Hero plate:** Battle of Vochan: dismounted archers vs war elephants — GEN, **Pagan temple murals**, landscape 4:3; must get right: howdah castles breaking into the trees, dozens of elephants not 2,000; caption: numbers inflated — see `illustration-plan.md`. Anchor ch-08:25 (1277 Yongchang plain).
- **Secondary plates:** none in the plan's secondary list. Critique §4 candidates: Pagan towers (:41; gilded brick stupas with *hti* bell-canopies; plating "a finger thick" is rhetoric); gold-for-silver market on the long descent (:35).
- **Maps:** A11 South-west circuit (II-7 – II-9).
- **Timelines / diagrams / tables:** C9 Gold : silver ratio gradient (II-7 / II-8; Vochan descent 1:5); D table II-8 Mien battle numbers (2,000 vs about 800 elephants, 12,000 vs about 700 men, 1272 vs 1277).
- **Characters appearing:** Kublai (the Kaan), Nescradin (Nasruddin), Sentemur (Esen-Temür), the King of Mien (Narathihapade in the file; Narathihapate), Prince Singtur, Marco Polo

## Gated by spikes
- S-01 Voice standard
- S-02 Acceptance lint and thresholds
- S-03 Apparatus conventions (compound tag, Gazetteer label)
- S-04 Gazetteer authority and naming policy (glosses, Vochan row)
- S-06 Fact verification sheet (unicorn gloss)
- S-08 LaTeX build pipeline (plate, map, chart, D table)
- S-09 Map and diagram pipeline (A11, C9)
- S-10 ✓ Image generation pilot (GEN hero)

## Tasks
_Created after the gating spikes close. Expected shapes:_
- `II-08.T5` Media placement (hero, A11, C9, Mien table) · S-08 ✓: write figures and tables as `registry/markdown-conventions.md` says; done when `tools/build/build.sh` places this file's figures with no placeholder or size warning.
- `II-08.T6` Lint pass and human voice read

### II-08.T1 — Critical and factual fixes
- **Status:** backlog · **Depends:** S-06 ✓, `II-08.T3` (W2: applied in the re-voice pass)
- **Do:**
  - **Facts (S-06 ✓, `registry/facts.md`):**
    - No claim here needed a verdict: each *Factual / fidelity* item cites its Yule line, so apply it as the backlog gives it.
  - Still-open rows use their hedge. When a library check settles one, update `registry/facts.md` first, then the chapter.
- **Done when:** every item under *Factual / fidelity* (and each *Critical* item not owned by `.T3` or a `HOT` task) is applied, or hedged as `registry/facts.md` says; each corrected Note cites the source key given there; a person has checked the changed sentences against the sheet.

### II-08.T3 — Re-voice to the S-01 standard
- **Status:** v3 draft recorded; independent human voice review pending · **Depends:** S-01 ✓, S-02 (lint), S-03 (flag wording) · **W4 order:** #2 (batch 1)
- **Current lint (2026-11-24):** 1,837 w · 2% verbatim · 0 quotes · 2 asides; 0 errors, 0 warnings. Literary pass (2026-11-24): smoothed repetition in the downhill market opening ("Polo gives us..." / "Polo gives no name...") and verified II-07 -> II-08 -> II-09 transitions. Measurements are automated; source, apparatus and human review remain separate.
- **Earlier baseline:** 2,887 words · 77% verbatim · "You must know" 3 · "Anyway" 1 · formula hinges 5 · archaisms 9 · Book first person 0 · asides 1
- **Do:**
  - Retell to ≤ 15% verbatim. Worst blocks: :21 (99%), :29 (100%), :31 (97%), :35 (87%), :41 (87%), :43 (93%).
  - Flag Ramusio-only passages (inline tag + "◇ Ramusio-only" Note) at :41, plus any listed under *Dispute handling* above.
  - Cut the closing recap :51 (124 words) to ≤ 1 forward sentence.
  - Remove "So/Thus …" restatement paragraphs :17, :29, :33; merge any identification content into Notes.
  - Zero archaisms, Book first person and "You must know" outside marked quotes; "Anyway" ≤ 1; formula hinges ≤ 3; quotes ≤ 2 per scene.
  - Resolve every item under *Voice and prose* and *Length and structure* above, and fold in this file's T1/T2 items (W2 facts, W3 flags) in the same pass.
  - Re-measure length after the re-voice (pilot dropped 40%); apply a cut plan only if still over 3,200; floor 1,800.
  - **Naming (S-04 ✓):** Use the book form (`gazetteer.csv` `book_name`) throughout; give each place one gloss on first mention (book form + modern form, e.g. *Cascar (Kashgar)*); no bare modern or alternate forms outside quotations. Chapter-specific conflicts are listed under *Naming and gazetteer* above. Now: bare variants: Yunnan → Carajan ×2, Bengal → Bangala ×2, Pegu → Bangala ×1; unglossed first mentions: Carajan, Vochan, Zardandan, Mien, Caugigu, Anin, Coloman, Cuiju. `python3 tools/lint.py -v vol-2/ch-08-mien-bangala.md` lists them as `name_policy` warnings; the rule becomes an error once every chapter has had its pass.
  - **People (S-05 ✓):** Same rule for people (`plans/registry/characters.yaml`): the book form throughout (Yule's form where Polo names the person, e.g. *Cublay*, *Alaü*, *Argon*; the modern form where he does not, e.g. *Chabi*, *Bolad*), glossed once on first mention (*Cublay (Kublai)*); no bare variant outside quotations. Now: bare variants: Kublai → Cublay ×1; unglossed first mentions: Sentemur (Esen-Temür). The lint lists them as `name_policy` warnings marked (S-05).
- **Done when:** lint green (S-02) + human voice read against II-2 (`VOICE-GUIDE.md` v2)

### II-08.T2 — Ramusio flags and labels to the S-03 convention
- **Status:** backlog · **Depends:** S-03 ✓, `II-08.T3` (the flags are written during the re-voice pass)
- **Now:** 1 Ramusio-only passage(s) reproduced from the first draft (`tools/local/ramusio-manifest.json`; Yule brackets). The manifest catches only near-verbatim passages, so read the covered Yule range for brackets the re-voice has paraphrased.
- **Do:**
  - Every Ramusio-only (or Pipino-, Jacopo-, Zelada-only) passage gets a 3–6-word inline flag naming its source, one flag per contiguous passage; a wholly Ramusian paragraph opens by saying so.
  - Its Note carries the label "Ramusio-only." (or the matching name) straight after the lead marker. The label is provenance and sits beside a reliability marker; ◇ is not used for it.
- **Done when:** `python3 tools/lint.py -v vol-2/ch-08-mien-bangala.md` shows no `ramusio` errors, and the flag count matches the passages found.

### II-08.T4 — Notes and apparatus to the S-03 convention
- **Status:** backlog · **Depends:** S-03 ✓, `APP.T2` (★ sweep), `II-08.T3` (re-voice renumbers Notes)
- **Now:** 11 Notes · 0 ★ · 0 without a lead marker · tag [R/M]
- **Do:**
  - Replace tag `[R/M]` with `**[M]**` (compound tags are retired; if the lean matters, say it in one clause of Note [1]).
  - Run `python3 tools/lint.py -v vol-2/ch-08-mien-bangala.md` and clear the `markers`, `tags` and `citations` errors; order markers per *Apparatus conventions* (one citation per anchor, ≤ 4 marker clauses per Note, `~` with a space).
  - Any chapter-specific Notes fixes from *Notes and apparatus* in the backlog above (orphans, swaps, renumbering) belong here too.
- **Done when:** the lint shows no `markers`, `tags` or `citations` errors for this file, and a person has read the Notes.

- **S-19 comparison intake (2026-11-12):** Use `plans/registry/comparanda.md` for this chapter’s checked witness locations and open leads. In the relevant Notes, say what each cited witness reports and give an edition-specific locator; verify lead passages before use, and omit unsupported comparisons. A public-domain quotation must be checked against the scan and attributed to the translation; BLD.T10 is pending. Do not treat shared subject matter as proof of Polo’s presence.

### II-08.T5 — Media placement (figures, tables, captions)
- **Status:** done (2026-11-23; plate II-8 `#fig-ii-8-vochan-battle` placed and proofed) · **Depends:** S-08 ✓, `II-08.T3` (re-voice establishes final anchors) · **W4 order:** with T5 batch
- **Do:**
  - **D (II-8) Mien battle numbers:** Create comparison table for Mien battle numbers. Structure per TBL.T1: pipe table, header row, `|---|---|` separator, no caption line, `booktabs` style, small type. Include a verdict column with markers (✓, ~, ✗, ◇, ?) where appropriate.
  - **S-17 research limit:** The Vochan/Ngasaunggyan identification and Pagan chronology still need direct specialist and primary-source comparisons. Attribute battle details and numbers to their sources; do **not** infer a settled scholarly reconstruction from the supplied report.
  - **S-17 priority return:** *Yuan shi* j. 210 describes a third-month 1277 elephant engagement under Hudu and companions and a separate tenth-month expedition under Nasr al-Din. Yule II.LI–LII gives 1272, Nescradin, 2,000 elephants, 60,000 enemy horse and foot, and 12,000 Yuan horse. The chronicle's roughly 700 vs 40,000–50,000 and 800 elephants describe opposing sides in the earlier engagement. **Compare like with like and attribute all numbers.**
  - **Table structure suggestion:**
    - Columns: Source (Polo, *Yuan shi*, Yule, Other), Engagement/Date, Elephants, Horse, Foot, Total forces, Verdict
    - Rows: Each battle/engagement with numbers
    - Verdict column: reliability assessment
  - **Critical:** Their correspondence to Polo's narrative and the location remain scholarly questions. Burmese witnesses were not inspected. Do not treat unsupported numbers as settled.
  - Anchor the table where the Mien battle is described.
  - Write the table in Markdown pipe format as specified in `registry/markdown-conventions.md`.
- **Done when:** `tools/build/build.sh` places the table without errors, and the table adheres to TBL.T1 style guidelines with proper attribution.

### II-08.T6 — Lint green and human read
- **Status:** backlog · **Depends:** every other task in this file · S-02 ✓
- **Baseline (2026-10-22, `plans/status/lint-baseline.md`):** 20 errors · 5 warnings — failing: archaism, asides, budgets, ramusio, recaps, scaffolding, tags, verbatim, you_must_know; warnings: ramusio, recaps, sentence
- **Do:** from `book/`, run `python3 tools/lint.py -v vol-2/ch-08-mien-bangala.md`; fix every error; take the warnings into the human read.
- **Done when:** the lint exits 0 for this file, its warnings have been reviewed, and a human has read it for voice against II-2.

## S-17 research limit (2026-11-11)

The Vochan/Ngasaunggyan identification and Pagan chronology still need direct specialist and primary-source comparisons. Attribute battle details and numbers to their sources, and do not infer a settled scholarly reconstruction from the supplied report; see [S-17 intake](../../../../../research/investigations/results/S-17-intake.md) and the [follow-up prompt](../../../../../research/investigations/S-17-follow-up-prompt.md).

## S-17 priority return (2026-11-16)

[Checked intake](../../../../../research/investigations/results/S-17-priority-return-2026-11-16-intake.md): The *Yuan shi* j. 210 transcription describes a third-month 1277 elephant engagement under Hudu and companions and a separate tenth-month expedition under Nasr al-Din. Yule II.LI–LII gives 1272, Nescradin, 2,000 elephants, 60,000 enemy horse and foot, and 12,000 Yuan horse. The chronicle's roughly 700 versus 40,000–50,000 and 800 elephants describe opposing sides in the earlier engagement; compare like with like and attribute all numbers. Their correspondence to Polo's narrative and the location remain scholarly questions. Burmese witnesses were not inspected.
