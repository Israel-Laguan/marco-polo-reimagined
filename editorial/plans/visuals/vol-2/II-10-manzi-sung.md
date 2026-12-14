# Visual Plan — Chapter II-10: Eastward to Manzi: Canal Cities and the Fall of the Sung

**Manuscript:** [ch-10-manzi-sung.md](../../../../manuscript/vol-2/ch-10-manzi-sung.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A12-canal-spine.svg`, `II-10-song-envoys.png`, `B4-song-endgame.svg`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 0, `PD-ART`: 2, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-10a` | Place | Grand Canal watershed / Nanwang hydraulic complex near Sinjumatu (Jining) | `PHOTO` | `manuscript/assets/field-guide/II-10a-grand-canal-watershed-nanwang.jpg` | `65%` (≥ 878 px) |
| [x] | `II-10b` | Custom/Scene | Yuan coastal salt-earth leaching and brine boiling (*Aobo tu*, c. 1334) | `PD-ART` | `manuscript/assets/public-domain/II-10b-yuan-coastal-salt-earth.jpg` | `65%` (≥ 878 px) |
| [x] | `II-10c` | Place | Daming Lake, Jinan (Chinangli) — site of Li Tan’s 1262 downfall | `PHOTO` | `manuscript/assets/field-guide/II-10c-daming-lake-jinan-chinangli.jpg` | `65%` (≥ 878 px) |
| [x] | `II-10d` | Custom/Scene | Southern Song imperial portrait of Emperor Duzong (r. 1264–1274) | `PD-ART` | `manuscript/assets/public-domain/II-10d-southern-song-imperial-portrait.jpg` | `65%` (≥ 878 px) |
| [x] | `II-10e` | Custom/Scene | Foundling officers logging birth horoscopes for exposed infants in Kinsay | `GEN` | `manuscript/assets/plates/II-10e-foundling-officers-logging-birth.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-10a` — Grand Canal watershed / Nanwang hydraulic complex near Sinjumatu (Jining) (`PHOTO`)
- **Anchor:** *"At Sinjumatu (Jining)... local builders have split it cleanly in two beside the wharves"*
- **Target:** `manuscript/assets/field-guide/II-10a-grand-canal-watershed-nanwang.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Grand Canal at Jining / Nanwang Archaeological Site. **Caution:** Surviving Nanwang masonry is largely Ming (1411), though the Yuan watershed canal already split waters here (Note 16).

### `II-10b` — Yuan coastal salt-earth leaching and brine boiling (*Aobo tu*, c. 1334) (`PD-ART`)
- **Anchor:** *"shovel sharp saline earth from the tidal flats... ladle that bitter liquor into wide iron pans"*
- **Target:** `manuscript/assets/public-domain/II-10b-yuan-coastal-salt-earth.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia PD illustration from Chen Chun’s Yuan *Aobo tu* (c. 1334) or Ming *Tiangong Kaiwu* (1637, clearly labelled as later comparandum; Note 6).

### `II-10c` — Daming Lake, Jinan (Chinangli) — site of Li Tan’s 1262 downfall (`PHOTO`)
- **Anchor:** *"The real uprising erupted early in 1262... Litan fortified Chinangli... threw himself into a lake"*
- **Target:** `manuscript/assets/field-guide/II-10c-daming-lake-jinan-chinangli.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Daming Lake, Jinan. **Caution:** Polo conflates Jinan with Yanzhou and misdates the revolt to 1273 (Notes 10–13).

### `II-10d` — Southern Song imperial portrait of Emperor Duzong (r. 1264–1274) (`PD-ART`)
- **Anchor:** *"Its sovereign wore the title Facfur—the Book’s name for the Song emperor Duzong"*
- **Target:** `manuscript/assets/public-domain/II-10d-southern-song-imperial-portrait.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia PD-Art copy of NPM Taipei hanging-scroll portrait of Emperor Duzong. **Caution:** Polo compresses Duzong and child emperor Gong’s 1276 surrender into one flight (Notes 26, 33–35).

### `II-10e` — Foundling officers logging birth horoscopes for exposed infants in Kinsay (`GEN`)
- **Anchor:** *"Facfur’s officers gathered the babies... Clerks logged the exact hour and planetary sign of each birth on slips"*
- **Target:** `manuscript/assets/plates/II-10e-foundling-officers-logging-birth.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Southern Song academy idiom (Ma Yuan / Xia Gui silk album-leaf), 4:3; clerks in Song robes with slips (no script), wet nurses with infants. **Caution:** Song foundling homes (*ciyou ju*) are real, but 20,000/year is golden-age folklore (Notes 36–39).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
