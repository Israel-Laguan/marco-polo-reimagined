# Voice Guide — Marco Polo Retelling (v3)

Use this guide for every chapter re-voice in [Workstream W4](plans/content-revision-plan.md#w4--re-voicing-pass). The approved benchmark is [II-3, *Feasts, Robes, and the Twelve Thousand Keshican*](../manuscript/vol-2/ch-03-feasts-keshican.md).

## Core voice

Tell *Il Milione* in two layers. The main narrative carries the journey, the drama, and the information a listener needs. The Notes and their companions reward a reader who stops to look more closely.

Let three sensibilities shape the telling:

- **Marco, the merchant observer**, notices the price of a sable lining, the names on a hawk's label, and the quantity of silk at the gate.
- **Rustichello, the chivalric romancer**, gives the court its pageantry, the battles their sweep, and the great arrivals their oral cadence. Use that energy without assigning individual lines or inventions to him without evidence.
- **The modern narrator** takes after Ramusio as an editor with an eye for the revealing detail. This narrator is generous with the reader, has a weakness for the practical object amid the spectacle, and can say what caught their eye and why. A well-placed “dear reader” invites us closer. Use it where the narrator has something to show us.

Read the source, then retell the scene in your own sentences. Turn catalogues into a sequence of actions with memorable objects and stakes. Give Polo's astonishing figures room to land, attribute them when the scale is doubtful, and put the detailed reckoning in the Notes. Keep important facts and distinctive details through the compression. Invent no speech, itinerary, or private thoughts.

## Measurable rules

`tools/lint.py` checks these. The exact word lists and limits are in [`rules.yaml`](rules.yaml): change a limit in both places.

| Rule | Limit | Notes |
|---|---|---|
| Verbatim Yule (words in shared 7-grams, narrative incl. epigraph) | **≤ 15%** | Pilot: 80% → 3%. I-1: 7%. |
| Marked Yule quotations | **≤ 2 per scene, ≤ 8 per chapter**, each ≤ 25 words | Italic inside quotation marks: *"in good sooth 'tis named well."* Choose for flavour, not information. Epigraph not counted. |
| Archaisms outside marked quotes (hath, doth, foison, certes, sundry, whilst, thereof, insomuch, to wit, 'tis…) | **0** | Pilot: 18 → 0. |
| Book first person outside marked quotes ("I tell you", "I assure you", "Now I will…", "I ought to mention") | **0** | Turn into reported speech: "Polo insists…", or quote it. |
| "You must know" outside marked quotes | **0** | |
| "Anyway" | **≤ 1** per chapter | Never "Anyway, next he mentions X". |
| Formula hinges ("Marco Polo starts by narrating", "Polo narrates", "According to the book", "next he mentions", "Then Polo describes", "Tradition has it") | **≤ 3** per chapter in total | |
| Any one attribution verb (says, explains, adds, insists, notes…) | **≤ 4** per chapter | Rotate. Rhetorical "says nothing of" doesn't count. |
| Asides (paragraphs opening with "—") | **≤ 80 words** each, **≤ 4** per chapter | Keep scholarly comparisons and extended disputes in Notes. Use a quick clause in the scene when the reader needs it. |
| Opening recap ("The Book has told…") | **0** | Carry one concrete detail from the previous chapter straight into the new scene. |
| Chapter outro | **One short paragraph**, forward-looking | Carry a detail from the closing scene into the next chapter’s first event or question. |
| Mid-chapter "So/Thus X…" restatement paragraphs | **0** | Merge any identification content into Notes. |
| Narrative length | **1,800–3,200** words; essay (III-12) **2,500–3,500**; each front/back file **≤ 1,200** | S-07: no relaxation for "long" chapters. Expect a catalogue chapter to shrink 25–40% on re-voice (pilot 3,167 → 1,894). Re-voice first, re-measure, then cut only if still over. Don't pad back to length. Front/back guide: F2 prose ≈ 500, B1 ≈ 800. |
| Average sentence length | **≤ 25 words** (advisory) | Pilot 22.5; before 29.1; I-1 23.1. |

## Front and back matter (S-07, closed 2026-11-10)

Each topic has one home; the topic-by-file matrix is in `plans/spikes/S-07-structure-length.md`.

- **F1 frames.** Background no chapter narrates, the volume's scope in one paragraph, the reader's key (the *How to read this book* box). It names a topic and points forward. It never gives a chapter's verdict.
- **F2 orients.** Map list, maps, captions, generated place tables, and map cautions about identifications. Routes and circuits are described here, not in F1.
- **Chapters narrate.** Chapter Notes give local verdicts. III-12 and its ledger weigh evidence across volumes.
- **B1 points.** A dispute shortlist, one line each (verdict + chapter and Note, written "see II-11, Note 4": no brackets, S-08), ≤ 40 words; and trivia the chapters' bodies do not tell. No closing summary.
- **III-10 / III-11 / III-12:** III-10 ends at 1324 and the readers of Marco's lifetime; III-11 tells the reception as events from 1375; III-12 weighs the arguments (home of the Wood debate, the silences, the manuscript families and the series' principles).
- **No phrase twice** across files.

## Openers and transitions

Keep the exact wording of the Yule–Cordier chapter epigraph, including its archaisms. In the first paragraph, pick up an image, place, or action from the previous chapter (or the volume's point of departure) and use it to enter a new scene. Give the reader a glimpse of the new scene's scale, danger, or sensory life before explaining how it works.

Rotate concrete scene and paragraph openers:

1. **The person or thing:** "Cublay Kaan is not drawn as a giant."
2. **The place:** "Off the north-west corner spreads a lake…"
3. **The time or season:** "Winter is the season of the capital."
4. **A number or measure:** "Taidu is a square, six miles a side…"
5. **An action:** "At night a great bell sounds in the middle of the city."
6. **A short signpost** (≤ 4 words, at most twice per chapter): "Then the household." / "Then the city."
7. **Attribution** (sparingly): "Among the Tartars, Polo explains, is a tribe…"

No two consecutive paragraphs open with the same two words or the same opener type.

Compose the scene by choosing where the reader stands and what comes into view next. Move from the lines of huntsmen to the little label on a hawk’s leg, or let the court ride on while the narrator stays at the gates with the merchants. The narrator can use “I” to express a judgment or invite the reader to look. Distinguish their perspective from what Polo saw or heard and from the historical Ramusio’s contributions.

Let the narrator enjoy putting on a show. “Picture this” can open up a view, “If you’ll come this way” can take the reader somewhere else, and “Good heavens” has a place when the roof comes off an elephant litter. A light British turn of phrase can give the voice colour. Let the thing we’re looking at explain an unfamiliar word, as the uniforms of the two hunting parties explain “livery”.

Give the narrator an occasional short paragraph of their own after a scene or a run of detail. A pause can make a comparison across cultures, let a modern reader picture being there, or show what a detail in a later witness does to the story. In II-4, Ramusio’s mention of gout lets the reader look out from the Kaan’s elephant litter after watching it pass from the ground. Keep the comment close to what the reader just saw and pick up the action in the next paragraph. Leave the longer source argument in the Notes.

Read the next chapter’s opening before writing the outro. Pick up a detail the reader still has in mind and let it lead to the next event or question. II-4 follows the silk through the city gates, then gives us a messenger at night and a minister on his way to the palace. End where the reader has a reason to turn the page.

## Naming

- Book / medieval form first; modern equivalent in parentheses on first mention in a chapter, e.g. Bocara (Bukhara).
- Book names thereafter, per `gazetteer.csv`.
- **People** follow the same rule, per `plans/registry/characters.yaml` (S-05): Yule's form where Polo names the person, glossed once (*Cublay (Kublai)*, *Argon (Arghun)*, *Casan (Ghazan)*); the modern form where he does not (*Chabi*, *Bolad*); Europeans in their modern form (*Niccolò*, *Rustichello*). An aside that corrects the Book still uses the book form: "Argon's brother Kiacatu", not "Arghun's brother Geikhatu".

## Apparatus conventions (S-03, closed 2026-10-22)

One system, four parts: **Notes** (numbered, at the chapter's end), **markers** (a verdict on each claim), **tags** (a verdict on the whole chapter) and **provenance labels** (where the text comes from). Each answers a different question, and none of them stands in for another.

### Chapter shape

1. Title and exact Yule–Cordier epigraph for the travel narrative. A reception chapter may use a credited epigraph suited to its subject.
2. Tag line: `**[V]**`, `**[R]**`, `**[M]**` or `**[reception]**` on its own line (Vols. II–III narrative chapters only)
3. `---`, then continuous storyteller narrative with inline note anchors.
4. `## Notes`

### Reliability markers (Notes only)

| Marker | Meaning |
|---|---|
| ✓ | corroborated: an independent source (Yuan, Persian, Arab, archaeology) confirms it |
| ~ | plausible: it fits, but a detail, date, scale or name is under strain |
| ✗ | probably wrong or exaggerated: contradicted, or a copyist's or later error |
| ◇ | marvel or hearsay: wonder-tale, legend or second-hand report, kept as what the Book says |
| ? | contested: scholars disagree and the evidence does not settle it |

- In a v3 Note, open with one verdict (✓ ~ ✗ ?). The wider apparatus retains ◇ for marvel or hearsay and can read the paired markers in earlier Notes. Keep markers out of the narrative.
- The **★ system is retired** (★★★ → ✓, ★★ → ~, ★ → ?; see the sweep rules below). The old "★ Dispute:" label is retired with it. A contested point takes `?` and a sentence saying what is contested.
- `~` is a marker only when a space follows it. Write approximations as "about" or "c." ("about 60 miles", never "~60 miles").
- ◇ means *marvel or hearsay* and nothing else. It does **not** mean Ramusio (see below).
- Use the plain characters ✓ ✗ ◇ (U+2713, U+2717, U+25C7), never emoji forms, so the print build can map them to one symbol font.

### Notes

Place each `[n]` immediately after the name, figure, object, or claim it covers, before the prose moves on. For example, “Polo calls them Keshican [1]” and “four companies of three thousand [2]” tell the reader exactly where each Note belongs. Number anchors in reading order and give each one a single matching Note under `## Notes`.

**Anchor placement (2026-11-23, from the I-2 pass):** a paragraph that makes several distinct claims carries several anchors — split the Note rather than land one trailing `[n]` over the whole paragraph. A paragraph-closing anchor is a review point: either it is a single-claim paragraph (fine), or it stacks claims and needs more anchors. Anchor each claim at the sentence or clause that raises it, e.g. the I-2 opener “Venetian records … came from [1]”, the Andrea tradition “of San Felice [2]”, and the brothers’ division “…ventures that follow [3]”. Where an anchor ends a sentence, place it before the full stop — “…came from [1].”, never “came from. [1]” — as the II-3 and II-4 models do. Splitting renumbers the chapter: re-run the citations check, and update `plans/registry/locators.md` pointers, back-matter or cross-chapter references, and the chapter task file when numbers move.

Open with the verdict and write two or three readable sentences about the anchored detail. Skip bolded labels, strings of verdicts, and lists of authorities. Choose the form that suits the claim.

1. **Curiosity.** Explain a word, object, or custom, with a memorable detail that earns the detour.
2. **Witness contrast.** Say what each witness observed and why the accounts differ or what the comparison can establish.
3. **Authority and navigation.** Give the verdict and its source, then point to the companion that carries the longer argument.

Use a short, named pointer where it helps. The Glossary (Back Matter II-2) holds terms and identifications. Trivia and Disputes (Back Matter II-1) holds side stories and disputes. Point to a named map or city plan in Front Matter II-2, an available plate, or the relevant appendix, chapter section, or Reliability Ledger entry. The narrative can carry a light visual cue such as `*(see Map A9)*`. Use companion titles and identifiers that the reader can find in the edition.

Use checked locators for comparative witnesses and say what each source actually reports. Paraphrase unless a short quotation is useful and you have checked it against a public-domain translation. See the [comparanda registry](../research/registry/comparanda.md) for checked passages and open leads. A parallel account can support a custom without establishing Polo's presence.

Merge duplicate or stub Notes into the relevant Note and renumber the anchors. Use the research registry for unresolved checks. Keep drafting instructions out of the book.

### Citations (S-24)

Style: *Chicago Manual of Style*, 18th ed., **author-date**, used inside the Notes only. Use `[n]` for source Notes in the narrative.

| What | Write in the Markdown | Prints as |
|---|---|---|
| Base text, a chapter | `[@yc, 1.61]` as a citation; `YC 1.61` inside a sentence | (YC 1.61) |
| Base text, a range / the Prologue / a Yule note | `[@yc, 3.9–11]` · `[@yc, Prol. 17–18]` · `[@yc, 2.23 n. 4]` | (YC 3.9–11) … |
| Cordier's 1920 addenda | `[@ycadd, on 2.23]` | (YC Add., on 2.23) |
| A modern work | `Vogel [-@vogel2013marco] shows…` or `…as Larner argues [@larner1999marco].` | Vogel (2013) shows… / (Larner 1999) |
| A writer we know only through Yule's notes | `John Wood [-@wood1841personal], in [@yc, 1.32]`; no key yet → `Wassaf, in [@yc, 3.17]` | John Wood (1841), in (YC 1.32) |
| A locator in a modern work | `Wood [-@wood1995did, ch. 11]` on the Great Wall omission; a page only if someone has seen it | Wood (1995, chap. 11) |

1. **Sigla.** `YC` = Yule–Cordier 1903; `YC Add.` = Cordier 1920. Locators are book.chapter in Arabic numerals (Yule's Book I, ch. LXI = 1.61; Prologue = Prol.). Each volume's front matter has a *List of abbreviations*.
2. **Keys** live in `plans/registry/bibliography.bib`. The lint rejects a key that isn't there and flags many modern scholars named in a Note without a matching mapped key. This is a check for omissions, not proof that a work supports a claim: ambiguous names, sources cited through Yule, and which work belongs to each claim still need a reader's review (BLD.T8, APP.T6). Keys are `authorYEARword` (S-12); the base text uses its siglum (`yc`, `ycadd`).
3. **No page numbers you haven't seen.** Book/chapter locators for primary texts are always fine.
4. **Old books are cited by their print edition.** A digitisation (Project Gutenberg, Internet Archive…) goes in the bibliography entry as the access route, never as the work's date.
5. **Epigraph credit**, one form: `> — Marco Polo, Book 2, ch. 12 (Yule–Cordier)`; ranges `chs. 9–11`; `Prologue, ch. 3` / `Prologue, preamble`; a Ramusio-only epigraph adds the source: `(Ramusio; Yule–Cordier)`. A non-Polo epigraph names its author, work and year. A paraphrase ends in *(adapted)*; a later tradition in *(tradition)*. `tools/local/cite_convert.py --pass A` sets Polo credits from the quotation itself.
6. **Works cited** at the end of each volume, generated from the keys that volume cites.

### Tags (whole-chapter verdict, Vols. II–III)

| Tag | Meaning |
|---|---|
| **[V]** | most of the chapter rests on what Polo says he saw or did |
| **[R]** | most of it rests on what he heard: reports, hearsay, court intelligence |
| **[M]** | both, in comparable measure |
| **[reception]** | the chapter is about the Book's afterlife, not about travel (III-10 to III-12) |

- **Compound tags are retired.** `[V/M]` and `[R/M]` fold into `[M]`. If the lean matters, say it in one clause of Note [1].
- Vol. I chapters, front matter and back matter carry no tag. The outline reserves tags for the realm and sea volumes, and Vol. I is one outward journey framed by its own front matter.
- Assigned tags (from the outline; each chapter's `.T4` confirms): II-8, II-14, III-2, III-3, III-4, III-5 → **[M]** (all were compounds); III-7 **[R]**; III-8 **[M]**; III-9 **[V]**; III-10, III-11, III-12 **[reception]**. All other tags stay as they are.

### Ramusio and later layers

Integrate vivid details from Ramusio, Pipino, Jacopo d'Acqui, or the Zelada Latin into the scene and place an anchor beside each distinct addition. Name the source in the Note. A sentence about a later witness can appear in the narrative when the witness's role matters to the story.

Give the Note an accurate provenance label such as “Ramusio-only.” or “Ramusio-only in part,” and explain which detail it applies to. Yule's brackets identify the source of his edition. If a checked witness also carries the passage, narrow the claim to the part unique to the later witness or cite the older text that carries it. A Note may say “Not Ramusio-only” when it identifies and cites that witness. The provenance label and the reliability verdict answer separate questions.

For near-verbatim Ramusio matches, lint flags a missing provenance label in the paragraph's Notes and warns when the paragraph has no anchor. Review the bracketed base text and `tools/local/ramusio-manifest.json` by hand for paraphrases and for the precise scope and placement of each anchor.

### ★ → marker sweep rules (for `APP.T2`)

- ★★★ → ✓ · ★★ → ~ · ★ → ?
- **A ★ on a clause that already has ✓ ~ ✗ ◇ ?** is deleted (e.g. "✓ Salt cakes… ★★★ Vogel" → "✓ Salt cakes… Vogel").
- A bare ★ is **✗** when the same clause calls the claim wrong, scrambled or exaggerated; **◇** when it calls it myth, topos or legend.
- "Dispute:" is dropped wherever it appears. A Note that is only "★ Dispute: …" is merged into the Note of its anchor, or given a lead marker by hand if it stands alone.
- The sweep is run as a script that **proposes** each change; a person confirms each of the ~81 ★ (the meaning is per clause).

### How the apparatus survives into LaTeX

The Markdown stays plain; the build (`tools/build/`, S-08 closed 2026-11-10) converts mechanically because every element has one fixed shape. The full list of shapes, with which lint rule guards each, is `plans/registry/markdown-conventions.md`; chapter tasks follow it.

| Element | Markdown | LaTeX build |
|---|---|---|
| Citation | `[n]` plain text, sequential | linked superscript; the `## Notes` list becomes **endnotes per chapter**, printed under *Notes* at the chapter's end with the Markdown's numbers |
| Marker | literal ✓ ~ ✗ ◇ ? at clause start, each a separate word | one macro sets the five in DejaVu Sans (`~` prints as ∼); the same in tables and the how-to box |
| Tag line | a paragraph that is only `**[V]**` etc. | small-caps line under the title |
| How-to-read box | `::: howto … :::` (Pandoc fenced div) | ruled box |
| Source citation | `[@key, locator]` (Pandoc citation) | `biblatex-chicago` (authordate) via `pandoc --biblatex`; base text prints "(YC 2.8)"; one PDF per volume, so *Works cited* and the *Abbreviations* list are per volume with no `refsection` |

**Conventions changed or made explicit by S-08** (lint: whether `tools/lint.py` should enforce it):

1. **Figure captions live in the image brackets**: `![Caption. *(Credit.)*](../assets/…)`. The separate `*Caption:*` paragraph is retired (6 figures, all in the F2 files; fixed in their `.T5`). Lint: **yes**, an error (`BLD.T6`).
2. **A bracketed number in the body is always a citation.** Refer to a Note in prose as "Note 11", or "II-11, Note 4" across files, never "Note [11]" (this applies to the B1 dispute shortlist from S-07). Lint: **already enforced**: a stray `[11]` breaks the `citations` sequence check.
3. **Media files:** PNG or JPEG whose extension matches the real type; ≥ 1,350 px wide at full width; vector art as a PDF beside the SVG/PNG. Lint: **no**; the build reports each case (placeholder box or warning).
4. **A `---` inside a chapter is a scene break**; only the rule under the title block and the rule before `## Notes` are structural. Lint: **no**.
5. **Markers in tables:** a table may carry a verdict column in the five markers (TBL's open S-03 question). Lint: **no**.
6. Headings: `# Chapter II-2` + `## Title`; front and back matter `# Front Matter I-2` / `# Back Matter …` + `## Title`. Lint: **yes**, a warning (`BLD.T6`).

## Base text and honesty

- Working base: Yule–Cordier: Yule's translation, 3rd ed. rev. Cordier (London: John Murray, 1903), with Cordier's *Notes and Addenda* (1920); read in the Project Gutenberg digitisation (eBooks 10636 and 12410, 2004). Eclectic toward the Geographic Old French line.
- Keep factual coverage from the outline beats; don't invent itinerary or quotations. Every quotation must be findable in `refs/`.
- Attribute later manuscript layers in the Notes and give uncertain claims an appropriately clear hedge in the narrative.
- Cite sources as § Citations says (Chicago author-date, keys in `plans/registry/bibliography.bib`); no fabricated page numbers.

## What to avoid

- Yule's syntax with modern spelling ("He has also caused the whole hill to be covered…") — that is transcription, however lightly edited.
- High-literary epic pastiche ("In the late summer of the year of Our Lord…")
- Silent omniscient third person that pretends to *be* the Book
- Long academic digressions mid-paragraph
- Help-desk phrasing ("In this chapter we will explore…")
- Slang or jokey sarcasm that undercuts the material

## Re-voice checklist (per chapter)

1. Read the backlog file in `plans/tasks/chapters/` and the Yule chapters it covers.
2. Verify the epigraph and open on a concrete bridge into the new scene. Retell scene by scene and keep at most two marked quotations per scene.
3. Apply the W2 factual findings and W3 provenance review. Give each claim a direct anchor beside it and write its Note in two or three sentences with checked sources and useful pointers; split multi-claim paragraphs into several anchors instead of one trailing note.
4. Read the narrative aloud for pace, voice, and continuity. Read the outro against the next chapter’s opening. Check the claim at each anchor against its Note and follow each companion pointer.
5. Run chapter lint and compare the result with II-3 in the human voice read.
