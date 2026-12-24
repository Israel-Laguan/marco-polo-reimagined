# Visual Plan — Chapter II-1: Cublay Kaan: Puissance, Nayan, and the Ordo of Victory

**Manuscript:** [ch-01-cublay-nayan.md](../../../../manuscript/vol-2/ch-01-cublay-nayan.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-1-nayan-elephant-tower.png`, `C5-paiza.svg`.
*Planned additions:* **5** (`PHOTO`: 0, `ARTIFACT`: 4, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-1a` | Ware/Artifact | Mongol lamellar armour and conical iron helmet (13th–14th c.) | `ARTIFACT` | `manuscript/assets/public-domain/II-1a-mongol-lamellar-armour-and.jpg` | `65%` (≥ 878 px) |
| [x] | `II-1b` | Ware/Artifact | Turco-Mongol *naqqāra* war kettle-drums | `ARTIFACT` | `manuscript/assets/public-domain/II-1b-turco-mongol-naqq-ra.jpg` | `65%` (≥ 878 px) |
| [x] | `II-1c` | Ware/Artifact | Mongol composite reflex bow (horn, sinew, and birch bark) | `ARTIFACT` | `manuscript/assets/public-domain/II-1c-mongol-composite-reflex-bow.jpg` | `65%` (≥ 878 px) |
| [x] | `II-1d` | Ware/Artifact | Yuan-era Ordos bronze East Syriac (Nestorian) cross | `ARTIFACT` | `manuscript/assets/public-domain/II-1d-yuan-era-ordos-bronze.jpg` | `65%` (≥ 878 px) |
| [x] | `II-1e` | Custom/Scene | Cublay incensing and kissing the Gospels at Easter | `GEN` | `manuscript/assets/plates/II-1e-cublay-incensing-and-kissing.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-1a` — Mongol lamellar armour and conical iron helmet (13th–14th c.) (`ARTIFACT`)
- **Anchor:** *"horsemen arrayed in boiled leather and overlapping iron plates"*
- **Target:** `manuscript/assets/public-domain/II-1a-mongol-lamellar-armour-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows an iron helmet in the National Museum of Mongolia, with no armour and no date in its source, and the caption says so (corrected 2026-12-24).

### `II-1b` — Turco-Mongol *naqqāra* war kettle-drums (`ARTIFACT`)
- **Anchor:** *"until the Great Kaan’s deep naqqāra kettle-drum thunders first"*
- **Target:** `manuscript/assets/public-domain/II-1b-turco-mongol-naqq-ra.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a modern Sikh *nagara* in northern India, not a medieval copper *naqqāra*, and the caption says so (corrected 2026-12-24). **Caution:** Authentic practice, though Rustichello frames the battle like an Arthurian tournament (Notes 15–16).

### `II-1c` — Mongol composite reflex bow (horn, sinew, and birch bark) (`ARTIFACT`)
- **Anchor:** *"archers draw short curved bows from the saddle"*
- **Target:** `manuscript/assets/public-domain/II-1c-mongol-composite-reflex-bow.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum CC0 photo (Met / British Museum / Inner Mongolia) of a traditional Mongol composite bow, showing the weapon that decided steppe battles.

### `II-1d` — Yuan-era Ordos bronze East Syriac (Nestorian) cross (`ARTIFACT`)
- **Anchor:** *"Nayan’s captured standard: stitched across its field gleams a Christian cross"*
- **Target:** `manuscript/assets/public-domain/II-1d-yuan-era-ordos-bronze.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum/Wikimedia photo (Met / British Museum / HKU) of Yuan Ordos bronze Nestorian crosses. **Caution:** *Yuan shi* mentions no cross banner; Nayan’s baptism is plausible but unconfirmed in Chinese annals (Note 20).

### `II-1e` — Cublay incensing and kissing the Gospels at Easter (`GEN`)
- **Anchor:** *"on Christian high festivals such as Easter... incenses its gilded binding, and presses his lips to the page"*
- **Target:** `manuscript/assets/plates/II-1e-cublay-incensing-and-kissing.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (YC; S-22 cues C1, C2), 4:3; Cublay c. 70s, Nestorian clerics, gilt Gospel book (no script, no Ming/Qing hall). **Caution:** Ramusio-only (1559) addition; echoes Rubruck on Möngke (Notes 28–29).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
