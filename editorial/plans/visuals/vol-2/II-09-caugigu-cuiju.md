# Visual Plan — Chapter II-9: Caugigu, Anin, Coloman, Cuiju — and Back

**Manuscript:** [ch-09-caugigu-cuiju.md](../../../../manuscript/vol-2/ch-09-caugigu-cuiju.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-9-dogs-and-tiger.png`.
*Planned additions:* **4** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-9a` | Place | Karst cliff hanging coffins (*Xuanguan*) of southwestern China (Coloman) | `PHOTO` | `manuscript/assets/field-guide/II-9a-karst-cliff-hanging-coffins.jpg` | `65%` (≥ 878 px) |
| [x] | `II-9b` | Animal/Flora | Yunnan / southwestern hill ponies bound for Indian markets (Anin) | `PHOTO` | `manuscript/assets/field-guide/II-9b-yunnan-southwestern-hill-ponies.jpg` | `65%` (≥ 878 px) |
| [x] | `II-9c` | Ware/Artifact | Tree-bark cloth (bast / paper-mulberry summer fabric) of Fungul | `ARTIFACT` | `manuscript/assets/public-domain/II-9c-tree-bark-cloth-bast.jpg` | `65%` (≥ 878 px) |
| [x] | `II-9d` | Custom/Scene | Full-body dragon, lion, and bird tattooing in Caugigu | `GEN` | `manuscript/assets/plates/II-9d-full-body-dragon-lion.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-9a` — Karst cliff hanging coffins (*Xuanguan*) of southwestern China (Coloman) (`PHOTO`)
- **Anchor:** *"climbers carry those chests up sheer mountain faces to hang inside great caverns"*
- **Target:** `manuscript/assets/field-guide/II-9a-karst-cliff-hanging-coffins.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows hanging coffins at Sagada in the Philippines, not south-western China, and the caption says so (corrected 2026-12-24). **Caution:** Polo compresses diverse burial practices; Coloman’s borders are provisional (Notes 13–14).

### `II-9b` — Yunnan / southwestern hill ponies bound for Indian markets (Anin) (`PHOTO`)
- **Anchor:** *"strings of stout hill horses sold in great numbers to buyers from India"*
- **Target:** `manuscript/assets/field-guide/II-9b-yunnan-southwestern-hill-ponies.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of stocky Yunnan/Sichuan mountain ponies. **Caution:** Anin’s location and distance are disputed (Notes 8, 10–11).

### `II-9c` — Tree-bark cloth (bast / paper-mulberry summer fabric) of Fungul (`ARTIFACT`)
- **Anchor:** *"At Fungul... locals weave cool, crisp summer garments out of tree bark"*
- **Target:** `manuscript/assets/public-domain/II-9c-tree-bark-cloth-bast.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows later Yi waistcoats of hemp and fireweed fibre, not tree-bark cloth, and the caption says so (replaced 2026-12-24). **Caution:** Fungul’s site is disputed (Notes 17–18).

### `II-9d` — Full-body dragon, lion, and bird tattooing in Caugigu (`GEN`)
- **Anchor:** *"Nearly the whole population wears lions, dragons, and birds pricked permanently into face, neck, chest, arms"*
- **Target:** `manuscript/assets/plates/II-9d-full-body-dragon-lion.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Dali kingdom scroll idiom, 4:3; market vignette of Tai/upland townsfolk with blue-black tattooing. **Caution:** Caugigu’s placement is disputed and Polo omits ritual meaning (Notes 6–7).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
