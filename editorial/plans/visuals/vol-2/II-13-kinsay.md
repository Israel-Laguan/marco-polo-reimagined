# Visual Plan — Chapter II-13: Kinsay: Capital of Manzi

**Manuscript:** [ch-13-kinsay.md](../../../../manuscript/vol-2/ch-13-kinsay.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-13-west-lake-barges.png`.
*Planned additions:* **5** (`PHOTO`: 1, `ARTIFACT`: 0, `PD-ART`: 2, `GEN`: 2)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-13a` | Custom/Scene | Fire alarm watchtower and night bridge-watch in Kinsay | `GEN` | `manuscript/assets/plates/II-13a-fire-alarm-watchtower-and.png` | `68%` (≥ 918 px) |
| [x] | `II-13b` | Place | Southern Song *West Lake* handscroll (*Xihu tu*, attrib. Li Song) | `PD-ART` | `manuscript/assets/public-domain/II-13b-southern-song-west-lake.jpg` | `65%` (≥ 878 px) |
| [x] | `II-13c` | Custom/Scene | Song-era urban market street and graded arched bridge (*Qingming shanghe tu* detail) | `PD-ART` | `manuscript/assets/public-domain/II-13c-song-era-urban-market.jpg` | `65%` (≥ 878 px) |
| [x] | `II-13d` | Ware/Artifact | Dried black peppercorns (*Piper nigrum*) — Kinsay’s daily 43-load spice trade | `PHOTO` | `manuscript/assets/field-guide/II-13d-dried-black-peppercorns-piper.jpg` | `65%` (≥ 878 px) |
| [x] | `II-13e` | Custom/Scene | Hemp-clad mourners burning paper horses, armour, and spirit money | `GEN` | `manuscript/assets/plates/II-13e-hemp-clad-mourners-burning.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-13a` — Fire alarm watchtower and night bridge-watch in Kinsay (`GEN`)
- **Anchor:** *"From a watchtower on a rise, a sentinel hammers a wooden board with a heavy mallet... householders drag iron-bound chests toward stone towers"*
- **Target:** `manuscript/assets/plates/II-13a-fire-alarm-watchtower-and.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Song–Yuan city-genre scroll (*Qingming shanghe tu* tradition, night ink-and-colour on silk), 4:3; watchtower, stone fire-storage tower, bridge guards (no Qing roofs/queues). **Caution:** Hourly signals and door-chalking are Ramusio-only; 12,000 bridges inflated (Notes 10–13).

### `II-13b` — Southern Song *West Lake* handscroll (*Xihu tu*, attrib. Li Song) (`PD-ART`)
- **Anchor:** *"Beyond the western walls gleams the West Lake... ringed with palaces and temples and cradling two islands"*
- **Target:** `manuscript/assets/public-domain/II-13b-southern-song-west-lake.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed image is a printed West Lake map of 1916 (Harvard Map Collection), not the Southern Song handscroll, and the caption says so (corrected 2026-12-24). **Caution:** 30-mile circuit overstates the ~6-mile lake; 100 wedding parties are Ramusio-only (Notes 7–8).

### `II-13c` — Song-era urban market street and graded arched bridge (*Qingming shanghe tu* detail) (`PD-ART`)
- **Anchor:** *"Ten colossal markets... Cunningly graded street approaches allow heavy horse-carts to roll smoothly over the top"*
- **Target:** `manuscript/assets/public-domain/II-13c-song-era-urban-market.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia PD-Art detail from Zhang Zeduan’s Northern Song *Qingming shanghe tu* (early 12th c.). **Caution:** Caption as Northern Song Kaifeng visual comparandum; 10-square market passage is Ramusio-only (Notes 3–4, 22, 29).

### `II-13d` — Dried black peppercorns (*Piper nigrum*) — Kinsay’s daily 43-load spice trade (`PHOTO`)
- **Anchor:** *"Kinsay alone absorbs forty-three loads of black pepper every single day"*
- **Target:** `manuscript/assets/field-guide/II-13d-dried-black-peppercorns-piper.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows dried black peppercorns (replaced 2026-12-24, so that it no longer repeats `III-6d`). **Caution:** Ramusio-only; ~10,000 lb/day likely reflects regional redistribution (Note 33).

### `II-13e` — Hemp-clad mourners burning paper horses, armour, and spirit money (`GEN`)
- **Anchor:** *"mourners dressed in coarse hemp follow the bier with music. They cast cut-out paper horses, armour, gold coins, and silk robes into the funeral fire"*
- **Target:** `manuscript/assets/plates/II-13e-hemp-clad-mourners-burning.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Song–Yuan city-genre scroll, 4:3; roadside funeral procession, mourners in pale hemp, burning paper effigies in brazier (Note 26).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
