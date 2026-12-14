# Volume II gap-chapter figures (II-9, II-12, II-13) and Volume II inline-figure audit

Scope note: read-only research. No manuscript or asset was changed. "Existing" = what is in `manuscript/assets/{maps,diagrams,timelines}` and `materials/figures/data/*.yaml`. Local refs quoted below are `research/refs/yule-ii-lvi-lix.txt` and `research/refs/yule-vol2.txt` (Yule-Cordier 1903 text in the repo). Web fetch budget was small; unverified links are flagged.

## Q1. Which Volume II chapters lack a placed inline figure?

### Takeaway
Only three chapters have no inline figure of their own, only a cross-reference: II-9, II-12, II-13. Every other Vol. II chapter has at least one placed figure. II-8 and II-11 carry a diagram (C9, C14) and cross-refer to the map. II-1 carries C5 and cross-refers to A7 (front matter).

### Cited Findings (audit of `manuscript/vol-2/ch-*.md`, grep of figure embeds)
| Chapter | Inline figure placed | Cross-ref only | Verdict |
|---|---|---|---|
| II-1 | C5 paiza diagram (`ch-01` l.55) | A7 (front-02) | OK, no new figure |
| II-2 | A9 Dadu plan | | OK |
| II-3 | C3 keshig rota | A9 | OK |
| II-4 | C17 seasonal orbit | A9 | OK |
| II-5 | C1 paper money, C2 yam | | OK |
| II-6 | A10 west road | | OK |
| II-7 | A11 southwest circuit | | OK |
| II-8 | C9 gold:silver | A11 | OK (map by reference) |
| **II-9** | **none** | A11 link at `ch-09` l.15 (to II-7) | **GAP** |
| II-10 | A12 canal spine, B4 Song endgame | | OK |
| II-11 | C14 trebuchets | A12 | OK |
| **II-12** | **none** (only plate II-12 trackers, II-12e silk; both GenAI illustrations, not figures) | A12 link l.13 and note [7] | **GAP** |
| **II-13** | **none** (plates only) | A12 link note [1] | **GAP** |
| II-14 | A13, A13 inset, C7, C12 | | OK |
| II-15 | A14, C8 | | OK |

Evidence: `multimedia-plan.md` §A lists A11 "II-7, referenced in II-8 and II-9" and A12 "II-10, referenced in II-11 through II-13". The plan §D also promises an "II-13 Kinsay numbers" table, and `TBL-tables.md` row says Done at `ch-13` lines 21-27. In the working tree and in HEAD, ch-13 has no Markdown table; the numbers are one prose sentence (paragraph 3, "Friar Odoric echoes ... a few hundred spans"). Ledger and manuscript disagree.

### Inferences
- The II-13 numbers comparison is promised in the plan, absent from the chapter, and is the cleanest candidate for a figure.
- II-9's prose says "eighty-seven marches ... if you sum the stages as the manuscripts give them". That sum only works with Ramusio's 25 days (Yule, below). With the French reading it is 77. This wording should be checked whichever figure is chosen.

### Gaps
- I did not open the built PDFs; this is a source audit only.

---

## Q2. II-9 (Caugigu, Anin, Coloman, Cuiju): what figure answers a question the text raises?

### Takeaway
Recommend a new non-geographic **stage ladder** (days between provinces, with witness variants and competing identifications), status **ready** after one prose check. Do not draw a new geographic map: A11 already plots this circuit as a dotted "reported" line, and the identifications are too disputed for a better pin.

