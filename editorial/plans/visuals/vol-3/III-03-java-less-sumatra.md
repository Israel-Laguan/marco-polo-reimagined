# Visual Plan — Chapter III-3: Java the Less: Ferlec to Fansur — Sumatran Kingdoms

**Manuscript:** [ch-03-java-less-sumatra.md](../../../../manuscript/vol-3/ch-03-java-less-sumatra.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-3-samara-camp.png`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-3a` | Animal/Flora | Sumatran rhinoceros (*Dicerorhinus sumatrensis*) | `PHOTO` | `manuscript/assets/field-guide/III-3a-sumatran-rhinoceros-dicerorhinus-sumatrensis.jpg` | `65%` (≥ 878 px) |
| [x] | `III-3b` | Place | Gravestone of Sultan Malik al-Salih (1297), Samudera Pasai | `ARTIFACT` | `manuscript/assets/public-domain/III-3b-gravestone-of-sultan-malik.jpg` | `65%` (≥ 878 px) |
| [x] | `III-3c` | Animal/Flora | Traditional palm-toddy tapping | `PHOTO` | `manuscript/assets/field-guide/III-3c-traditional-palm-toddy-tapping.jpg` | `65%` (≥ 878 px) |
| [x] | `III-3d` | Animal/Flora | Asian sappanwood (*Biancaea sappan*, "brazilwood") | `PHOTO` | `manuscript/assets/field-guide/III-3d-asian-sappanwood-biancaea-sappan.jpg` | `65%` (≥ 878 px) |
| [x] | `III-3e` | Custom/Scene | Sago palm trunk splitting & starch washing (*Metroxylon sagu*) | `PHOTO` | `manuscript/assets/field-guide/III-3e-sago-palm-trunk-splitting.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-3a` — Sumatran rhinoceros (*Dicerorhinus sumatrensis*) (`PHOTO`)
- **Anchor:** *"stiff black buffalo hair caked thick with river mud… Meet the Book's real unicorn"*
- **Target:** `manuscript/assets/field-guide/III-3a-sumatran-rhinoceros-dicerorhinus-sumatrensis.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a mud-coated Sumatran (or Javan) rhino. **Caution:** Scholars weigh Sumatran vs. Javan traits; pinning prey beneath knees is Ramusio-only (nn. 9–11).

### `III-3b` — Gravestone of Sultan Malik al-Salih (1297), Samudera Pasai (`ARTIFACT`)
- **Anchor:** *"an inscribed royal gravestone marks Muslim ruler Malik al-Salih's death at Samudera in 1297"*
- **Target:** `manuscript/assets/public-domain/III-3b-gravestone-of-sultan-malik.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the *Batu Aceh* tombstone in Aceh. **Caution:** Polo calls Samara’s townsfolk "idolaters"; scholars debate whether the extant stone is contemporary or a later replacement (nn. 20–21).

### `III-3c` — Traditional palm-toddy tapping (`PHOTO`)
- **Anchor:** *"a tapper slices a green bough and hangs an earthen jar beneath the wound"*
- **Target:** `manuscript/assets/field-guide/III-3c-traditional-palm-toddy-tapping.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed image is an early-19th-c. Indian painting of a sugar palm (*Borassus flabellifer*), not a tapper at work, and the caption says so (corrected 2026-12-24). **Caution:** Medical praise against dropsy/consumption/spleen is Ramusio-only (n. 18).

### `III-3d` — Asian sappanwood (*Biancaea sappan*, "brazilwood") (`PHOTO`)
- **Anchor:** *"orderly fields of red brazilwood (Asian sappanwood)… packed a pouch of that red dyewood seed home to Venice"*
- **Target:** `manuscript/assets/field-guide/III-3d-asian-sappanwood-biancaea-sappan.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of *Biancaea sappan* red heartwood chips. **Caution:** Distinct from South American brazilwood; Marco’s Venetian planting trial is unverified (nn. 26–27).

### `III-3e` — Sago palm trunk splitting & starch washing (*Metroxylon sagu*) (`PHOTO`)
- **Anchor:** *"split the tall trunks down the centre, and scoop out massive cores stuffed with fibrous white pith… crisp flat loaves"*
- **Target:** `manuscript/assets/field-guide/III-3e-sago-palm-trunk-splitting.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows sago palm fruit, not pith washing, and the caption says so (corrected 2026-12-24; first-person plural camp experience in F, nn. 30–31).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
