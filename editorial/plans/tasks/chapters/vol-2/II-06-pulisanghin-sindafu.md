# II-06 — West and Southwest: Pulisanghin to Sindafu

**File:** `vol-2/ch-06-pulisanghin-sindafu.md` · **Status:** v3 pass complete (2026-11-23) · **Kind:** narrative

> **Voice Guide v3 pass (2026-11-23):** Re-voiced dense western corridor catalogue stretches, split stacked paragraph-end anchors into claim-level anchors (`52` Notes, 2–3 sentences each), preserved `F-11`, `F-30`, `F-32`, `F-55`, and all four Ramusio witness flags, and fixed punctuation. Targeted lint passes (`1,913 w`, `1%` Yule overlap, `E0 W0`).

> **2026-11-17 source handoff:** Revisit the stele omission and F-32 without claiming a proven burial date, guaranteed invisibility or exhaustive scholarly consensus. See the [text and media handoff](../../../../../archive/editorial/status/critique-text-media-handoff-2026-11-17.md).

| Narrative words | Verbatim Yule | Tag | Citations | Over length? |
|---|---|---|---|---|
| 1,913 (pre-v3: 3,066) | 1% (pre-v3: 64%) | [V] | ok (52/52 Notes, single verdicts) | no |

## Backlog (from critique; not yet tasks)

Each item cites its critique ID (`vol-2.md` C1/M3/m4/nit) and `file:line`. It holds facts only; no fix is decided here unless the critique gave a concrete one. Severity prefix: **[C]** critical · **[M]** major · **[m]** minor · **[N]** nit.

### Critical
- **[C]** Near-transcription of Yule: 64%; example :23–25 (the Golden King story). Hinge-heaviest chapter in the volume: 14 hinges, "You must know" ×1. Keep Yule only as short marked quotations, one or two per scene. — vol-2 C2, §3 · ch-06:23–25

### Factual / fidelity
- **[N]** Note [3] says "Juju… ~30 miles west"; Zhuozhou lies south-west. — vol-2 N6 · ch-06:57

### Dispute handling and Ramusio flags
- — none found. (Scorecard: "Good stele and Acbalec handling". ch-06:29–31 and Note [8] correctly separate Cachanfu from Kenjanfu, and :33 makes the *silence* on the Nestorian stele its dispute hook; these are the reference for the M2 fix in II-F1/II-F2 and must survive the re-voice.)

### Voice and prose
- **[M]** Drafting instruction left in the prose: "flag it as such." Fix: delete, keep only the substance. — vol-2 M3 · ch-06:17; content plan W1.3
- **[M]** Recap padding: closes with "Here the chapter stops short of… For the present it has shown…". Fix: cut to at most one sentence or remove. — vol-2 M4 · ch-06:47
- **[M]** Aside-exit tic "Anyway, next he mentions X"; cap one per chapter, vary exits. Grep count of "Anyway" in file: 3. — vol-2 M4 · ch-06 (whole)

### Notes and apparatus
- **[M]** Notes leak tooling: "Gazetteer: *…*" status labels in Notes [3], [12], [14]. — vol-2 M3 · ch-06:57, :75, :79
- **[M]** Outline star legend in Notes: Note [14] uses ★★. Fix: convert to ✓/~/✗/◇/?. — vol-2 M7 · ch-06:79; content plan W5

### Naming and gazetteer
- **[M]** No modern gloss on first mention in the body for Caichu, Cachanfu, Cuncun, Acbalec Manzi, Kian-suy. Fix: one-word glosses in the body. — vol-2 M11 · ch-06 (first mentions)
- **[M]** Gazetteer `book_name` "Tainfu" differs from the chapter's "Taianfu" (front-02 follows the gazetteer). Fix: align gazetteer to the Yule form the chapter uses, others as aliases. — vol-2 M11
- **[M]** No gazetteer rows for Kenjanfu, Caichu, Caramoran, Cuncun (blocks map A10); Acbalec Manzi's front-02 row is in the wrong (Manzi corridor) table. — vol-2 M11, M2
- **Resolved at policy level by S-04 (2026-10-22):** `gazetteer.csv` v2 uses Yule forms and has the missing rows; this file's names are applied in `II-06.T3`.

### Length and structure
- W4 re-voice order: Vol. II batch position 6 of 14 after the II-2 pilot. — content plan W4

