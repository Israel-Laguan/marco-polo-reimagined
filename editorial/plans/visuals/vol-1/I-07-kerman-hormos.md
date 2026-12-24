# Visual Plan — Chapter I-7: Kerman, Camadi, Hormos: Heat, Stitched Ships, and the Road Back to Kerman

**Manuscript:** [ch-07-kerman-hormos.md](../../../../manuscript/vol-1/ch-07-kerman-hormos.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `I-7-carauna-escape.png`, `C13-sewn-plank-hormos.svg`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-7a` | Ware/Artifact | Persian turquoise in rock matrix & watered-steel (*ondanique* / *wootz*) blade | `ARTIFACT` | `manuscript/assets/public-domain/I-7a-persian-turquoise-in-rock.jpg` | `65%` (≥ 878 px) |
| [x] | `I-7b` | Animal/Flora | Persian fat-tailed sheep (or white humped zebu ox) | `PHOTO` | `manuscript/assets/field-guide/I-7b-persian-fat-tailed-sheep.jpg` | `65%` (≥ 878 px) |
| [x] | `I-7c` | Animal/Flora | Black francolin (*Francolinus francolinus*) of southern Iran | `PHOTO` | `manuscript/assets/field-guide/I-7c-black-francolin-francolinus-francolinus.jpg` | `65%` (≥ 878 px) |
| [x] | `I-7d` | Ware/Artifact | Coir-stitched wooden hull planking (Indian Ocean sewn-plank tradition) | `ARTIFACT` | `manuscript/assets/public-domain/I-7d-coir-stitched-wooden-hull.jpg` | `65%` (≥ 878 px) |
| [x] | `I-7e` | Custom/Scene | Townsfolk of Hormos wading chin-deep in palm canals during the *samūm* | `GEN` | `manuscript/assets/plates/I-7e-townsfolk-of-hormos-wading.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `I-7a` — Persian turquoise in rock matrix & watered-steel (*ondanique* / *wootz*) blade (`ARTIFACT`)
- **Anchor:** *"miners dig veins of turquoise and smelt steel called ondanique"*
- **Target:** `manuscript/assets/public-domain/I-7a-persian-turquoise-in-rock.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Iranian turquoise in matrix or Met CC0 close-up of crucible watered-steel (*wootz*). **Caution:** *Ondanique* derives from *hundwānī* (Indian steel); exact Kerman mine is unlocated (Notes 3–4).

### `I-7b` — Persian fat-tailed sheep (or white humped zebu ox) (`PHOTO`)
- **Anchor:** *"white humped ox ... sheep as big as asses, dragging fat tails weighing thirty pounds"*
- **Target:** `manuscript/assets/field-guide/I-7b-persian-fat-tailed-sheep.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows fat-tailed sheep in Afghanistan in 1976, not Iran, and the caption says so (corrected 2026-12-24). **Caution:** Fat-tailed sheep are real; "thirty pounds" is an extreme specimen (Notes 10–11).

### `I-7c` — Black francolin (*Francolinus francolinus*) of southern Iran (`PHOTO`)
- **Anchor:** *"red-beaked, red-legged francolins strut through the scrub"*
- **Target:** `manuscript/assets/field-guide/I-7c-black-francolin-francolinus-francolinus.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a francolin of the Rudbar/Jiroft scrub.

### `I-7d` — Coir-stitched wooden hull planking (Indian Ocean sewn-plank tradition) (`ARTIFACT`)
- **Anchor:** *"hull planks are stitched together with this twine and wooden pins—not a single iron nail"*
- **Target:** `manuscript/assets/public-domain/I-7d-coir-stitched-wooden-hull.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of coconut-coir stitched planking (*Jewel of Muscat* or Omani *batil*). Complements Diagram C13 (Note 20).

### `I-7e` — Townsfolk of Hormos wading chin-deep in palm canals during the *samūm* (`GEN`)
- **Anchor:** *"When the scorching wind blasts off the desert, people wade into the water up to their chins"*
- **Target:** `manuscript/assets/plates/I-7e-townsfolk-of-hormos-wading.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Ilkhanid Persian painting (*Jami' al-Tawarikh* manner), 4:3; locals in thin linen submerged in a garden channel under bending palms while ochre dust blows. **Caution:** Illustrates Polo’s *samūm* report (Note 22); omit Ramusio-only baked-army yarn (Note 23).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
