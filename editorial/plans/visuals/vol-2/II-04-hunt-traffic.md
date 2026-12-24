# Visual Plan — Chapter II-4: Hunt, Hounds, Litter, and the Traffic of a Million

**Manuscript:** [ch-04-hunt-traffic.md](../../../../manuscript/vol-2/ch-04-hunt-traffic.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-04_npm-liu-guandao-hunt.jpg`, `II-04_omont1907-pl47-f42v.jpg`, `C17-seasonal-orbit.svg`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 0, `PD-ART`: 0, `GEN`: 2)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-4a` | Animal/Flora | Central Asian golden eagle (*Aquila chrysaetos*, *bürküt*) | `PHOTO` | `manuscript/assets/field-guide/II-4a-central-asian-golden-eagle.jpg` | `65%` (≥ 878 px) |
| [x] | `II-4b` | Animal/Flora | Inner Asian / Mongolian working mastiff (*Chinuchi* hounds) | `PHOTO` | `manuscript/assets/field-guide/II-4b-inner-asian-mongolian-working.jpg` | `65%` (≥ 878 px) |
| [x] | `II-4c` | Animal/Flora | Siberian sable (*Martes zibellina*) | `PHOTO` | `manuscript/assets/field-guide/II-4c-siberian-sable-martes-zibellina.jpg` | `65%` (≥ 878 px) |
| [x] | `II-4d` | Custom/Scene | Covered tiger-cart with little companion dog approaching game downwind | `GEN` | `manuscript/assets/plates/II-4d-covered-tiger-cart-with.png` | `68%` (≥ 918 px) |
| [x] | `II-4e` | Custom/Scene | *Toscaol* falcon-watcher and *Bularguchi* lost-property banner at Cachar Modun | `GEN` | `manuscript/assets/plates/II-4e-toscaol-falcon-watcher-and.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-4a` — Central Asian golden eagle (*Aquila chrysaetos*, *bürküt*) (`PHOTO`)
- **Anchor:** *"On open ground there are eagles trained for wolves"*
- **Target:** `manuscript/assets/field-guide/II-4a-central-asian-golden-eagle.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a wild golden eagle flying in Switzerland, not a *berkutchi* with a bird on the fist, and the caption says so (corrected 2026-12-24). **Caution:** Living continuity of steppe *búrġút* wolf-hunting (Note 5).

### `II-4b` — Inner Asian / Mongolian working mastiff (*Chinuchi* hounds) (`PHOTO`)
- **Anchor:** *"two thousand handlers have one or more mastiffs in their charge"*
- **Target:** `manuscript/assets/field-guide/II-4b-inner-asian-mongolian-working.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a Mongolian/Tibetan mastiff (*bankhar*). **Caution:** 10,000 men per brother and 5,000 hounds per flank are epic exaggerations (Note 7).

### `II-4c` — Siberian sable (*Martes zibellina*) (`PHOTO`)
- **Anchor:** *"Those panels are sable and ermine... a thousand gold bezants"*
- **Target:** `manuscript/assets/field-guide/II-4c-siberian-sable-martes-zibellina.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC wildlife photo of *Martes zibellina*. **Caution:** 1,000–2,000 bezant price is merchant wonder, though sable was the premier court fur (Note 15).

### `II-4d` — Covered tiger-cart with little companion dog approaching game downwind (`GEN`)
- **Anchor:** *"a covered cart beyond the gates of Cambaluc... It has a tiger inside... with a little dog for company"*
- **Target:** `manuscript/assets/plates/II-4d-covered-tiger-cart-with.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (Liu Guandao manner; S-22 cue C5), 4:3; two-wheeled cart with raised cover, striped tiger and small dog inside. **Caution:** Downwind-approach advice is Ramusio-only (Note 4).

### `II-4e` — *Toscaol* falcon-watcher and *Bularguchi* lost-property banner at Cachar Modun (`GEN`)
- **Anchor:** *"pairs of Toscaol watch the sky... goes to the Bularguchi... His banner flies from the highest spot"*
- **Target:** `manuscript/assets/plates/II-4e-toscaol-falcon-watcher-and.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (YC; S-22 cues C5, C23), 4:3; marsh-edge tent city, watcher with hood/whistle, blank high banner (no script). **Caution:** Cachar Modun is unfixed; 10,000 tents inflated (Notes 10–14).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
