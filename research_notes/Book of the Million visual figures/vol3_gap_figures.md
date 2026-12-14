# Volume III gap chapters: map and diagram research (III-2, 3, 4, 7, 8, 10, 11, 12)

Scope: read-only pass over `manuscript/vol-3/`, `editorial/plans/multimedia-plan.md`, `research/registry/*`, `research/gazetteer.csv`, `materials/figures/data/{A16,B5}.yaml`, and the rendered PDFs of A1, A16, A17, B5, C11. Nothing in the manuscript or assets was modified. All figures below are proposals: source-generated SVG+PDF at the 4.5 in measure, shared palette, no modern borders, solid = stated by the Book, dashed = reconstruction, dotted = reported only. Gazetteer reliability and id_confidence values are quoted from `research/gazetteer.csv`.

Link-check legend used below: [V] fetched and confirmed this session; [S] surfaced only in a search result; [X] failed or empty on fetch (do not rely until re-checked); [R] link taken from the repo registry, not re-fetched.

## 1. Coverage table and inline-placement audit

### Takeaway
Of the 8 gap chapters, III-11 already carries an inline figure (Timeline B5, `ch-11-afterlives.md` line 39, id `fig-b5-reception`), so the earlier audit's "no figure" is a counting-rule issue, not a missing asset. III-1, III-5, III-6 and III-9 have placed inline figures; no new figure is needed there. Seven of the eight gaps have a defensible, evidence-backed concept; III-4 and III-7 need small data checks before build.

### Cited Findings
- III-1: Diagram C12 (line 16) and Map A15 (line 36) are inline; plates are separate. — [ch-01](../../manuscript/vol-3/ch-01-ships-chipangu.md)
- III-5: Map A17 is inline at line 14 (fig id `fig-a17-book-and-coast`); III-6 has Diagram C10 inline at line 47 and only refers to A17 (the A17 SVG itself lives in III-5). — [ch-05](../../manuscript/vol-3/ch-05-maabar-st-thomas.md), [ch-06](../../manuscript/vol-3/ch-06-mutfili-kesmacoran.md)
- III-9: Map A16 (line 30) and Diagram C11 (line 34) are inline. — [ch-09](../../manuscript/vol-3/ch-09-cocachin-return.md)
- III-11: B5 is inline; its YAML has 23 events (1298 through 2024), including Cépoy 1307, "Marco Polo Milion" 1319, Wood 1995; the rendered PDF text confirms these. The 2026-11-19 review found the caption mismatch, since fixed in the chapter caption ("…to 2024… axis breaks between 1680 and 1815"). — `materials/figures/data/B5.yaml`; `research/investigations/results/B5-review-2026-11.md`
- III-10 has no figure, only a cross-reference to B5 in Note 18. III-12 has an inline Markdown table (7 rows: claim / evidence / verdict) and one inline facsimile (Catalan Atlas caravan), no map or diagram.
- B5's label "Lisbon: Portuguese, from Pipino" (1502) is not supported by ch-11 text or Note 13, which says only that Valentim Fernandes paired Polo with Conti. Check facts F-21 / Cordier App. H before the next B5 regeneration.

| Chapter | Suggested figure | Status | Existing asset | Key uncertainty |
|---|---|---|---|---|
| III-2 | New A19 "Zayton to the Straits": Book's stated stages Chamba, Condur, Locac, Pentam, Malaiur; Java as dotted spur | ready (with caution flags) | none; A16 dashes cross the same sea but depict the embassy reconstruction, do not reuse | Locac (Lopburi vs Ligor), Malaiur (Jambi), Chamba date 1280/1285/1288, Java unvisited |
| III-3 | New A20 "Java the Less: six named kingdoms of eight" (north Sumatra regional) | ready | A16 only marks Samara as a possible stop | Dagroian disputed; Basma uncertain; Fansur reliability conflict (see §3); two kingdoms unnamed |
| III-4 | New A21 "Lambri to Seilan" Bay of Bengal map, Adam's Peak inset as claims panel | needs research (small) | none | Gauenispola unfixed; Sendemain ID disputed; Adam's Peak needs a gazetteer row; footprint wording |
| III-7 | New A22 "The Book's chain vs the coast": bearing schematic and modern placement, with Madeigascar name-drift strip | needs research (small) | A1 (overview only), C11 cross-ref | Male and Female unfixed (never pinned); Madeigascar = Mogadishu is Pelliot/Andreose reconstruction |
| III-8 | New A23 "Aden to Hormos: the Book's bearings vs the shore"; alternative: itinerary comparison Aden to Alexandria | ready for map; comparison needs research | C11 (monsoon, reuse by cross-ref), A16 (Gulf end only) | Hormos? = Minab proxy; Calatu to Hormos leg; Sanudo figures |
| III-10 | New C18 "Milione: explanations against documents" | ready (3 hypotheses); needs source for "Emilione" | B5 (cross-ref only) | 1305 surety may be a namesake; Agnese; "Emilione" unattributed in Note 8 |
| III-11 | Reuse B5 (placed). Add C19 "Witness families" only if a diagram is required | reuse existing; C19 needs research | B5 | Stemma disputed; sigla meanings must be checked in Moule–Pelliot |
| III-12 | New C20 "Wood's objections and where the replies engage them" matrix | needs research (small) | inline table (keep) | cell coding for replies known only via Ma/Gadrat |

