# Figure production brief — maps and diagrams

**Audience:** a separate visual-production agent with generative-image capabilities.  
**Scope:** the 15 chapters currently lacking an inline map or diagram.  
**Research basis:** [Figure research report](../../reports/Book%20of%20the%20Million%20visual%20figures.md), particularly its chapter briefs and source-verification notes. The research report contains more detailed data, draft captions and source leads; its unverified claims are not production-ready facts.

## Assignment and deliverables

Create one appropriate inline **map or diagram** for each chapter below, subject to the evidence gates. A timeline or a link to a figure in another chapter does not satisfy this particular requirement. Each figure should answer a question raised by its own chapter. Existing maps may be adapted or reused where they genuinely serve that chapter; record reuse and avoid misrepresenting a reconstruction as Polo's journey.

For each completed figure deliver its source data and editable source, a print PDF, a corresponding SVG for Markdown, a caption with factual and uncertainty disclosures, source and licence credits, and the proposed inline anchor. Integrate it with the existing figure workflow if authorized to edit the repository; otherwise deliver a reviewable package with placement instructions. Document research still needed and do not invent evidence to fill a missing cell or make a design look complete. IDs below are **provisional reservations**, not existing assets. Check for naming collisions before writing.

### Evidence and design rules

- Read the target chapter and its Notes, the appropriate brief in the research report, [multimedia plan](multimedia-plan.md), `research/gazetteer.csv`, `research/registry/facts.md`, and existing assets before designing. Verify claims and numbers against the actual cited witnesses or reliable scholarship. Much of the report's Yule–Cordier text and page-level evidence was not read; “ready” there is not a substitute for verification.
- Follow `materials/figures/style.yaml`: Noto Serif, 4.5-inch text measure, volume colors, clean greyscale legibility, and consistent legends. Generate vector figures from data with `tools/media/`; use existing Natural Earth base data and gazetteer. Avoid borders of modern states on medieval maps. Do not scale source-generated figures beyond their designed size. If a raster component is justified, ensure at least 300 effective ppi at final placement.
- Use the map convention consistently: **solid = sequence or route stated by the Book**, **dashed = editorial reconstruction**, **dotted = reports/places not established as travelled**. Mark places by the gazetteer's reliability and disputed identifications with `?`; distinguish an illustrative connecting line from a verified voyage. Never give an unfixed or legendary location a false exact pin. If needed, use a schematic separate from a real-coordinate map.
- On every map showing Hormos, include: “Hormos? marks the Minab area; the exact site of Old Hormuz is uncertain.”
- **Generative art can help with non-factual decorative texture or a clearly labeled conceptual mockup.** Do not use generated imagery as the source of coastlines, distances, route geometry, place names, historical objects, numbers, witness evidence, or readable labels. Draw those as editable vector elements from verified inputs. Disclose any generated illustrative component according to the edition's Rule 1; do not make a modern illustration look like an actual historical artifact.
- Keep each caption inside the Markdown image bracket, as required by `tools/lint.py`. Verify labels, captions and citations manually; image models can invent lettering or detail. Render and inspect the figures and their print placement.

## Coverage and provisional IDs

| Chapter | ID | Proposed figure | Production gate |
|---|---|---|---|
| I-4 | A19 | Armenia, Georgia and the Caspian | Check A4 data, stated routes and label reliability |
| I-5 | C24 | The Caliph's end: a restricted witness matrix | Check each witness cell and resolve table vs figure |
| I-6 | C18 | The Magi at Saba: three layers of the account | Book-only schematic first; verify optional parallels |
| I-10 | C19 | Pamier-to-Lop stage strip | Verify day counts and witness attribution |
| II-9 | C20 | Caugigu stage ladder and variant counts | Verify the 15/25-day readings and totals |
| II-12 | A20 | Yangzi to Qiantang regional map | Check places, route convention and manuscript variants |
| II-13 | C21 | Kinsay bridges: claims and counts | Verify each number, date, source and geographic scope |
| III-2 | A21 | Zayton to the Straits | Verify mileages and textual bearings |
| III-3 | A22 | Java the Less: six named kingdoms | Resolve Fansur's first-person wording and marker status |
| III-4 | A23 | Lambri to Seilan and Adam's Peak claims | Verify distances, route evidence and footprint passage |
| III-7 | A24 | The Book's chain beside the modern coast | Verify distances, identifications and unfixed places |
| III-8 | A25 | Aden to Hormos: sequence versus bearings | Verify source bearings; preserve solid-line convention |
| III-10 | C22 | How Marco became Milione | Verify document readings and attribution of explanations |
| III-11 | C25 | Witness-families reading aid | Timeline B5 is present but does not meet map/diagram requirement; research sigla first |
| III-12 | C23 | Wood's objections and replies | Read the reply sources before assigning matrix cells |

