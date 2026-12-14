# Visual Plan — Chapter I-13: Chandu: Bamboo Palace, White Horses, Bacsi and Sensin

**Manuscript:** [ch-13-chandu.md](../../../../manuscript/vol-1/ch-13-chandu.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C16-cane-palace-roof.svg`, `I-13-mares-milk-libation.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 1, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-13a` | Place | Archaeological earthworks and steppe site of Shangdu (Xanadu) | `PHOTO` | `manuscript/assets/field-guide/I-13a-archaeological-earthworks-and-steppe.jpg` | `65%` (≥ 878 px) |
| [x] | `I-13b` | Animal/Flora | White-morph gyrfalcon (*Falco rusticolus*) | `PHOTO` | `manuscript/assets/field-guide/I-13b-white-morph-gyrfalcon-falco.jpg` | `65%` (≥ 878 px) |
| [x] | `I-13c` | Custom/Scene | Hunting cheetah ("leopard") perched on a horse’s croup behind its rider (1280 detail) | `PD-ART` | `manuscript/assets/public-domain/I-13c-hunting-cheetah-leopard-perched.jpg` | `65%` (≥ 878 px) |
| [x] | `I-13d` | Ware/Artifact | Tibetan/Yuan Buddhist bronze ritual *vajra* and bell (*ghanta*) | `ARTIFACT` | `manuscript/assets/public-domain/I-13d-tibetan-yuan-buddhist-bronze.jpg` | `65%` (≥ 878 px) |
| [x] | `I-13e` | Custom/Scene | The *Bacsi* levitate golden goblets across the banquet hall at Chandu | `GEN` | `manuscript/assets/plates/I-13e-the-bacsi-levitate-golden.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `I-13a` — Archaeological earthworks and steppe site of Shangdu (Xanadu) (`PHOTO`)
- **Anchor:** *"Even today, ruined earthworks and stone foundations trace the rings of its enclosure"*
- **Target:** `manuscript/assets/field-guide/I-13a-archaeological-earthworks-and-steppe.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of UNESCO Site of Xanadu (Shangdu), Inner Mongolia. **Caution:** UNESCO’s 25,000 ha is the protected property, not the palace footprint (Note 2).

### `I-13b` — White-morph gyrfalcon (*Falco rusticolus*) (`PHOTO`)
- **Anchor:** *"More than two hundred gerfalcons sit in the mews alone"*
- **Target:** `manuscript/assets/field-guide/I-13b-white-morph-gyrfalcon-falco.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a white gyrfalcon (*Falco rusticolus*) illustrating Kublai’s Arctic raptors (Note 4).

### `I-13c` — Hunting cheetah ("leopard") perched on a horse’s croup behind its rider (1280 detail) (`PD-ART`)
- **Anchor:** *"Sometimes Cublay rides out across the park with a tame leopard perched behind his saddle"*
- **Target:** `manuscript/assets/public-domain/I-13c-hunting-cheetah-leopard-perched.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** PD-Art detail crop of Liu Guandao’s *Khubilai Khan Hunting* (1280, NPM Taipei; S-22 cue C5). **Caution:** Full scroll appears in Vol. II ch. 4; medieval "leopard" here is a trained Asiatic cheetah.

### `I-13d` — Tibetan/Yuan Buddhist bronze ritual *vajra* and bell (*ghanta*) (`ARTIFACT`)
- **Anchor:** *"Bacsi, foreign Tibetan and Kashmiri magicians who dress cleanly, shave head and chin, and chant loud liturgies"*
- **Target:** `manuscript/assets/public-domain/I-13d-tibetan-yuan-buddhist-bronze.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Met/museum CC0 photo of 13th–14th-c. Tibetan/Yuan gilt-bronze *vajra* and bell, anchoring the Tibetan Tantric rituals Polo calls *Bacsi* magic (Notes 15–17).

### `I-13e` — The *Bacsi* levitate golden goblets across the banquet hall at Chandu (`GEN`)
- **Anchor:** *"Whenever the Kaan calls for drink, golden cups glide through the air to his hand untouched"*
- **Target:** `manuscript/assets/plates/I-13e-the-bacsi-levitate-golden.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (S-22 cues C1, C2, C25), 4:3; Kublai enthroned, gilded goblets gliding across open air from a buffet while *Bacsi* chant; no script. **Caution:** Polo’s report of court illusion; buffet detail is partly Ramusio-only (Notes 18–19).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
