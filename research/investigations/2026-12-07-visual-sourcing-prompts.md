# Visual Encyclopedia — Deep Research Prompts (Post-Pass 2)

**Created:** 2026-12-07 · **Feeds:** [visual-sources.md](../registry/visual-sources.md), [visual-sources.csv](../registry/visual-sources.csv), and `manuscript/assets/ATTRIBUTIONS.md` · **Preceded by:** `tools/media/source_research.py` (Pass 2: 157 `wiki-found`, 4 `local-ready`, 33 `planned-gen`, 7 `needs-focused-research`)

Two copy-ready prompts, each capped at **10 items**, to resolve:
1. **Prompt V-1 (10 items):** All **7** remaining `needs-focused-research` slots plus the **3** highest-priority off-target Pass 2 matches.
2. **Prompt V-2 (6 items):** The **6** remaining Pass 2 matches that need a more accurate/distinct commercial-print file (e.g. a real manuscript scan instead of a monument plaque, or a distinct object not already printed in another chapter).

Paste raw outputs untouched into `research/investigations/results/V-1-raw.md` and `V-2-raw.md` per [research/investigations/README.md](README.md).

---

## Prompt V-1 — Unresolved Slots & Top Replacements (10 items)

```text
I am sourcing print-ready, commercially reusable images (≥ 900 px wide; Public Domain, CC0, CC BY, or CC BY-SA only — NO CC-NC, NO CC-ND, NO BnF Gallica paid-licence scans, NO Italian heritage-fee Marciana scans) for an open-source, print-published edition of Marco Polo's Travels ("The Book of the Million").

Find exact, verifiable image URLs (Wikimedia Commons File: pages, Internet Archive scans, Met/Cleveland CC0 records, Library of Congress, or National Palace Museum / museum open-data records) for the 10 items below. If no commercial-print-safe image ≥ 900 px exists for an item, say "no eligible source — route to GEN" rather than guessing.

Items (10):
1. [I-4d] Natural earth-oil (naphtha) surface seepage or historical Baku/Absheron oil spring photograph (distinct from Alexandre Michon's 1887 Balakhany gusher if a natural seepage photo exists; otherwise confirm exact Wikimedia Commons filename, resolution, and PD status of Michon's 1887 Balakhany oil photo).
2. [I-9b] Natural pink-red spinel ("balas ruby") crystal in white marble matrix from Badakhshan / Kuh-i-Lal (needs ≥ 900 px wide; Commons had only thumbnails < 878 px).
3. [II-10b] Yuan-dynasty salt-making illustration from Chen Chun's *Aobo tu* (c. 1334) OR a PD scan of the 1637 Ming *Tiangong Kaiwu* sea-salt boiling woodcut (give exact Internet Archive / Wikimedia Commons / Library of Congress URL and edition date).
4. [III-1d] Kamakura-period (13th-century) gilded wood Thousand-Armed Avalokiteśvara (Senju Kannon) statue (e.g., Tokyo National Museum / ColBase / Nara National Museum / Wikimedia Commons; confirm exact licence, e.g., ColBase Government Standard Terms 2.0 or PD/CC).
5. [III-3b] 1297 gravestone of Sultan Malik al-Salih at Samudera Pasai, Aceh, Indonesia (Wikimedia Commons or museum/archaeological repository, CC/PD, ≥ 900 px wide).
6. [III-4a] *Livre des merveilles* (BnF MS fr. 2810) Andaman *cynocephali* (dog-headed men) miniature from Henri Omont's 1907 monochrome facsimile (*Reproduction des 265 miniatures*, Internet Archive `gri_33125001125638` or Gallica-free scan) — give exact Internet Archive leaf/page number and plate number so we avoid paid BnF Gallica scans.
7. [III-11e] High-resolution scan of a commentary-heavy page from Henry Yule & Henri Cordier, *The Book of Ser Marco Polo* (3rd ed., 1903, Internet Archive / Wikimedia Commons) showing 2–4 lines of Polo's text above dense footnotes.
8. [II-4c] Wildlife photograph or museum specimen of a Siberian sable (*Martes zibellina*) — Pass 2 accidentally matched a French town ("Sable-sur-Sarthe"). Need an actual *Martes zibellina* image ≥ 900 px wide.
9. [III-6b] *Livre des merveilles* (BnF MS fr. 2810) Valley of Diamonds (meat and white eagles) miniature from Henri Omont's 1907 facsimile (Internet Archive `gri_33125001125638`) — give exact Internet Archive leaf/page number and plate number.
10. [III-12c] Pre-Ming rammed-earth frontier wall remains in northern China (e.g., Han-era Yumenguan / Dunhuang rammed-earth Great Wall or Jin/Yuan earthen border trench — NOT the Ming stone-and-brick wall at Badaling/Mutianyu).

OUTPUT FORMAT (required). (1) A table with columns: `#` · slot ID · exact title & holder · direct page URL & image URL · pixel dimensions (if known) · exact licence / reuse terms · verification status (confirmed / fallback / not found). (2) Short notes for any caveats (e.g., edition date, cropping needed, or why no commercial-print file exists). **Rules:** do not invent URLs, plate numbers, or pixel dimensions; only report links you directly verified. Prefer Wikimedia Commons (PD/CC0/CC BY/CC BY-SA), Internet Archive NOT_IN_COPYRIGHT facsimiles, ColBase, and Met/CMA CC0.
```

---

## Prompt V-2 — Spot-Check Replacements & Distinct Masters (6 items)

```text
I am refining a second batch of 6 image slots for our print-published edition of Marco Polo's Travels ("The Book of the Million"). Each item below already has a rough Wikimedia hit, but needs either a more accurate subject or a distinct object not already printed elsewhere in the book.

