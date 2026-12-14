# Visual Plan — Chapter I-1: In a Genoese Prison: How This Book Was Made

**Manuscript:** [ch-01-genoa-prison.md](../../../../manuscript/vol-1/ch-01-genoa-prison.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A18-adriatic-inset.svg`, `I-1-genoa-dictation.png`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 1, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-1a` | Place | Korčula (Curzola) coastline and Dalmatian channel | `PHOTO` | `manuscript/assets/field-guide/I-1a-kor-ula-curzola-coastline.jpg` | `65%` (≥ 878 px) |
| [x] | `I-1b` | Custom/Scene | Dawn clash of Venetian and Genoese war galleys at Curzola | `GEN` | `manuscript/assets/plates/I-1b-dawn-clash-of-venetian.png` | `68%` (≥ 918 px) |
| [x] | `I-1c` | Place | Palazzo San Giorgio, Genoa (traditional detention quarters) | `PHOTO` | `manuscript/assets/field-guide/I-1c-palazzo-san-giorgio-genoa.jpg` | `65%` (≥ 878 px) |
| [x] | `I-1d` | Ware/Artifact | Late 13th-century Venetian silver *grosso* (or early gold *ducat*) | `ARTIFACT` | `manuscript/assets/public-domain/I-1d-late-13th-century-venetian.jpg` | `65%` (≥ 878 px) |
| [x] | `I-1e` | Ware/Artifact | Early French illuminated opening of the *Devisement* (Omont 1907 facsimile) | `PD-ART` | `manuscript/assets/public-domain/I-1e-early-french-illuminated-opening.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-1a` — Korčula (Curzola) coastline and Dalmatian channel (`PHOTO`)
- **Anchor:** *"fell upon the island of Curzola (Korčula)"*
- **Target:** `manuscript/assets/field-guide/I-1a-kor-ula-curzola-coastline.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Korčula island / Pelješac Channel. **Caution:** The 1298 battle is documented, but Marco’s capture there as *sopracomito* is Ramusio-only (Notes 5, 7); Jacopo d’Acqui places capture at Ayas.

### `I-1b` — Dawn clash of Venetian and Genoese war galleys at Curzola (`GEN`)
- **Anchor:** *"A sopracomito stepping onto a narrow war galley ... At dawn on Sunday"*
- **Target:** `manuscript/assets/plates/I-1b-dawn-clash-of-venetian.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Italian Gothic illumination (Venetian trecento / Paolo Veneziano manner), 4:3; oar-driven war galleys, lateen sails, crossbowmen (no cannon, no script). **Caution:** Ramusio-only tradition for Marco’s presence (Notes 5, 7).

### `I-1c` — Palazzo San Giorgio, Genoa (traditional detention quarters) (`PHOTO`)
- **Anchor:** *"In Genoa’s detention quarters, Marco met Rustichello of Pisa"*
- **Target:** `manuscript/assets/field-guide/I-1c-palazzo-san-giorgio-genoa.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the 1260 medieval brick/stone facade of Palazzo San Giorgio. **Caution:** Later enlarged/restored; Marco’s specific quarters are tradition, not documented (Note 1).

### `I-1d` — Late 13th-century Venetian silver *grosso* (or early gold *ducat*) (`ARTIFACT`)
- **Anchor:** *"borrowed silver against a spice cargo due home from the Levant"*
- **Target:** `manuscript/assets/public-domain/I-1d-late-13th-century-venetian.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum/Wikimedia CC0 photo of a Venetian *grosso* or early gold *ducat* (first struck 1284).

### `I-1e` — Early French illuminated opening of the *Devisement* (Omont 1907 facsimile) (`PD-ART`)
- **Anchor:** *"Franco-Italian, the hybrid literary language they chose ... copies travelled"*
- **Target:** `manuscript/assets/public-domain/I-1e-early-french-illuminated-opening.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Omont 1907 monochrome PD facsimile (pl. 1, after BnF fr. 2810). **Caution:** c. 1410 Parisian reception; the 1298 Genoa parchment is lost (Note 24).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
