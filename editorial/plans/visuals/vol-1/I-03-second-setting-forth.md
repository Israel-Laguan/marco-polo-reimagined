# Visual Plan — Chapter I-3: The Second Setting-Forth: Pope, Oil, and the Boy Marco

**Manuscript:** [ch-03-second-setting-forth.md](../../../../manuscript/vol-1/ch-03-second-setting-forth.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A4-acre-to-hormos.svg`, `I-3-presentation-at-kaiping.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-3a` | Place | Hanging oil lamps inside the Church of the Holy Sepulchre, Jerusalem | `PHOTO` | `manuscript/assets/field-guide/I-3a-hanging-oil-lamps-inside.jpg` | `65%` (≥ 878 px) |
| [x] | `I-3b` | Ware/Artifact | Medieval Levantine glass oil ampulla or rock-crystal vessel | `ARTIFACT` | `manuscript/assets/public-domain/I-3b-medieval-levantine-glass-oil.jpg` | `65%` (≥ 878 px) |
| [x] | `I-3c` | Custom/Scene | The two Dominican friars turn back at Layas under Templar escort | `GEN` | `manuscript/assets/plates/I-3c-the-two-dominican-friars.png` | `68%` (≥ 918 px) |
| [x] | `I-3d` | Ware/Artifact | Six-script Yuan imperial inscription (Cloud Platform, Juyong Pass) | `ARTIFACT` | `manuscript/assets/public-domain/I-3d-six-script-yuan-imperial.jpg` | `65%` (≥ 878 px) |
| [x] | `I-3e` | Place | Palazzo dei Papi (Papal Palace), Viterbo | `PHOTO` | `manuscript/assets/field-guide/I-3e-palazzo-dei-papi-papal.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-3a` — Hanging oil lamps inside the Church of the Holy Sepulchre, Jerusalem (`PHOTO`)
- **Anchor:** *"rode up to Jerusalem to draw oil from the lamp burning at the Holy Sepulchre"*
- **Target:** `manuscript/assets/field-guide/I-3a-hanging-oil-lamps-inside.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Rotunda / hanging oil lamps. **Caution:** Current marble Aedicule is an 1810 rebuilding; Crusader rotunda and pilgrim oil custom date to Polo’s era (Note 3).

### `I-3b` — Medieval Levantine glass oil ampulla or rock-crystal vessel (`ARTIFACT`)
- **Anchor:** *"small glass flask of oil"* / *"delicate crystal vessels as papal gifts"*
- **Target:** `manuscript/assets/public-domain/I-3b-medieval-levantine-glass-oil.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Met photo shows a Byzantine rock-crystal flask with a cross (10th–12th c.), not a glass ampulla, and the caption says so (corrected 2026-12-24).

### `I-3c` — The two Dominican friars turn back at Layas under Templar escort (`GEN`)
- **Anchor:** *"handed their papal credentials and crystal gifts over to the Polos, and hurried straight back aboard ship"*
- **Target:** `manuscript/assets/plates/I-3c-the-two-dominican-friars.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Crusader Acre school (Arsenal Bible, c. 1250s manner), 3:4; Dominican habits, Templar white mantle with red cross, Polos (Marco ~17, no paiza) on stone quay. **Caution:** Mamluk sack of Ayas was 1275; 1271 saw frontier alarms (Note 12).

### `I-3d` — Six-script Yuan imperial inscription (Cloud Platform, Juyong Pass) (`ARTIFACT`)
- **Anchor:** *"imperial decrees and stone gates spoke in ’Phags-pa Mongol, Uighur, Arabic, Persian, Chinese, and Tibetan"*
- **Target:** `manuscript/assets/public-domain/I-3d-six-script-yuan-imperial.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the six-script inscription on the east wall of the Cloud Platform (replaced 2026-12-24; the earlier photo showed a modern protection stone). **Caution:** Later Yuan (1342–45) comparandum; Prologue never names which four scripts Marco claimed to master (Notes 19–20).

### `I-3e` — Palazzo dei Papi (Papal Palace), Viterbo (`PHOTO`)
- **Anchor:** *"Behind locked doors at Viterbo, the cardinals were still stalling"*
- **Target:** `manuscript/assets/field-guide/I-3e-palazzo-dei-papi-papal.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Gothic loggia of Palazzo dei Papi, Viterbo (built 1266–67, exact site of the 1268–71 conclave; Note 5).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
