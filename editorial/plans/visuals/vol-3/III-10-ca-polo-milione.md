# Visual Plan — Chapter III-10: Ca’ Polo, *Milione*, and the City That Would Not Believe

**Manuscript:** [ch-10-ca-polo-milione.md](../../../../manuscript/vol-3/ch-10-ca-polo-milione.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-10-tartar-coat-jewels.png`.
*Planned additions:* **5** (`PHOTO`: 1, `ARTIFACT`: 2, `PD-ART`: 2, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-10a` | Place | *Arco del Milion*, Corte Seconda del Milion, Venice | `PHOTO` | `manuscript/assets/field-guide/III-10a-arco-del-milion-corte.jpg` | `65%` (≥ 878 px) |
| [x] | `III-10b` | Ware/Artifact | Marco Polo’s will of 9 January 1324 | `ARTIFACT` | `manuscript/assets/public-domain/III-10b-marco-polos-will-of.jpg` | `65%` (≥ 878 px) |
| [x] | `III-10c` | Ware/Artifact | Dried deer musk pod (*Moschus*) & apothecary aromatics | `ARTIFACT` | `manuscript/assets/public-domain/III-10c-dried-deer-musk-pod.jpg` | `65%` (≥ 878 px) |
| [x] | `III-10d` | Ware/Artifact | Pietro d’Abano’s *Conciliator* diagram of Marco’s southern star | `PD-ART` | `manuscript/assets/public-domain/III-10d-pietro-dabanos-conciliator-diagram.jpg` | `65%` (≥ 878 px) |
| [x] | `III-10e` | Custom/Scene | 1477 Nuremberg woodcut portrait of Marco Polo | `PD-ART` | `manuscript/assets/public-domain/III-10e-1477-nuremberg-woodcut-portrait.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-10a` — *Arco del Milion*, Corte Seconda del Milion, Venice (`PHOTO`)
- **Anchor:** *"ancestral house in San Giovanni Grisostomo… stairways, porticoes, and chambers beside his house"*
- **Target:** `manuscript/assets/field-guide/III-10a-arco-del-milion-corte.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of the Veneto-Byzantine archway in Corte del Milion, Venice (nn. 2, 13).

### `III-10b` — Marco Polo’s will of 9 January 1324 (`ARTIFACT`)
- **Anchor:** *"the priest-notary Giovanni Giustiniani climbed the stairs to take the will of an ailing Marco Polo"*
- **Target:** `manuscript/assets/public-domain/III-10b-marco-polos-will-of.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** 19th-c. PD facsimile (Yule/Cicogna) of Marciana Cod. Lat. V, 58 (=2437), no. 33 (avoids Italian heritage fees). **Caution:** Do not imply freed servant Pietro "of the Tartars" came from Asia with Marco (nn. 27–28).

### `III-10c` — Dried deer musk pod (*Moschus*) & apothecary aromatics (`ARTIFACT`)
- **Anchor:** *"sued his agent Paulo Girardo over a pound and a half of fine musk… estate inventory"*
- **Target:** `manuscript/assets/public-domain/III-10c-dried-deer-musk-pod.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia/museum photo of a dried musk pod visualizing the 1311 *Petizion* lawsuit and 1324/1366 estate keepsakes (nn. 11–12, 32).

### `III-10d` — Pietro d’Abano’s *Conciliator* diagram of Marco’s southern star (`PD-ART`)
- **Anchor:** *"In his medical Conciliator, Pietro d'Abano… recorded Marco's sketch of a great faint tailed star"*
- **Target:** `manuscript/assets/public-domain/III-10d-pietro-dabanos-conciliator-diagram.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** PD scan from an early printed *Conciliator* (or Yule Intro. § 77 reproduction). **Caution:** Meeting c. 1300–03; whether Marco sketched a comet, Magellanic Clouds, or Southern Cross remains open (nn. 23–24).

### `III-10e` — 1477 Nuremberg woodcut portrait of Marco Polo (`PD-ART`)
- **Anchor:** *"no surviving likeness was ever drawn from the living traveller"*
- **Target:** `manuscript/assets/public-domain/III-10e-1477-nuremberg-woodcut-portrait.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** PD scan of Friedrich Creussner’s 1477 woodcut (Dibdin 1822 facsimile or Wikimedia PD). **Caution:** Explicitly caption as posthumous reception art, not a likeness from life (n. 34).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
