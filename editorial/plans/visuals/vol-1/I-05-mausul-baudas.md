# Visual Plan — Chapter I-5: Mausul, Baudas, and the Mountain That Moved

**Manuscript:** [ch-05-mausul-baudas.md](../../../../manuscript/vol-1/ch-05-mausul-baudas.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `I-5-caliph-treasure.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-5a` | Ware/Artifact | 13th–14th-century Mongol-era cloth of gold (*nasīj* / *baldachin*) with winged beasts | `ARTIFACT` | `manuscript/assets/public-domain/I-5a-13th-14th-century-mongol.jpg` | `65%` (≥ 878 px) |
| [x] | `I-5b` | Ware/Artifact | 13th-century Mosul inlaid metalwork or Jazira textile fragment | `ARTIFACT` | `manuscript/assets/public-domain/I-5b-13th-century-mosul-inlaid.jpg` | `65%` (≥ 878 px) |
| [x] | `I-5c` | Place | Date-palm groves along the waterways of Basra (Bastra) | `PHOTO` | `manuscript/assets/field-guide/I-5c-date-palm-groves-along.jpg` | `65%` (≥ 878 px) |
| [x] | `I-5d` | Place | Mustansiriya Madrasa on the Tigris bank, Baghdad (built 1227–1233) | `PHOTO` | `manuscript/assets/field-guide/I-5d-mustansiriya-madrasa-on-the.jpg` | `65%` (≥ 878 px) |
| [x] | `I-5e` | Custom/Scene | The one-eyed cobbler prays and the mountain moves outside Baudas | `GEN` | `manuscript/assets/plates/I-5e-the-one-eyed-cobbler.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `I-5a` — 13th–14th-century Mongol-era cloth of gold (*nasīj* / *baldachin*) with winged beasts (`ARTIFACT`)
- **Anchor:** *"silk and cloth of gold ... nasich, nac, and cramoisy—worked with birds and beasts"*
- **Target:** `manuscript/assets/public-domain/I-5a-13th-14th-century-mongol.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Cleveland Museum of Art CC0 (`1989.50`, gold-on-silk lampas with winged lions/birds; S-22 cue C8). Shows the luxury textile behind *nasich* and *baldachin* (Notes 9–10).

### `I-5b` — 13th-century Mosul inlaid metalwork or Jazira textile fragment (`ARTIFACT`)
- **Anchor:** *"The Book calls the country Mausul (Mosul) ... stamps that same name on the fine cloth"*
- **Target:** `manuscript/assets/public-domain/I-5b-13th-century-mosul-inlaid.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum CC0 photo (Met / British Museum) of 13th-c. Mosul craft. **Caution:** Pelliot notes Polo’s claim that *mosolin* cloth was silk-and-gold may have slipped up from other wares (Note 2).

### `I-5c` — Date-palm groves along the waterways of Basra (Bastra) (`PHOTO`)
- **Anchor:** *"Downstream lies Bastra (Basra), ringed by palm groves yielding the finest dates on earth"*
- **Target:** `manuscript/assets/field-guide/I-5c-date-palm-groves-along.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Shatt al-Arab / Basra date-palm groves (*Phoenix dactylifera*, Note 7).

### `I-5d` — Mustansiriya Madrasa on the Tigris bank, Baghdad (built 1227–1233) (`PHOTO`)
- **Anchor:** *"At Baudas (Baghdad), bales go straight aboard Tigris river-craft"*
- **Target:** `manuscript/assets/field-guide/I-5d-mustansiriya-madrasa-on-the.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Abbasid brick courtyard of Mustansiriya Madrasa—a genuine pre-1258 landmark. **Caution:** Restored in modern times; Marco’s personal visit is unproven (Note 28).

### `I-5e` — The one-eyed cobbler prays and the mountain moves outside Baudas (`GEN`)
- **Anchor:** *"The cobbler drops to his knees and lifts his hands to heaven ... the hill heaves up"*
- **Target:** `manuscript/assets/plates/I-5e-the-one-eyed-cobbler.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** French Gothic marvel lens (*Livre des merveilles* manner), 3:4; cobbler kneeling before a lifted cross while the Caliph’s horsemen watch a shifting hill. **Caution:** Travelling folk-miracle also set at Tabriz and Cairo’s Muqaṭṭam; manuscript dates conflict (Notes 17, 26).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
