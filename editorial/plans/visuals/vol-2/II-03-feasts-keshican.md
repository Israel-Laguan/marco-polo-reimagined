# Visual Plan — Chapter II-3: Feasts, Robes, and the Twelve Thousand Keshican

**Manuscript:** [ch-03-feasts-keshican.md](../../../../manuscript/vol-2/ch-03-feasts-keshican.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `C3-keshig.svg`, `II-03_omont1907-pl43-f39r.jpg`, `II-3-white-feast-procession.png`.
*Planned additions:* **5** (`PHOTO`: 0, `ARTIFACT`: 3, `PD-ART`: 0, `GEN`: 2)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-3a` | Ware/Artifact | Yuan *nasīj* imperial dragon cloth-of-gold (*jisün* fabric) | `ARTIFACT` | `manuscript/assets/public-domain/II-3a-yuan-nas-j-imperial.jpg` | `65%` (≥ 878 px) |
| [x] | `II-3b` | Ware/Artifact | The 1265 *Dushan* Jade Wine Basin (*Dushan Dayuhai*) | `ARTIFACT` | `manuscript/assets/public-domain/II-3b-the-1265-dushan-jade.jpg` | `65%` (≥ 878 px) |
| [x] | `II-3c` | Ware/Artifact | Yuan gilt-silver banquet tableware (stem-cup, saucer, dish) | `ARTIFACT` | `manuscript/assets/public-domain/II-3c-yuan-gilt-silver-banquet.jpg` | `65%` (≥ 878 px) |
| [x] | `II-3d` | Custom/Scene | Threshold wardens and silk-muffled cupbearers in the banquet hall | `GEN` | `manuscript/assets/plates/II-3d-threshold-wardens-and-silk.png` | `68%` (≥ 918 px) |
| [x] | `II-3e` | Custom/Scene | Unchained "lion" (tiger) kneeling before Cublay’s dais | `GEN` | `manuscript/assets/plates/II-3e-unchained-lion-tiger-kneeling.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-3a` — Yuan *nasīj* imperial dragon cloth-of-gold (*jisün* fabric) (`ARTIFACT`)
- **Anchor:** *"twelve thousand barons and knights sit clad in silk-and-gold robes... chisun"*
- **Target:** `manuscript/assets/public-domain/II-3a-yuan-nas-j-imperial.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Met Open Access CC0 (`Met 2012.399`, dragon cloth of gold; S-22 cue C24; distinct from `I-5a`). **Caution:** 13 annual distributions (156,000 suits) and 10,000-bezant price are inflated (Notes 14–15, 18).

### `II-3b` — The 1265 *Dushan* Jade Wine Basin (*Dushan Dayuhai*) (`ARTIFACT`)
- **Anchor:** *"a colossal golden cistern holding enough wine or fermented mare's milk to fill a tavern cask"*
- **Target:** `manuscript/assets/public-domain/II-3b-the-1265-dushan-jade.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Khubilai’s surviving 1265 carved jade wine basin in Tuancheng, Beijing. **Caution:** Polo describes a golden cistern (partly Ramusio-only), while Odoric saw a giant jade jar (Note 6).

### `II-3c` — Yuan gilt-silver banquet tableware (stem-cup, saucer, dish) (`ARTIFACT`)
- **Anchor:** *"a heavy gold pitcher called a vernique... flanked by two deep golden drinking cups with handles"*
- **Target:** `manuscript/assets/public-domain/II-3c-yuan-gilt-silver-banquet.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a Liao silver ewer with warming bowl and a Yuan silver cup, not the Met tableware, and the caption says so (corrected 2026-12-24). **Caution:** Surviving Yuan court vessels are gilt-silver rather than pure solid gold on Polo’s epic scale (Note 7).

### `II-3d` — Threshold wardens and silk-muffled cupbearers in the banquet hall (`GEN`)
- **Anchor:** *"two colossal wardens armed with heavy staves... tie cloths of fine silk and beaten gold thread over their mouths"*
- **Target:** `manuscript/assets/plates/II-3d-threshold-wardens-and-silk.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (YC; S-22 cues C1, C2), 4:3; tall *dahan* wardens at threshold, kneeling servers wearing gold-silk mouth-mufflers. **Caution:** Threshold penalty is Ramusio-only (corroborated by Carpini/Rubruck/Odoric; Notes 9–11).

### `II-3e` — Unchained "lion" (tiger) kneeling before Cublay’s dais (`GEN`)
- **Anchor:** *"an unchained lion is led into the banquet hall... lies quietly down at the Emperor’s feet"*
- **Target:** `manuscript/assets/plates/II-3e-unchained-lion-tiger-kneeling.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan court painting (YC; S-22 cues C1, C3), 4:3; striped Asian tiger resting before the dais (medieval "lion" = tiger). **Caution:** Literary theatre corroborated in type by Odoric’s mummers (Note 27).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
