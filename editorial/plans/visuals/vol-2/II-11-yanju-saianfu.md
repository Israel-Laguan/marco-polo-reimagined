# Visual Plan — Chapter II-11: Yanju and Saianfu: Governorship Claim and the Mangonel Story

**Manuscript:** [ch-11-yanju-saianfu.md](../../../../manuscript/vol-2/ch-11-yanju-saianfu.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C14-trebuchet-comparison.svg`, `II-11-xiangyang-trebuchet-turned.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-11a` | Ware/Artifact | Latin tombstone of Caterina Vilioni (1342), Yangzhou (Yanju) | `ARTIFACT` | `manuscript/assets/public-domain/II-11a-latin-tombstone-of-caterina.jpg` | `65%` (≥ 878 px) |
| [x] | `II-11b` | Place | City walls and Han River waterfront of Xiangyang (Saianfu) | `PHOTO` | `manuscript/assets/field-guide/II-11b-city-walls-and-han.jpg` | `65%` (≥ 878 px) |
| [x] | `II-11c` | Place | Elevated Grand Canal stone embankment beside Lake Gaoyou (Cayu) | `PHOTO` | `manuscript/assets/field-guide/II-11c-elevated-grand-canal-stone.jpg` | `65%` (≥ 878 px) |
| [x] | `II-11d` | Place | The 1049 Northern Song Iron Pagoda (*Tieta*) of Kaifeng (Nanghin) | `PHOTO` | `manuscript/assets/field-guide/II-11d-the-1049-northern-song.jpg` | `65%` (≥ 878 px) |
| [x] | `II-11e` | Custom/Scene | Salt barges clearing customs at Yanju’s Lianghuai salt wharves | `GEN` | `manuscript/assets/plates/II-11e-salt-barges-clearing-customs.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-11a` — Latin tombstone of Caterina Vilioni (1342), Yangzhou (Yanju) (`ARTIFACT`)
- **Anchor:** *"Later fourteenth-century Latin gravestones uncovered in the city prove that other Italian merchants lived, traded, and died along these canals"*
- **Target:** `manuscript/assets/public-domain/II-11a-latin-tombstone-of-caterina.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC BY-SA photo of the 1342 Gothic-script Latin stele in Yangzhou Museum, cropped above the museum label. It replaced a scan from a modern book on 2026-12-24. **Caution:** Proves an Italian community a generation later, NOT Marco’s claimed governorship (Notes 10–15).

### `II-11b` — City walls and Han River waterfront of Xiangyang (Saianfu) (`PHOTO`)
- **Anchor:** *"Saianfu (Xiangyang) and its twin river fortress of Fancheng across the Han"*
- **Target:** `manuscript/assets/field-guide/II-11b-city-walls-and-han.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a heritage plaque on Xiangyang’s city wall, not the river or moat, and the caption says so (corrected 2026-12-24). **Caution:** Surviving walls are mostly Ming/Qing on the Song–Yuan footprint; siege ended March 1273 before Polos arrived (Notes 21, 29–31).

### `II-11c` — Elevated Grand Canal stone embankment beside Lake Gaoyou (Cayu) (`PHOTO`)
- **Anchor:** *"narrow stone-paved causeway rising high above endless water... green paddies lie sunken far below"*
- **Target:** `manuscript/assets/field-guide/II-11c-elevated-grand-canal-stone.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the old stone embankment at the Pingjin Weir site, Gaoyou, Jiangsu (Note 3; replaced 2026-12-24). **Caution:** The surviving stonework is later than Polo.

### `II-11d` — The 1049 Northern Song Iron Pagoda (*Tieta*) of Kaifeng (Nanghin) (`PHOTO`)
- **Anchor:** *"First comes Nanghin (Kaifeng)... its name preserves the historic Jin 'Southern Capital'"*
- **Target:** `manuscript/assets/field-guide/II-11d-the-1049-northern-song.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Kaifeng’s glazed-brick Iron Pagoda (1049), standing in Polo’s day (Note 18).

### `II-11e` — Salt barges clearing customs at Yanju’s Lianghuai salt wharves (`GEN`)
- **Anchor:** *"watch salt barges clearing customs: every bag carries a stamped ticket, and every ticket means silver for Cambaluc"*
- **Target:** `manuscript/assets/plates/II-11e-salt-barges-clearing-customs.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan literati / city-genre ink-and-colour idiom, 4:3; canal wharves, salt barges, tax clerks checking permits (no script). **Caution:** Shows real Lianghuai salt administration without endorsing Marco’s governorship (Notes 10, 14, 16).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
