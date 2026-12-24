# Visual Plan — Chapter I-9: Balc, Badashan, Pashai, Keshimur: Rubies, Azure, and High Valleys

**Manuscript:** [ch-09-balc-badashan.md](../../../../manuscript/vol-1/ch-09-balc-badashan.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A5-balc-to-pein.svg`, `I-9-balas-mines.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-9a` | Place | Pre-Mongol brick ruins of Balkh (Noh Gumbad / Haji Piyada Mosque) | `PHOTO` | `manuscript/assets/field-guide/I-9a-pre-mongol-brick-ruins.jpg` | `65%` (≥ 878 px) |
| [x] | `I-9b` | Ware/Artifact | Natural Badakhshan red spinel ("balas ruby") crystal in marble matrix | `GEN` | `manuscript/assets/plates/I-9b-natural-badakhshan-red-spinel.png` | `68%` (≥ 918 px) |
| [x] | `I-9c` | Ware/Artifact | Raw Sar-e-Sang lapis lazuli specimen and ground ultramarine pigment | `ARTIFACT` | `manuscript/assets/public-domain/I-9c-raw-sar-e-sang.jpg` | `65%` (≥ 878 px) |
| [x] | `I-9d` | Ware/Artifact | Raw Mediterranean red coral (*Corallium rubrum*) branches | `ARTIFACT` | `manuscript/assets/public-domain/I-9d-raw-mediterranean-red-coral.jpg` | `65%` (≥ 878 px) |
| [x] | `I-9e` | Place | Kashmiri-style Western Himalayan Buddhist murals (Alchi Monastery, Ladakh, c. 1200) | `PHOTO` | `manuscript/assets/field-guide/I-9e-kashmiri-style-western-himalayan.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-9a` — Pre-Mongol brick ruins of Balkh (Noh Gumbad / Haji Piyada Mosque) (`PHOTO`)
- **Anchor:** *"Beyond Sapurgan rises Balc (Balkh), its shattered marble palaces"*
- **Target:** `manuscript/assets/field-guide/I-9a-pre-mongol-brick-ruins.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the 9th-c. Noh Gumbad Mosque ruins at Balkh, Afghanistan—genuine pre-1220 remains (Notes 3–4).

### `I-9b` — Natural Badakhshan red spinel ("balas ruby") crystal in marble matrix (`GEN`)
- **Anchor:** *"balas rubies, known to modern mineralogists as spinels"*
- **Target:** `manuscript/assets/plates/I-9b-natural-badakhshan-red-spinel.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** No eligible high-res pink-red Badakhshan spinel photo found in V-1 deep research; routed to `GEN` (Ilkhanid JT / mineral vignette showing pink-red octahedral spinel crystals in white marble, Note 15).

### `I-9c` — Raw Sar-e-Sang lapis lazuli specimen and ground ultramarine pigment (`ARTIFACT`)
- **Anchor:** *"veins of blue like ore—the finest lapis lazuli in the world ... church wall in Padua or Florence"*
- **Target:** `manuscript/assets/public-domain/I-9c-raw-sar-e-sang.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a raw Sar-e-Sang specimen only, with no ground pigment (Note 17), and the caption says so (corrected 2026-12-24).

### `I-9d` — Raw Mediterranean red coral (*Corallium rubrum*) branches (`ARTIFACT`)
- **Anchor:** *"Keshimur pays handsomely for red coral"*
- **Target:** `manuscript/assets/public-domain/I-9d-raw-mediterranean-red-coral.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia/museum CC photo of raw *Corallium rubrum* branches—the lightweight Mediterranean export traded to Kashmir and Tibet (Note 30).

### `I-9e` — Kashmiri-style Western Himalayan Buddhist murals (Alchi Monastery, Ladakh, c. 1200) (`PHOTO`)
- **Anchor:** *"Behind those tales of storm-calling priests stood a real Himalayan crossroads of monasteries"*
- **Target:** `manuscript/assets/field-guide/I-9e-kashmiri-style-western-himalayan.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Alchi Monastery (11th–13th c., Kashmiri Buddhist school; Style Guide I-9). Balances Polo’s secondhand "sorcery" claims (Notes 27–28).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