Constraints: ≥ 900 px wide; Public Domain, CC0, CC BY, or CC BY-SA only (NO CC-NC, NO CC-ND, NO BnF Gallica paid-licence scans, NO Italian heritage-fee Marciana scans). If no eligible image exists, say "no eligible source — route to GEN".

Items (6):
1. [I-12f] Yuan-dynasty Church of the East (Nestorian) Christian gravestone from Inner Mongolia (e.g., Olon Süme / Önggüd / Chifeng, 13th–14th c., showing cross-on-lotus or Syriac/Turkic script) — Pass 2 matched an unrelated file (`Ye Shi.jpg`).
2. [II-12a] View of Golden Island (*Jinshan*) monastery, Zhenjiang (preferably an exterior/hilltop pagoda view rather than an interior hall shot).
3. [III-8c] Real photograph of sun-drying sardines or small fish on a beach in Oman or Yemen (Pass 2 matched an unrelated 1918 book illustration `Ancient_apostles`).
4. [III-10b] 19th-century public-domain facsimile of Marco Polo's will (9 January 1324, Marciana Cod. Lat. V, 58 = 2437, no. 33) — e.g., in Yule–Cordier (1903), Cicogna, or an Internet Archive PD volume — rather than a photo of a modern wall plaque or a Marciana scan requiring an Italian heritage fee.
5. [III-10d] Early printed diagram of Marco Polo's "tailed star" from Pietro d'Abano's *Conciliator differentiarum* (or Yule–Cordier Intro. § 77 reproduction) — Pass 2 matched a generic portrait of Pietro d'Abano from the *Nuremberg Chronicle*.
6. [III-12b] Yuan-dynasty *chao* paper-money bronze printing plate (e.g., 200-*wen* or 500-*wen* plate or surviving Zhongtong/Zhiyuan note) distinct from the Bank of Japan Currency Museum 2-*guan* photo already printed in Chapter II-5 (`Yuan_dynasty_banknote_with_its_printing_plate_1287.jpg`).

OUTPUT FORMAT (required). (1) A table with columns: `#` · slot ID · exact title & holder · direct page URL & image URL · pixel dimensions (if known) · exact licence / reuse terms · verification status (confirmed / fallback / not found). (2) Short notes for any caveats. **Rules:** do not invent URLs, plate numbers, or pixel dimensions; only report links you directly verified.
```