## Figure briefs

### A19 — I-4: Armenia, Georgia and the Caspian

**Placement:** after the Derbend and Sea of Ghel passages, near the chapter's closing discussion of uncertain personal travel. **Purpose:** orient the places and distinguish the reported Georgian-border oil from the well-known Baku sources. **Form:** regional map, approximately 33–51°E and 36–44°N; use existing gazetteer locations and examine A4 before reusing its Ayas–Savast–Arzinga–Arziron–Tauris route. Show a reconstruction as dashed, with reported places distinguished; a dotted association must not imply an established road. Label the Caspian “Sea of Ghel.” Avoid invented endpoints for the Genoese transport story and avoid placing an exact location for the Book's mislocated oil. Treat the Ark and Alexander's gate as legends, and clearly attribute Ramusio-only additions. The report's proposed source labels and claims require cross-checking against Notes 12–28. **Fallback:** re-embed A4 only if its coverage and caption serve this chapter. **Caption concept:** map of the places named in the Book; distinguish reconstruction, reported-only places and the location of the Baku oil sources.

### C24 — I-5: The Caliph's end in the witnesses

**Placement:** after the passage beginning “Behind the stagecraft,” near the competing accounts of the fall of Baghdad. **Purpose:** distinguish narrative traditions without implying all sources agree. **Form:** compact evidence matrix: rows for Polo, Hayton as checked, the account attributed to Ṭūsī, Gregory of Akner, Rashid al-Din and, only if verified, late Ibn al-Furāt; columns for confrontation over treasure, confinement and reported death. Use symbols for **reported**, **not reported in the checked passage**, and **not checked**. Do not mark an unchecked claim as absent. Use the restricted account in `research/investigations/results/S-16-final-external-intake.md` and `research/registry/facts.md`; the report itself warns against an incompatible matrix. Treat carpet/trampling as an attributed account, not an uncontested modern consensus without direct source checks. Note Polo's 1255 date versus the 1258 sack only once sources are checked. **Format gate:** decide whether the missing planned table should be restored as an accessible Markdown table or rendered as a diagram, while still meeting the user's diagram requirement. Do not substitute an unsupported Tigris–Gulf map.

### C18 — I-6: The Magi at Saba

**Placement:** after the passage comparing the claimed tombs and before the Eight Kingdoms discussion. **Purpose:** separate what the Book says about Saba from a reported legend and competing local tomb claims. **Form:** three clearly labeled panels: “At Saba in the Book,” “The castle's tale,” and “Local tomb claims,” plus an optional **not-to-scale** locator strip. Show Saba and approximate Avah only if their gazetteer treatment supports it. Cala Ataperistan is unfixed: use text, not a pin. Label the story of the gifts, stone and fire as legend. **Gate:** use only the Book-supported layer until the optional Matthew, Ammianus and Odoric parallels are checked at page level. No Eight Kingdoms map based on speculative identifications. **Fallback:** reuse A4 with a properly generated crop if it adds useful context.

### C19 — I-10: Mountain stages and days

**Placement:** after the Pamier crossing paragraph and before the existing crossing plate. **Purpose:** show the Book's stage sequence without implying a surveyed route or proportional distances. **Form:** equal-width, “not to scale” boxes for Badashan, Vocan, Pamier, Cascar, Yarcan, Cotan and Lop; visually separate Bolor and Samarcan as reported side-places. Use `Pein?` and attribute its alternative identifications. **Gate:** verify the 8-day Yarcan–Cotan and 30-day approach-to-Lop wordings, the twelve-day Pamier figure and the exact source witness before printing any count. Separate Ramusio-only horn cairns, wolves and other details. Avoid elevations, boiling temperatures and speculative jade-river geography. **Fallback:** reuse A5 if the chapter needs orientation rather than a stage strip.

### C20 — II-9: Stage ladder with witness variants

**Placement:** after the Caugigu/Anin uncertainty paragraph. **Purpose:** make the succession and variant day counts legible without pretending the disputed places are fixed. **Form:** a not-to-scale ladder from Bangala through Caugigu, Anin, Coloman and Fungul to Sindafu; use reported/uncertain markings and named source attributions. The research report gives 30 + 25 + 8 + 12 + 12 = **87** on Yule's Ramusio-based reading, versus **77** when the 15-day French reading is substituted. **Gate:** recheck the actual witness wording and scope in Yule–Cordier and the chapter before printing either total; label 77 as editorial arithmetic if used. Do not assign exact coordinates or collapse disputed proposed identifications into a single settled itinerary. **Fallback:** re-embed A11 if its caption describes the reported circuit accurately.

### A20 — II-12: Yangzi to Qiantang

