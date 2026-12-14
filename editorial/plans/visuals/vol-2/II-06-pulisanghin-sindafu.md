# Visual Plan — Chapter II-6: West and Southwest: Pulisanghin to Sindafu

**Manuscript:** [ch-06-pulisanghin-sindafu.md](../../../../manuscript/vol-2/ch-06-pulisanghin-sindafu.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-6-pulisanghin-bridge.png`, `A10-west-road.svg`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-6a` | Custom/Scene | Roofed bridge market of Sindafu (Chengdu) | `GEN` | `manuscript/assets/plates/II-6a-roofed-bridge-market-of.png` | `68%` (≥ 918 px) |
| [x] | `II-6b` | Place | Carved marble lions on the Lugou (Marco Polo) Bridge parapets | `PHOTO` | `manuscript/assets/field-guide/II-6b-carved-marble-lions-on.jpg` | `65%` (≥ 878 px) |
| [x] | `II-6c` | Place | Cliffside timber plank road (*zhandao*) in the Qinling Mountains (Cuncun) | `PHOTO` | `manuscript/assets/field-guide/II-6c-cliffside-timber-plank-road.jpg` | `65%` (≥ 878 px) |
| [x] | `II-6d` | Ware/Artifact | The 781 Nestorian Stele of Xi’an (Kenjanfu) | `ARTIFACT` | `manuscript/assets/public-domain/II-6d-the-781-nestorian-stele.jpg` | `65%` (≥ 878 px) |
| [x] | `II-6e` | Place | The muddy Caramoran (Yellow River) at the Shanxi–Shaanxi bend | `PHOTO` | `manuscript/assets/field-guide/II-6e-the-muddy-caramoran-yellow.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `II-6a` — Roofed bridge market of Sindafu (Chengdu) (`GEN`)
- **Anchor:** *"a covered bridge on stone piers... Morning carpenters nail open wooden shop-stalls down both flanks"*
- **Target:** `manuscript/assets/plates/II-6a-roofed-bridge-market-of.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan literati / *jiehua* handscroll, 2:1; painted timber roof on stone piers, silk stalls, *Comercque* booth, barges below (no Qing roofs/queues). **Caution:** Half-mile length and 1,000 bezants/day toll are rhetorical (Notes 50–51).

### `II-6b` — Carved marble lions on the Lugou (Marco Polo) Bridge parapets (`PHOTO`)
- **Anchor:** *"One limestone lion sits perched atop its marble post... another carved lion crouches beneath"*
- **Target:** `manuscript/assets/field-guide/II-6b-carved-marble-lions-on.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC close-up of Lugou Bridge marble lions, Beijing. **Caution:** Surviving bridge and most lions date to 1698 Kangxi rebuilding; Polo’s 24 arches overstate 11–13 arches (Notes 3–4).

### `II-6c` — Cliffside timber plank road (*zhandao*) in the Qinling Mountains (Cuncun) (`PHOTO`)
- **Anchor:** *"those terrifying cliffside gallery tracks (zhandao) anchored into sheer rock holes"*
- **Target:** `manuscript/assets/field-guide/II-6c-cliffside-timber-plank-road.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of reconstructed Mingyue Gorge or Baoxie *zhandao*. **Caution:** Modern reconstruction along ancient rock sockets; Polo’s exact Qinling pass is uncertain (Note 39).

### `II-6d` — The 781 Nestorian Stele of Xi’an (Kenjanfu) (`ARTIFACT`)
- **Anchor:** *"Marco makes not a single mention of Kenjanfu’s famed Christian stele, carved in 781"*
- **Target:** `manuscript/assets/public-domain/II-6d-the-781-nestorian-stele.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Xi’an Stele (Forest of Stone Steles Museum). **Caution:** Illustrates a famous silence; it may have been buried in 1278 (Note 36).

### `II-6e` — The muddy Caramoran (Yellow River) at the Shanxi–Shaanxi bend (`PHOTO`)
- **Anchor:** *"muddy banks of the Caramoran... too fierce for any bridge"*
- **Target:** `manuscript/assets/field-guide/II-6e-the-muddy-caramoran-yellow.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC landscape of the wide middle Yellow River near Tongguan/Yongji. **Caution:** Riverside canes are Ramusio-only (Notes 24, 27).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