## Media hooks
- **Hero plate:** Caravan crossing the Pulisanghin bridge — GEN, Yuan landscape / *jiehua*, handscroll 3:1; must get right: Jin bridge, 11 arches, archaic lions (many of today's lions are Ming/Qing re-carvings; Jin-built 1189–92); caption: Polo says 24 arches — see `illustration-plan.md`. Anchor ch-06:13.
- **Secondary plates:** GEN Roofed bridge market, Sindafu (plan; anchor :43, morning stalls, the Kaan's *Comercque* toll-house). Critique §4 candidate: gallery road of Cuncun (:35; plank road over a Qinling gorge).
- **Maps:** A10 The west road (Cambaluc → Pulisanghin → Juju → (Acbaluc) → Taianfu → Pianfu → Caichu → Caramoran crossing → Cachanfu → Kenjanfu → Cuncun → Acbalec Manzi → Sindafu; critique §5 map 1).
- **Timelines / diagrams / tables:** — none assigned
- **Characters appearing:** Kublai (the Kaan), Prince Mangalai (Mangala), Prester John and the Golden King (legend), Marco Polo, Ahmad (mentioned)

## Gated by spikes
- S-01 Voice standard
- S-02 Acceptance lint and thresholds
- S-03 Apparatus conventions (★★, Gazetteer labels in Notes)
- S-04 Gazetteer authority and naming policy (glosses, Taianfu, missing rows)
- S-06 Fact verification sheet (Juju bearing)
- S-08 LaTeX build pipeline (plates, map)
- S-09 Map and diagram pipeline (A10)
- S-10 ✓ Image generation pilot (GEN hero and secondary)

## Tasks
_Created after the gating spikes close. Expected shapes:_
- `II-06.T5` Media placement (hero, secondary, A10) · **done (2026-11-23):** `maps/A10-west-road.svg` (`#fig-a10-west-road`) and hero plate `plates/II-6-pulisanghin-bridge.png` (`#fig-ii-6-pulisanghin-bridge`) placed and proofed with zero placeholder or size warnings.
- `II-06.T6` Lint pass and human voice read

### II-06.T1 — Critical and factual fixes
- **Status:** backlog · **Depends:** S-06 ✓, `II-06.T3` (W2: applied in the re-voice pass)
- **Do:**
  - **Facts (S-06 ✓, `registry/facts.md`):**
    - F-30: Note [3]: Juju lies south-west of Cambaluc, not west.
  - Still-open rows use their hedge. When a library check settles one, update `registry/facts.md` first, then the chapter.
- **Done when:** every item under *Factual / fidelity* (and each *Critical* item not owned by `.T3` or a `HOT` task) is applied, or hedged as `registry/facts.md` says; each corrected Note cites the source key given there; a person has checked the changed sentences against the sheet.

### II-06.T3 — Re-voice to the S-01 standard
- **Status:** v3 draft recorded; independent human voice review pending · **Depends:** S-01 ✓, S-02 (lint), S-03 (flag wording) · **W4 order:** #6 (batch 2)
- **Current lint (2026-11-24):** 1,958 w · 1% verbatim · 0 quotes · 2 asides; 0 errors, 0 warnings. Measurements are automated; source, apparatus and human review remain separate.
- **Literary pass (2026-11-24):** Removed repetitive "cleanly", "crisp", and "brisk" modifiers, fixed punctuation around the Sindafu toll-house reckoning, added a short narrator pause on Sindafu's covered bridge, and verified the II-06 -> II-07 transition. Human voice review remains open.
- **Earlier baseline:** 3,022 words · 64% verbatim · "You must know" 0 · "Anyway" 3 · formula hinges 8 · archaisms 6 · Book first person 0 · asides 2
- **Do:**
  - Retell to ≤ 15% verbatim. Worst blocks: :23 (74%), :31 (88%), :35 (74%), :37 (87%), :39 (87%), :43 (99%).
  - Flag Ramusio-only passages (inline tag + "◇ Ramusio-only" Note) at :27, plus any listed under *Dispute handling* above.
  - Asides over 80 words: :17 (203), :33 (99). Trim; move traveller/scholar lists to Notes.
  - Cut the closing recap :47 (92 words) to ≤ 1 forward sentence.
  - Zero archaisms, Book first person and "You must know" outside marked quotes; "Anyway" ≤ 1; formula hinges ≤ 3; quotes ≤ 2 per scene.
  - Resolve every item under *Voice and prose* and *Length and structure* above, and fold in this file's T1/T2 items (W2 facts, W3 flags) in the same pass.
  - Re-measure length after the re-voice (pilot dropped 40%); apply a cut plan only if still over 3,200; floor 1,800.
  - **Naming (S-04 ✓):** Use the book form (`gazetteer.csv` `book_name`) throughout; give each place one gloss on first mention (book form + modern form, e.g. *Cascar (Kashgar)*); no bare modern or alternate forms outside quotations. Chapter-specific conflicts are listed under *Naming and gazetteer* above. Now: bare variants: Lugou Bridge → Pulisanghin ×1, Qara Mören → Caramoran ×1, Hwang Ho → Caramoran ×1, Chengdu → Sindafu ×1; unglossed first mentions: Cuncun, Acbalec Manzi, Tebet, Caindu, Carajan. `python3 tools/lint.py -v vol-2/ch-06-pulisanghin-sindafu.md` lists them as `name_policy` warnings; the rule becomes an error once every chapter has had its pass.
  - **People (S-05 ✓):** Same rule for people (`plans/registry/characters.yaml`): the book form throughout (Yule's form where Polo names the person, e.g. *Cublay*, *Alaü*, *Argon*; the modern form where he does not, e.g. *Chabi*, *Bolad*), glossed once on first mention (*Cublay (Kublai)*); no bare variant outside quotations. Now: bare variants: Ahmad → Achmath ×1, Kublai → Cublay ×1, Mangala → Mangalai ×1; unglossed first mentions: none. The lint lists them as `name_policy` warnings marked (S-05).
- **Done when:** lint green (S-02) + human voice read against II-2 (`VOICE-GUIDE.md` v2)

### II-06.T2 — Ramusio flags and labels to the S-03 convention
- **Status:** backlog · **Depends:** S-03 ✓, `II-06.T3` (the flags are written during the re-voice pass)
- **Now:** 4 Ramusio-only passage(s) reproduced from the first draft (`tools/local/ramusio-manifest.json`; Yule brackets). The manifest catches only near-verbatim passages, so read the covered Yule range for brackets the re-voice has paraphrased.
- **Do:**
  - Every Ramusio-only (or Pipino-, Jacopo-, Zelada-only) passage gets a 3–6-word inline flag naming its source, one flag per contiguous passage; a wholly Ramusian paragraph opens by saying so.
  - Its Note carries the label "Ramusio-only." (or the matching name) straight after the lead marker. The label is provenance and sits beside a reliability marker; ◇ is not used for it.
- **Done when:** `python3 tools/lint.py -v vol-2/ch-06-pulisanghin-sindafu.md` shows no `ramusio` errors, and the flag count matches the passages found.

### II-06.T4 — Notes and apparatus to the S-03 convention
- **Status:** backlog · **Depends:** S-03 ✓, `APP.T2` (★ sweep), `II-06.T3` (re-voice renumbers Notes)
- **Now:** 14 Notes · 2 ★ · 0 without a lead marker · tag [V]
- **Do:**
  - Tag line `**[V]**` is already correct; confirm it against the chapter's evidence (V = seen, R = heard, M = both).
  - 2 ★ rating(s): handled by the `APP.T2` sweep; here, check that none remain and that merged "★ Dispute:" text reads as a proper clause.
  - Run `python3 tools/lint.py -v vol-2/ch-06-pulisanghin-sindafu.md` and clear the `markers`, `tags` and `citations` errors; order markers per *Apparatus conventions* (one citation per anchor, ≤ 4 marker clauses per Note, `~` with a space).
  - Any chapter-specific Notes fixes from *Notes and apparatus* in the backlog above (orphans, swaps, renumbering) belong here too.
- **Done when:** the lint shows no `markers`, `tags` or `citations` errors for this file, and a person has read the Notes.

### II-06.T6 — Lint green and human read
- **Status:** backlog · **Depends:** every other task in this file · S-02 ✓
- **Baseline (2026-10-22, `plans/status/lint-baseline.md`):** 22 errors · 3 warnings — failing: archaism, asides, budgets, markers, ramusio, recaps, scaffolding, verbatim; warnings: names, ramusio, sentence
- **Do:** from `book/`, run `python3 tools/lint.py -v vol-2/ch-06-pulisanghin-sindafu.md`; fix every error; take the warnings into the human read.
- **Done when:** the lint exits 0 for this file, its warnings have been reviewed, and a human has read it for voice against II-2.

## S-17 research handoff (2026-11-11)

S17-F4: Acbalec is a probable Hanzhong-area interpretation from prior Pelliot work, not a surveyed exact stop; Lugou bridge’s historical arch/lion count was not checked for this intake. [Source audit and unresolved questions](../../../../../research/investigations/results/S-17-intake.md). Choose within the 2–3 enrichment-item budget; this is a backlog handoff, not a completed manuscript edit.

## U-3 source handoff (2026-11-17)

From the [U-3 intake](../../../../../research/investigations/results/U-3-intake.md) (10 checks, 10 hits). **Applied 2026-11-17.** F-55. Note [6]: add Pelliot's Jiangzhou 絳州 to the site list, with his caveat that the distances fit no site (`[@pelliot1959notes, vol. 1, "Caiciu"]`); Kiai-chau is Marsden's, adopted by Wylie and Richthofen. Note [7]: "no Jin-history match" is Wylie's search of the Liao and Kin histories and Cordier's of Harlez (both via Yule). These are inputs to the chapter's `.T1`/`.T4`/`.T3` work, not completed edits.