**Placement:** near the Chinginju/Suju passage or current A12 cross-reference. **Purpose:** clarify the crossing, order of towns and reported bearings at a scale more useful than A12's overview. **Form:** source-generated regional map from gazetteer rows for Yanju, Sinju, Caiju, Chinghianfu, Chinginju, Suju, Vuju, Vughin, Changan and Kinsay where supported. Mark disputed Vughin with `?` and label the Book's southeast bearing versus the modern placement without claiming a surveyed historical route. Distinguish the Geographic Text's names and editorial identifications from shared witness text. Use modern base geography only with that limitation explicit. **Gate:** verify witness status, connections and node names before choosing solid, dashed or dotted lines. Do not include a Pingjiang map date or bridge count until the apparent 1229/1247 conflict is resolved. **Fallback:** an accurate source-generated crop of A12, if sufficient.

### C21 — II-13: Kinsay bridges, claimed and counted

**Placement:** beside the paragraph beginning “A hundred miles round and twelve thousand stone bridges.” **Purpose:** compare claims while showing that they count different places and periods. **Form:** a compact, clearly labeled logarithmic dot strip, not proportional illustrations of bridges; mark source, date and geographic scope beside each value. Candidates in the report include Polo and Odoric's 12,000, Wassaf's 360, G. E. Moule's 848 department-wide and 111 on a modern city map, and A. C. Moule's 347 reported second-hand. **Gate:** check the underlying sources before plotting each point; omit or explicitly mark anything found only second-hand. Do not present them as directly comparable counts. An accessible table may accompany the chart. Do not add unsupported pepper, tax or population charts.

### A21 — III-2: Zayton to the Straits

**Placement:** after the Pentam rudder or Malaiur passage. **Purpose:** help the reader follow the Book's southern sequence while separating reported Java from visited or uncertain locations. **Form:** regional map, approximately 95–125°E and −9–28°N, with Zayton, Chamba, Condur, Locac?, Pentam, Malaiur? and Java using gazetteer reliability. Sondur is unfixed and should appear as text only. A leg based on Yule/Pauthier's reconstructed restart must be dashed and attributed; report-only Java must not imply a visit. **Gate:** verify the mileages, bearings and the sequence in the actual witness before labeling. Explain alternative identifications of Locac and Malaiur. Do not substitute A16's separately reconstructed embassy route.

### A22 — III-3: Java the Less, six named kingdoms

**Placement:** after the chapter's opening paragraph. **Purpose:** show six named kingdoms in the Book's order, not suggest that every location is settled or that the other two named kingdoms are known. **Form:** regional Sumatra map, approximately 93–106°E and −4–8°N, with Ferlec, Basma?, Samara, Dagroian? as an unpinned region, Lambri and Fansur. Number their Book order; treat lines and markers according to the actual evidence. **Gate:** inspect the first-person sago passage against the gazetteer's `reported_only` Fansur status; do not silently choose between them. Confirm all identifications and any claimed visits. Link to C10 for the Pole Star rather than creating unsupported astronomical data.

### A23 — III-4: Lambri to Seilan

**Placement:** after the Seilan arrival or before the Adam's Peak plate. **Purpose:** locate the Book's island sequence while keeping places, voyage claims and religious traditions distinct. **Form:** Bay of Bengal map with Lambri, Necuveran, Angamanain and Seilan according to their evidentiary status; Gauenispola is unfixed and appears as text only. Optional inset distinguishes the Book's religious claims from outside traditions, if each is sourced. The gazetteer's Lambri and Seilan longitudes differ by about **14.5°**, not 28°; include all required geography and labels before fixing map extent. **Gate:** verify the 150- and 1,000-mile claims and the footprint passage in the actual Yule–Cordier witness. Do not draw the relic journey to Cambaluc without route evidence or assert a precise identity for Sendemain.

### A24 — III-7: The Book's chain beside the coast

**Placement:** near the opening or after the Madeigascar passage. **Purpose:** compare the Book's reported order and bearings with a modern regional reference without drawing a fictitious journey. **Form:** a two-panel schematic: a not-to-scale Book sequence at left and a Natural Earth reference map at right. Male and Female islands are legendary/unfixed: use an unpinned label, never precise coordinates. Mark Scotra, the proposed Madeigascar/Mogadishu identification, Zanghibar and Abash according to their uncertainty; avoid border outlines and connecting routes on the real map unless independently supported. **Gate:** check every printed distance and bearing against the source text; attribute the Mogadishu identification to its proponents and verify the name forms. Do not state a conjectural identification as settled fact.

### A25 — III-8: Aden to Hormos, sequence versus bearings

