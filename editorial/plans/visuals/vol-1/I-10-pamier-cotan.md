# Visual Plan — Chapter I-10: Pamier, Cascar, Samarcand, Yarcan, Cotan: Roof of the World to Jade Country

**Manuscript:** [ch-10-pamier-cotan.md](../../../../manuscript/vol-1/ch-10-pamier-cotan.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `I-10-pamier-crossing.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-10a` | Place | High valley of the Wakhan Corridor and Pamir alpine lake | `PHOTO` | `manuscript/assets/field-guide/I-10a-high-valley-of-the.jpg` | `65%` (≥ 878 px) |
| [x] | `I-10b` | Animal/Flora | Marco Polo sheep (*Ovis ammon polii*) showing massive spiral horns | `PHOTO` | `manuscript/assets/field-guide/I-10b-marco-polo-sheep-ovis.jpg` | `65%` (≥ 878 px) |
| [x] | `I-10c` | Place | Oasis gardens and earthen lanes of Kashgar (Cascar) | `PHOTO` | `manuscript/assets/field-guide/I-10c-oasis-gardens-and-earthen.jpg` | `65%` (≥ 878 px) |
| [x] | `I-10d` | Ware/Artifact | Water-worn Hotan nephrite jade river cobbles ("jasper and chalcedony") | `ARTIFACT` | `manuscript/assets/public-domain/I-10d-water-worn-hotan-nephrite.jpg` | `65%` (≥ 878 px) |
| [x] | `I-10e` | Custom/Scene | Jade gatherers wading in snowmelt streams at Cotan / Pein | `GEN` | `manuscript/assets/plates/I-10e-jade-gatherers-wading-in.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `I-10a` — High valley of the Wakhan Corridor and Pamir alpine lake (`PHOTO`)
- **Anchor:** *"At the top of that climb sits Vocan (Wakhan) ... stream pours out of a high mountain lake"*
- **Target:** `manuscript/assets/field-guide/I-10a-high-valley-of-the.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Wakhan Corridor / Lake Zorkul or Karakul. **Caution:** The lake appears in TA and Ramusio; F mentions only river and plain (Note 4).

### `I-10b` — Marco Polo sheep (*Ovis ammon polii*) showing massive spiral horns (`PHOTO`)
- **Anchor:** *"Giant wild sheep roam these heights with horns 'good six palms' long"*
- **Target:** `manuscript/assets/field-guide/I-10b-marco-polo-sheep-ovis.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of *Ovis ammon polii*. **Caution:** Named *Ovis polii* by Blyth in 1841 after Polo; horn-cairn snow markers are Ramusio-only (Notes 5–6).

### `I-10c` — Oasis gardens and earthen lanes of Kashgar (Cascar) (`PHOTO`)
- **Anchor:** *"Cascar (Kashgar) greets the caravan with vineyards, cotton fields, walled gardens"*
- **Target:** `manuscript/assets/field-guide/I-10c-oasis-gardens-and-earthen.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows Kashgar’s old town across bare ground in 2017, not lanes and orchards, and the caption says so (corrected 2026-12-24).

### `I-10d` — Water-worn Hotan nephrite jade river cobbles ("jasper and chalcedony") (`ARTIFACT`)
- **Anchor:** *"Waders pull smooth stones from the streams—jasper and chalcedony in the Book’s words"*
- **Target:** `manuscript/assets/public-domain/I-10d-water-worn-hotan-nephrite.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a modern carved pendant of Hotan jade, not river cobbles, and the caption says so (Note 24; corrected 2026-12-24).

### `I-10e` — Jade gatherers wading in snowmelt streams at Cotan / Pein (`GEN`)
- **Anchor:** *"men standing knee-deep in snowmelt water at dawn, feeling with bare toes for smooth, heavy cobbles"*
- **Target:** `manuscript/assets/plates/I-10e-jade-gatherers-wading-in.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Dunhuang / Uyghur Buddhist mural manner, 4:3; men in rolled-up oasis tunics wading in a braided glacial stream, broker sorting cobbles on the bank. **Caution:** Exact site of Pein is disputed (Uzun-tatïr vs Keriya; Note 24).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
