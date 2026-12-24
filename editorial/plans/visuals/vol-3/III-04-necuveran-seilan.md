# Visual Plan — Chapter III-4: Necuveran, Angamanain, Seilan: Islands of Rumour and the Foot on the Peak

**Manuscript:** [ch-04-necuveran-seilan.md](../../../../manuscript/vol-3/ch-04-necuveran-seilan.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-4-adams-peak-pilgrims.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 1, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-4a` | Custom/Scene | Dog-headed men (*Cynocephali*) of Angamanain | `PD-ART` | `manuscript/assets/public-domain/III-4a-dog-headed-men-cynocephali.jpg` | `65%` (≥ 878 px) |
| [x] | `III-4b` | Place | Iron chains & summit crag of Sri Pada (Adam’s Peak) | `PHOTO` | `manuscript/assets/field-guide/III-4b-iron-chains-summit-crag.jpg` | `65%` (≥ 878 px) |
| [x] | `III-4c` | Ware/Artifact | Rough alluvial Sri Lankan gemstones (Ratnapura) | `PHOTO` | `manuscript/assets/field-guide/III-4c-rough-alluvial-sri-lankan.jpg` | `65%` (≥ 878 px) |
| [x] | `III-4d` | Custom/Scene | Polonnaruwa-era sculpture of Śākyamuni Buddha (Gal Vihara) | `ARTIFACT` | `manuscript/assets/public-domain/III-4d-polonnaruwa-era-sculpture-of.jpg` | `65%` (≥ 878 px) |
| [x] | `III-4e` | Custom/Scene | Arrival of the Ceylon relics at Cambaluc (1284) | `GEN` | `manuscript/assets/plates/III-4e-arrival-of-the-ceylon.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `III-4a` — Dog-headed men (*Cynocephali*) of Angamanain (`PD-ART`)
- **Anchor:** *"Every man on the beach… wears the heavy muzzle, glaring eyes, and jagged teeth of a huge mastiff hound"*
- **Target:** `manuscript/assets/public-domain/III-4a-dog-headed-men-cynocephali.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Omont 1907 monochrome PD facsimile of BnF fr. 2810 Andaman *cynocephali* miniature. **Caution:** Classical bestiary fable contradicting the Book’s own detail of settled rice-farming (nn. 6–8).

### `III-4b` — Iron chains & summit crag of Sri Pada (Adam’s Peak) (`PHOTO`)
- **Anchor:** *"rusted iron bolts straight into cliff rock… At the rocky crest sits a revered grave and hollowed rock footprint"*
- **Target:** `manuscript/assets/field-guide/III-4b-iron-chains-summit-crag.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the chained summit ascent of Sri Pada, Sri Lanka. **Caution:** Present Buddhist (Śākyamuni) and Muslim (Adam) traditions neutrally (nn. 16–19, 28).

### `III-4c` — Rough alluvial Sri Lankan gemstones (Ratnapura) (`PHOTO`)
- **Anchor:** *"river-washed sapphires, bright yellow topazes, deep violet amethysts, and fiery garnets"*
- **Target:** `manuscript/assets/field-guide/III-4c-rough-alluvial-sri-lankan.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows rough Yogo sapphires from Montana, USA, not Sri Lankan stones, and the caption says so (corrected 2026-12-24). **Caution:** Sendemain’s forearm-long ruby is gem romance (nn. 14–15).

### `III-4d` — Polonnaruwa-era sculpture of Śākyamuni Buddha (Gal Vihara) (`ARTIFACT`)
- **Anchor:** *"had the young prince only received baptism, he would have shone as a great saint of Our Lord Jesus Christ"*
- **Target:** `manuscript/assets/public-domain/III-4d-polonnaruwa-era-sculpture-of.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of 12th–13th-c. Polonnaruwa Buddha grounding Polo’s Western biography of Siddhārtha (nn. 20–26).

### `III-4e` — Arrival of the Ceylon relics at Cambaluc (1284) (`GEN`)
- **Anchor:** *"Christian clerks, yellow-robed monks, and all the citizens of Cambaluc to march out with banners and music… green porphyry"*
- **Target:** `manuscript/assets/plates/III-4e-arrival-of-the-ceylon.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting, 2:1 handscroll crop, silk ground, no script, no Ming yellow tiles; covered relic chest and green stone alms-bowl. **Caution:** 1284 date unconfirmed; Chinese annals record Buddhist-relic envoys; food-multiplying bowl is legend (nn. 29–32).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
