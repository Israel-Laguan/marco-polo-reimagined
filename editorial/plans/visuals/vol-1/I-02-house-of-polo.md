# Visual Plan — Chapter I-2: The House of Polo and the Elder Voyage

**Manuscript:** [ch-02-house-of-polo.md](../../../../manuscript/vol-1/ch-02-house-of-polo.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A3-elder-voyage.svg`, `I-02-alt_omont1907-pl3-fol2v-mono.jpg`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-2a` | Place | Sudak (Soldaia) bay and Crimean headland | `PHOTO` | `manuscript/assets/field-guide/I-2a-sudak-soldaia-bay-and.jpg` | `65%` (≥ 878 px) |
| [x] | `I-2b` | Place | Pre-Mongol brick architecture of Bukhara (Kalyan Minaret / Samani Mausoleum) | `PHOTO` | `manuscript/assets/field-guide/I-2b-pre-mongol-brick-architecture.jpg` | `65%` (≥ 878 px) |
| [x] | `I-2c` | Ware/Artifact | Medieval cabochon-cut rubies, sapphires, and pearls | `ARTIFACT` | `manuscript/assets/public-domain/I-2c-medieval-cabochon-cut-rubies.jpg` | `65%` (≥ 878 px) |
| [x] | `I-2d` | Ware/Artifact | Yuan-era iron *paiza* (safe-conduct tablet) with silver ’Phags-pa script | `ARTIFACT` | `manuscript/assets/public-domain/I-2d-yuan-era-iron-paiza.jpg` | `65%` (≥ 878 px) |
| [x] | `I-2e` | Place | Crusader harbour and vaulted Hospitaller halls of Acre (Akko) | `PHOTO` | `manuscript/assets/field-guide/I-2e-crusader-harbour-and-vaulted.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-2a` — Sudak (Soldaia) bay and Crimean headland (`PHOTO`)
- **Anchor:** *"sailed across the Greater Sea to their family foothold at Soldaia (Sudak)"*
- **Target:** `manuscript/assets/field-guide/I-2a-sudak-soldaia-bay-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Sudak bay and cliffs. **Caution:** Surviving Genoese stone fortress walls date mostly to the 14th–15th c., after the Polos’ c. 1260 crossing (Note 5).

### `I-2b` — Pre-Mongol brick architecture of Bukhara (Kalyan Minaret / Samani Mausoleum) (`PHOTO`)
- **Anchor:** *"rose the mud-brick walls and turquoise domes of Bocara (Bukhara)"*
- **Target:** `manuscript/assets/field-guide/I-2b-pre-mongol-brick-architecture.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Kalyan Minaret (1127) or Samani Mausoleum (10th c.), standing during the brothers’ stay. **Caution:** Avoid 16th-c. Shaybanid madrasas; 3-year stay is a Prologue rounding (Note 13).

### `I-2c` — Medieval cabochon-cut rubies, sapphires, and pearls (`ARTIFACT`)
- **Anchor:** *"Convert your silver into cut rubies, sapphires, and pearls ... fits inside a belt"*
- **Target:** `manuscript/assets/public-domain/I-2c-medieval-cabochon-cut-rubies.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a giant modern star ruby on display, not medieval stones, and the caption says so (corrected 2026-12-24). **Caution:** Period stones were polished cabochon, not modern faceted brilliant-cuts.

### `I-2d` — Yuan-era iron *paiza* (safe-conduct tablet) with silver ’Phags-pa script (`ARTIFACT`)
- **Anchor:** *"an inscribed Tablet of Gold, the imperial paiza"*
- **Target:** `manuscript/assets/public-domain/I-2d-yuan-era-iron-paiza.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Met Open Access CC0 (`Met 1993.256`, late 13th-c. iron *paiza* with silver inlay; S-22 cue C34). **Caution:** Surviving iron plaque, not the gold tablet Polo describes or his personal *paiza* (Note 19).

### `I-2e` — Crusader harbour and vaulted Hospitaller halls of Acre (Akko) (`PHOTO`)
- **Anchor:** *"took ship down the coast to Acre. They stepped ashore in April 1269"*
- **Target:** `manuscript/assets/field-guide/I-2e-crusader-harbour-and-vaulted.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Acre’s 12th–13th-c. Hospitaller Knights’ Halls. **Caution:** Outer sea-walls are mostly Ottoman; vaulted Hospitaller halls are genuine Crusader fabric.

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
