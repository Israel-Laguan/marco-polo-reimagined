# Visual Plan — Chapter II-15: Great Turkey, Caidu’s Daughter, and the Wars of the Ponent

**Manuscript:** [ch-15-great-turkey-ponent.md](../../../../manuscript/vol-2/ch-15-great-turkey-ponent.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `A14-mongol-horizon.svg`, `II-15-aijaruc-wrestling.png`, `C8-ilkhan-succession.svg`.
*Planned additions:* **5** (`PHOTO`: 2, `ARTIFACT`: 1, `PD-ART`: 1, `GEN`: 1)

> This chapter includes `GEN` vignette slot(s): follow [illustration-style-guide.md](../../illustration-style-guide.md) (Rule 1 disclosure, no script/seals, YAML sidecar in `materials/plates/`).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `II-15a` | Custom/Scene | Six-dog bearskin courier sledge crossing the frozen mire of Conchi | `GEN` | `manuscript/assets/plates/II-15a-six-dog-bearskin-courier.png` | `68%` (≥ 918 px) |
| [x] | `II-15b` | Place | The Terek River and North Caucasus steppe (winter 1262–63 battleground) | `PHOTO` | `manuscript/assets/field-guide/II-15b-the-terek-river-and.jpg` | `65%` (≥ 878 px) |
| [x] | `II-15c` | Ware/Artifact | Mongol birch-bark quiver with light arrows and heavy broadheads | `ARTIFACT` | `manuscript/assets/public-domain/II-15c-mongol-birch-bark-quiver.jpg` | `65%` (≥ 878 px) |
| [x] | `II-15d` | Custom/Scene | Ilkhanid cavalry / court folio (*Jami' al-Tawarikh* or Diez Albums) | `PD-ART` | `manuscript/assets/public-domain/II-15d-ilkhanid-cavalry-court-folio.jpg` | `65%` (≥ 878 px) |
| [x] | `II-15e` | Animal/Flora | Steppe marmot (*Marmota sibirica* / *M. bobak*) — "Pharaoh’s rats" | `PHOTO` | `manuscript/assets/field-guide/II-15e-steppe-marmot-marmota-sibirica.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `II-15a` — Six-dog bearskin courier sledge crossing the frozen mire of Conchi (`GEN`)
- **Anchor:** *"The sledge sits flat on the snow without runners, lined with a shaggy bearskin seat and pulled by six big dogs"*
- **Target:** `manuscript/assets/plates/II-15a-six-dog-bearskin-courier.png` (`width=68%`, min ≥ 918 px wide)
- **Sourcing / Style & Caution:** Ilkhanid Persian (*Jami' al-Tawarikh*) miniature, 4:3; flat runnerless wooden toboggan lined with bearskin, six dogs in traces, dark subarctic pines. **Caution:** Siberian dog-sledges are real; 13-day span and runnerless design follow Polo (Note 21).

### `II-15b` — The Terek River and North Caucasus steppe (winter 1262–63 battleground) (`PHOTO`)
- **Anchor:** *"Alaü (Hülegü) and Barca pitch rival camps"* / historical Terek clash
- **Target:** `manuscript/assets/field-guide/II-15b-the-terek-river-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia photo shows the upper Terek in Mtskheta-Mtianeti, Georgia, not the North Caucasus plain, and the caption says so (corrected 2026-12-24). **Caution:** Polo reverses the outcome—Berke defeated Hülegü’s army under Abaqa on the frozen Terek in 1262–63 (Notes 29–30).

### `II-15c` — Mongol birch-bark quiver with light arrows and heavy broadheads (`ARTIFACT`)
- **Anchor:** *"thirty light arrows for long-range volleys and thirty heavy broadheads for close work"*
- **Target:** `manuscript/assets/public-domain/II-15c-mongol-birch-bark-quiver.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Museum/Wikimedia photo (Met / Hermitage / Inner Mongolia) of a 13th–14th-c. Mongol quiver and narrow vs. broadhead iron arrowheads (Note 5).

### `II-15d` — Ilkhanid cavalry / court folio (*Jami' al-Tawarikh* or Diez Albums) (`PD-ART`)
- **Anchor:** *"Off come the iron fetters... Argon rides out at the head of the very army that hauled him there in chains"*
- **Target:** `manuscript/assets/public-domain/II-15d-ilkhanid-cavalry-court-folio.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** The placed Wikimedia image shows Jonah and the whale from a *Jami' al-Tawarikh* of about 1400 (Met 33.113), not Ilkhanid cavalry, and the caption says so (corrected 2026-12-24). **Caution:** Polo misdates Arghun’s accession to 1286 (historically 1284) and telescopes Baraq and Abaqa’s deaths (Notes 11, 15).

### `II-15e` — Steppe marmot (*Marmota sibirica* / *M. bobak*) — "Pharaoh’s rats" (`PHOTO`)
- **Anchor:** *"All summer, hunters dine on abundant little burrowing marmots Polo names Pharaoh’s rats"*
- **Target:** `manuscript/assets/field-guide/II-15e-steppe-marmot-marmota-sibirica.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC wildlife photo of a Tarbagan or Bobak marmot. **Caution:** Note 20 flags "Pharaoh’s rat" has uncertain identity here, with steppe marmots the likeliest Siberian summer game.

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [ ] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md) and YAML sidecars saved in `materials/plates/` for `GEN` slots.
- [ ] `make lint` and `make test` pass.
