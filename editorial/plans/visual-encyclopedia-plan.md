# Visual Encyclopedia Expansion Plan — *The Book of the Million*

**Status:** Draft v1 (2026-12-07) · **Scope:** All 40 narrative chapters (Volumes I–III) · **Rules:** [illustration-style-guide.md](illustration-style-guide.md) · **Hero plates:** [illustration-plan.md](illustration-plan.md) · **Maps & diagrams:** [multimedia-plan.md](multimedia-plan.md)

## 1. Goal and Summary

The current edition places **1 hero plate per chapter** (plus occasional maps and technical diagrams) across chapters of 2,800–4,600 words. Because *The Book of the Million* names hundreds of places, animals, plants, trade wares, and medieval customs unfamiliar to modern readers, this plan expands the book into a **heavily illustrated visual-encyclopedia edition** by adding **201 new reader-helper visual slots** (4–6 per chapter; average 5.0 per chapter).

The expansion uses a **hybrid sourcing model**:
- **Real CC/PD photographs (`PHOTO`)** for real-world geography, surviving ruins, and living wildlife/flora.
- **Museum & archaeological objects (`ARTIFACT`)** for period textiles, coins, gemstones, weapons, tableware, inscriptions, and shipwrecks.
- **Historical artworks & facsimiles (`PD-ART`)** for period maps, scrolls, and reception art (using license-clean facsimiles such as Omont 1907, LoC, and Naya 1873).
- **Period-style GenAI vignettes (`GEN`)** for medieval customs, lost scenes, and marvels, painted in each chapter’s regional tradition from [illustration-style-guide.md](illustration-style-guide.md).

### Series Totals (201 New Slots, Cross-Volume Deduplicated)

| Volume | Chapters | `PHOTO` | `ARTIFACT` | `PD-ART` | `GEN` | Total New Slots |
|---|---:|---:|---:|---:|---:|---:|
| **Vol. I** (*From Venice to the Khan*) | 13 | 36 | 18 | 2 | 10 | **66** |
| **Vol. II** (*The Realm of Kublai*) | 15 | 35 | 16 | 5 | 19 | **75** |
| **Vol. III** (*Seas, Return, and After*) | 12 | 28 | 16 | 10 | 6 | **60** |
| **Total** | **40** | **99 (49.3%)** | **50 (24.9%)** | **17 (8.5%)** | **35 (17.4%)** | **201 (100%)** |

