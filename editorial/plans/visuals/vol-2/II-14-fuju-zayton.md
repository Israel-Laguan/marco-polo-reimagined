# Visual Plan — Chapter II-14: Fuju, Zayton, and the Haven of the World

**Manuscript:** [ch-14-fuju-zayton.md](../../../../manuscript/vol-2/ch-14-fuju-zayton.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A13-fujian-road.svg`, `II-14-zayton-harbour.png`, `C7-zayton-cost.svg`, `A13-tyunju-inset.svg`, `C12-seagoing-junk.svg`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-14a` | Animal/Flora | Black Silkie fowl (*Gallus lanatus*) of Kelinfu | `PHOTO` | `manuscript/assets/field-guide/II-14a-black-silkie-fowl-gallus.jpg` | `65%` (≥ 878 px) |
| [x] | `II-14b` | Place | Twin Song stone pagodas of Kaiyuan Temple, Quanzhou (Zayton) | `PHOTO` | `manuscript/assets/field-guide/II-14b-twin-song-stone-pagodas.jpg` | `65%` (≥ 878 px) |
| [x] | `II-14c` | Ware/Artifact | Song–Yuan Dehua / Fujian *qingbai* white export porcelain bowl (Tyunju) | `ARTIFACT` | `manuscript/assets/public-domain/II-14c-song-yuan-dehua-fujian.jpg` | `65%` (≥ 878 px) |
| [x] | `II-14d` | Place | Ashab (Qingjing) Mosque (1009) or medieval Tamil Hindu carvings, Quanzhou | `PHOTO` | `manuscript/assets/field-guide/II-14d-ashab-qingjing-mosque-1009.jpg` | `65%` (≥ 878 px) |
| [x] | `II-14e` | Animal/Flora | Yellow *Gardenia* fruit pods ("saffron-like") and camphor tree (*Cinnamomum camphora*) | `PHOTO` | `manuscript/assets/field-guide/II-14e-yellow-gardenia-fruit-pods.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `II-14a` — Black Silkie fowl (*Gallus lanatus*) of Kelinfu (`PHOTO`)
- **Anchor:** *"jet-black fowls dressed not in feathers, but in soft glossy fur like a tabby cat’s velvet coat"*
- **Target:** `manuscript/assets/field-guide/II-14a-black-silkie-fowl-gallus.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a black Silkie chicken showing hair-like plumage (confirmed by Odoric, Note 17).

### `II-14b` — Twin Song stone pagodas of Kaiyuan Temple, Quanzhou (Zayton) (`PHOTO`)
- **Anchor:** *"Stand beside Marco on the granite seawall and count tall pine masts crowded across the wide bay"*
- **Target:** `manuscript/assets/field-guide/II-14b-twin-song-stone-pagodas.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the main hall and courtyard of Kaiyuan Temple, Quanzhou, not its two stone pagodas (1228–1250), and the caption says so (corrected 2026-12-24). **Caution:** 100:1 pepper-ship ratio is hyperbole (Notes 26–27).

### `II-14c` — Song–Yuan Dehua / Fujian *qingbai* white export porcelain bowl (Tyunju) (`ARTIFACT`)
- **Anchor:** *"a kiln town Polo names Tyunju (perhaps Dehua), moulding pale hillside earth into the finest translucent porcelain bowls"*
- **Target:** `manuscript/assets/public-domain/II-14c-song-yuan-dehua-fujian.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a 17th–18th-c. Dehua teapot (Hong Kong Museum of Art), not a Song–Yuan bowl, and the caption says so (corrected 2026-12-24). **Caution:** Jingdezhen dwarfed Fujian; 30–40-year clay-aging story is Ramusio-only (Notes 32–35).

### `II-14d` — Ashab (Qingjing) Mosque (1009) or medieval Tamil Hindu carvings, Quanzhou (`PHOTO`)
- **Anchor:** *"Arab and Persian factors, Tamil shipmasters, and Fujian brokers haggling on the wharves"*
- **Target:** `manuscript/assets/field-guide/II-14d-ashab-qingjing-mosque-1009.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Quanzhou’s granite Ashab Mosque portal (1009/1310)—genuine surviving architecture of Zayton’s overseas merchant quarters (avoids duplicating `III-1a`'s shipwreck hull).

### `II-14e` — Yellow *Gardenia* fruit pods ("saffron-like") and camphor tree (*Cinnamomum camphora*) (`PHOTO`)
- **Anchor:** *"bright yellow gardenia fruit that dyes broth and flavours steamed rice like costly saffron... dark glossy camphor forests"*
- **Target:** `manuscript/assets/field-guide/II-14e-yellow-gardenia-fruit-pods.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC botanical photo of *Gardenia jasminoides* yellow dye pods or camphor foliage (Notes 11, 23, 25).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [ ] `make lint` and `make test` pass.