**Placement:** near the opening of the chapter. **Purpose:** contrast the Book's sequence and bearings with the actual coast. **Form:** regional map or paired schematic and reference map, roughly 40–62°E and 10–30°N, showing Aden, Esher, Dufar, Calatu and Hormos? with the appropriate reported-only/uncertain markers. **Decision:** use the edition's **solid line for the Book's stated sequence**, not the report's proposed dotted sequence; explain explicitly that a line connects named places in textual order and does not certify an actual voyage. Separate the Book's stated northwesterly bearings from the real coast so that the drawn geometry does not silently “correct” or endorse them. Use dashed or dotted only for their established meanings. **Gate:** verify each bearing and mileage in the relevant witness. Include the exact Hormos/Minab caveat. A separate Alexandria itinerary comparison needs further research and is not part of the ready design.

### C22 — III-10: How Marco became Milione

**Placement:** beside “The name in the city.” **Purpose:** distinguish attested document names from later explanations of the byname. **Form:** side-by-side panels for proposed explanations and documents, with tags such as “attested,” “proposed,” and “later tradition.” No arrows should imply a proved cause. The report identifies a 1319 roll, an uncertain 1305 namesake, and explanations attributed to Ramusio, Jacopo d'Acqui, Fontanini and an “Emilione” hypothesis. **Gate:** check the 1319 document reading, the 1305 identification, and each explanation's author and source before showing it; omit an unsourced fourth explanation rather than inventing it. This diagram is distinct from B5's chronology.

### C25 — III-11: Witness families reading aid

**Placement:** inline in III-11, near the chapter's discussion of copying and transmission. **Purpose:** fulfill the requested diagram requirement without presenting a disputed family tree as fact. **Form:** a simple comparison grid of source-verified witness sigla, language and one well-documented example of variation; title it “relations disputed — not a stemma.” Do not use arrows that assert descent. B5 remains inline as a timeline, but is not counted as a map/diagram. **Gate:** verify the meaning, grouping and sample passage for each included siglum, including FA, FB, TA/LT, VA and VB. The research report's alternative anchor in III-12 would not close the III-11 gap. A smaller, source-checked grid is better than an invented complete taxonomy.

### C23 — III-12: Objections and replies

**Placement:** near “The Frances Wood debate and principal replies.” **Purpose:** show which checked authors address which objections without scoring historical truth or duplicating the chapter's existing evidence table. **Form:** an accessible matrix with objection rows and named reply-source columns. Filled = directly checked and addresses the objection; hatched = known through an explicitly identified secondary source; blank = not found in sources examined. **Gate:** obtain and read the relevant Wood, de Rachewiltz, Haw, Vogel and other pages before coding; a source's absence from a search is not proof it offers no reply. Treat the Saianfu chronology, Great Wall, tea and documentary silences with the chapter's existing distinctions. Do not imply that the Ahmad-record Polo is Marco or use the later-discovered Xi'an stele as a medieval omission.

## Order of work and research gaps

1. Recheck the working-tree placements and source rules. Resolve the II-9 arithmetic and source variants, the Pingjiang stele date, Fansur wording, B5's unsupported “Lisbon” label, and the `ycadd` bibliography target before relevant figures or captions rely on them. Do not assume all report leads were read.
2. Prepare source-backed prototypes for I-4, I-5 (restricted matrix), II-9, II-13, III-3 and III-10. The report calls these comparatively mature, but each gate above still applies.
3. Proceed with I-10, II-12, III-2 and III-8 after the specified small source checks. Use the line-style and 14.5° decisions above rather than the conflicting report drafts.
4. Complete research for I-6's optional parallels, III-4, III-7, III-11 and III-12. If evidence remains insufficient, deliver a clearly marked draft or evidence gap instead of fabricating a completed figure.
5. For any finished implementation, add facts to the fact registry where required, record sources and licences, check all captions and names, regenerate editable/vector/print outputs, run the relevant lint and builds, and inspect the figures at final size in the PDFs.

## Research references and limitations

- [Full chapter-by-chapter research report](../../reports/Book%20of%20the%20Million%20visual%20figures.md) — detailed source leads, proposed captions and explicit verification limits.
- [Existing multimedia plan](multimedia-plan.md) — visual system, map line conventions, prior assets and tooling.
- `research/gazetteer.csv`, `research/registry/facts.md`, chapter Notes, `materials/figures/data/`, and `tools/media/` — the repository's factual and production inputs.
- [Yule–Cordier, Volume II, Project Gutenberg](https://www.gutenberg.org/files/12410/12410-h/12410-h.htm) — primary edition for checking the reported III-8 sequence; consult relevant chapters directly rather than relying on snippets.

The research report records inaccessible or unread sources including parts of Pelliot, Wood, Haw, several manuscript and map references, and several external links. Treat a reported locator as a lead until the relevant page is actually checked. Research status and the above figure descriptions are a production handoff, not proof that every historical claim is settled.
