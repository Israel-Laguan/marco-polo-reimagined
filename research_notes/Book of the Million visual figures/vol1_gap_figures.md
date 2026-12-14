# Volume I gap chapters: defensible map and diagram proposals (I-4, I-5, I-6, I-10) and placement audit of the other Vol. I chapters

Conventions used below: **solid** = route stated by the Book; **dashed** = reconstruction; **dotted** = place reported only. Gazetteer reliability and id_confidence are quoted from `research/gazetteer.csv`. Hormos? marks the Minab area; the exact site of Old Hormuz is uncertain (S-16 caption rule). No modern borders. Output spec for every figure: source-generated SVG+PDF, 4.5 in measure, one `materials/figures/data/*.yaml` (maps) or TikZ/`diagram.py` source (diagrams), `style.yaml` palette (Vol. I madder `#A8432B`).

Verification legend: [V] = fetched this session and confirmed; [R] = from the repo's own registry (`research/registry/sources.md`), not re-fetched; [U] = not verified, treat as a lead.

Repo facts checked (local files):
- `multimedia-plan.md` places A4 in I-3 "referenced in I-4 through I-8", A5 in I-9 "referenced in I-10". Chapters I-4, I-5, I-6 and I-10 each contain only a one-line cross-reference ("See the map of the outbound road, I-3" / "highlands and Tarim, I-9"). They have photographs, public-domain images and generated plates, but no map, diagram or table.
- `multimedia-plan.md` § D and `tasks/cross/TBL-tables.md` list tables "I-5 How the Caliph died" (`I-05.T5`, marked "Done", cited at `ch-05…md :29–34`) and "I-6 Eight kingdoms of Persia". **Neither table exists in the manuscript**: `grep -c '^|'` gives 0 for ch-05 and ch-06 both in the working tree and at HEAD. The ledger and the manuscript disagree; this matters for I-5 and I-6 below.
- `A4.yaml` extent is 31–62°E, 25–43°N, so it geographically contains Anatolia, Armenia, Georgia, Derbent and Baku, but only labels Ayas, Savast, Arziron, Tauris, Mausul, Baudas, Saba, Yasdi, Kerman and the Hormos loop. Its two Ayas-to-Kerman routes (via Tauris, via Mausul/Baudas) are both dashed (reconstructed). Hormos is labelled "Hormos? (Minab area)".
- `A5.yaml` already draws Badashan, Vocan, Pamier, Cascar, Yarcan, Cotan, Pein with dashed Pamier crossing and dotted Bolor and Samarcan.

---

## 1. Which Vol. I chapters already have a placed inline figure (versus cross-reference only)?

### Takeaway
Nine of the 13 chapters have an inline figure of the right kind; the four true gaps are I-4, I-5, I-6 and I-10, as the brief assumed. No further proposals for I-1, I-2, I-3, I-7, I-8, I-9, I-11, I-12, I-13.

### Cited Findings
- I-1: Map A18 (Adriatic inset) placed, `ch-01-genoa-prison.md` line 29. Status: covered.
- I-2: Map A3 (elder voyage) placed, `ch-02…md` line 25. Covered.
- I-3: Map A4 placed under "Map of the outbound road", `ch-03…md` line 33. Covered (home of A4).
- I-7: Diagram C13 (sewn-plank ship) placed, `ch-07…md` line 47. Hormos itself is on A4, one chapter earlier. Covered; any future Hormos map must keep the Minab caveat.
- I-8: Diagrams C15 (qanat) and C6 (tutia furnace) placed, `ch-08…md` lines 13 and 19. Arbre Sec has no fixed site (gazetteer: unfixed; facts.md S-16 second pass says the plane-tree and *šul* readings do not establish a location), so a map is **not recommended**.
- I-9: Map A5 placed under "Map of the highlands and Tarim", `ch-09…md` line 19. Covered.
- I-11: Map A6 placed, `ch-11…md` line 15. Covered.
- I-12: Diagram C4 (decimal army) placed, `ch-12…md` line 49. The A6 reference covers Caracoron/Tenduc; the planned Kaan-succession table is a table, not a figure. Covered.
- I-13: Diagram C16 (cane palace roof) placed, `ch-13…md` line 23. The plan says C17 (seasonal orbit) is "referenced in I-13"; it is placed in II-4, so I-13 relies on a cross-reference. Acceptable; unfixed Cachar Modun/Chagannor argue against a new map.

