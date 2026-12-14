# Visual Plan — Chapter III-12: Closing Essay: Reliability, Silence, and the Art of the Book

**Manuscript:** [ch-12-reliability-essay.md](../../../../manuscript/vol-3/ch-12-reliability-essay.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-12-alt_loc1959-facsimile-caravan.jpg`.
*Planned additions:* **4** (`PHOTO`: 1, `ARTIFACT`: 2, `PD-ART`: 1, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-12a` | Ware/Artifact | Yuan-era multi-script tombstones of Quanzhou (Arabic, Syriac, Latin, Tamil) | `ARTIFACT` | `manuscript/assets/public-domain/III-12a-yuan-era-multi-script.jpg` | `65%` (≥ 878 px) |
| [x] | `III-12b` | Ware/Artifact | Yuan bronze printing plate / surviving *chao* paper-money fragment (alternative angle) | `ARTIFACT` | `manuscript/assets/public-domain/III-12b-yuan-bronze-printing-plate.jpg` | `65%` (≥ 878 px) |
| [x] | `III-12c` | Place | Pre-Ming rammed-earth frontier wall remains in northern China | `PHOTO` | `manuscript/assets/field-guide/III-12c-pre-ming-rammed-earth.jpg` | `65%` (≥ 878 px) |
| [x] | `III-12d` | Ware/Artifact | Early *Il Milione* manuscript folio (Bodleian MS. Bodl. 264 or Omont 1907) | `PD-ART` | `manuscript/assets/public-domain/III-12d-early-il-milione-manuscript.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-12a` — Yuan-era multi-script tombstones of Quanzhou (Arabic, Syriac, Latin, Tamil) (`ARTIFACT`)
- **Anchor:** *"corroborated by independent Yuan, Persian, Arabic, and archaeological records of a cosmopolitan Mongol world"*
- **Target:** `manuscript/assets/public-domain/III-12a-yuan-era-multi-script.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Yuan-era foreign merchant tombstones in Quanzhou Museum (avoids duplicating `II-05`'s paper-money plate and `I-13a`'s Shangdu earthworks).

### `III-12b` — Yuan bronze printing plate / surviving *chao* paper-money fragment (alternative angle) (`ARTIFACT`)
- **Anchor:** *"stamped sheets of mulberry bark passing as legal tender… matches historical practice"*
- **Target:** `manuscript/assets/public-domain/III-12b-yuan-bronze-printing-plate.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum CC photo of a Yuan *Zhiyuan* bronze printing plate (Vogel 2013 corroboration). **Caution:** Do not claim an individual block is dated exactly 1287 without catalog verification (n. 10).

### `III-12c` — Pre-Ming rammed-earth frontier wall remains in northern China (`PHOTO`)
- **Anchor:** *"The continuous brick-and-stone rampart photographed by tourists today belongs mostly to the later Ming dynasty. Earlier earthen frontier walls existed"*
- **Target:** `manuscript/assets/field-guide/III-12c-pre-ming-rammed-earth.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of eroded pre-Ming rammed-earth frontier wall—visually resolving the Great Wall / Frances Wood silence debate (nn. 19, 27).

### `III-12d` — Early *Il Milione* manuscript folio (Bodleian MS. Bodl. 264 or Omont 1907) (`PD-ART`)
- **Anchor:** *"step back one last time into that stone room in Genoa in the year 1298… Franco-Italian scribes copying by candlelight"*
- **Target:** `manuscript/assets/public-domain/III-12d-early-il-milione-manuscript.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Bodleian open-access folio or Omont 1907 PD facsimile illustrating transmission across F, Pipino, V, and Z. **Caution:** Curzola (1298) vs. Ayas (1296) capture remains unresolved (nn. 6–7).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
