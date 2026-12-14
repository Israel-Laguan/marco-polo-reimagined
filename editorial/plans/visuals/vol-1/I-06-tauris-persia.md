# Visual Plan — Chapter I-6: Tauris, Persia of the Three Kings, and the Eight Kingdoms

**Manuscript:** [ch-06-tauris-persia.md](../../../../manuscript/vol-1/ch-06-tauris-persia.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `I-6-saba-magi-tombs.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-6a` | Place | Vaulted brick domes and skylights of the Tabriz Historic Bazaar | `PHOTO` | `manuscript/assets/field-guide/I-6a-vaulted-brick-domes-and.jpg` | `65%` (≥ 878 px) |
| [x] | `I-6b` | Custom/Scene | The Three Magi peer into the well as fire drops from heaven | `GEN` | `manuscript/assets/plates/I-6b-the-three-magi-peer.png` | `68%` (≥ 918 px) |
| [x] | `I-6c` | Animal/Flora | Asiatic wild asses (*Equus hemionus*), Negev comparandum | `PHOTO` | `manuscript/assets/field-guide/I-6c-asiatic-wild-asses-negev.jpg` | `65%` (≥ 878 px) |
| [x] | `I-6d` | Ware/Artifact | Dated 1266 Kashan lustre star tile showing Persian courtly couple | `ARTIFACT` | `manuscript/assets/public-domain/I-6d-dated-1266-kashan-lustre.jpg` | `65%` (≥ 878 px) |
| [x] | `I-6e` | Place | Desert brick caravanserai on the Yazd–Kerman plain | `PHOTO` | `manuscript/assets/field-guide/I-6e-desert-brick-caravanserai-on.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-6a` — Vaulted brick domes and skylights of the Tabriz Historic Bazaar (`PHOTO`)
- **Anchor:** *"turns up again under the vaulted skylights of Tauris (Tabriz)"*
- **Target:** `manuscript/assets/field-guide/I-6a-vaulted-brick-domes-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Tabriz Bazaar (UNESCO). **Caution:** Rebuilt after the 1780 earthquake; illustrates the enduring vaulted bazaar layout of Ilkhanid Tabriz (Notes 1–2).

### `I-6b` — The Three Magi peer into the well as fire drops from heaven (`GEN`)
- **Anchor:** *"they toss it down a well, and straightway fire drops from heaven into the water"*
- **Target:** `manuscript/assets/plates/I-6b-the-three-magi-peer.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Ilkhanid Persian painting (*Jami' al-Tawarikh* manner), 4:3; three crowned kings in Persian robes leaning over a brick wellhead as flame descends; no script. **Caution:** Syncretic legend combining Epiphany with Zoroastrian fire lore (Notes 13–16).

### `I-6c` — Asiatic wild asses (*Equus hemionus*), Negev comparandum (`PHOTO`)
- **Anchor:** *"wild asses bound through the scrub"*
- **Target:** `manuscript/assets/field-guide/I-6c-asiatic-wild-asses-negev.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Asiatic wild asses in the Negev, Israel, used as a comparison for the Persian route (Note 26).

### `I-6d` — Dated 1266 Kashan lustre star tile showing Persian courtly couple (`ARTIFACT`)
- **Anchor:** *"weavers turning out silk and cloth of gold"* / Persian dress
- **Target:** `manuscript/assets/public-domain/I-6d-dated-1266-kashan-lustre.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Cleveland Museum of Art CC0 (`1915.524`, dated 1266; S-22 cue C36) or Met `12.49.4` Ilkhanid phoenix tile (C35). Exact period evidence for Ilkhanid dress and silks.

### `I-6e` — Desert brick caravanserai on the Yazd–Kerman plain (`PHOTO`)
- **Anchor:** *"seven days across a level plain offer only three roofed halts for the night"*
- **Target:** `manuscript/assets/field-guide/I-6e-desert-brick-caravanserai-on.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a fortified Persian desert caravanserai (e.g., Ribat-i Sharaf or Zein-o-din). **Caution:** Date the photographed building clearly as an architectural comparandum (Note 26).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
