# Visual Plan — Chapter II-8: Mien and Bangala: Elephants, Battle, Towers of Gold and Silver

**Manuscript:** [ch-08-mien-bangala.md](../../../../manuscript/vol-2/ch-08-mien-bangala.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C9-gold-silver.svg`, `II-8-vochan-battle.png`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 0, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-8a` | Place | Gilded stupas of Bagan (Amien / Mien) with bell-hung *hti* spires | `PHOTO` | `manuscript/assets/field-guide/II-8a-gilded-stupas-of-bagan.jpg` | `65%` (≥ 878 px) |
| [x] | `II-8b` | Animal/Flora | Gaur (*Bos gaurus*) — "wild cattle as tall as elephants" | `PHOTO` | `manuscript/assets/field-guide/II-8b-gaur-bos-gaurus-wild.jpg` | `65%` (≥ 878 px) |
| [x] | `II-8c` | Animal/Flora | Asian elephant (*Elephas maximus*) in Myanmar teak forest | `PHOTO` | `manuscript/assets/field-guide/II-8c-asian-elephant-elephas-maximus.jpg` | `65%` (≥ 878 px) |
| [x] | `II-8d` | Animal/Flora | Galingale (*Alpinia galanga*) and Himalayan spikenard of Bangala | `PHOTO` | `manuscript/assets/field-guide/II-8d-galingale-alpinia-galanga-and.jpg` | `65%` (≥ 878 px) |
| [x] | `II-8e` | Custom/Scene | Capturing stampeded war elephants with Mien mahouts | `GEN` | `manuscript/assets/plates/II-8e-capturing-stampeded-war-elephants.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-8a` — Gilded stupas of Bagan (Amien / Mien) with bell-hung *hti* spires (`PHOTO`)
- **Anchor:** *"two stone pyramid towers built beside his tomb... hung round with bells—gilded bells on one tower, silvered bells on the other"*
- **Target:** `manuscript/assets/field-guide/II-8a-gilded-stupas-of-bagan.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of 13th-c. Bagan stupas (Shwezigon or Mingalazedi, 1274). **Caution:** "Finger-thick gold plating" exaggerates gold leaf; Amien’s site (Bagan vs. Tagaung) is debated (Notes 19–22).

### `II-8b` — Gaur (*Bos gaurus*) — "wild cattle as tall as elephants" (`PHOTO`)
- **Anchor:** *"woods teeming with deer, wild cattle, and elephants"*
- **Target:** `manuscript/assets/field-guide/II-8b-gaur-bos-gaurus-wild.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC wildlife photo of an adult gaur (*Bos gaurus*; Notes 26, 29).

### `II-8c` — Asian elephant (*Elephas maximus*) in Myanmar teak forest (`PHOTO`)
- **Anchor:** *"Wild elephants roam the trees"* / war-elephant timber capture
- **Target:** `manuscript/assets/field-guide/II-8c-asian-elephant-elephas-maximus.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows Sri Lankan elephants in water at Yala National Park, not Southeast Asian forest, and the caption says so (corrected 2026-12-24).

### `II-8d` — Galingale (*Alpinia galanga*) and Himalayan spikenard of Bangala (`PHOTO`)
- **Anchor:** *"Cotton drives a trade all its own, flanked by ginger, galingale, spikenard, and cane sugar"*
- **Target:** `manuscript/assets/field-guide/II-8d-galingale-alpinia-galanga-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows galangal rhizomes (replaced 2026-12-24); it does not show spikenard. **Caution:** Yule doubted Polo ever visited Bengal (Note 27).

### `II-8e` — Capturing stampeded war elephants with Mien mahouts (`GEN`)
- **Anchor:** *"Mongol troopers fell heavy trees to block the forest paths, yet they still need the king’s captured elephant-drivers to... calm them"*
- **Target:** `manuscript/assets/plates/II-8e-capturing-stampeded-war-elephants.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Pagan temple mural idiom (13th-c. Bagan ochre/red/green on plaster), 4:3; felled trees, elephants with broken howdahs, Burmese mahouts with ankus hooks. **Caution:** 200+ beasts and 1272 vs. 1277 dates remain unresolved (Notes 2, 11–13).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