### Inferences
- The A5 map physically covers I-10's geography, so I-10 needs a new *kind* of figure (stage counts), not another map.

### Gaps
- Did not open the built PDFs; placement was read from the Markdown only.

---

## 2. I-4 (Hermenia, Turcomania, Georgiania): what figure answers a question the text raises?

### Takeaway
Recommend a new half-page **regional map A4b, "Armenia, Georgia and the Caspian: places the Book names"**, because the chapter's two error notes ([16] Baku oil placed "on the Georgian border"; [27] Euphrates into the Caspian) and its closing caution ([28] "no one can trace every pass") are all geographic questions that A4 answers only by omission. Status: **ready** after two small gazetteer additions (Paipurth, label for the Sea of Ghel).

### Anchor
After the Derbend / Sea of Ghel paragraphs, i.e. before "All these mountain chapters stitch together several caravan roads" (the paragraph citing Note [28]). Alternative: at the head of the chapter in place of the bare cross-reference.

### Purpose
Show readers (a) how much of the chapter is a road (Ayas to Tauris) and how much is a gazetteer of reported side-places; (b) where Baku, Derbent and the Caspian actually lie against the Georgia and Tabriz roads (so Note [16] and [27] are visible, not just asserted); (c) which names are Ramusio-only.

### Form and data (Map, Lambert conformal conic, extent about 33–51°E, 36–44°N; Natural Earth 1:10m; 5° graticule; scale bar about 300 km; no borders; region labels only)
Nodes (gazetteer id: reliability / id_confidence):
- `ayas` visited/firm, `savast` visited/firm, `arzinga` likely_visited/firm, `arziron` likely_visited/firm, `tauris` visited/firm: marker ramp per `style.yaml`.
- `conia`, `casaria` reported_only/firm (named in the Turcomania list), `arzizi` reported_only/probable (Lake Van country), `ararat` reported_only/firm, `georgiania` reported_only/firm (**region label, not a point; area text "Georgiania"**), `derbend` reported_only/firm, `baku` reported_only/firm.
- Add text-only label "Paipurth (Bayburt) · Ramusio only" (no gazetteer row exists; Bayburt is the field-guide photo `I-4d`; do not plot unless a gazetteer row with source is added). Add sea label "Sea of Ghel (Caspian)".
Edges:
- **Dashed** (reconstruction): `ayas`, waypoint, `savast`, `arzinga`, `arziron`, `tauris`. Identical to the existing A4 line; the chapter never says the Polos travelled it (Note [28] says no personal visit to each place is established). Do **not** draw it solid.
- **Dotted** (reported only): `arziron` to `ararat`, `tauris` or `arziron` to `georgiania` (region), `georgiania` to `derbend`, `derbend` to `baku`, `baku` to Ghel. These are spokes of a report, not a route.
- **No solid lines** anywhere: nothing in these four Book chapters (YC 1.1–4) states a travelled leg with days.
- Inset note box (text, not geometry): "The Book puts the oil on the Georgian frontier; the great oil-wells of Baku lie on the Caspian shore (Note 16)". Do not draw a "Book position" marker (no source gives coordinates for where Polo thought it was).
Layer separation (as a legend line): Book base text; "Ramusio only" in italics (Paipurth; Ararat pasture and mud; Georgian forts; sturgeon rivers per notes [12], [14], [20], [26]); modern evidence (Derbent Sasanian walls, UNESCO, Note 22); legend (Ark, Alexander's gate).

### Draft caption
"Map A4b. Armenia, Georgia and the Caspian in the Book's first four chapters. The dashed line is a reconstruction of the road from Ayas to Tauris; the dotted spokes join places the Book reports without describing a journey. Baku and Derbent lie on the Caspian, not on the Georgian frontier as the Book's wording suggests. Italic labels occur only in Ramusio. Hormos is off this map. *(Map: this edition, from the Book and S-16.)*"

### Sources
- Book text: Yule–Cordier 1903, vol. 1, Book I ch. 1–4, [Project Gutenberg ebook 10636, "The Travels of Marco Polo, Volume 1"](https://www.gutenberg.org/ebooks/10636), public domain in the USA [V]. HTML: `https://www.gutenberg.org/cache/epub/10636/pg10636-images.html` [V as listed on the ebook page; page text not read].
- Witnesses for the Ramusio-only items: [Moule & Pelliot 1938, vol. 1 (archive.org)](https://archive.org/details/descriptionofwor01polo) [V: title, 1938, Routledge, vol. 1]; chapter and page numbers used in the manuscript notes: ch. 22 p. 97 (Ararat), ch. 23 p. 99 (Caspian sturgeon/salmon). No licence statement on the page; use for citation only, do not reproduce text.
- Derbent: UNESCO 2003 listing, cited in manuscript note [22] (`@unesco2003derbent`) [R].
- Base map: [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/), "public domain" [V].
- Coordinates: gazetteer rows above, each carrying a Wikipedia link in the CSV [R].

### Reuse terms
Natural Earth PD; gazetteer is the edition's own CSV; no third-party artwork. Original generated figure.

### Uncertainties
- Which Georgian city or route Polo had in mind: the gazetteer treats Georgiania as a region; do not add a capital.
- Ark/Ararat, Alexander's gate, St Leonard's fish miracle: legend; text only.
- The twelve-day Genoese overland haul to the Caspian (Note 25) has no endpoints; draw nothing.

### Not recommended alternatives
- A "Ramusio-only inventory" bar chart: too many items are mixed ("in part") per the notes; a count would imply false precision.

---

## 3. I-5 (Mausul, Baudas): what figure answers a question the text raises?

### Takeaway
Recommend a **witness matrix (evidence table-figure), "The Caliph's end in five accounts"**, anchored to the treasure-tower exemplum, because the chapter explicitly says "chroniclers argued for generations" and Note [14] carries the evidence but the planned table `I-05.T5` is absent from the manuscript. Status: **ready, but only with the restricted matrix**; flag the TBL ledger discrepancy. A Tigris–Gulf map is **not recommended** (needs research).

### Anchor
Paragraph beginning "Behind the stagecraft, chroniclers across the Islamic world and Christendom argued for generations…", immediately before "In reality, part of the plunder went east…". It should sit where the plate `I-5-caliph-treasure` currently ends the Baudas siege section.

### Purpose
Separate Polo's tale (treasure, starvation) from other witnesses so the reader does not mistake the vault story for the historical death. Make visible that sources disagree on method (starvation, execution, carpet) and on how much is shared motif (the treasure taunt).

### Form and data (matrix, columns = narrative elements, rows = witnesses; cells use a fixed three-state glyph: reported / not reported in the checked translation / not checked; **never** use "no" for "not checked")
Rows and cells, **only** what the repo's restricted matrix supports (`research/investigations/results/S-16-final-external-intake.md`, "Restricted caliph matrix"; the report-supplied matrix that contradicts Neggaz "must not be used", `facts.md` line 165):
1. Polo (Yule–Cordier 1.6): treasure confrontation yes; confined with treasure, no food or drink yes; death by starvation. Evidence limit: Yule's narrative read, versions not collated.
2. Hayton, as quoted by Neggaz: treasure confrontation yes; confined with treasure, no food or drink; starvation. Secondary translation only.
3. Persian account attributed to Ṭūsī, as quoted by Neggaz: golden tray and rebuke yes; confinement plus a no-food-except-gold episode; death reported **without method, not starvation as cause**. Attribution debated.
4. Gregory of Akner, as quoted by Neggaz: treasure exchange yes; three days without bread or water before the exchange; given to troops to be killed (not starvation).
5. Rashid al-Din: a starvation episode and then execution at Waqf (Neggaz); mark treasure column "not specified here". Planned table also names Ibn al-Furāt (via Cordier quoting Le Strange; "later account"); keep it only with the Cordier/Le Strange note [14] reference, flag as late.
6. Modern evidence row (separate band): Wikipedia summarising Jackson 2017, Morgan 1986, Atwood 2004: executed with family and court on 20 February 1258, in a rolled carpet and trampled, because spilling royal blood was taboo. Mark as modern consensus summary, not a witness [V, secondary].
Row groups: "Polo's Book", "Later and parallel witnesses", "Modern synthesis".
Footer: "Dates: the Book dates the fall 1255; the sack was February 1258" (cross-ref B6, the Book-date-versus-history timeline in I-back-01).

### Draft caption
"Figure I-5. How the last Abbasid caliph is said to have died. Polo's treasure-tower starvation matches Hayton but not every version: other accounts have the treasure taunt without starvation, or execution by troops or in a carpet. Cells record only what the cited translations state; blank means not checked. *(Table-figure: this edition, from Yule–Cordier 1.6, Neggaz 2020 and Jackson 2017.)*"

### Sources
- Polo: [Yule–Cordier vol. 1, PG 10636](https://www.gutenberg.org/ebooks/10636), Book I ch. 6 and notes [V].
- [Neggaz 2020, "The Many Deaths of the Last ʿAbbāsid Caliph", JRAS 30](https://www.academia.edu/79828007/The_Many_Deaths_of_the_Last_Abb%C4%81sid_Caliph_al_Musta_%E1%B9%A3im_bi_ll%C4%81h_d_1258_) [R; repo marks "see note", passages inspected, not independently re-fetched]. Copyright: article, cite only; do not copy translations beyond a short phrase.
- Modern synthesis: [Wikipedia, Siege of Baghdad (1258), "Sack and aftermath"](https://en.wikipedia.org/wiki/Siege_of_Baghdad_(1258)) [V]; it cites Jackson 2017 pp. 128–129, Morgan 1986 p. 133, Atwood 2004 p. 29, Boyle 1968 p. 348, May 2018 p. 166 (the page text was only read to character 100,000 of 120,447). Wikipedia text CC BY-SA; use only facts, no wording.
- Date correction: manuscript note [11]: Cordier supplies 1258, Yule translation prints 1255 [R].
- Hayton: [Bedrosian translation, attalus.org](https://www.attalus.org/armenian/hetumtoc.html) [R; not re-fetched]; chapter not pinpointed in the repo; verify before quoting.

### Reuse terms
Original table-figure; sources cited, no text reproduced. Yule–Cordier PD; Neggaz and Jackson are in-copyright (facts only).

### Uncertainties
- Neggaz's translations are secondary; the Ṭūsī attribution is debated; Persian and Armenian originals not independently read (repo says so). Ibn al-Furāt column is relayed through Cordier quoting Le Strange.
- The chapter's other episode (the mountain moved by the cobbler, dated 1275 or 1225) is legend with conflicting dates: text only. Parallels at Tabriz and Muqaṭṭam are reported in Notes [26]; no figure.

### Alternative not recommended / needs research
- **Tigris–Gulf corridor map** (Mausul, Baudas, Bastra, Kisi, "eighteen days" Baudas to Kisi). Note [8] flags that the Book collapses the Gulf. A map could show the gap, but the "eighteen days" is the Book's figure and no sourced river-distance value is in the repo; Mausul/Baudas are already on A4 as dashed reconstruction. Status: **needs research** (not drawn). Bastra and Kisi are in the gazetteer as reported_only/firm.

---

## 4. I-6 (Tauris, Persia, Saba): what figure answers a question the text raises?

### Takeaway
Recommend a **layered "Magi at Saba" claims diagram** (schematic, not a map) answering: what did Marco see or hear at Saba, what is the Book's separate fire-and-stone story, and where do the three tomb claims point? A map or an Eight-Kingdoms figure is **not recommended** because the places are unfixed or only Yule-identified. Status: **needs research** for the parallel-tradition layer; the Book-only layer is **ready**.

### Anchor
After the paragraph beginning "The castle claims one king's grave, Saba a second, and Avah (Āvah) the third", just before the Eight-Kingdoms paragraph ("A merchant setting out again needs to know who holds the road").

### Purpose
Untangle three layers the prose interleaves: Marco's own Saba encounter (three tombs, preserved bodies, locals ignorant of the names); a story told at Cala Ataperistan (offerings, three ages, stone, well, fire) ; the competing local claims that one king lies at each of Saba, the castle and Avah (note [15]). Mark what is legend.

### Form and data (three-column schematic, plus a small locator map strip)
Columns and node text:
- **A. Reported by the Book at Saba** (solid frame): "Three tombs side by side under a square pavilion; bodies with hair and beard preserved [Book]; townsfolk answer only 'three kings'; names Jaspar, Melchior, Balthasar [Book, Latin tradition]". Modern comparison: Wikipedia's Saveh page (Legends) states the Iranian tradition that the Magi came from Saveh and quotes the same Polo description [V].
- **B. Told at the castle, three days on** (dashed frame = reported tale): "Cala Ataperistan, 'Castle of the Fire-worshippers' (site unlocated); gifts of gold, incense, myrrh; three ages see three forms; the babe's box; stone thrown in a well; fire descends; fire kept alive, fetched from up to ten days away [Book]". Legend label.
- **C. Competing tomb claims** (dotted frame): "Castle: one king; Saba: second; Avah: third [Book]. Avah, about sixteen miles SSE of Saba, bearing taken by Abbott without visiting (Yule, per note [15])".
Locator strip (not to scale): `saba` visited/firm (Saveh); `avah` reported_only/probable, approximate (Āvah, about 16 miles SSE, Yule); Cala Ataperistan **unfixed**, text only: "three days from Saba (Book); site unknown"; Kashan marked likely_visited/probable but **not named by the Book**, only by Odoric (later witness; see gaps). Lines: dotted Saba to Avah (reported), no line to Cala Ataperistan.
Optional mini-panel "Parallels (not Polo)": Matthew 2 gifts; Ammianus on sacred fire (Yule 1.13–14 nn.1–3, relayed in note [16]); Odoric on Cashan.

### Draft caption
"Figure I-6. The Magi at Saba. At Saba, Marco reports three tombs and an unhelpful answer. The story of the gifts, the stone and the fire is told at a castle whose site is unknown. The Book also records three local claims for the three kings' graves. The Magi legend combines Epiphany and Persian fire-lore. *(Schematic: this edition, from Yule–Cordier 1.13–14.)*"

### Sources
- Book: [Yule–Cordier vol. 1, PG 10636](https://www.gutenberg.org/ebooks/10636), Book I ch. 13–14 with notes nn. 1–3 (note [15] Abbott's report) [V that the ebook exists; chapter text not read this session].
- Place: [Wikipedia, Saveh](https://en.wikipedia.org/wiki/Saveh), "Legends" and "Main sights" (Aveh and Alishar as archaeological sites) [V].
- Moule–Pelliot variant text: [archive.org descriptionofwor01polo](https://archive.org/details/descriptionofwor01polo) [V]; chapter pinpoints for Saba are not recorded in the repo's notes; fetch before quoting.
- Pelliot, *Notes on Marco Polo* vol. 1, "AVA" pp. 55–56 (cited in `gazetteer.csv` `avah` notes): [R], no free link in registry; **[U]**.

### Reuse terms
Original schematic; Wikipedia used as fact source only (CC BY-SA content not copied).

### Uncertainties
- Cala Ataperistan: unlocated (manuscript note [11]); do not plot it.
- Avah's position is Yule/Abbott's bearing, "approximate"; the gazetteer places it at 34.82, 50.45 with id_confidence probable.
- Whether the "three tombs at Saba" belong to Polo's outward or return journey, and how Saba's tombs relate to the Cologne relics (a later tradition not discussed in the manuscript): not drawn.
- Odoric's Magi account (cited in the manuscript place table for Kashan): not verified this session; **[U]**.

### Alternatives
- **Eight kingdoms of Persia map** (Casvin, Curdistan, two Lors, Suolstan, Istanit, Serazy, Soncara, Tonocain): **not recommended** as a map. Only `tonocain` is in the gazetteer (a regional reference, not a boundary); Istanit/Isfahan is a conjectured copyist's slip (note [18]); Yule's identifications for Suolstan and Soncara are not independently checked in the repo. The existing plan (a table with identification and confidence) is the better form; it is also missing from the manuscript (see discrepancy above).
- **Tabriz trade-network schematic** (Gulf spices, Baudas silk, Genoese factors, "Cremesor"): **not recommended**: no quantity or route values in the Book beyond list items; would invite invention.
- **Reuse A4** for the Tauris-to-Kerman road: A4 already dashes Tauris, Saba, Yasdi, Kerman. If a map is wanted in I-6, place a half-scale excerpt of A4 (same data) rather than a new map. Status: reuse existing.

---

## 5. I-10 (Pamier, Cascar, Cotan): what figure answers a question the text raises?

### Takeaway
Recommend a **stage-and-days strip, "What the Book counts from Badashan to Lop"**, scaled by nothing, to show which durations the Book states, which are reported rather than travelled (Bolor, Samarcan), and where the ten-day and twenty-day claims sit. A5 (already in I-9) shows the places but not the counts. Status: **ready**, using only numbers printed in the chapter and Book text; verify two days-counts first.

### Anchor
After the Pamier paragraph ("Then comes the Pamier … twelve days with every ounce of food…"), i.e. before the plate `I-10-pamier-crossing`; or immediately after "See the map of the highlands and Tarim, I-9" at the chapter head.

### Purpose
Answer the reader's question "how long was each stage and which stages are on the road?" without inventing distances. Separate the **Book's** day counts, **later-witness** additions (Ramusio-only items), and **modern evidence**.

### Form and data (horizontal strip, one row, left to right; text boxes are equal width, not proportional to distance; label every box "not to scale")
Boxes (line style = relation to the line of march):
1. **Solid**: Badashan to Vocan: "12 days up the river" [Book; chapter note 1].
2. **Solid**: Vocan: "three days wide; chief 'None'" [Book].
3. **Solid**: "three days higher: the highest ground, no bushes" [Book].
4. **Solid**: Pamier: "twelve days, no houses, no birds, fire weak" [Book]; sub-flag "good grass, ten days to fatten a lean beast" (Book per French text; lake detail only in TA/Ramusio, notes [3]–[4]).
5. **Dotted spur**: Bolor: "forty days of mountains, skin-clad hunters" **reported, off the line of march** (notes [10]; Pelliot: Balūr).
6. **Solid**: Cascar to Yarcan to Cotan: Cotan "eight days east of Yarcan" per the chapter text; verify exact wording at YC 1.36.
7. **Dotted spur**: Samarcan, church with the hanging pillar, "Polo does not claim to have been there" [gazetteer: reported_only/firm].
8. **Solid or dashed**: Pein: gazetteer id_confidence **disputed**; label "Pein?" with "Uzun-tatïr (Pelliot, Bernardini) or near Keriya (Cordier)".
9. **Solid**: "thirty waterless days" to Lop and the desert: chapter wording; verify against YC 1.37–38.
Sidebar boxes with layer tags: **Book**: day counts, goitre at Yarcan, jade stones at Pein. **Ramusio-only**: wolves and horn cairns (note 6), water explanation of goitre (note 20), cotton at Yarcan (note 21), name Great Turkey extended to Lop (note 26). **Modern**: *Ovis polii* named by Blyth 1841 citing Polo (note 5); *Bám-i-Duniah* "Roof of the World", Wood 1838 via Yule (note 9). **Legend**: floating pillar.
Do **not** add altitudes, distances or the boiling temperature in this figure.

### Draft caption
"Figure I-10. The stages of Marco's mountain crossing as the Book counts them. Boxes are not to scale. Solid boxes belong to the line of march; dotted boxes mark Bolor and Samarcan, which the Book reports without describing a visit. Pein's position is disputed. *(Schematic: this edition, from Yule–Cordier 1.32–37.)*"

### Sources
- Book: [Yule–Cordier vol. 1, PG 10636](https://www.gutenberg.org/ebooks/10636), Book I ch. 32–37 (Pamier ch. 32; Cascar 33; Samarcan 34; Yarcan 35; Cotan 36; Pein 37) [V ebook; chapter text not read this session].
- Variants: [Moule & Pelliot 1938 vol. 1](https://archive.org/details/descriptionofwor01polo), chs. 49–54 per manuscript notes (ch. 50 pp. 141–142 for the Pamier; ch. 54 p. 146 for the Cotan produce) [V item; page numbers from manuscript notes [R]].
- V witness: [Simion 2019 (Ca' Foscari, open access CC BY 4.0)](https://doi.org/10.30687/978-88-6969-321-2) [R; not re-fetched], §§ 26.16–17 and 28.3–8 per manuscript notes. French: [Eusebi 2018](https://edizionicafoscari.unive.it/en/edizioni4/libri/978-88-6969-224-6/) [R], ch. 49 § 9; ch. 53 §§ 4–8.
- Pein: [Bernardini, Encyclopaedia Iranica, "Polo, Marco"](https://www.iranicaonline.org/articles/polo-marco/) [R; not re-fetched]; Pelliot, *Notes* vol. 2 pp. 800–802 [R, no link; **[U]**].
- Blyth: [BHL part 13450](https://www.biodiversitylibrary.org/part/13450) [R]. Cotan/jade/Marco Polo context: [Wikipedia, Hotan](https://en.wikipedia.org/wiki/Hotan) (jade from Yurungkash "White Jade River"; Polo's eight-day province, cotton, vineyards) [V]; the page does not mention a Black Jade River by name.

### Reuse terms
Original schematic; Simion V CC BY 4.0; others cited, not copied.

### Uncertainties
- Which Pamir line, and how the "twelve days" reconcile with the road to Cascar: Yule discusses several lines (notes [1], [7]); do not draw a path on a map here.
- Pein and Uzun-tatïr/Keriya; Bolor limits (Pelliot).
- Whether Polo personally visited Cotan or Pein is in the gazetteer as visited/uncertain; the figure only labels the Book's own order.

### Alternatives not recommended or needing research
- **Altitude-and-boiling panel** (Marco's fire that "would not cook"): the physics is robust (my own standard-atmosphere estimate is about 86–87 °C near 4,000 m; WebSearch result, **not a sourced figure**; an Engineering Toolbox table row labelled 4000 is in feet, so it does not apply; the two relevant sources are [Wikipedia, High-altitude cooking](https://en.wikipedia.org/wiki/High-altitude_cooking) and [Engineering Toolbox](https://www.engineeringtoolbox.com/boiling-points-water-altitude-d_1344.html), both **[U]**, only found by search, not opened). Marco's own altitude is unknown, the Book blames cold (note [8], "the cause … stays open"), and the manuscript states no elevations. Status: **needs research** (a sourced elevation for the Pamir stretch, e.g. a gazetteer elevation field, would be required). Do not plot.
- **Jade-river schematic** (Yurungkash, Karakash, Cotan, Pein): **needs research**. Hotan's page names the White Jade River; Pein's location is disputed; Book's "jasper and chalcedony" is not a river inventory. Photograph `I-10d` (CC BY-SA 4.0 per `visual-sources.md`) already serves as visual support.
- **Reuse A5**: already placed in I-9; if the strip is not accepted, add an inline repeat of A5 (same data, no new status).

---

## 6. Cross-cutting notes for the report writer

### Takeaway
Reuse is preferred where A4/A5 already hold the geography; the new figures are one map (I-4), one evidence matrix (I-5), one legend-layer schematic (I-6) and one stage strip (I-10). All four obey the three line styles and avoid modern borders.

### Cited Findings
- Edition conventions (solid/dashed/dotted, Natural Earth, Equal Earth/Lambert, 4.5 in measure, SVG+PDF, YAML per map): `editorial/plans/multimedia-plan.md` "Principles" and "Visual system".
- Hormos caption rule: `multimedia-plan.md` § A "Map caption rule (S-16)".
- Natural Earth: "in the public domain" [V: naturalearthdata.com/about/terms-of-use/].
- Yule–Cordier vol. 1 on Gutenberg: "Public domain in the USA" [V].
- Moule–Pelliot vol. 1 on archive.org: page shows no licence statement; Routledge 1938 [V].

### Gaps
- Wikisource (Yule–Cordier) chapter URLs: not fetched; no confirmed URL. Gutenberg is the repo's own cited link.
- DARE / Digital Atlas of Roman and Medieval Civilizations: the URL `dare.ht.lu.se` failed (DNS lookup error); not verified, and it covers the Roman world, so it is not suited to these chapters anyway. Pleiades, GeoNames and Latham Penguin not consulted.
- Odoric's Magi passage (Cashan), Hayton's chapter reference, Pelliot's *Notes* pagination, Yule 1.36–38 exact day counts: not read this session.
- The I-5 and I-6 tables listed as "Done" in `TBL-tables.md` are absent from the Markdown; either the ledger or the build is out of sync.
- Page images of every Yule note are unseen; chapter note cross-references rely on the manuscript's own notes.
