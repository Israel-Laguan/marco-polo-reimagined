# Visual Plan — Chapter I-8: Cobinan, the Arbre Sec, and the Old Man of the Mountain

**Manuscript:** [ch-08-arbre-sec-old-man.md](../../../../manuscript/vol-1/ch-08-arbre-sec-old-man.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C15-qanat.svg`, `C6-tutia-furnace.svg`, `I-8-dry-tree.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-8a` | Place | Aerial view of desert *qanāt* well-shaft lines in Kerman/Yazd | `PHOTO` | `manuscript/assets/field-guide/I-8a-aerial-view-of-desert.jpg` | `65%` (≥ 878 px) |
| [x] | `I-8b` | Ware/Artifact | 12th–13th-century Persian cast-metal hand mirror | `ARTIFACT` | `manuscript/assets/public-domain/I-8b-12th-13th-century-persian.jpg` | `65%` (≥ 878 px) |
| [x] | `I-8c` | Animal/Flora | Monumental Oriental plane tree (*Platanus orientalis*) with mottled bark | `PHOTO` | `manuscript/assets/field-guide/I-8c-monumental-oriental-plane-tree.jpg` | `65%` (≥ 878 px) |
| [x] | `I-8d` | Place | Mountain crag and fortress ruins of Alamut, Alborz Mountains | `PHOTO` | `manuscript/assets/field-guide/I-8d-mountain-crag-and-fortress.jpg` | `65%` (≥ 878 px) |
| [x] | `I-8e` | Custom/Scene | The fabled Paradise Garden of the Old Man of the Mountain | `GEN` | `manuscript/assets/plates/I-8e-the-fabled-paradise-garden.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `I-8a` — Aerial view of desert *qanāt* well-shaft lines in Kerman/Yazd (`PHOTO`)
- **Anchor:** *"Peer down into vertical shafts cut straight through the desert sand"*
- **Target:** `manuscript/assets/field-guide/I-8a-aerial-view-of-desert.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC aerial photo of *qanāt* shaft-rings crossing the Iranian desert. Pairs with Diagram C15. **Caution:** Underground desert stream openings are Ramusio-only (Note 3).

### `I-8b` — 12th–13th-century Persian cast-metal hand mirror (`ARTIFACT`)
- **Anchor:** *"Great steel mirrors are forged here, polished bright enough to catch a buyer’s eye"*
- **Target:** `manuscript/assets/public-domain/I-8b-12th-13th-century-persian.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum CC0 photo (Met / V&A / Louvre) of a 12th–13th-c. Seljuk/Ilkhanid polished metal mirror (Note 4).

### `I-8c` — Monumental Oriental plane tree (*Platanus orientalis*) with mottled bark (`PHOTO`)
- **Anchor:** *"One side of its bark shows green, the other white ... rough as a chestnut bur"*
- **Target:** `manuscript/assets/field-guide/I-8c-monumental-oriental-plane-tree.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a plane signed “Chinar, age 400 years (approx.)”; its source gives no location, so the caption no longer says Iran (corrected 2026-12-24). **Caution:** Oriental plane is Marsden/Yule’s proposal; species and site remain disputed (Notes 9–10).

### `I-8d` — Mountain crag and fortress ruins of Alamut, Alborz Mountains (`PHOTO`)
- **Anchor:** *"Behind a massive fortress blocking a narrow mountain pass ... associated with Alamut"*
- **Target:** `manuscript/assets/field-guide/I-8d-mountain-crag-and-fortress.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the rock crag and ruins of Alamut Castle, Qazvin. **Caution:** Secondhand tale; Khurshāh surrendered Alamut in Dec 1256 (Notes 19, 21, 24).

### `I-8e` — The fabled Paradise Garden of the Old Man of the Mountain (`GEN`)
- **Anchor:** *"gilded and painted pavilions, and four conduits running through the grass: cool water alongside wine, milk, and honey"*
- **Target:** `manuscript/assets/plates/I-8e-the-fabled-paradise-garden.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** French Gothic marvel lens (*Livre des merveilles* manner), 4:3; walled orchard, painted pavilions, four streams, waking youth. **Caution:** Explicitly caption as outsider legend (Virani 2021, Notes 13–15, 18), not Nizārī practice.

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
