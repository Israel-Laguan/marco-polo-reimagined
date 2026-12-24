# Visual Plan — Chapter II-12: Kian, Suju, and the Approach to Heaven’s City

**Manuscript:** [ch-12-kian-suju.md](../../../../manuscript/vol-2/ch-12-kian-suju.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-12-kiang-trackers.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-12a` | Place | Golden Island (*Jinshan*) monastery, Zhenjiang (Chinghianfu) | `PHOTO` | `manuscript/assets/field-guide/II-12a-golden-island-jinshan-monastery.jpg` | `65%` (≥ 878 px) |
| [x] | `II-12b` | Ware/Artifact | The 1247 *Pingjiang tu* carved stone city map of Song Suzhou | `ARTIFACT` | `manuscript/assets/public-domain/II-12b-the-1247-pingjiang-tu.jpg` | `65%` (≥ 878 px) |
| [x] | `II-12c` | Place | High-arched granite canal bridge in Suzhou (Suju) | `PHOTO` | `manuscript/assets/field-guide/II-12c-high-arched-granite-canal.jpg` | `65%` (≥ 878 px) |
| [x] | `II-12d` | Animal/Flora | Fresh green ginger (*Zingiber officinale*) rhizomes of Jiangnan | `PHOTO` | `manuscript/assets/field-guide/II-12d-fresh-green-ginger-zingiber.jpg` | `65%` (≥ 878 px) |
| [x] | `II-12e` | Custom/Scene | Silk folders packing oiled-paper bolts onto mule pack-frames at Changan (Jiaxing) | `GEN` | `manuscript/assets/plates/II-12e-silk-folders-packing-oiled.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-12a` — Golden Island (*Jinshan*) monastery, Zhenjiang (Chinghianfu) (`PHOTO`)
- **Anchor:** *"a steep rocky islet crowned by an ancient Buddhist abbey housing some two hundred monks"*
- **Target:** `manuscript/assets/field-guide/II-12a-golden-island-jinshan-monastery.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Jinshan Temple, Zhenjiang. **Caution:** Silt joined the island to the south bank by the 1860s; current halls are later rebuildings (Note 16).

### `II-12b` — The 1247 *Pingjiang tu* carved stone city map of Song Suzhou (`ARTIFACT`)
- **Anchor:** *"Marco delights in Suju’s six thousand cut-stone bridges... a 1247 marble city plan of Suzhou"*
- **Target:** `manuscript/assets/public-domain/II-12b-the-1247-pingjiang-tu.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo/rubbing of the 1247 *Pingjiang tu* stele (Suzhou Stone Inscription Museum)—shows Suzhou’s real 300+ bridges vs. Polo’s 6,000 (Notes 27, 29–30).

### `II-12c` — High-arched granite canal bridge in Suzhou (Suju) (`PHOTO`)
- **Anchor:** *"white granite arches lofty enough for a sea galley... grey sandstone steps hollowed smooth"*
- **Target:** `manuscript/assets/field-guide/II-12c-high-arched-granite-canal.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the long, low Precious Belt Bridge south of Suzhou, not a high-arched stepped bridge, and the caption says so (corrected 2026-12-24). **Caution:** Surviving spans are mostly Ming/Qing rebuildings in Song–Yuan style (Notes 29–30).

### `II-12d` — Fresh green ginger (*Zingiber officinale*) rhizomes of Jiangnan (`PHOTO`)
- **Anchor:** *"true medicinal rhubarb and fresh green ginger flourish across neighbouring hills"*
- **Target:** `manuscript/assets/field-guide/II-12d-fresh-green-ginger-zingiber.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the leafy shoots, not the rhizomes, and the caption says so (corrected 2026-12-24). **Caution:** Note 31 flags medicinal rhubarb did not grow near Suzhou—likely confusing Suzhou with Gansu Sukchur.

### `II-12e` — Silk folders packing oiled-paper bolts onto mule pack-frames at Changan (Jiaxing) (`GEN`)
- **Anchor:** *"Silk folders lay shimmering cloth inside oiled paper against damp autumn fog and strap fresh bales onto narrow wooden pack-frames"*
- **Target:** `manuscript/assets/plates/II-12e-silk-folders-packing-oiled.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan literati handscroll (Zhao Mengfu / Qian Xuan manner), 4:3; dusk canal wharf, merchants packing sendal silk (Song–Yuan dress, no Qing queues). **Caution:** Vuju–Vughin–Changan sequence appears in F alone (Note 35).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