### Cited Findings (Polo's claims, from Yule-Cordier text in repo)
- Intervals as printed in Yule: Bangala to Caugigu 30 days; Caugigu to Anin [25] days; Anin to Coloman 8 days; Coloman to Fungul 12 days along a river; Fungul to Sindafu 12 days; "Total from Bangala to Ch'eng-tu fu 87 days" (Yule's note 6, ch. 59). — [Yule-Cordier text, `research/refs/yule-ii-lvi-lix.txt` l.134-137, 366-368, 413-417, 487-491]; archive scan of the same 1903 edition: [archive.org booksermarcopol02yulegoog](https://archive.org/details/booksermarcopol02yulegoog) (appeared in search, page not opened, scan completeness unverified).
- The 25 is Ramusio's reading; "All the French MSS. and other texts except Ramusio's read 15. We adopt Ramusio's reading, 25, for reasons which will appear below" (Yule ch. 57 n. 2). — same file l.~255-257.
- Yule states the line of travel is "real or hypothetical", that Bangala is "reached per saltum with no indication of interval", and that Polo "spoke of Caugigu, and probably of Anin, as he did of Bangala, from report only", with the return to Sindafu perhaps through the western edge of Kweichow. — same file l.~492-500, 636-641. Dashed/dotted logic in A11 already follows this (`materials/figures/data/A11.yaml`, route style `reported`).
- Identifications offered (all disputed): Caugigu = Kiang Hung (Yule; name read as Rashid's Kafchikue = Chinese Kiao-chi-kwe, i.e. Tonking); Pauthier proposed Laos / Kiang-mai (Yule rejects on intervals); Anin = Ho-nhi / Ngo-ning (Homi, Lin-ngan) per Yule and Garnier, but Pauthier read Aniu = Tonking/Annam; Coloman = Wei-ning area (Yule's second choice) or Lo-ping (first choice); Fungul = Siu-chau (Yibin) per Richthofen, or Phungan; Cordier's added note says Caugigu is Kiao-chi, Aniu is Nan-yue, both northern Annam. — same file l.~28-60, 140-175, 500-660.
- Yule: it takes Polo "24 days" from Coloman to Chengdu; Cordier adds the land route is 22 days Yunnan-fu to Suifu. — same file l.~647-649.
- Existing gazetteer rows: caugigu (Kiang Hung, uncertain/disputed), anin (Jianshui), coloman (region pin), cuiju (Guiyang), fungul (Yibin), all in `research/gazetteer.csv` rows 1030-1070.

### Recommendation II-9-A: "The stage ladder" (new diagram, status: ready)
- **Anchor:** after the paragraph ending "...hearsay rather than a paced survey, leaving Anin sliding..." (Anin section, note [10]-[11]), or right after the opening paragraph "East of Bangala..." if one figure only.
- **Purpose:** answers "how long is this loop, and which numbers are the Book's?" A reader meets 30, 15 or 25, 8, 12, 12 and "eighty-seven" in prose and cannot hold them.
- **Form:** a vertical or horizontal ladder, 4.5 in wide. Nodes (all dotted rings, "reported only", because Yule treats Caugigu and Anin as report; Sindafu solid ring): Bangala, Caugigu, Anin, Coloman, Fungul (in Cuiju), Sindafu. Edges: Bangala-Caugigu "30 days"; Caugigu-Anin two stacked edges "15 days (all French MSS)" and "25 days (Ramusio; Yule adopts)"; Anin-Coloman "8 days"; Coloman-Fungul "12 days along a river"; Fungul-Sindafu "12 days along the river". Edge line style: dotted (reported) for all; Fungul-Sindafu solid is NOT justified, since Yule says Polo may have travelled only the latter part. Keep dotted, state in caption.
- **Side columns:** per node, identifications as separate witnesses, each labelled by name: Yule; Pauthier; Pelliot (see uncertainty); Cordier. No single "modern name" column.
- **Totals strip:** "Yule's total, with Ramusio's 25: 87" (quoted from Yule). Second total "with the French 15: 77" is editorial arithmetic (87 minus 10); label it as such, or leave it implicit.
- **Draft caption:** "Stage counts between the provinces after Bangala, as the Book gives them. The Caugigu-Anin interval is 15 days in every French manuscript and 25 in Ramusio; Yule adopts 25 and obtains 87 days to Sindafu. The places are reported, not visited, on Yule's reading, and every identification shown is disputed. *(Diagram: this edition, after Yule-Cordier, Book II chs. 56-59.)*"
- **Sources:** Yule-Cordier vol. 2 (scan above); Wikisource has a partial Yule-Cordier? not checked. Local text file above carries exact wording.
- **Reuse terms:** facts only, drawn from a PD 1903 text; no licence issue. Diagram is original.
- **Uncertainties / checks before building:** (1) Manuscript note [7] gives Jiaozhiguo as Pelliot's derivation and cites `pelliot1959notes` entry 128; I did not see Pelliot's volume, but the Yule-Cordier text attributes the Kiao-chi/Annam reading to Yule (the name) and Cordier. Confirm attribution in Pelliot before captioning. (2) Manuscript note [10] says 15 in "Geographic French F text" and 25 in Ramusio; Yule says "all the French MSS and other texts except Ramusio's". Align wording. (3) "Eighty-seven marches" in the prose presupposes 25.
- **Not Polo's:** the identifications and the "loop" shape are commentators'.

### Alternative II-9-B: reuse A11 (status: reuse existing)
Embed a crop or a second placement of A11 (`manuscript/assets/maps/A11-southwest-circuit.svg`) at the Caugigu opening, replacing the current link to II-7. Cheapest fix for the "cross-reference only" gap, but it adds no new information. A11 already shows the loop as a dotted line with Kiang Hung pins; an enlarged inset that also plotted Pauthier's Tonking/Hanoi-area reading would need a defensible point (none exists: Yule and Pauthier name regions, not sites), so it is **not recommended** to add candidate pins beyond the existing gazetteer rows. Yule's own "Itinerary No. V" is already archived (`map-caugigu.jpg`) as a facsimile; a PD historic reproduction could go in the back matter but is not source-generated.

### Inferences
- The ladder is robust because every number is quoted from Yule's text and notes, and the figure never positions anything on the earth.

### Gaps
- Pelliot's own entries (Notes on Marco Polo, entries 22, 128, 363) not opened.
- Could not verify an online URL for the exact Yule page numbers; the archive.org scan was not opened.

---

## Q3. II-12 (Kian, Suju): what figure answers a question the text raises?

### Takeaway
Primary: a larger-scale regional map of the Yangzi crossing and Jiangnan canal stages ("A12b"), generated from existing gazetteer rows; status **ready** except for two noted caveats. Secondary candidates (Suzhou bridges strip; Changzhou 1275 mini-chronology; Grand Canal construction strip) are **needs research**.

### Cited Findings
- A12 covers lon 108-122.3, lat 28.6-40.4 (`materials/figures/data/A12.yaml`). Every II-12 stop (Sinju-2 Yizheng, Caiju Guazhou, Chinghianfu Zhenjiang, Chinginju Changzhou, Suju Suzhou, Vuju-1 Huzhou, Vughin Wujiang, Changan Jiaxing) falls in about 2.5 degrees at the southern edge of that frame, so labels crowd. The gazetteer already has coordinates and reliability for all (`research/gazetteer.csv` rows 1240-1310).
- Sinju compass slip: Polo puts Sinju 15 miles south-east of Yanju; Yizheng is south-west (manuscript note [2]; Yule 2.71 n. 1).
- The Suju to Kinsay sequence Vuju-Vughin-Changan is in the Geographic Text alone; Yule discusses that the order is not a direct consecutive route (Hu-chau a possible digression, Wukiang then Kiahing); Pelliot tentatively shifts the names (Yule-Cordier ch. 76 n. 5, `research/refs/yule-vol2.txt` ~l.10515-10540; manuscript note [35]).
- Chinese sources on Changzhou (Gaubil, via Yule): occupied by Mongols about April 1275, recovered two months later by Song forces, stormed by Bayan (Yule vol. 2 n. 3 on Chinginju, ~`yule-vol2.txt` l.10300-10312; manuscript notes [25]-[26]).
- Suzhou plan: Yule reproduces a rubbing of a city plan "incised on marble ... since A.D. 1247" and says "Marco Polo's eyes have probably rested on this fine work" (`yule-vol2.txt` l.10497-10501, 10556). Counter-evidence: a Sinica museum record and Asia Society both date the Pingjiang tu stele to 1229 (Shaoding 2); Pingjiang tu is a different carving from Wang Zhiyuan's 1247 incised maps (Yule's own footnote says four maps incised in 1247: the city, the Empire, the Heavens, one lost). — [Academia Sinica museum item](https://museum.sinica.edu.tw/en/collection/5/item/390/) (appeared in search, page not opened); [Asia Society, Visible Traces](https://sites.asiasociety.org/education/VISIBLE_TRACES/maps/mp02.html) (fetch returned HTTP 402, not read). A search snippet reports 359 bridges on the Pingjiang tu; unverified.
- Manuscript note [29] says "a 1247 marble city plan of Suzhou" shows hundreds of cut-stone bridges. Date vs Pingjiang tu 1229 and the bridge claim need checking before any caption.

### Recommendation II-12-A: "The Yangzi crossing to the Qiantang" (A12b, regional map; status: ready, with caveats)
- **Anchor:** after the paragraph "Downstream and slightly south-east lies Caiju (Guazhou)..." or the Suju paragraph; best at the start of the Chinginju/Suju section where the reader needs the sequence. Replace the current A12 link at l.13.
- **Purpose:** show the order of the stages the chapter narrates and where the Book's bearings disagree with the modern map.
- **Data (nodes from gazetteer):** Yanju (Yangzhou), Sinju-2 Yizheng (likely visited, probable), Caiju Guazhou, Chinghianfu Zhenjiang, Chinginju Changzhou, Suju Suzhou (visited, firm), Vuju-1 Huzhou, Vughin Wujiang (disputed, "?"), Changan Jiaxing, Kinsay Hangzhou, plus Ganfu (II-13 port) optional.
- **Edges / styles:** solid = textual itinerary Yanju-Sinju-Caiju-Chinghianfu-Chinginju-Suju (as in A12); Suju-Vughin-Changan-Kinsay: dashed, because the three towns come from the Geographic Text only and Yule and Pelliot disagree on how the names map; Suju-Vuju-1 dotted as a possible digression (Yule's reading); Caiju-Chinghianfu as the crossing, solid. Optional thin dashed arrow from Yanju at the Book's stated bearing (south-east, 15 miles) to show the compass slip against the plotted Yizheng. This arrow is an editorial annotation, labelled so.
- **No modern borders**; rivers from Natural Earth major rivers only.
- **Draft caption:** "From the Yangzi to Kinsay. Solid lines follow the Book's sequence of towns; dashes mark the Vuju-Vughin-Changan names that only the Geographic Text gives, where identifications differ (Yule: Wujiang and Jiaxing; Pelliot reads the names differently). The Book puts Sinju south-east of Yanju; Yizheng lies south-west. *(Map: this edition, from the Book, Yule-Cordier and the gazetteer.)*"
- **Sources:** gazetteer and Natural Earth (public domain; [naturalearthdata.com](https://www.naturalearthdata.com), not fetched this session); Yule-Cordier as above.
- **Uncertainties:** Vughin point is soft; Tinju (Nantong) is a II-11 matter; Golden Island silt-joined to the south bank by the 1860s (manuscript note [16]) cannot be mapped without data; do not draw an island. Historical Yangzi mouth position and Taihu shoreline are not in Natural Earth at medieval state; do not claim them.
- **Redundancy risk:** A12 already has these dots. If the build team prefers minimal assets, this is a candidate for status "reuse existing" via a zoomed crop of A12 data. The justification for a new frame is the label crowding at A12 scale.

### Candidate II-12-B: Suzhou bridge claim against the Chinese plan (status: needs research)
A single-axis strip: Polo's 6,000 stone bridges (Book) versus a bridge count taken from the Pingjiang tu. The Chinese count (359 in a search snippet) was not verified, and the stele date conflicts with Yule's 1247. Needs a published count and date from a reliable source before it can be captioned. Do not count bridges on the stele myself.

### Candidate II-12-C: Changzhou 1275 mini-chronology (status: needs research)
Three-point strip: first Mongol occupation about April 1275, Song recovery two months later, Bayan's storming (Chinese annals via Gaubil, as reported by Yule), against the Book's one night of Alan drunkenness. Month-level dates rest on Yule's secondary report; I did not verify them in Chinese sources. B4 (II-10) already covers the larger Song endgame, so this is optional.

### Candidate II-12-D: Grand Canal construction strip (status: needs research)
Manuscript note [14] gives 1283 (grain north) and 1292 (main northern section). Not checked against the UNESCO nomination or another modern source here. Possibly better in II-10/II-11 than II-12. The Yellow River course change (relevant to II-10's Caramoran passage) is out of scope for the gap chapters; no figure recommended here.

### Inferences
- The most defensible new asset is a zoomed map, because the chapter's real puzzle is order and bearing, which only a map shows.

### Gaps
- No online scan page for the 1903 Yule-Cordier vol. 2 pages on Sinju, Chinginju, Suju was opened.
- CHGIS (Harvard) returned HTTP 403, so its availability for Jiangnan prefecture points is unverified. Pleiades not queried.

---

## Q4. II-13 (Kinsay): what figure answers a question the text raises?

### Takeaway
Primary: **"Kinsay's bridges, claimed and counted"**, a one-axis log strip (non-geographic), status **ready for the Yule-sourced values; one value flagged second-hand**. This also repairs the missing II-13 numbers table. A Kinsay city-layout schematic and a Mengliang lu bridge inventory are **needs research**; the layout schematic cannot be drawn without a plan to trace.

### Cited Findings
Bridge counts (all counts of bridges; scope differs, so label scope):
- Polo (Yule-Cordier text): 12,000 bridges, 100 miles around. Odoric makes the same statement; Wassaf 360 bridges; Marignolli says "ten thousand noble bridges" is what authors tell; Bishop G. E. Moule added the department's (Fu) bridge lists and found 848; a large modern city map shows 111. — Yule-Cordier ch. 76 n. 2, `research/refs/yule-vol2.txt` ~l.10849-10925; manuscript note [3]; registry fact S17-F5 (`research/registry/facts.md` l.179).
- Mascherpa pairs 347 bridges / 35 li, where 347 is A. C. Moule's count; Pochmalicki reports it as 117 in the city plus 230 in the environs. A. C. Moule's pages and the Chinese gazetteer's counting boundaries are not inspected in this project (`facts.md` l.179; `scholarship.md` Q11). — [Mascherpa 2024, open access Tubingen volume, chapter at p. 133](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/151266) (search result and handle seen; chapter text not read by me; licence CC BY-NC-ND per search summary).

Circuit and size (units differ; do not convert):
- Polo: 100 miles. Odoric: same. Yule: the modern wall is 35 li (Hang-chau Fu-Chi); Sui wall 36 li 90 paces; Tang reconstruction 892 about 70 li; Song perhaps "not far short of 100 li", and Yule floats that Polo's 100 miles may stand for 100 li. Wassaf: 24 parasangs. Ibn Battuta: length three days' journey. Rashid: diameter 11 parasangs, three post stages. Masalik al-Absar: a day long, half a day broad. — Yule-Cordier ch. 76 n. 2 (same lines).
- Mascherpa: West Lake about 6 miles round vs Polo 30 (manuscript note [7], `scholarship.md` Q11).

Chinese sources on layout and bridges:
- Mengliang lu (Wu Zimu, 1274, per Yule/Cordier, `yule-vol2.txt` ~l.10868-10880). Chinese Wikisource text is available chapter by chapter; juan 7 is headed Hangzhou with sections 大河橋道, 小河橋道, 西河橋道, 小西河橋道, 倚郭城南橋道, 倚郭城北橋道 and then 禁城九廂坊巷; juan 12 has 西湖, 下湖, 浙江, 城內外河, 湖船, 江海船艦, 河舟. — [Wikisource 夢粱錄 juan 7](https://zh.wikisource.org/wiki/夢粱錄/卷07) and [juan 12](https://zh.wikisource.org/wiki/夢粱錄/卷12), fetched and headings read; I did not count any bridges. The Chinese Text Project (ctext.org) blocked automated access (security interstitial), so ctext links are **unverified**.
- Print edition cited in the repo (Wu & Kan 2015) is flagged unconfirmed in `research/registry/sources.md`.
- Moule's plan of the Imperial City of Hangchow in the 13th century, with 17 gates, appears in Yule-Cordier (`yule-vol2.txt` ~l.10895-10905). Yule describes the Song city as slender-waisted "like a drum", with its pagoda marking the south-west and its north gate one and a half to two miles beyond the present north wall.
- Hangzhou was the Southern Song capital as Lin'an 1138-1276 (the page also says chosen 1132); Gernet estimated "well over one million" by 1276 per Wikipedia. — [Wikipedia, Hangzhou](https://en.wikipedia.org/wiki/Hangzhou) (fetched).
- A. C. Moule, *Quinsai* (1957) and G. E. Moule's Hangchow notes are the standard Western gazetteer-based studies; Gernet 1962 (trans.) and Moule & Pelliot 1938 are in the repo source list (`sources.md`). I did not open any of them online.

Layers to keep separate in any II-13 figure: Polo's base claims (12,000 bridges, 100 miles, craft guilds, 1.6 million hearths); Ramusio-only additions (watch and alarm detail, ten markets, pepper figure, West Lake barges, palace tour, per manuscript notes [4], [8], [11]-[15], [27]-[36]; Mascherpa argues they come from a Z-related source richer than the Toledo copy, `scholarship.md` l.102); later witnesses (Odoric, Ibn Battuta, Wassaf, Rashid, Marignolli); Chinese gazetteer/guide texts; modern counts and editorial reconstruction.

### Recommendation II-13-A: "Kinsay's bridges, claimed and counted" (new chart, status: ready, flag one value)
- **Anchor:** replace/extend paragraph 3 ("A hundred miles round and twelve thousand stone bridges..."), where the numbers argument is already prose; note [3] holds the sources.
- **Purpose:** question raised: "which number should I believe?" Shows the scale gap at a glance.
- **Form:** horizontal log-scale strip, count 100 to 20,000, markers only (no bars, no fabricated midpoints). Markers by witness class using the visual system's marker shapes: Book/medieval Western (filled): Polo 12,000, Odoric 12,000 (same figure), Marignolli "ten thousand" (reported as what authors say, so ring); Persian: Wassaf 360; Chinese gazetteer counts by G. E. Moule: 848 (department-wide), 111 (modern city map); A. C. Moule via Mascherpa 347 (hollow marker, "second-hand; not inspected"), with Pochmalicki's split 117 + 230 as a bracket note, same flag. Scope labels in each marker: "city", "department (fu)", "city plus environs".
- **Line styles:** n/a (no route). Use solid ink for Book, dashed outline for second-hand.
- **Companion panel (optional, text only):** the circuit and the lake as a small matrix with units as reported: Polo 100 mi; Odoric 100 mi; Wassaf 24 parasangs; Ibn Battuta 3 days' length; Rashid 11 parasangs diameter; Chinese 35 li (modern Fu-Chi), 36 li 90 paces (Sui), ~70 li (Tang 892); Mascherpa 35 li about 20 miles; West Lake 30 vs 6 miles. No cross-unit conversion by us beyond Mascherpa's own, quoted.
- **Draft caption:** "Bridges of Kinsay (Hangzhou), as claimed and as counted. The Book and Odoric give 12,000; Wassaf 360. G. E. Moule counted 848 across the department and 111 on a modern city map; A. C. Moule's 347 is reported by Mascherpa and is not checked here. Counts use different boundaries and periods. *(Chart: this edition, after Yule-Cordier ch. 76 n. 2 and Mascherpa 2024.)*"
- **Reuse terms:** numbers are facts; sources PD (Yule 1903) and CC BY-NC-ND (Mascherpa, quotation of figures only). Original chart.
- **Uncertainties:** the 347 and the 117/230 split depend on a secondary report; scope of "848" is department-wide, not the walled city; Marignolli's "ten thousand" is a hearsay-of-authors statement.
- **Not Polo's:** every number except 12,000 and 100 miles.
- **Status note:** if the build team prefers a table (as the plan and ledger say), the same data fit the "II-13 Kinsay numbers" table; the chart is the stronger option because the values span two orders of magnitude.

### Candidate II-13-B: Hangzhou city-layout schematic against Polo's description (status: needs research)
- **Question raised:** where are the West Lake, the palace, the canals, the "ten markets between the avenue and a canal" (Ramusio-only)?
- **Form:** schematic plan, labelled "reconstruction", with Polo's features as dotted callouts and Chinese features (palace, Imperial Way, West Lake, the Qiantang river, 17 gates after Moule) as solid. Layers: Book vs Ramusio vs Chinese sources.
- **Problem:** without a published plan to trace there are no coordinates. Candidates: G. E. Moule's plan of the 13th-century city printed in Yule-Cordier vol. 2 (PD, but a facsimile is not "source-generated"), the capital map in the 1268 *Xianchun Lin'an zhi* (no free image found by search), Fu Xinian-type scholarly reconstructions, and CHGIS (403 on fetch). Do not infer positions from the modern map; Yule notes the Song city differs from the modern walled city and the Mongol-period walls were later reduced.
- **Action needed:** obtain Moule's plan and Gernet's plan figures and decide whether to redraw (check rights) or to include a cropped PD reproduction with credit.

### Candidate II-13-C: Mengliang lu bridge inventory by waterway (status: needs research, not recommended until sourced)
Mengliang lu juan 7 groups bridges by waterway and suburb, which would support a stacked bar of Chinese-listed bridges by group, set against 12,000. That requires counting names in the Chinese text, which is original research and boundary-sensitive (the same issue Mascherpa notes). Do not publish a count until a scholarly count or a verified tally of the text is in hand. Wikisource text exists to do the count properly; ctext.org links unverified.

### Not recommended
- A "pepper per day" or tax-revenue figure: Polo's pepper (Ramusio-only) and tax values are the problem claims (manuscript notes [33], [37], [41]); Vogel's analysis is not in hand. Charting them would give false precision.
- A "Kinsay population" chart: no sourced figures in the repo beyond Polo's 1.6 million hearths (itself disputed, note [22]).

### Inferences
- Because the Yule note already lays out most counts, figure II-13-A needs no new research beyond confirming the Mascherpa page.

### Gaps
- A. C. Moule 1957, Moule and Pelliot 1938, Gernet 1962: no online copy opened; no page references verified.
- Mengliang lu print edition (Wu and Kan 2015) unconfirmed; ctext.org blocked.
- Mascherpa chapter text not read in this pass; open-access record only seen via search.

---

## Q5. Summary of statuses, sources, and caveats

### Takeaway
| Chapter | Figure | Form | Status |
|---|---|---|---|
| II-9 | Stage ladder with witness variants and identifications | new diagram | ready (prose check needed) |
| II-9 | Re-embed A11 | existing map | reuse existing (optional) |
| II-12 | A12b Yangzi to Qiantang, with F-only stages dashed | new regional map | ready (caveats) |
| II-12 | Suzhou bridges vs Pingjiang tu | strip | needs research |
| II-12 | Changzhou 1275 mini-chronology | strip | needs research |
| II-12 | Grand Canal construction strip; Yellow River course change | strip | needs research / out of scope for gap chapters |
| II-13 | Kinsay bridges, claimed and counted | log strip | ready (flag second-hand value) |
| II-13 | Hangzhou layout schematic | plan | needs research |
| II-13 | Mengliang lu bridge inventory | chart | needs research; not recommended until counted |

### Cited Findings (link verification log)
- Verified (fetched): [archive.org 1871 vol. 2 item `bookofsermarcopo02polo`](https://archive.org/details/bookofsermarcopo02polo) (first edition 1871, "NOT_IN_COPYRIGHT"; this is NOT the 1903 Cordier edition); [zh.wikisource 夢粱錄 index](https://zh.wikisource.org/wiki/夢粱錄), [juan 7](https://zh.wikisource.org/wiki/夢粱錄/卷07), [juan 12](https://zh.wikisource.org/wiki/夢粱錄/卷12); [Wikipedia Hangzhou](https://en.wikipedia.org/wiki/Hangzhou).
- Seen in search results, page not opened (treat as unverified): [archive.org 1903 Yule-Cordier vol. 2 (Harvard/Google scan)](https://archive.org/details/booksermarcopol02yulegoog); [Tubingen OA volume 10900/151266](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/151266); [Sinica Pingjiang tu record](https://museum.sinica.edu.tw/en/collection/5/item/390/); [Gutenberg Yule vol. 2, 12410](https://www.gutenberg.org/files/12410/old/12410-h/12410-h.htm) (search summary says it is a different arrangement of the 1903 text plus 1920 addenda).
- Failed / blocked: ctext.org (security check, automated access discouraged); Harvard CHGIS (HTTP 403); Asia Society Visible Traces (HTTP 402). No working Commons file found for the Pingjiang tu or the *Xianchun Lin'an zhi* capital map. Pleiades and Natural Earth not queried this session.
- Plan constraints respected: line semantics from `multimedia-plan.md` (solid = stated, dashed = reconstructed, dotted = reported only), no modern borders, 4.5 in measure, SVG+PDF from the generator.

### Inferences
- Manuscript issues spotted en passant (not fixed): (1) ch-09 "eighty-seven marches" holds only with Ramusio's 25; (2) ch-12 note [29] "1247 marble city plan": Yule says 1247 but museum records date the Pingjiang tu stele to 1229, so the date and identification need checking; (3) ch-13's promised numbers table is absent although `TBL-tables.md` marks it done; (4) ch-09 note [7] attributes the Jiaozhi derivation to Pelliot, while the Yule-Cordier text gives the Kiao-chi reading to Yule (name) and Cordier (Annam).

### Gaps
- Pelliot, Moule and Pelliot 1938, A. C. Moule 1957, Gernet 1962 were not consulted directly; page references are not given for them.
