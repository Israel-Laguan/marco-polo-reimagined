# Visual Plan — Chapter III-7: Male and Female, Scotra, Madeigascar, Zanghibar, Abash

**Manuscript:** [ch-07-male-abash.md](../../../../manuscript/vol-3/ch-07-male-abash.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-7-rukh-elephant.png`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-7a` | Place | Socotra limestone coast & highlands | `PHOTO` | `manuscript/assets/field-guide/III-7a-socotra-limestone-coast-highlands.jpg` | `65%` (≥ 878 px) |
| [x] | `III-7b` | Ware/Artifact | Raw sperm-whale ambergris | `PHOTO` | `manuscript/assets/field-guide/III-7b-raw-sperm-whale-ambergris.jpg` | `65%` (≥ 878 px) |
| [x] | `III-7c` | Animal/Flora | Sub-fossil *Aepyornis* (elephant bird) egg | `ARTIFACT` | `manuscript/assets/public-domain/III-7c-sub-fossil-aepyornis-elephant.jpg` | `65%` (≥ 878 px) |
| [x] | `III-7d` | Animal/Flora | Reticulated giraffe & Somali black-headed white sheep | `PHOTO` | `manuscript/assets/field-guide/III-7d-reticulated-giraffe-somali-black.jpg` | `65%` (≥ 878 px) |
| [x] | `III-7e` | Place | Ethiopian highland rock-hewn church (Lalibela/Tigray) or 13th–14th c. gospel leaf | `ARTIFACT` | `manuscript/assets/public-domain/III-7e-ethiopian-highland-rock-hewn.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-7a` — Socotra limestone coast & highlands (`PHOTO`)
- **Anchor:** *"Five hundred miles further south looms Scotra (Socotra), a rocky ocean crossroads"*
- **Target:** `manuscript/assets/field-guide/III-7a-socotra-limestone-coast-highlands.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Socotra’s rocky coast/escarpment (nn. 7–8).

### `III-7b` — Raw sperm-whale ambergris (`PHOTO`)
- **Anchor:** *"render clear lamp-oil from the head, and slice grey ambergris out of its belly"*
- **Target:** `manuscript/assets/field-guide/III-7b-raw-sperm-whale-ambergris.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia/museum photo of raw grey ambergris. **Caution:** Floating *bottesella* whaling is Ramusio-only; ambergris forms in the lower intestine around squid beaks, not the stomach (nn. 10–11).

### `III-7c` — Sub-fossil *Aepyornis* (elephant bird) egg (`ARTIFACT`)
- **Anchor:** *"one single Ruc wing-feather… measuring ninety spans long"*
- **Target:** `manuscript/assets/public-domain/III-7c-sub-fossil-aepyornis-elephant.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia museum photo of a giant Malagasy *Aepyornis maximus* egg (noting raphia-palm midribs traded as *rukh* quills). **Caution:** *Rukh* is Arab seafaring legend; "Madeigascar" conflates Mogadishu with Madagascar (nn. 13, 16, 18–21).

### `III-7d` — Reticulated giraffe & Somali black-headed white sheep (`PHOTO`)
- **Anchor:** *"white-bodied sheep crowned cleanly with pitch-black heads… quiet roadside sketch of the giraffe"*
- **Target:** `manuscript/assets/field-guide/III-7d-reticulated-giraffe-somali-black.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows two male reticulated giraffes at San Francisco Zoo, with no sheep (nn. 23–24, 26–27), and the caption says so (corrected 2026-12-24).

### `III-7e` — Ethiopian highland rock-hewn church (Lalibela/Tigray) or 13th–14th c. gospel leaf (`ARTIFACT`)
- **Anchor:** *"Step ashore at last upon the cool plateau of Abash (Ethiopian highlands)"*
- **Target:** `manuscript/assets/public-domain/III-7e-ethiopian-highland-rock-hewn.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the Church of Saint George, Lalibela, and the caption says so (corrected 2026-12-24). **Caution:** "Baptism with fire" conflates scarification with religious rites; 1288 Aden war is unverified (nn. 29–31, 35, 38).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
