# Visual Plan — Chapter III-1: Ships of Manzi and the Island of Chipangu

**Manuscript:** [ch-01-ships-chipangu.md](../../../../manuscript/vol-3/ch-01-ships-chipangu.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C12-seagoing-junk.svg`, `A15-invasions-of-japan.svg`, `III-01_kyushu-boarding-detail.jpg`.
*Planned additions:* **5** (`PHOTO`: 1, `ARTIFACT`: 3, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-1a` | Ware/Artifact | Quanzhou Bay Song–Yuan Shipwreck Hull (1974) | `ARTIFACT` | `manuscript/assets/public-domain/III-1a-quanzhou-bay-song-yuan.jpg` | `65%` (≥ 878 px) |
| [x] | `III-1b` | Custom/Scene | Chipangu’s Golden Palace (As Imagined) | `GEN` | `manuscript/assets/plates/III-1b-chipangus-golden-palace-as.png` | `68%` (≥ 918 px) |
| [x] | `III-1c` | Ware/Artifact | 1281 Takashima Wreck Artifact (*Tetsuhau* Bomb or Stone Anchor) | `ARTIFACT` | `manuscript/assets/public-domain/III-1c-1281-takashima-wreck-artifact.jpg` | `65%` (≥ 878 px) |
| [x] | `III-1d` | Ware/Artifact | Kamakura-period Thousand-Armed Avalokiteśvara (Senju Kannon) Statue | `ARTIFACT` | `manuscript/assets/public-domain/III-1d-kamakura-period-thousand-armed.jpg` | `65%` (≥ 878 px) |
| [x] | `III-1e` | Ware/Artifact | Rose-tinted Japanese Akoya sea pearls | `PHOTO` | `manuscript/assets/field-guide/III-1e-rose-tinted-japanese-akoya.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-1a` — Quanzhou Bay Song–Yuan Shipwreck Hull (1974) (`ARTIFACT`)
- **Anchor:** *"hauling a late-thirteenth-century merchantman out of coastal silt near Zayton counted twelve transverse bulkheads"*
- **Target:** `manuscript/assets/public-domain/III-1a-quanzhou-bay-song-yuan.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the excavated hull at Quanzhou Museum of Overseas Communications History. **Caution:** 13 compartments are Ramusio-only (n. 7); keel limber holes qualify strict watertightness (n. 11).

### `III-1b` — Chipangu’s Golden Palace (As Imagined) (`GEN`)
- **Anchor:** *"roofs every ridge and gable with plates of beaten gold… golden flagstones—'a good two fingers thick'"*
- **Target:** `manuscript/assets/plates/III-1b-chipangus-golden-palace-as.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** *Livre des merveilles* European marvel lens, 3:4 portrait, parchment ground, no script. **Caution:** Hearsay marvel exaggerating gilded Japanese temples; Marco never visited Japan (nn. 27–28, 57).

### `III-1c` — 1281 Takashima Wreck Artifact (*Tetsuhau* Bomb or Stone Anchor) (`ARTIFACT`)
- **Anchor:** *"Divers working the seabed off Takashima… raised Chinese-framed hull timbers"*
- **Target:** `manuscript/assets/public-domain/III-1c-1281-takashima-wreck-artifact.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a memorial stone to the Mongol invasions at Takashima, not a wreck find, and the caption says so (corrected 2026-12-24). **Caution:** Book conflates 1274 and 1281 into "1279" (nn. 40–45).

### `III-1d` — Kamakura-period Thousand-Armed Avalokiteśvara (Senju Kannon) Statue (`ARTIFACT`)
- **Anchor:** *"Gilded statues glare down with clustered heads and whole thickets of arms—four, ten, even a thousand hands"*
- **Target:** `manuscript/assets/public-domain/III-1d-kamakura-period-thousand-armed.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a 13th-c. gilded wood Senju Kannon (e.g., Tokyo National Museum; nn. 50–51).

### `III-1e` — Rose-tinted Japanese Akoya sea pearls (`PHOTO`)
- **Anchor:** *"large round rose-coloured pearls that fetch every silver penny a white pearl commands"*
- **Target:** `manuscript/assets/field-guide/III-1e-rose-tinted-japanese-akoya.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC close-up of natural rose-tinted Akoya pearls. **Caution:** Red pearl in a corpse’s mouth is Ramusio-only (n. 30); Columbus annotated this on fol. 57v (n. 31).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
