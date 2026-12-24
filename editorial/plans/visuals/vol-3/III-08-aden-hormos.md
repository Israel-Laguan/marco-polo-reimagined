# Visual Plan — Chapter III-8: Aden, Esher, Dufar, Calatu, Hormos Again

**Manuscript:** [ch-08-aden-hormos.md](../../../../manuscript/vol-3/ch-08-aden-hormos.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-8-hormos-windcatchers.png`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 0, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-8a` | Place | Aden natural volcanic crater harbour | `PHOTO` | `manuscript/assets/field-guide/III-8a-aden-natural-volcanic-crater.jpg` | `65%` (≥ 878 px) |
| [x] | `III-8b` | Animal/Flora | Dhofar frankincense tree (*Boswellia sacra*) & resin tears | `PHOTO` | `manuscript/assets/field-guide/III-8b-dhofar-frankincense-tree-boswellia.jpg` | `65%` (≥ 878 px) |
| [x] | `III-8c` | Custom/Scene | Sun-drying sardines on the southern Arabian shore | `GEN` | `manuscript/assets/plates/III-8c-sun-drying-sardines-on.png` | `68%` (≥ 918 px) |
| [x] | `III-8d` | Place | Archaeological ruins of medieval Qalhat (Calatu), Oman | `PHOTO` | `manuscript/assets/field-guide/III-8d-archaeological-ruins-of-medieval.jpg` | `65%` (≥ 878 px) |
| [x] | `III-8e` | Place | Surviving Persian Gulf wind-catchers (*bādgīr*) | `PHOTO` | `manuscript/assets/field-guide/III-8e-surviving-persian-gulf-wind.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-8a` — Aden natural volcanic crater harbour (`PHOTO`)
- **Anchor:** *"Down from the cool highlands of Abash lies Aden… tall ocean hulls from India ride deep"*
- **Target:** `manuscript/assets/field-guide/III-8a-aden-natural-volcanic-crater.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Aden’s crater harbour, Yemen (nn. 2–3, 7).

### `III-8b` — Dhofar frankincense tree (*Boswellia sacra*) & resin tears (`PHOTO`)
- **Anchor:** *"Trees scarcely taller than little European firs bleed pale fragrant sap wherever gatherers notch trunks"*
- **Target:** `manuscript/assets/field-guide/III-8b-dhofar-frankincense-tree-boswellia.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of *Boswellia sacra* in Dhofar, Oman showing notched bark and milky resin tears (nn. 13, 19–20).

### `III-8c` — Sun-drying sardines on the southern Arabian shore (`GEN`)
- **Anchor:** *"netters haul staggering shoals of tiny silvery fish up the shingle beach… sole fodder to horses, oxen, and camels"*
- **Target:** `manuscript/assets/plates/III-8c-sun-drying-sardines-on.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** No verified photo of sardines drying on an Omani/Yemeni beach found in V-2 deep research; routed to `GEN` (Baghdad school al-Wasiti idiom, 4:3, showing small silvery fish spread on shingle beach with pack camels/horses nearby; confirmed by Nearchus and Ibn Baṭṭūṭa, n. 18). Near-miss fallback if needed: `File:Dunst_Oman_scan0234_-_bei_der_Arbeit.jpg`.

### `III-8d` — Archaeological ruins of medieval Qalhat (Calatu), Oman (`PHOTO`)
- **Anchor:** *"Above Calatu's grain sacks rise strong stone ramparts—genuine thirteenth-century towers, kilns, and crowded quarters"*
- **Target:** `manuscript/assets/field-guide/III-8d-archaeological-ruins-of-medieval.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of UNESCO Ancient City of Qalhat, Oman (nn. 21, 25–26).

### `III-8e` — Surviving Persian Gulf wind-catchers (*bādgīr*) (`PHOTO`)
- **Anchor:** *"a hooded plaster chimney-scoop turned squarely into the sea breeze"*
- **Target:** `manuscript/assets/field-guide/III-8e-surviving-persian-gulf-wind.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the interior of the Dolat Abad wind-catcher at Yazd, inland, not Gulf-coast towers, and the caption says so (corrected 2026-12-24). **Caution:** Surviving towers post-date Polo; Old Hormuz stood on the Minab mainland before c. 1300 (nn. 30–31).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
