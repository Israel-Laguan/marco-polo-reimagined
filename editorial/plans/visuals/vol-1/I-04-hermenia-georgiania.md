# Visual Plan — Chapter I-4: Lesser and Greater Hermenia; Turcomania; Georgiania *(Wave 0 Pilot)*

**Manuscript:** [ch-04-hermenia-georgiania.md](../../../../manuscript/vol-1/ch-04-hermenia-georgiania.md) · **Master plan:** [visual-encyclopedia-plan.md](../../visual-encyclopedia-plan.md) · **Style guide:** [illustration-style-guide.md](../../illustration-style-guide.md)

*Existing:* `I-4-layas-quay.png`.
*Planned additions:* **5** (`PHOTO`: 4, `ARTIFACT`: 1, `PD-ART`: 0, `GEN`: 0)

> All slots in this chapter are `PHOTO` / `ARTIFACT` / `PD-ART` (no GenAI generation needed).

## Visual Slots

| Done | Slot | Cat. | Subject | Src | Target File | Width (300 dpi min) |
|---|---|---|---|---|---|---|
| [x] | `I-4a` | Place | Snow-capped Mount Ararat (Ağrı Dağı) rising over the highland plain | `PHOTO` | `manuscript/assets/field-guide/I-4a-snow-capped-mount-ararat.jpg` | `65%` (≥ 878 px) |
| [x] | `I-4b` | Ware/Artifact | 13th-century Anatolian Seljuk knotted wool carpet | `ARTIFACT` | `manuscript/assets/public-domain/I-4b-13th-century-anatolian-seljuk.jpg` | `65%` (≥ 878 px) |
| [x] | `I-4c` | Place | Sasanian stone fortifications and defile of Derbent (the Iron Gate) | `PHOTO` | `manuscript/assets/field-guide/I-4c-sasanian-stone-fortifications-and.jpg` | `65%` (≥ 878 px) |
| [x] | `I-4d` | Place | Bayburt Castle above the Çoruh River | `PHOTO` | `manuscript/assets/field-guide/I-4d-bayburt-castle.jpg` | `65%` (≥ 878 px) |
| [x] | `I-4e` | Animal/Flora | Eurasian goshawk (*Astur gentilis*) on a falconer’s fist | `PHOTO` | `manuscript/assets/field-guide/I-4e-eurasian-goshawk-astur-gentilis.jpg` | `65%` (≥ 878 px) |

## Slot Briefs & Historical Cautions

### `I-4a` — Snow-capped Mount Ararat (Ağrı Dağı) rising over the highland plain (`PHOTO`)
- **Anchor:** *"towering cone of Ararat (Mount Ararat), where the Book places Noah’s Ark"*
- **Target:** `manuscript/assets/field-guide/I-4a-snow-capped-mount-ararat.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Mount Ararat from the Armenian plain. **Caution:** Noah’s Ark is local tradition; summer pasture and mud details are partly Ramusio-only (Notes 13–14).

### `I-4b` — 13th-century Anatolian Seljuk knotted wool carpet (`ARTIFACT`)
- **Anchor:** *"what the Book hails as the finest carpets in the world"*
- **Target:** `manuscript/assets/public-domain/I-4b-13th-century-anatolian-seljuk.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia/museum CC photo of a 13th-c. Konya Seljuk carpet (Alaeddin Mosque group). Illustrates Turcomania’s premier export (Note 5).

### `I-4c` — Sasanian stone fortifications and defile of Derbent (the Iron Gate) (`PHOTO`)
- **Anchor:** *"narrow four-league defile between the Caucasus crags and the Caspian surf—the famous pass of Derbend"*
- **Target:** `manuscript/assets/field-guide/I-4c-sasanian-stone-fortifications-and.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of Naryn-Kala citadel and the Sasanian walls of Derbent, Dagestan (UNESCO). **Caution:** Sasanian frontier works built centuries after Alexander; Alexander’s Iron Gate is legend (Notes 21–22).

### `I-4d` — Bayburt Castle above the Çoruh River (`PHOTO`)
- **Anchor:** *"the castle of Paipurth (Baiburt), guarding a rich silver mine"*
- **Target:** `manuscript/assets/field-guide/I-4d-bayburt-castle.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Modern Wikimedia photograph of Bayburt Castle and the Çoruh River. **Caution:** Paipurth and the silver mine are Ramusio-only; the precise mine remains uncertain (Note 12).

### `I-4e` — Eurasian goshawk (*Astur gentilis*) on a falconer’s fist (`PHOTO`)
- **Anchor:** *"Georgian silk, cloth of gold, and prized goshawks for the fist"*
- **Target:** `manuscript/assets/field-guide/I-4e-eurasian-goshawk-astur-gentilis.jpg` (`width=65%`, min ≥ 878 px wide)
- **Sourcing / Style & Caution:** Wikimedia CC photo of a Eurasian goshawk (*Astur gentilis*), illustrating the prized Caucasus raptor (Note 23).

**Source correction:** The original registry image depicted eggs; the selected replacement depicts a goshawk on a falconer’s glove in Wales.

## Completion Checklist

- [x] Assets saved at exact target paths with matching binary headers (`JPG` for photos/scans, `PNG` for `GEN`) and ≥ 300 dpi width.
- [x] Inline bracket captions placed in manuscript (`![Caption...](../assets/...){#fig-... width=...%}`), respecting all historical cautions.
- [x] Credits added to [ATTRIBUTIONS.md](../../../../manuscript/assets/ATTRIBUTIONS.md).
- [x] `make lint` and `make test` pass.
