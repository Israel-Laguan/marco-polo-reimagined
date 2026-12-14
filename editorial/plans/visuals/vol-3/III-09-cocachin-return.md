# Visual Plan — Chapter III-9: The Princess Cocachin: Departure, Sea Passage, and the Way Home

**Manuscript:** [ch-09-cocachin-return.md](../../../../manuscript/vol-3/ch-09-cocachin-return.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-9-court-farewell-two-tablets.png`, `A16-cocachin-return.svg`, `C11-monsoon-cocachin.svg`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-9a` | Ware/Artifact | Yuan-era Mongol noblewoman’s *boqta* bridal headdress (archaeological/portrait) | `ARTIFACT` | `manuscript/assets/public-domain/III-9a-yuan-era-mongol-noblewomans.jpg` | `65%` (≥ 878 px) |
| [x] | `III-9b` | Custom/Scene | Cocachin’s farewell to the Polos at Ghazan’s camp | `GEN` | `manuscript/assets/plates/III-9b-cocachins-farewell-to-the.png` | `68%` (≥ 918 px) |
| [x] | `III-9c` | Ware/Artifact | Surviving leaf of the *Yongle dadian* | `ARTIFACT` | `manuscript/assets/public-domain/III-9c-surviving-leaf-of-the.jpg` | `65%` (≥ 878 px) |
| [x] | `III-9d` | Place | Trabzon (Trebizond) medieval ramparts & Black Sea coast | `PHOTO` | `manuscript/assets/field-guide/III-9d-trabzon-trebizond-medieval-ramparts.jpg` | `65%` (≥ 878 px) |
| [x] | `III-9e` | Place | Negropont (Chalkida, Euboea) & the Euripus Strait | `PHOTO` | `manuscript/assets/field-guide/III-9e-negropont-chalkida-euboea-the.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-9a` — Yuan-era Mongol noblewoman’s *boqta* bridal headdress (archaeological/portrait) (`ARTIFACT`)
- **Anchor:** *"escorting the young Mongol princess Cocachin to become the Ilkhan’s bride"*
- **Target:** `manuscript/assets/public-domain/III-9a-yuan-era-mongol-noblewomans.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum/Wikimedia photo of a Yuan birch-bark/silk *boqta* headdress (Inner Mongolia Museum) or Yuan imperial consort portrait (avoids duplicating `I-2d`'s *paiza*). **Caution:** Unmarried Cocachin wore braids until her marriage to Ghazan at Abhar (S-05).

### `III-9b` — Cocachin’s farewell to the Polos at Ghazan’s camp (`GEN`)
- **Anchor:** *"outside those Khorasan felt tents… Cocachin wept bitterly, looking upon the three Venetians like fathers"*
- **Target:** `manuscript/assets/plates/III-9b-cocachins-farewell-to-the.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Ilkhanid *Jami' al-Tawarikh* idiom, 4:3, paper ground (S-22 cue C6, no Safavid turbans, no script). **Caution:** Rashīd al-Dīn places the marriage at Abhar, not Khorasan/Dry Tree, and never names the Polos; Arbre Sec is Ramusio-only (nn. 20–23).

### `III-9c` — Surviving leaf of the *Yongle dadian* (`ARTIFACT`)
- **Anchor:** *"A Chinese court order preserved in the Yongle dadian likewise lists provisioning for Oulatay, Apusca, and Coja"*
- **Target:** `manuscript/assets/public-domain/III-9c-surviving-leaf-of-the.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia / LoC PD photo of an original Ming *Yongle dadian* leaf. **Caution:** Names the three Persian envoys but never mentions the Polos; departure year (1290/91 vs. 1292) is debated (nn. 13, 22).

### `III-9d` — Trabzon (Trebizond) medieval ramparts & Black Sea coast (`PHOTO`)
- **Anchor:** *"At Trebizond (Trabzon) on the Black Sea… nearly four thousand hyperpera lost"*
- **Target:** `manuscript/assets/field-guide/III-9d-trabzon-trebizond-medieval-ramparts.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Trabzon’s Byzantine fortress walls and coast (Maffeo Polo’s 1310 will, n. 27).

### `III-9e` — Negropont (Chalkida, Euboea) & the Euripus Strait (`PHOTO`)
- **Anchor:** *"sailed onward past Constantinople (Istanbul) and Negropont (Chalkida on Euboea), stepping onto the paving stones of Venice in 1295"*
- **Target:** `manuscript/assets/field-guide/III-9e-negropont-chalkida-euboea-the.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Euripus Strait at Chalkida (n. 28).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