*All 24 optional secondary candidates previously listed in [illustration-plan.md](illustration-plan.md#optional-secondary-candidates) have been folded into this ledger where appropriate.*

---

## 2. Visual Hierarchy, Layout, and Print Rules

To keep the book cohesive across photographs, museum objects, and period-idiom paintings:

| Visual Tier | Asset Directory | Typical Width | Min. Width at 300 dpi (`book.lua`) | Caption & Credit Requirement |
|---|---|---:|---:|---|
| **Hero plates** (existing) | `manuscript/assets/plates/` or `public-domain/` | `78%`–`100%` | 1,053–1,350 px | Full editorial caption + Rule 1 disclosure (if GEN) or provenance (if PD). |
| **Field-guide photos** (`PHOTO`) | `manuscript/assets/field-guide/` | `60%`–`70%` | 810–945 px | Ground modern vs. medieval reality (e.g., later rebuildings, modern species vs. medieval term). Credit photographer + CC/PD licence in `ATTRIBUTIONS.md`. |
| **Period artifacts** (`ARTIFACT`) | `manuscript/assets/public-domain/` | `55%`–`70%` | 743–945 px | Name object, period/date, collection, and licence (prefer Met/Cleveland CC0, Wikimedia CC/PD). |
| **Historical art** (`PD-ART`) | `manuscript/assets/public-domain/` | `60%`–`75%` | 810–1,013 px | Name original work, facsimile/scan edition, and reuse terms. **Never** use paid-licence BnF Gallica scans or unpaid Italian heritage scans (S-11 rule). |
| **Regional vignettes** (`GEN`) | `manuscript/assets/plates/` | `60%`–`70%` | 810–945 px | Mandatory Rule 1 disclosure (*"Modern illustration in the manner of [tradition]. Not a historical artifact. This edition."*) + YAML sidecar in `materials/plates/` + `ATTRIBUTIONS.md` row. |

### Pipeline Compliance (`tools/lint.py` and `tools/build/book.lua`)
1. **Inline bracket captions only:** Place captions inside `![Caption...](../assets/...){#fig-... width=65%}`—never a separate `*Caption:*` paragraph (enforced by `tools/lint.py`).
2. **Exact format & header match:** `book.lua` inspects actual file magic bytes (`PNG`/`JPG`/`PDF`) and checks `px >= ceil(1350 * width% / 100)`. Save photos as `.jpg` (sRGB), generated masters as `.png` (sRGB).
3. **Evidential discipline:** Every caption must respect the chapter’s Notes—flagging Ramusio-only details, legends, disputed identifications, and post-Polo architecture (e.g., Ming/Qing rebuildings).
4. **Print page budget:** Adding ~60–75 compact figures per volume will increase 6×9 in print length by roughly 45–65 pages per volume. If a chapter becomes visually crowded during PDF proofing, pair two related `PHOTO`/`ARTIFACT` items into a single 2-up composite plate.

---

## 3. Suggested Rollout Waves

1. **Wave 0 — Pilot (Chapter I-4):** Source and place all 5 slots in `manuscript/vol-1/ch-04-hermenia-georgiania.md` (`I-4a`–`I-4e`), update `manuscript/assets/ATTRIBUTIONS.md`, run `make lint` and `make test`, and inspect Markdown + PDF rendering to lock in caption tone and image width.
2. **Wave 1 — Volume I (I-1 to I-13):** Remaining 61 slots (52 `PHOTO`/`ARTIFACT`/`PD-ART` + 9 `GEN` vignettes).
3. **Wave 2 — Volume II (II-1 to II-15):** 75 slots (56 `PHOTO`/`ARTIFACT`/`PD-ART` + 19 `GEN` vignettes).
4. **Wave 3 — Volume III (III-1 to III-12):** 60 slots (55 `PHOTO`/`ARTIFACT`/`PD-ART` + 5 `GEN` vignettes).

---

---

## 4. Per-Chapter Visual Plans (40 Files)

Each chapter has its own self-contained visual plan under `editorial/plans/visuals/vol-{1,2,3}/` so sourcing and image-generation sessions only need to load one chapter at a time.

### Volume I — *From Venice to the Khan*

| Ch. | Visual Plan | Slots | `PHOTO` | `ARTIFACT` | `PD-ART` | `GEN` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `I-1` | [In a Genoese Prison: How This Book Was Made](visuals/vol-1/I-01-genoa-prison.md) | 5 | 2 | 1 | 1 | 1 | planned |
| `I-2` | [The House of Polo and the Elder Voyage](visuals/vol-1/I-02-house-of-polo.md) | 5 | 3 | 2 | 0 | 0 | planned |
| `I-3` | [The Second Setting-Forth: Pope, Oil, and the Boy Marco](visuals/vol-1/I-03-second-setting-forth.md) | 5 | 2 | 2 | 0 | 1 | planned |
| `I-4` | [Lesser and Greater Hermenia; Turcomania; Georgiania *(Wave 0 Pilot)*](visuals/vol-1/I-04-hermenia-georgiania.md) | 5 | 4 | 1 | 0 | 0 | pilot |
| `I-5` | [Mausul, Baudas, and the Mountain That Moved](visuals/vol-1/I-05-mausul-baudas.md) | 5 | 2 | 2 | 0 | 1 | planned |
| `I-6` | [Tauris, Persia of the Three Kings, and the Eight Kingdoms](visuals/vol-1/I-06-tauris-persia.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `I-7` | [Kerman, Camadi, Hormos: Heat, Stitched Ships, and the Road Back to Kerman](visuals/vol-1/I-07-kerman-hormos.md) | 5 | 2 | 2 | 0 | 1 | planned |
| `I-8` | [Cobinan, the Arbre Sec, and the Old Man of the Mountain](visuals/vol-1/I-08-arbre-sec-old-man.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `I-9` | [Balc, Badashan, Pashai, Keshimur: Rubies, Azure, and High Valleys](visuals/vol-1/I-09-balc-badashan.md) | 5 | 2 | 2 | 0 | 1 | planned |
| `I-10` | [Pamier, Cascar, Samarcand, Yarcan, Cotan: Roof of the World to Jade Country](visuals/vol-1/I-10-pamier-cotan.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `I-11` | [Charchan, Lop, Tangut, Camul: Desert Voices and the Edge of Cathay](visuals/vol-1/I-11-lop-tangut.md) | 5 | 4 | 1 | 0 | 0 | planned |
| `I-12` | [Caracoron, Chinghis, Prester John, Tenduc: How the Tartars Became Lords](visuals/vol-1/I-12-caracoron-tenduc.md) | 6 | 4 | 1 | 0 | 1 | planned |
| `I-13` | [Chandu: Bamboo Palace, White Horses, Bacsi and Sensin](visuals/vol-1/I-13-chandu.md) | 5 | 2 | 1 | 1 | 1 | planned |

### Volume II — *The Realm of Kublai*

| Ch. | Visual Plan | Slots | `PHOTO` | `ARTIFACT` | `PD-ART` | `GEN` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `II-1` | [Cublay Kaan: Puissance, Nayan, and the Ordo of Victory](visuals/vol-2/II-01-cublay-nayan.md) | 5 | 0 | 4 | 0 | 1 | planned |
| `II-2` | [Person, Wives, Sons, and the Palace Inside the Walls](visuals/vol-2/II-02-person-palace.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `II-3` | [Feasts, Robes, and the Twelve Thousand Keshican](visuals/vol-2/II-03-feasts-keshican.md) | 5 | 0 | 3 | 0 | 2 | planned |
| `II-4` | [Hunt, Hounds, Litter, and the Traffic of a Million](visuals/vol-2/II-04-hunt-traffic.md) | 5 | 3 | 0 | 0 | 2 | planned |
| `II-5` | [Ahmad the Bailo, Paper Money, Posts, Coal, and Charity](visuals/vol-2/II-05-ahmad-paper-coal.md) | 5 | 2 | 1 | 0 | 2 | planned |
| `II-6` | [West and Southwest: Pulisanghin to Sindafu](visuals/vol-2/II-06-pulisanghin-sindafu.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `II-7` | [Tebet, Caindu, Carajan, Zardandan](visuals/vol-2/II-07-tebet-carajan.md) | 6 | 2 | 2 | 0 | 2 | planned |
| `II-8` | [Mien and Bangala: Elephants, Battle, Towers of Gold and Silver](visuals/vol-2/II-08-mien-bangala.md) | 5 | 4 | 0 | 0 | 1 | planned |
| `II-9` | [Caugigu, Anin, Coloman, Cuiju — and Back](visuals/vol-2/II-09-caugigu-cuiju.md) | 4 | 2 | 1 | 0 | 1 | planned |
| `II-10` | [Eastward to Manzi: Canal Cities and the Fall of the Sung](visuals/vol-2/II-10-manzi-sung.md) | 5 | 2 | 0 | 2 | 1 | planned |
| `II-11` | [Yanju and Saianfu: Governorship Claim and the Mangonel Story](visuals/vol-2/II-11-yanju-saianfu.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `II-12` | [Kian, Suju, and the Approach to Heaven’s City](visuals/vol-2/II-12-kian-suju.md) | 5 | 3 | 1 | 0 | 1 | planned |
| `II-13` | [Kinsay: Capital of Manzi](visuals/vol-2/II-13-kinsay.md) | 5 | 1 | 0 | 2 | 2 | planned |
| `II-14` | [Fuju, Zayton, and the Haven of the World](visuals/vol-2/II-14-fuju-zayton.md) | 5 | 4 | 1 | 0 | 0 | planned |
| `II-15` | [Great Turkey, Caidu’s Daughter, and the Wars of the Ponent](visuals/vol-2/II-15-great-turkey-ponent.md) | 5 | 2 | 1 | 1 | 1 | planned |

### Volume III — *Seas, Return, and After*

| Ch. | Visual Plan | Slots | `PHOTO` | `ARTIFACT` | `PD-ART` | `GEN` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `III-1` | [Ships of Manzi and the Island of Chipangu](visuals/vol-3/III-01-ships-chipangu.md) | 5 | 1 | 3 | 0 | 1 | planned |
| `III-2` | [Chamba, Java, Locac, Pentam: The Southern Ocean Road](visuals/vol-3/III-02-chamba-java.md) | 5 | 4 | 1 | 0 | 0 | planned |
| `III-3` | [Java the Less: Ferlec to Fansur — Sumatran Kingdoms](visuals/vol-3/III-03-java-less-sumatra.md) | 5 | 4 | 1 | 0 | 0 | planned |
| `III-4` | [Necuveran, Angamanain, Seilan: Islands of Rumour and the Foot on the Peak](visuals/vol-3/III-04-necuveran-seilan.md) | 5 | 2 | 1 | 1 | 1 | planned |
| `III-5` | [Maabar: Pearls, Suttee, Horses, and St Thomas](visuals/vol-3/III-05-maabar-st-thomas.md) | 5 | 1 | 2 | 0 | 2 | planned |
| `III-6` | [Mutfili to Kesmacoran: Diamonds, Brahmans, and the Westward Shore](visuals/vol-3/III-06-mutfili-kesmacoran.md) | 6 | 4 | 1 | 1 | 0 | planned |
| `III-7` | [Male and Female, Scotra, Madeigascar, Zanghibar, Abash](visuals/vol-3/III-07-male-abash.md) | 5 | 3 | 2 | 0 | 0 | planned |
| `III-8` | [Aden, Esher, Dufar, Calatu, Hormos Again](visuals/vol-3/III-08-aden-hormos.md) | 5 | 4 | 0 | 0 | 1 | planned |
| `III-9` | [The Princess Cocachin: Departure, Sea Passage, and the Way Home](visuals/vol-3/III-09-cocachin-return.md) | 5 | 2 | 2 | 0 | 1 | planned |
| `III-10` | [Ca’ Polo, *Milione*, and the City That Would Not Believe](visuals/vol-3/III-10-ca-polo-milione.md) | 5 | 1 | 2 | 2 | 0 | planned |
| `III-11` | [Afterlives: Maps, Columbus, and the Making of a Witness](visuals/vol-3/III-11-afterlives.md) | 5 | 0 | 0 | 5 | 0 | planned |
| `III-12` | [Closing Essay: Reliability, Silence, and the Art of the Book](visuals/vol-3/III-12-reliability-essay.md) | 4 | 1 | 2 | 1 | 0 | planned |
