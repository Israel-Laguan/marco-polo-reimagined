# Visual Plan — Chapter II-2: Person, Wives, Sons, and the Palace Inside the Walls

**Manuscript:** [ch-02-person-palace.md](../../../../manuscript/vol-2/ch-02-person-palace.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `II-2-green-mount.png`, `A9-dadu-city-plan.svg`.
*Planned additions:* **5** (`PHOTO`: 3, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-2a` | Place | Surviving Yuan Dadu rammed-earth city wall (*Tucheng*) | `PHOTO` | `manuscript/assets/field-guide/II-2a-surviving-yuan-dadu-rammed.jpg` | `65%` (≥ 878 px) |
| [x] | `II-2b` | Ware/Artifact | Yuan polychrome glazed roof tiles (*liuli*) from Dadu | `ARTIFACT` | `manuscript/assets/public-domain/II-2b-yuan-polychrome-glazed-roof.jpg` | `65%` (≥ 878 px) |
| [x] | `II-2c` | Animal/Flora | Sika deer (*Cervus nippon*) in northern parkland | `PHOTO` | `manuscript/assets/field-guide/II-2c-sika-deer-cervus-nippon.jpg` | `65%` (≥ 878 px) |
| [x] | `II-2d` | Place | Qionghua Island and Taiye Lake (Beihai Park), Beijing | `PHOTO` | `manuscript/assets/field-guide/II-2d-qionghua-island-and-taiye.jpg` | `65%` (≥ 878 px) |
| [x] | `II-2e` | Custom/Scene | Midnight curfew lantern-bearer hailed by Dadu gate patrol | `GEN` | `manuscript/assets/plates/II-2e-midnight-curfew-lantern-bearer.png` | `68%` (≥ 918 px) |

## Slot Briefs & Historical Cautions

### `II-2a` — Surviving Yuan Dadu rammed-earth city wall (*Tucheng*) (`PHOTO`)
- **Anchor:** *"battered mud-brick wall ten paces thick at its turf footing"*
- **Target:** `manuscript/assets/field-guide/II-2a-surviving-yuan-dadu-rammed.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Yuan Dadu City Wall Ruins Park, Beijing. **Caution:** Polo’s 24-mile circuit and 12 gates overstate excavated Dadu’s 11 gates (Notes 38–39).

### `II-2b` — Yuan polychrome glazed roof tiles (*liuli*) from Dadu (`ARTIFACT`)
- **Anchor:** *"glazed roof tiles fired red, yellow, green, and sapphire blue like polished crystal"*
- **Target:** `manuscript/assets/public-domain/II-2b-yuan-polychrome-glazed-roof.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia/Capital Museum/Met photo of Yuan green/yellow/blue glazed ridge tiles. **Caution:** Avoid Ming/Qing yellow-only roofs; Dadu excavations confirm polychrome glazes (Note 24).

### `II-2c` — Sika deer (*Cervus nippon*) in northern parkland (`PHOTO`)
- **Anchor:** *"white deer, timid gazelles, sleek squirrels, and the small antlerless buck"*
- **Target:** `manuscript/assets/field-guide/II-2c-sika-deer-cervus-nippon.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of *Cervus nippon* (avoids duplicating `I-12e`'s musk deer while illustrating the imperial hunting park fauna, Note 26).

### `II-2d` — Qionghua Island and Taiye Lake (Beihai Park), Beijing (`PHOTO`)
- **Anchor:** *"a broad artificial lake teeming with prized fish... A single bowshot north rises a steep tree-clad mound"*
- **Target:** `manuscript/assets/field-guide/II-2d-qionghua-island-and-taiye.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Taiye Lake and Qionghua Island. **Caution:** Explicitly flag that the White Dagoba (*Baita*) is a 1651 Qing addition absent in Cublay’s day (Notes 28–31).

### `II-2e` — Midnight curfew lantern-bearer hailed by Dadu gate patrol (`GEN`)
- **Anchor:** *"only someone hurrying for a physician or a midwife... must swing a lit paper lantern"*
- **Target:** `manuscript/assets/plates/II-2e-midnight-curfew-lantern-bearer.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Yuan *jiehua* / court ink-and-colour idiom, 4:3; straight boulevard, timber gatehouse, Yuan guards (no Ming/Qing roofs). **Caution:** 1,000 guards/gate is inflated; "suspicion toward conquered subjects" is Ramusio-only (Notes 42–44).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
