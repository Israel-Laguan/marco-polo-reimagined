# Visual Plan — Chapter I-11: Charchan, Lop, Tangut, Camul: Desert Voices and the Edge of Cathay

**Manuscript:** [ch-11-lop-tangut.md](../../../../manuscript/vol-1/ch-11-lop-tangut.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A6-lop-to-chandu.svg`, `I-11-lop-spirits.png`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-11a` | Place | Singing Sand Dunes (Mingsha Shan) near Dunhuang | `PHOTO` | `manuscript/assets/field-guide/I-11a-singing-sand-dunes-mingsha.jpg` | `65%` (≥ 878 px) |
| [x] | `I-11b` | Place | Cliffside Buddhist cave-temples of Mogao near Dunhuang (Sachiu) | `PHOTO` | `manuscript/assets/field-guide/I-11b-cliffside-buddhist-cave-temples.jpg` | `65%` (≥ 878 px) |
| [x] | `I-11c` | Ware/Artifact | Fibrous natural asbestos mineral veins ("salamander" fibre) | `ARTIFACT` | `manuscript/assets/public-domain/I-11c-fibrous-natural-asbestos-mineral.jpg` | `65%` (≥ 878 px) |
| [x] | `I-11d` | Animal/Flora | Asian medicinal rhubarb (*Rheum palmatum*) plant and dried root | `PHOTO` | `manuscript/assets/field-guide/I-11d-asian-medicinal-rhubarb-rheum.jpg` | `65%` (≥ 878 px) |
| [x] | `I-11e` | Place | Colossal reclining Buddha of Dafo Si (Giant Buddha Temple), Zhangye (Campichu) | `PHOTO` | `manuscript/assets/field-guide/I-11e-colossal-reclining-buddha-of.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-11a` — Singing Sand Dunes (Mingsha Shan) near Dunhuang (`PHOTO`)
- **Anchor:** *"filling even broad daylight with 'the sound of a variety of musical instruments, and still more commonly the sound of drums'"*
- **Target:** `manuscript/assets/field-guide/I-11a-singing-sand-dunes-mingsha.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows singing dunes near Mesaieed, Qatar, not Mingsha Shan, and the caption says so (corrected 2026-12-24). Shows the acoustic dune phenomenon behind the Lop spirit-drums (Notes 5, 7).

### `I-11b` — Cliffside Buddhist cave-temples of Mogao near Dunhuang (Sachiu) (`PHOTO`)
- **Anchor:** *"Close by stand the painted caves of Mogao, preserving centuries of Buddhist devotion"*
- **Target:** `manuscript/assets/field-guide/I-11b-cliffside-buddhist-cave-temples.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the mid-Tang musicians mural in Mogao Cave 159, not the cliff facade, and the caption says so (corrected 2026-12-24). **Caution:** Book mentions Buddhist houses at Sachiu without recording a personal visit to Mogao (Note 10).

### `I-11c` — Fibrous natural asbestos mineral veins ("salamander" fibre) (`ARTIFACT`)
- **Anchor:** *"Once the rocky fibres are separated, beaten, and spun, the resulting napkin comes out of a blazing hearth whiter"*
- **Target:** `manuscript/assets/public-domain/I-11c-fibrous-natural-asbestos-mineral.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC mineral photo of fibrous chrysotile/tremolite asbestos showing hair-like spinnable threads (Note 21).

### `I-11d` — Asian medicinal rhubarb (*Rheum palmatum*) plant and dried root (`PHOTO`)
- **Anchor:** *"Sukchur (Jiuquan), where fine mountain rhubarb draws traders from afar"*
- **Target:** `manuscript/assets/field-guide/I-11d-asian-medicinal-rhubarb-rheum.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of *Rheum palmatum* and dried apothecary root slices (Note 23).

### `I-11e` — Colossal reclining Buddha of Dafo Si (Giant Buddha Temple), Zhangye (Campichu) (`PHOTO`)
- **Anchor:** *"huge reclining figures ringed by smaller images—and a colossal reclining Buddha still survives in the city today"*
- **Target:** `manuscript/assets/field-guide/I-11e-colossal-reclining-buddha-of.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the 34.5 m gilt-clay reclining Buddha at Dafo Si, Zhangye. **Caution:** Built c. 1098 (Western Xia); whether it is the exact statue Polo saw remains open (Note 28).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