### Inferences
- Counting rule: if "map or diagram" excludes timelines, III-11 still needs C19; if timelines count, III-11 is covered and C19 is optional.
- Proposed numbering A19–A23 and C18–C20 follows the multimedia plan's next free numbers (maps run to A18, diagrams to C17); confirm with the plan owner.

### Gaps
- Repo key `ycadd` links Gutenberg 12410, which [V] resolves to "The Travels of Marco Polo, Volume 2" (Yule–Cordier text), not Cordier's 1920 Addenda by title. Check before citing it as the Addenda. https://www.gutenberg.org/ebooks/12410
- Repo link for `rougeulle2017qalhat` (https://journals.openedition.org/cy/3442) returned 404 [X]. Needs a replacement locator before the III-8 figure cites Qalhat archaeology.

## 2. III-2 Chamba, Java, Locac, Pentam

### Takeaway
A regional map of the Book's stated stages answers "how does the southern road run, and which stops did Polo actually see?" without borrowing A16's embassy reconstruction. Status: ready, with labels that keep Java, Locac and Malaiur visibly tentative.

### Cited Findings
- Anchor: after the Pentam rudder-lifting paragraph (before the `III-2-shoal-rudders` plate, line 38–40), or after the Malaiur paragraph (line 42).
- Book stages and stated distances (as the chapter prints them, from Yule 3.5–3.8): Zayton to Chamba 1,500 mi WSW; Chamba to Java 1,500 mi (reported, "Polo did not visit Great Java", Note 13); Chamba to Sondur/Condur 700 mi SSW (Yule follows Pauthier's restart bearing, Note 22); Condur to Locac 500 mi; Locac to Pentam 500 mi; Pentam sixty-mile shoal strait; Malaiur thirty miles beyond. — [ch-02](../../manuscript/vol-3/ch-02-chamba-java.md) Notes 1, 13, 22–30
- Yule–Cordier Book III chapter headings are 3.5 Chamba, 3.6 Java, 3.7 Sondur/Condur and Locac, 3.8 Pentam and Malaiur (from the Gutenberg synopsis; ch. 3.9 onward confirmed as IX–XIV). — [Gutenberg 12410, Vol. 2 text](https://www.gutenberg.org/ebooks/12410) [V]
- Gazetteer rows: chamba (13.5, 109.2; visited; probable; region), java (-7.5, 110.0; reported_only; firm; region), condur (8.69, 106.61; reported_only; probable), sondur (unfixed, never plotted), locac (14.8, 100.6269; uncertain; probable), pentam (1.15, 104.5; likely_visited; probable), malaiur (-1.59, 103.61; uncertain; probable). — `research/gazetteer.csv`
- Locac: Pelliot = Lopburi (Lavo), Yule favoured Ligor, citing the 1292 Sukhothai (Ram Khamhaeng) inscription whose authenticity is contested. — ch-02 Note 27; Ram Khamhaeng forgery debate in `research/registry/enrichment.md` E37a (Chamberlain 1991, [contents, sealang.net](http://sealang.net/sala/ram91) [R])
- Chinese record contradicts the Book on Chamba: peaceful investiture 1278; invasion late 1282; retreat spring 1284; Sagatu dies in Annam 1285; Java expedition 1292–93 under Shi Bi, Ike Mese, Gao Xing. — ch-02 Notes 2, 6, 19–21 (*Yuan shi*, juan 13, 17, 129, 162, 210)
- Pelliot's *Notes on Marco Polo* is the standard locator for Locac and Pentam (entries cited as vol. 2 pp. 766–770 and entry 313 in the repo); Moule–Pelliot 1938 is on the Internet Archive. — [Moule–Pelliot vol. 1](https://archive.org/details/descriptionofwor01polo) [V]; Pelliot 1959 [R], no free link found.
- Reuse terms: Yule–Cordier is public domain; Natural Earth is public domain (per the multimedia plan); Pelliot 1959 and Moule–Pelliot are cited for facts, not reproduced.

### Inferences (brief)
- Form: Lambert conformal conic regional map, about 4.5 x 4.5 in, extent roughly 95–125E, -9 to 28N (to be fixed in YAML; do not extend to Java's east end).
- Edges: solid Zayton to Chamba (Book-stated stage, illustrative course); solid Chamba to Condur to Locac to Pentam to Malaiur (stated sequence; the Condur restart from Chamba is Yule/Pauthier's reading, so mark the Condur leg dashed); dotted Chamba to Java (reported only). Java marker: white with black ring, regional label "Java (reported only)". Locac and Malaiur: "?" labels per the disputed-place rule; caption names Ligor and Jambi alternatives. Sondur: unpinned text only.
- Draft caption: "Map A19. The Book's southern stages from Zayton. Solid lines follow the stated sequence along illustrative courses; the dashed leg to Condur follows Yule's reading of the bearing; the dotted line marks Java, which the Book reports without a visit. Locac is placed at Lopburi after Pelliot (Yule preferred Ligor); Malaiur at Jambi (uncertain). *(Map: this edition, from the Book and gazetteer.)*"
- Alternative (needs research): a two-lane chronology "Book against Yuan shi" for Chamba and Java (1278/1280/1285/1288 vs 1282–84; 1292–93). It would extend B6 (Book date vs history) rather than add a new form; evidence sits in Notes 2, 6, 10, 19–21 and is solid, but facts.md rows would be needed per the timeline rule.

### Gaps
- Chamba date variants (1280 Pauthier/Ramusio, 1285 Geographic Text, 1288 Geographic Latin) cannot be placed on a map; keep them in the Notes.
- Did not open Yule 3.5–3.8 text itself (Gutenberg file is 2.3 MB and the fetch returned only the synopsis); verify the mileages against the text before build.
- No source found that places the fleet of 1291 at Champa on the return (scholarship.md Q7).

## 3. III-3 Java the Less: Ferlec to Fansur

### Takeaway
A regional map of north Sumatra that separates the six named kingdoms from the two the Book never describes, with disputed identifications marked, answers the chapter's central question (which are real places, which did Marco see). Status: ready.

### Cited Findings
- Anchor: after the opening paragraph, before "Step onto the high poop deck" (line 11–13), or alongside the Samara camp plate (line 33).
- Chapter claims eight kingdoms, six described; the two others are not named and not visited (ch-03 Note 4, citing Yule 3.9 n. 2 and 3.11). — [ch-03](../../manuscript/vol-3/ch-03-java-less-sumatra.md)
- Yule–Cordier headings: IX Java the Less, Ferlec and Basma; X Samara and Dagroian; XI Lambri and Fansur. — [Gutenberg 12410](https://www.gutenberg.org/ebooks/12410) [V]
- Gazetteer (lat, lon; reliability; id_confidence): ferlec 4.80, 97.60; likely_visited; firm (approximate). basma 5.10, 97.20; uncertain; probable (approximate). samara 5.1667, 97.1667; visited; firm (approximate). dagroian 4.50, 98.00; uncertain; **disputed** (region). lambri 5.55, 95.30; likely_visited; firm (approximate). fansur 2.00, 98.40; reported_only; firm. — `research/gazetteer.csv`
- Identifications by place: Ferlec = Perlak (Yule 3.9 n. 3); Basma = Pasai/Pacem area (Yule 3.9 n. 4, Pelliot Notes I pp. 86–87, entry 62); Samara = Samudera Pasai; Dagroian: Pelliot calls it a crux, suggests a Batak-related polity near Pedir, offers no firm solution (Notes II pp. 613–615); Lambri = Lamuri, Aceh headland, with Daly et al. 2019 placing medieval Lamri at Lamreh; Fansur = Barus. A search-result excerpt of the Digital Silk Road scans of Yule vol. 2 matches Pelliot's remarks on Dagroian, Lambri and Basma. — `research/gazetteer.csv` notes; [Yule–Cordier scan pages, DSR](https://dsr.nii.ac.jp/toyobunko/III-2-F-c-104/V-2/page/0244.html.en) [S]
- Samudera Pasai: Malik al-Salih tombstone dated 1297; Lambourn and Ismail debate contemporary versus later stones; Wikipedia's page itself mixes 1267 and 1297 for the same ruler, so do not source the date from it. — ch-03 Note 21; [Lambourn 2008](https://doi.org/10.1163/156852008x307447) [R]; [Samudera Pasai, Wikipedia](https://en.wikipedia.org/wiki/Samudera_Pasai_Sultanate) [V]
- Witness layers for Samara: wooden defences in F and V; ditches, five towers and about 2,000 men in Zelada and Ramusio; trade with villagers Ramusio-only. — Notes 15–17; [Simion 2019, CC BY 4.0](https://doi.org/10.30687/978-88-6969-321-2) [R]

### Inferences (brief)
- Form: regional map, Lambert conic, extent about 93–106E, -4 to 8N, 4.5 x ~4.5 in. Pole Star note as a text caption cross-reference to C10 (Note 2), no new data.
- Markers: Samara black (visited); Ferlec and Lambri grey (probably visited); Basma white-grey ring "Basma?"; Dagroian drawn as an unpinned regional ring labelled "Dagroian? (site disputed)"; Fansur white with black ring (reported only).
- Edges: solid coastal sequence Ferlec, Basma, Samara, Dagroian, Lambri, Fansur only if the chapter order is the Book's; Basma to Fansur is the Book's order and is not a geographic order (Fansur lies at 2N on the west coast; Lambri at the north tip). Recommend dotted for Dagroian onward and a note "numbers 1–6 follow the Book's order". Do not draw two ghost kingdoms.
- Draft caption: "Map A20. The six Sumatran kingdoms the Book describes, numbered in its order. The Book says the island has eight and names six. Dagroian cannot be fixed (Pelliot calls it a crux); Basma and Ferlec are placed at Pasai and Perlak after Yule. Marker positions are regional, not surveyed. *(Map: this edition, from the Book and gazetteer.)*"

### Gaps
- Conflict to resolve: gazetteer lists Fansur as reported_only, while ch-03 (Note 31, Eusebi's French edition) has the travellers eating sago at Fansur in the first person and the text says six harbours he "touches". Pick one and say so in the caption, or mark Fansur "reported (one text has Marco eating sago there)".
- I could not open Yule's own n. 2 on the eight kingdoms or Pelliot's volume pages; locators above are the repo's.
- Whether a map should show the "eight" at all: no source seen names the missing two.

## 4. III-4 Necuveran, Angamanain, Seilan

### Takeaway
A Bay of Bengal map from Lambri to Seilan, with a small Adam's Peak "claims" inset, is the figure the chapter needs. It is ready except for a gazetteer row for the Peak and a check on the footprint wording.

### Cited Findings
- Anchor: after the Seilan arrival paragraph (line 19) or before the Adam's Peak plate (line 27).
- Stated sequence in the Book: Lambri north to Gauenispola (about 150 mi, never described again), then Necuveran, then Angamanain, then Seilan about 1,000 mi WSW. Seilan circuit 2,400 mi (older charts 3,600), true coast under 700 mi. — [ch-04](../../manuscript/vol-3/ch-04-necuveran-seilan.md) Notes 1, 2, 9, 10 (Yule 3.11–3.14)
- Gazetteer: necuveran 7.5, 93.7; likely_visited; firm (region). angamanain 12.5, 92.8; reported_only; firm (region). seilan 7.8731, 80.7718; visited; firm (region). gauenispola unfixed (unplotted). lambri as above. — `research/gazetteer.csv`
- Sendemain's identity is open: Yule (Parakramabahu), Tennent (Chandra Banu), a northern Tamil chief; Hultzsch reports 1284 vs 1288 for Bhuvanekabahu I's death. — ch-04 Note 11; Tennent 1859 (`tennent1859ceylon`, no direct link in the registry)
- Adam's Peak: 2,243 m, southern Central Highlands, about 40 km NE of Ratnapura; Buddhist footprint, Hindu (Shiva), some Muslim and Christian traditions (Adam; St Thomas); Ibn Battuta climbed in 1344 and describes chains. The same page states that Polo "did not mention a footprint", which conflicts with chapter wording at line 29 and Note 18; verify against Yule 3.15 before the caption mentions a footprint. — [Sri Pada, Wikipedia](https://en.wikipedia.org/wiki/Sri_Pada) [V] (secondary source, use only as a lead)
- In the Book only Muslims (Adam) and Buddhists (Sagamoni Borcan) claim the peak; Hindu, Gnostic and Christian claims come from outside sources. — facts F-23; ch-04 Note 18
- Relic mission: Yuan embassy of 1284 in the Book; Chinese annals record Ceylon relic envoys in the 1280s (Yiheimishi), date unconfirmed (Note 29).

### Inferences (brief)
- Form: Lambert map, extent about 90–106E (to include Lambri) by 4–14N is awkward at 4.5 in; use two coordinated panels or crop Lambri to a marginal arrow. Recommended single map 90–100E to 78–82E is not possible, so choose: (a) full Lambri to Seilan, ~28 degrees wide, 4.5 x ~2.8 in; the Adam's Peak inset is a separate half-width diagram (like A13's Tyunju inset) showing a three-row table: "In the Book: Adam (Muslim), Sagamoni Borcan (Buddhist); Outside the Book: Shiva (Hindu), St Thomas (some Christians)".
- Edges: solid Lambri to Necuveran to Angamanain to Seilan only for the stated sequence; Angamanain marker white-ring (reported only); Gauenispola as floating text "Gauenispola (unfixed)". Seilan label and a small "Adam's Peak" tick need a gazetteer row (source: GeoNames/Wikipedia; licence CC BY).
- Do not draw the relic journey to Cambaluc as a line (no route evidence); mention it in the caption.
- Draft caption: "Map A21. From Lambri across the Bay of Bengal. Solid lines follow the Book's order of islands; Angamanain is reported, not visited. Gauenispola cannot be placed. Sendemain, Seilan's king, is identified differently by Yule, Tennent and later writers. *(Map: this edition, from the Book and gazetteer.)*"

### Gaps
- Footprint wording; Adam's Peak coordinates not in gazetteer; Pleiades does not cover medieval Sri Lanka well (not searched).
- Did not verify the 1,000-mile and 150-mile figures against the Yule text.

## 5. III-7 Male and Female, Scotra, Madeigascar, Zanghibar, Abash

### Takeaway
The reader's question is "where are these places, and why do the Book's bearings not match the map?" A schematic that sets the Book's chain beside modern positions answers it, and handles unfixed Male and Female without pinning them. Status: needs light research.

### Cited Findings
- Anchor: opening (line 12) or after the Madeigascar paragraph (line 28).
- Book chain as stated in the chapter: Kesmacoran to Male and Female about 500 mi south; Male and Female thirty miles apart; Scotra about 500 mi further south; Madeigascar about 1,000 mi south of Scotra; Zanghibar; Abash as "Middle India"; Maabar to Madeigascar about twenty days, return three months; 12,700 islands, 13 greater and 8 lesser kingdoms. — [ch-07](../../manuscript/vol-3/ch-07-male-abash.md) lines 12–52; Yule 3.31–3.35
- Gazetteer: male-and-female legendary, unfixed, no coordinates, **never plotted** (map.py refuses); scotra 12.5, 53.8; reported_only; firm. madeigascar 2.0392, 45.3419; reported_only; probable (Mogadishu). zanghibar -6.1659, 39.2026; reported_only; probable (region). abash 9.145, 40.4897; reported_only; firm (region). aden 12.7855, 45.0187; reported_only; firm. kesmacoran: see III-6 row. — `research/gazetteer.csv`
- Male and Female: Yule weighs the Maldives, Kuria Muria, Abd al-Kuri; no society located; the gazetteer note says the chapter refuses the Maldives. — ch-07 Notes 1, 6
- Madeigascar = Mogadishu: Pelliot proposes it; Andreose argues a scribal corruption (Z *Mogdaxo*, V *Madaschor*, F index *Mogclasio*), pp. 76–77, and also asserts a link to the later island name, which the repo says to attribute, not state. — ch-07 Note 16; `research/registry/scholarship.md` Q8; Pelliot 1959, vol. 2 pp. 779–781 [R]; [Andreose 2024 PDF](https://air.uniud.it/retrieve/b3b7119f-e838-4452-a8fb-d541865d0e91/2024%20The%20textual%20Transmission.pdf) [S, fetch timed out]
- Abash war: Book says 1288; an Ethiopian embassy to Cairo in 1290 died at ʿAydhab (Ibn ʿAbd al-Zahir, via Loiseau 2019); Trimingham proposes Yagbeʾa Sion. — ch-07 Notes 33, 35, 37, 38; [Loiseau 2019](https://doi.org/10.1163/9789004384637_021) [R]
- Existing map A1 shows the Indian Ocean only at overview scale; C11 shows monsoon seasons for the Cocachin voyage; neither shows these coasts or the bearing issue. — A1 and C11 PDFs inspected via text extraction only.

### Inferences (brief)
- Form: two-panel figure, 4.5 x ~5 in. Left panel (schematic, no geography): vertical ribbon of the Book's chain, Kesmacoran, Male and Female (hollow, unfixed), Scotra, Madeigascar, Zanghibar, labelled with the stated mileages as "Book: 500 mi" etc. Right panel (Natural Earth, Mercator-free Equal Earth, extent ~35–70E by -8 to 28N): modern positions of Kesmacoran (see III-6 row), Scotra, Aden, Mogadishu, Zanzibar coast ring, Abash ring; thin dotted grey lines linking panels to show the displacement. No line between right-panel points (no stated route).
- Strip beneath: "Madeigascar: name forms in witnesses" F index *Mogclasio*, V *Madaschor*, Z *Mogdaxo*, Book *Madeigascar* (Andreose's reconstruction, Pelliot agrees on Mogadishu).
- Draft caption: "Map A22. Left: the Book's chain of places with its stated distances. Right: the same places on a modern map. The Book's bearings do not fit the coast, and Male and Female cannot be placed. 'Madeigascar' is read as Mogadishu by Pelliot and, through a textual argument, by Andreose; the island of Madagascar is not meant. *(Diagram and map: this edition.)*"
- Alternative: omit the schematic and only do a regional map of Socotra, Mogadishu, Zanzibar, Aden. Weaker: hides the bearing problem.

### Gaps
- Mileage and direction checks against Yule needed; Kesmacoran's row must be read from the gazetteer.
- Ethiopian "Abash" has no source for borders; keep as a labelled region, no outline.
- Zanzibar vs the broader Swahili coast: region ring, not a point.

## 6. III-8 Aden, Esher, Dufar, Calatu, Hormos Again

### Takeaway
Preferred figure: a map of the Arabian shore from Aden to the Gulf that sets Polo's compass bearings against the real coast (the chapter itself says they are skewed) and carries the Hormos? caveat. Alternative: a three-column itinerary comparison for the Aden to Alexandria pepper road. A new monsoon diagram is not recommended; cross-reference C11.

### Cited Findings
- Anchor: opening (line 11) for the map; the Alexandria comparison belongs after line 13.
- Book sequence: Aden; Esher 400 mi NW of Aden; Dufar 500 mi onward; Calatu 600 mi NW; Hormos 300 mi NNW of Calatu; Kisi (Kish) mentioned about 500 mi WNW of Calatu. — [ch-08](../../manuscript/vol-3/ch-08-aden-hormos.md) Notes 11, 19, 21, 28–30 (Yule 3.36–3.40)
- The chapter states the real coast runs ENE from Aden and that Calatu lies NE of Dhofar (Notes 11, 21), i.e. the Book's bearings are rotated. Use this as the figure's thesis.
- Gazetteer: aden 12.7855, 45.0187; esher 14.76, 49.60; dufar 17.0151, 54.0924; calatu 22.70, 59.37; hormos 27.1308, 57.0869 (uncertain; disputed; approximate; "Old Hormuz, Minab area"); kisi 26.5575, 53.9803; all reported_only except hormos uncertain. — `research/gazetteer.csv`
- Hormuz caveat: the old mainland port was near modern Minab; the capital moved to the island (Jarun/Jerun, now Hormuz Island) at the turn of the 14th century, with sources differing by a year (1300 vs 1301); Iranica adds that Harmozia (Arrian, Nearchus) is sometimes identified with Minab, and that the Jerun story is of uncertain reliability. — [Kingdom of Hormuz, Wikipedia](https://en.wikipedia.org/wiki/Kingdom_of_Hormuz) [V]; [Iranica, Hormuz I](https://www.iranicaonline.org/articles/hormuz-i) [S]; [Iranica, Hormuz II](https://www.iranicaonline.org/articles/hormuz-ii/) [X, HTTP 403 on fetch]; Pleiades Harmozeia/Armuzia entries exist, e.g. https://pleiades.stoa.org/places/29586 [S]. Edition caption rule S-16: "Hormos? marks the Minab area; the exact site of Old Hormuz is uncertain." — `editorial/plans/multimedia-plan.md`
- Qalhat archaeology: late 13th-century ramparts, workshops (Rougeulle 2017); chapter Note 25. Repo locator returned 404 [X].
- Pepper road: Book, 7 days by small boats up the Red Sea, 30 days by camel to the Nile, then barge to Alexandria; Ramusio adds zerms and the Calizene canal; Sanudo gives a nine-day camel portage and Nile navigation. Note 4 says the camel trek was nearer 13–20 days from ʿAydhab, with no source named in the Note. — ch-08 Notes 3–6 (Yule 3.36 n. 1)
- C11 already covers monsoon months for both seas from Deng and Li 2011 "by analogy" (a Ming-era account) and F-15. A new monsoon diagram would duplicate it and rest on the same analogy. — C11 PDF text; facts S18-F4; [Deng and Li 2011](https://doi.org/10.1017/S0373463310000469) [R; DOI redirects to Cambridge Core, not read]

### Inferences (brief)
- Map form: Equal Earth or Lambert, extent about 40–62E by 10–30N, 4.5 x ~4.2 in. Two overlays: faint grey "the coast" (Natural Earth) with gazetteer markers (all reported-only white ring, Hormos? white-grey ring labelled "Hormos? (Minab area)"), and a dotted line labelled "the Book's order" Aden to Esher to Dufar to Calatu to Hormos. Edge style: dotted, since all are reported-only places in the gazetteer; this departs from the A17 "solid = stated order" convention, so confirm with the plan owner. Add short labels "Book: 400 mi NW" etc. No modern borders; no Oman/Yemen outlines.
- Alternative comparison diagram: three vertical lanes (Book / Ramusio / Sanudo) from Aden to Alexandria, nodes Aden, Red Sea landing (unnamed in the Book; Yule's candidates ʿAydhab, Quseir need source), Nile, Alexandria; bars labelled with each text's own figures; no distances drawn to scale.
- Draft caption (map): "Map A23. The Arabian shore as the Book orders it. Dotted line: the Book's sequence and bearings, all at second hand; the real coast runs east-north-east from Aden. Hormos? marks the Minab area; the exact site of Old Hormuz is uncertain. *(Map: this edition, from the Book and gazetteer.)*"

### Gaps
- Cannot confirm Sanudo's nine days from the page itself (only via Yule n. 1 as cited in Note 6).
- The 13–20 day ʿAydhab to Qus claim in Note 4 lacks a source; verify before it appears on a figure.
- Which Gulf island Marco meant by the fort near the mouth is unnamed; not plotted.

## 7. III-10 Ca' Polo, Milione

### Takeaway
Best fit is a non-geographic diagram of the byname: explanations on one side, dated documents on the other, so the reader sees what is attested (a 1319 roll) against what is only proposed. Status: ready for three explanations, needs one source for the fourth.

### Cited Findings
- Anchor: "The name in the city" (line 22–26).
- Explanations: Ramusio, millions of gold in the Kaan's revenue (Yule Intro §§ 5, 37, 44); Jacopo d'Acqui, a million lire of family wealth; Fontanini, a million tall stories; an "Emilione" ancestor surname proposed in Venetian archival scholarship (no author named in Note 8). — [ch-10](../../manuscript/vol-3/ch-10-ca-polo-milione.md) Notes 7–8
- Documents: 1319 confraternity roll "Marco Polo Milion", identified by Pozza and reported by Bolognari 2024 pp. 38–39 with a 14th-century Florentine Pipino title containing Milion; 10 April 1305 Great Council entry naming "Marcus Paulus Milion" is of uncertain identity (possibly a cousin). — Notes 9–10; [Bolognari 2024, open access](https://doi.org/10.30687/TranScript/2785-5708/2024/01/002) [R]
- Reception layer: Ramusio's homecoming supper and coats are Ramusio-only; no 14th-century deed corroborates them (Notes 1–6); Gadrat-Ouerfelli 2026 says Ramusio's story and "Milione" later hurt Polo's credit. — [Gadrat-Ouerfelli 2026, CC BY 4.0](https://journals.openedition.org/viatica/5918) [V]; scholarship.md "Still to read" 2
- Hard documents elsewhere in the chapter (could populate a second lane): 9 March 1311 judgment (musk); May 1323 stair dispute; will 9 January 1324 (1323 more veneto); inventory in a 1366 court copy; San Lorenzo rebuilt 1592. — Notes 11–13, 27, 32–33; Formentin and Schiavon 2024, 1366 sentence (`formentin2024sentenza` in `research/registry/sources.md`, open-access PDF per the registry; link not re-fetched)
- B5 already prints 1307, 1319 and 1324; a chronological Venice figure would repeat B5 events.
- Sister option: Polo family diagram from the 1324 will (Donata, daughter of Vitale Badoer; Fantina m. Marco Bragadin; Bellela and Bertuccio Querini; Moreta m. Ranuzzo Dolfino then Tommaso Gradenigo; Agnese in a 1319 will, status open). — Notes 14–16; [Gullino, DBI](https://www.treccani.it/enciclopedia/marco-polo_%28Dizionario-Biografico%29/) [R]. Agazzi and Cester 2024 treat the house archaeology (no usable location data seen). Not recommended as a map of Ca' Polo without a verified location.

### Inferences (brief)
- Form: two-column diagram, 4.5 x ~3.6 in. Left column "Explanations" (four boxes, each with proposer and date of that source; "Emilione" box dashed if kept). Right column "Documents" (two boxes: 1305, dotted ring "may be a cousin"; 1319, solid). Edges: none implied between columns; instead tags "attested", "proposal", "later tradition (Ramusio, 1559)". Do not draw an arrow from any explanation to the documents.
- Draft caption: "Diagram C18. How Marco became Milione. Four explanations are on record; none is proved. The byname is documented in Venice by 1319; the 1305 entry may name a namesake. Ramusio's account of the nickname comes from 1559. *(Diagram: this edition, from Yule–Cordier, Introduction, and Bolognari.)*"
- Optional: a family diagram C18b only after Agnese is settled in the registry.

### Gaps
- Who proposed "Emilione" and where; Fontanini's work and date (Note 8 cites Yule Intro §§ 5, 37, 44 only).
- I did not open Bolognari or Gadrat for the page-level wording of the 1319 roll beyond the repo's notes.
- Location of Corte Sabbionera for any Venice plan: no verified coordinates seen; do not draw.

## 8. III-11 Afterlives (timeline and witness families)

### Takeaway
B5 is a placed reception timeline and should be counted or reused as such. If the edition wants a diagram of the manuscript tradition as well, present witness families and the layers of one Samara passage, not a single stemma, because the stemma is disputed.

### Cited Findings
- B5: inline at `ch-11-afterlives.md` line 39; YAML and PDF verified (see §1). Placement table in the multimedia plan lists B5 for III-11 with feeders in III-10 and III-B1. — [multimedia-plan.md](../../editorial/plans/multimedia-plan.md)
- Agreed: the first text was Franco-Italian, made with Rustichello at Genoa in 1298 (Andreose 2024). Benedetto's two branches are "inadequate"; Burgio and Eusebi (2008) put Z alone against everything else, with F four copies below the archetype; Andreose says the data do not permit a definitive classification. The Venice school sees V as the first step of Polo's own rewriting and Z as a later Venetian redaction (Andreose counts at least four stages in Z); Benedetto's single-redaction model has Z closest to the Genoa text. A third group treats some additions as later interpolations (Dieu 1947, Reichert 1997). — `research/registry/scholarship.md` Q1 (citing `andreose2024textual`, `burgio2008nuova`, `mascherpa2018fonte`)
- Corroboration from search results: Benedetto (1928) distinguishes two branches; F survives as one full manuscript plus a fragment; Pipino translated from a VA-type exemplar in the first quarter of the 14th century; Z1 is Benedetto's siglum for the lost "Ghisi" codex Ramusio used; Terracini 1933 and Simion 2019 offer alternative stemmata; Calloni 2025 reproduces both. Not confirmed from page text. — [Cugliana, Ecdotica 2019](https://site.unibo.it/ecdotica/it/indice-degli-autori/autori-c/16-2019-_elisa-cugliana.pdf) [S]; [Ca' Foscari ch. 2 (Calloni volume), PDF unreadable via fetch](https://edizionicafoscari.it/media/pdf/books/978-88-6969-322-9/978-88-6969-322-9-ch-02_prDyGPj.pdf) [X]
- Ramusio's sources, by Mascherpa: Z, P, VB, L and V without outside contamination; his long Quinsai additions derive from a Z-related source richer than the Toledo copy (a reconstruction). — scholarship.md Q10
- Witness-level evidence already in the repo (best for a concrete diagram): Samara camp (F, V vs Z, Ramusio; Ramusio-only items), loss figures by witness (FA, P 600; FB 500; LT/TA 700; V 600 + 100 women; VB "more than 600"; Ramusio about 600 including mariners; F 18 survivors vs Yule 8), and Madeigascar forms (F *Mogclasio*, V *Madaschor*, Z *Mogdaxo*). — ch-03 Notes 15–17; facts S18-F2; ch-07 Note 16; [Moule–Pelliot 1938, vol. 1 p. 91 apparatus](https://archive.org/details/descriptionofwor01polo) [V]
- Foligno codex announced 6 September 2024 as a new copy of VA, the 145th in the project's census, press-level only. The project page returned an empty body [X]. — scholarship.md; [Le vie di Marco Polo](https://leviedimarcopolo.it/en/node/6038) [X]
- Open-access home for the transmission chapter and Simion's digital edition: Tübingen Library Publishing volume, DOI redirects to https://publikationen.uni-tuebingen.de/xmlui/handle/10900/151266 [V redirect only; page timed out]. Licence not confirmed.

### Inferences (brief)
- C19 form: not a tree. A grid, witnesses down the left (F, FA, FB, TA/LT, VA, VB, V, Z, P, R), one line per witness giving language, approximate date range only if sourced, and one "what it adds at Samara" cell. Marking: ink = Genoa-derived base; indigo outline = Venetian redactions (V, Z per Venice school); ochre dashed = print composite (Ramusio). A top-left note: "Relations disputed (Benedetto; Burgio and Eusebi; Venice school). Not a stemma."
- Anchor in III-11: Note 27 paragraph on Benedetto and Moule–Pelliot (line 51), or in III-12 under "Method: … manuscripts; the Ramusio problem" (line 26–28). I recommend III-12, since that section lists the families and the Samara example; III-11 keeps B5.
- Draft caption: "Diagram C19. Witness families of the Book, with what each adds in one passage (Samara, Book III). The groups and their relations are disputed; this is a reading aid, not a stemma. *(Diagram: this edition, from Moule–Pelliot, Simion and Andreose.)*"

### Gaps
- Meaning of sigla FA, FB, TA, LT, VA, VB: not verified from text; check Moule–Pelliot vol. 1 introduction before labels are final. Dates for witnesses not collected; leave blank.
- Foligno count and family: only a press-level claim in the repo.
- Which stemma (Benedetto, Terracini 1933, Burgio, Simion 2019) to depict: unresolved; recommendation is none.

## 9. III-12 Reliability essay

### Takeaway
The chapter already has a claim/evidence/verdict table. The best additional figure is a matrix of Wood's objections against the principal replies, because it shows where the debate actually meets, without claiming a verdict. A second matrix of claims against corroboration would repeat the table and is not recommended.

### Cited Findings
- Anchor: heading "The Frances Wood debate and principal replies" (line 67–73).
- Wood's objections, as the chapter lists them: Polos unnamed in Chinese and Persian records; Chinese cities carry Persian or Mongol names; Saianfu chronology; Yanju governorship absent from gazetteers; tea; foot-binding; the Great Wall. — [ch-12](../../manuscript/vol-3/ch-12-reliability-essay.md) lines 69, Notes 18–26; [Wood 1995, chs. 8, 11, 15 and Conclusion (page locators in repo)](https://xinxingren.gen.nz/neoclassics/Wood_1995/Wood_1995.html) [V, text truncated at ch. 6 on fetch]
- Replies (all as the repo reports): de Rachewiltz 1997/2002 on the Wall and a temporary Yanju post; Haw 2006 on routes, fauna and chronology (Haw 2006 ch. 4–5; Chandu ch. 5); Vogel 2013 on paper money, salt, revenues; Huang Shijian on tea (1993, 1994), the Wall (1999, with Gong Yingyan) and foot-binding (2006, 2011), via Ma only; Jackson 1998 concedes the embassy sources do not name the Polos; Luo 2024 argues Persian competence from the names; Ma's summary that the "missing" things were not prominent in Yuan China. — scholarship.md "The presence debate", Q4, Q2; `research/registry/locators.md`; [de Rachewiltz 2002 (ANU)](https://openresearch-repository.anu.edu.au/handle/1885/41883) [X, handle redirect not followed]; [Haw 2006, IA](https://archive.org/details/marcopoloschinav0000step) [V, access-restricted]; [Jackson 1998](https://www.amherst.edu/system/files/Jackson%20Marco%20Polo.pdf) [R]; [Gadrat-Ouerfelli 2026](https://journals.openedition.org/viatica/5918) [V]
- History of the doubt: Magalhaes 1688 defence; Green 1747 on the Wall; Wood 1995 revival (confirmed on the CC BY page). — Gadrat-Ouerfelli 2026 [V]
- Saianfu: the Yuan record names the engineers and the 1273 surrender precedes the Polos' 1275 arrival at court; no reply that rescues the Book's claim is recorded in the repo. — ch-12 Note 23 (✗)
- Wall: Ming Jiayuguan dated 1372; earlier earthworks exist (F-24). Great Wall as a Ming brick-faced structure (Wood grants it). — facts F-24; ch-12 Note 19
- Do not use the Xi'an Nestorian stele as a "miss": found 1625 (F-32). Do not state that the Polo of the Ahmad record is Marco (F-08: Bolad). — `research/registry/facts.md`
- Mongol-era tea notices and Odoric's bound-feet remark (ch. 46) are the chapter's sources for the two silences; Golas 1999 (coal) is unconfirmed in the registry.

### Inferences (brief)
- Form: 7 rows (objections) x 5 columns (de Rachewiltz, Haw, Vogel, Huang/Ma, Jackson/other). Cell code: filled = reply addresses it and the source was read; hatched = reply reported by another scholar (not read); blank = no reply found in the sources checked. Saianfu row would be mostly blank, as the chapter's own ✗. No colour for "Wood right/wrong"; the figure reports who answered what.
- Draft caption: "Diagram C20. Wood's objections of 1995 and the replies that address each. Filled cells mark a reply we checked; hatched cells a reply known only through another scholar's summary; blank cells mean none was found in the sources consulted. The matrix does not weigh the arguments. *(Diagram: this edition, from the works cited.)*"
- Alternative (not recommended): claims against corroboration type. It would duplicate the chapter's table and risks implying equal weight for fiscal, archaeological and silence evidence.

### Gaps
- Cell coding needs a pass against Haw 2006, de Rachewiltz 2002 and Vogel 2013 pages (only chapter-level locators exist); Huang Shijian replies are second-hand.
- `haw2024anachronisms` and `haw2023departure` were not read (abstracts only per scholarship.md).
- I did not independently check that the 1997 ZAS paper and the 2002 ANU text coincide; the repo registry itself flags this.

## 10. Implementation order and reuse

### Takeaway
Cheapest and safest first: A20 and A19 (gazetteer data exists), A23 (map), then C18, A21, A22, with C19 and C20 last because both need page-level checks.

### Cited Findings
- Reuse: C11 for III-8 (cross-ref); A16 should not be reused in III-2 or III-4 (its Chamba–Samara and Samara–Seilan lines are embassy reconstructions); A17 is a strip-map technique model for A22 and A23; B5 serves III-10 and III-11 by cross-reference only. — A16.yaml, A17 PDF text, multimedia-plan §A
- Licences (to be recorded on build): Natural Earth public domain; Yule–Cordier 1903 public domain; Moule–Pelliot 1938, Pelliot 1959, Wood 1995, Haw 2006, Vogel 2013: cite, do not reproduce; Gadrat-Ouerfelli 2026 CC BY 4.0 [V]; Simion 2019 CC BY 4.0 [R]; GeoNames CC BY 4.0 and Pleiades licence [not verified this pass].

### Inferences
- Proposed order: A20, A19, A23, C18, A21, A22, C20, C19.

### Gaps
- Inputs not accessible this session: Yule 3.5–3.40 prose, Pelliot's *Notes*, Moule–Pelliot sigla pages, Wood and Haw page text, Iranica Hormuz II (403), Foligno page (empty), Rougeulle locator (404), Andreose PDF (timed out), the Tübingen volume page (timed out), Ca' Foscari PDF (binary).
- No figures, assets or manuscript text were changed.
