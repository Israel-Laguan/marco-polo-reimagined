# Visual Plan — Chapter III-11: Afterlives: Maps, Columbus, and the Making of a Witness

**Manuscript:** [ch-11-afterlives.md](../../../../manuscript/vol-3/ch-11-afterlives.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `III-11_colombina-right-page.jpg`, `B5-reception.svg`.
*Planned additions:* **5** (`PHOTO`: 0, `ARTIFACT`: 0, `PD-ART`: 5, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `III-11a` | Place | Fra Mauro’s *Mappamundi* (c. 1450s), East Asia & Chipangu detail | `PD-ART` | `manuscript/assets/public-domain/III-11a-fra-mauros-mappamundi-c.jpg` | `65%` (≥ 878 px) |
| [x] | `III-11b` | Ware/Artifact | Title page of Ramusio’s *Navigationi et viaggi*, Vol. 2 (1559) | `PD-ART` | `manuscript/assets/public-domain/III-11b-title-page-of-ramusios.jpg` | `65%` (≥ 878 px) |
| [x] | `III-11c` | Place | 16th-century map splitting "Cathay" and "China" | `PD-ART` | `manuscript/assets/public-domain/III-11c-16th-century-map-splitting.jpg` | `65%` (≥ 878 px) |
| [x] | `III-11d` | Custom/Scene | Matteo Ricci’s World Map (*Kunyu Wanguo Quantu*, 1602) detail | `PD-ART` | `manuscript/assets/public-domain/III-11d-matteo-riccis-world-map.jpg` | `65%` (≥ 878 px) |
| [x] | `III-11e` | Ware/Artifact | Annotated commentary page from Yule–Cordier (1903) | `PD-ART` | `manuscript/assets/public-domain/III-11e-annotated-commentary-page-from.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `III-11a` — Fra Mauro’s *Mappamundi* (c. 1450s), East Asia & Chipangu detail (`PD-ART`)
- **Anchor:** *"Fra Mauro's surviving map in Venice's Marciana Library… includes an early named island related to Polo's Chipangu"*
- **Target:** `manuscript/assets/public-domain/III-11a-fra-mauros-mappamundi-c.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Carlo Naya’s 1873 photographic facsimile (PD, avoids Marciana heritage fee). **Caution:** Relation between the surviving Marciana map and the 1459 Portuguese commission remains debated (nn. 6–7).

### `III-11b` — Title page of Ramusio’s *Navigationi et viaggi*, Vol. 2 (1559) (`PD-ART`)
- **Anchor:** *"1559, the second volume of Venice's grand printed Navigationi et viaggi collection"*
- **Target:** `manuscript/assets/public-domain/III-11b-title-page-of-ramusios.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Internet Archive / Wikimedia PD scan of the 1559 Venice title page. **Caution:** Composite text and sole source for several celebrated scenes (n. 20).

### `III-11c` — 16th-century map splitting "Cathay" and "China" (`PD-ART`)
- **Anchor:** *"mapmakers trying to reconcile overland reports of Cathay with coastal Portuguese news of China sometimes split them into two separate countries"*
- **Target:** `manuscript/assets/public-domain/III-11c-16th-century-map-splitting.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia PD detail from Ortelius’s *Tartariae sive Magni Chami Regni* (1570) or Fries (1522) showing northern Cathay separated from southern China (nn. 8–9).

### `III-11d` — Matteo Ricci’s World Map (*Kunyu Wanguo Quantu*, 1602) detail (`PD-ART`)
- **Anchor:** *"Matteo Ricci deduced… that medieval Cathay and Ming China were the very same empire"*
- **Target:** `manuscript/assets/public-domain/III-11d-matteo-riccis-world-map.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia PD detail of Ricci’s 1602 East Asia panel illustrating the Jesuit synthesis confirmed by Bento de Góis’s 1603–07 trek (nn. 22–23).

### `III-11e` — Annotated commentary page from Yule–Cordier (1903) (`PD-ART`)
- **Anchor:** *"three lines of Polo sit atop three pages of Persian chronicles, Chinese gazetteers, and rival etymologies"*
- **Target:** `manuscript/assets/public-domain/III-11e-annotated-commentary-page-from.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Internet Archive / Wikimedia PD page scan of Yule–Cordier (1903) showing the unmistakable text-to-footnote ratio (n. 26).

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
