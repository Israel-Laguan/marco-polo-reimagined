# Visual Plan — Chapter II-5: Ahmad the Bailo, Paper Money, Posts, Coal, and Charity

**Manuscript:** [ch-05-ahmad-paper-coal.md](../../../../manuscript/vol-2/ch-05-ahmad-paper-coal.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-5-paper-money.png`, `II-05_zhiyuan-2-guan-note-and-plate.jpg`, `C1-paper-money.svg`, `C2-yam.svg`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 2)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-5a` | Custom/Scene | *Yam* foot-runner with brass bell-girdle at a relay booth | `GEN` | `manuscript/assets/plates/II-5a-yam-foot-runner-with.png` | `68%` (≥ 918 px) |
| [x] | `II-5b` | Animal/Flora | Paper mulberry (*Broussonetia papyrifera*) bark and leaves | `PHOTO` | `manuscript/assets/field-guide/II-5b-paper-mulberry-broussonetia-papyrifera.jpg` | `65%` (≥ 878 px) |
| [x] | `II-5c` | Ware/Artifact | North China anthracite coal ("black burning stones") | `PHOTO` | `manuscript/assets/field-guide/II-5c-north-china-anthracite-coal.jpg` | `65%` (≥ 878 px) |
| [x] | `II-5d` | Ware/Artifact | Yuan printed almanac (*Tacuin*) or Guo Shoujing astronomical instrument | `ARTIFACT` | `manuscript/assets/public-domain/II-5d-yuan-printed-almanac-tacuin.jpg` | `65%` (≥ 878 px) |
| [x] | `II-5e` | Custom/Scene | Midnight assassination of Ahmad Fanakati (*Achmath*) in Dadu | `GEN` | `manuscript/assets/plates/II-5e-midnight-assassination-of-ahmad.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-5a` — *Yam* foot-runner with brass bell-girdle at a relay booth (`GEN`)
- **Anchor:** *"Foot-runners wearing wide bell-girdles sprint three-mile stages between small relay booths"*
- **Target:** `manuscript/assets/plates/II-5a-yam-foot-runner-with.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan woodblock (*Quanxiang pinghua*, 1321–23) idiom, wide panel; runner handing wrapped packet to clerk (no script). **Caution:** 300,000 horses and 10,000 stations are inflated (Notes 21–23).

### `II-5b` — Paper mulberry (*Broussonetia papyrifera*) bark and leaves (`PHOTO`)
- **Anchor:** *"strip the pale inner bast from between the wood and rough bark of the mulberry tree"*
- **Target:** `manuscript/assets/field-guide/II-5b-paper-mulberry-broussonetia-papyrifera.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the fruits and leaves, not the bark, and the caption says so (corrected 2026-12-24). **Caution:** Note 13 clarifies papermakers used paper mulberry, distinct from silkworm white mulberry (*Morus alba*).

### `II-5c` — North China anthracite coal ("black burning stones") (`PHOTO`)
- **Anchor:** *"dig black stones out of the mountains and lay them on their hearths"*
- **Target:** `manuscript/assets/field-guide/II-5c-north-china-anthracite-coal.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of lustrous anthracite coal. **Caution:** Thrice-weekly hot baths link is Ramusio-only (Notes 30–31).

### `II-5d` — Yuan printed almanac (*Tacuin*) or Guo Shoujing astronomical instrument (`ARTIFACT`)
- **Anchor:** *"a single Venetian groat buys a little printed Tacuin weather-almanac"*
- **Target:** `manuscript/assets/public-domain/II-5d-yuan-printed-almanac-tacuin.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the 1276 Gaocheng observatory, not a printed almanac, and the caption says so (replaced 2026-12-24; the earlier photo showed a modern bust of Guo Shoujing). **Caution:** *Tacuin* passage and 5,000 astrologers are Ramusio-only (Note 35).

### `II-5e` — Midnight assassination of Ahmad Fanakati (*Achmath*) in Dadu (`GEN`)
- **Anchor:** *"Inside the great hall, lamps blaze round a figure seated high on the dais... Chenchu swings a sword"*
- **Target:** `manuscript/assets/plates/II-5e-midnight-assassination-of-ahmad.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan woodblock (*pinghua*) or court painting, 4:3; torchlit hall, impostor prince on dais, bearded Central Asian minister kneeling. **Caution:** Entire Ahmad episode is Ramusio-only; *Yuan shi* gives Wang Zhu a copper mace, and *Po-lo* was Bolad, not Marco (Notes 1, 8, 12).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
