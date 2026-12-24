# Visual Plan — Chapter III-5: Maabar: Pearls, Suttee, Horses, and St Thomas

**Manuscript:** [ch-05-maabar-st-thomas.md](../../../../manuscript/vol-3/ch-05-maabar-st-thomas.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A17-book-and-coast.svg`, `III-5-pearl-divers.png`.
*Planned additions:* **5** (`PHOTO`: 1, `ARTIFACT`: 2, `PD-ART`: 0, `GEN`: 2)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-5a` | Ware/Artifact | Chola / Pandyan bronze royal or devotee figure | `ARTIFACT` | `manuscript/assets/public-domain/III-5a-chola-pandyan-bronze-royal.jpg` | `65%` (≥ 878 px) |
| [x] | `III-5b` | Custom/Scene | Arabian warhorses landed on the Maabar shore | `GEN` | `manuscript/assets/plates/III-5b-arabian-warhorses-landed-on.png` | `68%` (≥ 918 px) |
| [x] | `III-5c` | Ware/Artifact | South Indian spouted bronze water vessel (*kindi* / *kundikā*) | `ARTIFACT` | `manuscript/assets/public-domain/III-5c-south-indian-spouted-bronze.jpg` | `65%` (≥ 878 px) |
| [x] | `III-5d` | Custom/Scene | The chalk circle around the king’s horse (*dharnā* debt arrest) | `GEN` | `manuscript/assets/plates/III-5d-the-chalk-circle-around.png` | `68%` (≥ 918 px) |
| [x] | `III-5e` | Place | Wild Indian peacocks (*Pavo cristatus*) & Mylapore shrine tradition | `PHOTO` | `manuscript/assets/field-guide/III-5e-wild-indian-peacocks-pavo.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-5a` — Chola / Pandyan bronze royal or devotee figure (`ARTIFACT`)
- **Anchor:** *"bare save for a fine loincloth… broad collar blazing with rubies… 104 large pearls"*
- **Target:** `manuscript/assets/public-domain/III-5a-chola-pandyan-bronze-royal.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Met Open Access / Wikimedia photo of 12th–13th-c. Chola/Pandyan bronze. **Caution:** 104 beads vs. traditional 108; *Pacauta* invocation is Ramusio-only (nn. 10–14).

### `III-5b` — Arabian warhorses landed on the Maabar shore (`GEN`)
- **Anchor:** *"Out from Kisi, Hormos, Esher, Dufar, and Aden sail packed horse-dhows… grooms ladle steamed rice"*
- **Target:** `manuscript/assets/plates/III-5b-arabian-warhorses-landed-on.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Chola temple mural idiom, 4:3, plaster ground, no deities, no script; Gulf horse-boat, Arabian chargers led ashore, Tamil grooms. **Caution:** Farrier-blockade cartel is Polo’s mercantile guess (nn. 20–24).

### `III-5c` — South Indian spouted bronze water vessel (*kindi* / *kundikā*) (`ARTIFACT`)
- **Anchor:** *"hold private bronze flasks high aloft so cool water pours cleanly down the throat without lips brushing the rim"*
- **Target:** `manuscript/assets/public-domain/III-5c-south-indian-spouted-bronze.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum/Wikimedia photo of a traditional South Indian bronze *kindi*. **Caution:** Right-hand eating and no-lip-contact pouring are Ramusio-only, though authentic practice (n. 29).

### `III-5d` — The chalk circle around the king’s horse (*dharnā* debt arrest) (`GEN`)
- **Anchor:** *"Marco swears he once watched even the king check his horse inside a foreign merchant's drawn ring"*
- **Target:** `manuscript/assets/plates/III-5d-the-chalk-circle-around.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Chola temple mural idiom, 4:3, plaster ground, no deities, no script; jewelled king halting his mount inside a white chalk circle drawn by a foreign merchant. **Caution:** Ramusio-only anecdote (n. 33).

### `III-5e` — Wild Indian peacocks (*Pavo cristatus*) & Mylapore shrine tradition (`PHOTO`)
- **Anchor:** *"quiet dusty lanes lead inland to Mailapur… wild peacocks strutted round the saint at prayer"*
- **Target:** `manuscript/assets/field-guide/III-5e-wild-indian-peacocks-pavo.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows a single peacock feather, not birds in Tamil Nadu, and the caption says so (corrected 2026-12-24). **Caution:** Peacock-arrow martyrdom and 1288 granary miracle are local legends; palm tax is Ramusio-only (nn. 39–44).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [x] `make lint` and `make test` pass.
