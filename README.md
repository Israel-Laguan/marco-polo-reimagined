# The Book of the Million

*A three-volume retelling of Marco Polo’s* Le Devisement dou monde*, researched, edited, illustrated, and published as an open-source book.*

[Read the book](#read-the-book) · [How this book is made](#part-ii--the-ai-assisted-book-pipeline) · [Collaborate](#collaborate--contribute) · [Repository map](#repository-map) · [Working locally](#working-locally)

![The Book of the Million — from a Genoese prison across the Pamirs to Kublai Khan’s court and the ships of Zayton](materials/readme-banner.jpg)

---

## Part I — The Book

In the autumn of 1298, a Venetian merchant named Marco Polo sat in a Genoese prison across a wooden table from Rustichello da Pisa, a writer of Arthurian romances. Over that winter, Marco dictated twenty-four years of travel across Persia, Central Asia, Kublai Khan’s China, and the Indian Ocean. Their collaboration—*Il Milione*—became one of the most famous and fiercely debated books in history.

**The Book of the Million** is a complete modern retelling of that work, grounded in the classic 1903 Yule–Cordier translation and cross-checked against Yuan, Persian, Arabic, and modern scholarship.

![Map A1 — The world of the Book: outbound overland road, circuits in Kublai’s realm, and the maritime return](manuscript/assets/maps/A1-series-overview.svg)

### What makes this edition different

- **Two layers of reading.** The main narrative retells Marco’s journey in vivid, continuous prose—balancing the merchant’s eye for prices and ports, the romancer’s sense of spectacle, and a modern narrator’s curiosity. All historical reckoning, textual disputes, and source comparisons live backstage in numbered chapter **Notes**.
- **Transparent reliability.** Chapters in Volumes II and III carry a witness tag (`[V]` visited, `[R]` reported, `[M]` mixed, `[reception]` afterlives). Every Note opens with a reliability marker:
  - `✓` **Corroborated** by an independent source (Yuan records, Persian/Arab chronicles, or archaeology)
  - `~` **Plausible**, though a date, name, or figure is under strain
  - `✗` **Probably wrong or exaggerated**
  - `◇` **Marvel or hearsay**, preserved as what the Book says
  - `?` **Contested** among scholars
- **Rich visual companion.** Across its ~160,000 words and 40 chapters, the three volumes include **39 period-style illustrated plates**, **9 public-domain historical artworks**, **18 route and regional maps**, **6 timelines**, and **17 technical diagrams** (covering everything from Yuan paper money and *yam* relay stations to sewn-plank ships and counterweight trebuchets), backed by a **393-entry bibliography** and per-volume pronunciation glossaries.

### Read the book

| Volume I · *From Venice to the Khan* | Volume II · *The Realm of Kublai* | Volume III · *Seas, Return, and After* |
|---|---|---|
| ![I-1 Genoa prison dictation](manuscript/assets/plates/I-1-genoa-dictation.png) | ![II-13 West Lake pleasure barges](manuscript/assets/plates/II-13-west-lake-barges.png) | ![III-9 Kublai’s farewell and golden tablets](manuscript/assets/plates/III-9-court-farewell-two-tablets.png) |
| *I-1 · Genoa prison dictation — Italian Gothic illumination style* | *II-13 · Pleasure barges on West Lake, Kinsay — Song–Yuan landscape style* | *III-9 · Kublai’s farewell and golden tablets for the sea voyage home* |

| Volume | Title | Scope | Read in repo |
|---|---|---|---|
| **I** | *From Venice to the Khan* | 13 chapters · Genoa prison, the elder Polos, and the overland road to Shangdu | [Volume I index](manuscript/vol-1/README.md) |
| **II** | *The Realm of Kublai* | 15 chapters · Kublai’s court, Cambaluc, paper money, Kinsay, Zayton, and the Mongol horizon | [Volume II index](manuscript/vol-2/README.md) |
| **III** | *Seas, Return, and After* | 12 chapters · Chipangu, the Indian Ocean, Princess Cocachin’s return, Venice, and a closing reliability essay | [Volume III index](manuscript/vol-3/README.md) |

- **Download formatted editions:** Print-ready 6×9 in PDFs with separate wraparound covers and hardcover endpapers, UTF-8 plain-text editions, and buildable LaTeX source packages are published on [GitHub Releases](https://github.com/Israel-Laguan/marco-polo-reimagined/releases).
- **Current status:** See [Series Status](editorial/SERIES-STATUS.md) and the [volume outline](editorial/outline-summary.md).

---

## Part II — The AI-Assisted Book Pipeline

This repository is also a working blueprint for **AI-assisted, open-source scholarly publishing**. Rather than treating AI as an unchecked ghostwriter, the project treats the book like a software codebase: canonical Markdown, structured fact and naming registries, human-in-the-loop verification, deterministic linting, and automated print typesetting.

```mermaid
flowchart LR
  subgraph R["1. Research"]
    R1["External deep-research<br/>spikes (S-12–S-23)"] --> R2["Trust-rule intake &<br/>source spot-checks"]
    R2 --> R3["Structured registries<br/>(bib · facts · gazetteer · cast)"]
  end

  subgraph E["2. Edit & Illustrate"]
    E1["Editorial spikes &<br/>chapter tasks"] --> E2["Voice-guided drafting<br/>(VOICE-GUIDE.md)"]
    E3["Data-driven maps,<br/>timelines & diagrams"] --> E2
    E4["Period-tradition plates &<br/>public-domain artworks"] --> E2
  end

  subgraph V["3. Verify (CI)"]
    V1["Manuscript lint<br/>(gating)"] --> V2["Python test suite<br/>(gating)"]
    V2 --> V3["Harper + Vale<br/>prose checks"]
    V2 --> V4["Pandoc + LuaLaTeX<br/>+ ChkTeX"]
  end

  subgraph P["4. Publish"]
    P1["PR staging → main<br/>+ owner sign-off"] --> P2["Deterministic rebuild<br/>& page/text diff"]
    P2 --> P3["GitHub Release<br/>(PDF · TXT · LaTeX)"]
  end

  R3 --> E1
  R3 --> E3
  E2 --> V1
  V4 --> P1
```

### 1. Research — leads, not sources

Scholarship and fact verification are separated from prose drafting through time-boxed **spikes** ([planning board](editorial/plans/README.md)):

- **Deep-research prompts ([`research/investigations/`](research/investigations/README.md)):** Self-contained prompts are run externally and pasted untouched into `research/investigations/results/` as an audit trail.
- **Intake trust rules:** Deep-research output is treated as a *lead, not a source*. Every cited work must resolve to a real DOI, catalogue record, or scan; page numbers are forbidden unless directly seen; Wikipedia and blogs are never cited.
- **Canonical registries ([`research/registry/`](research/registry/), [`research/gazetteer.csv`](research/gazetteer.csv)):** Verified findings land in machine-readable files that downstream tools enforce:
  - [`manuscript/bibliography.bib`](manuscript/bibliography.bib) (393 BibTeX entries) and generated [`research/registry/sources.md`](research/registry/sources.md)
  - [`research/gazetteer.csv`](research/gazetteer.csv) (198 place names with medieval/modern pairs and first-mention gloss rules)
  - [`research/registry/characters.yaml`](research/registry/characters.yaml) (54 historical figures with naming, ages, and visual cues)
  - [`research/registry/facts.md`](research/registry/facts.md), [`locators.md`](research/registry/locators.md), [`scholarship.md`](research/registry/scholarship.md), and [`comparanda.md`](research/registry/comparanda.md)

### 2. Edit — voice discipline and structured drafting

All 52 manuscript files live as plain Markdown in [`manuscript/`](manuscript/) and are ordered by [`manuscript/edition.json`](manuscript/edition.json):

- **Scoped workflow:** Strategy docs → time-boxed spikes → feedback to plan → per-chapter tasks (`T1` facts, `T2` Ramusio/disputes, `T3` re-voice, `T4` Notes/apparatus, `T5` media, `T6` lint + human read).
- **Measurable style rules ([`editorial/VOICE-GUIDE.md`](editorial/VOICE-GUIDE.md)):** The house style is encoded as concrete limits rather than vague adjectives—for example, ≤ 15% verbatim 7-gram overlap with Yule–Cordier, zero archaisms outside marked quotes, capped attribution verbs and asides, strict chapter length bands, and mandatory inline/Note provenance flags for Ramusio-only passages.
- **Consistent naming & citations:** Medieval book forms appear first with a modern parenthetical gloss on first mention per chapter; citations use Chicago author-date Pandoc keys checked against `bibliography.bib`.

### 3. Illustrate & visualize — period-accurate media

Visual assets are tracked separately from generated print outputs:

- **Programmatic maps, timelines, and diagrams ([`tools/media/`](tools/media/), [`materials/figures/`](materials/figures/)):** Route maps, comparative timelines, and technical diagrams are generated from structured YAML/CSV data into print-ready SVG/PDF assets.
- **Illustrated plates ([`materials/plates/`](materials/plates/), [`editorial/plans/illustration-style-guide.md`](editorial/plans/illustration-style-guide.md)):** Each generated plate is painted in the period tradition of its setting (Italian Gothic, Ilkhanid, Yuan court, etc.), constrained by character cues (`tools/characters.py`), period reference sheets, and strict anti-anachronism rules.
- **Public-domain artworks ([`manuscript/assets/public-domain/`](manuscript/assets/public-domain/)):** Real historical manuscripts and scrolls are preferred wherever cleared facsimiles exist, with full provenance tracked in [`manuscript/assets/ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md).

| Programmatic technical diagram (`tools/media/diagram.py`) | Programmatic comparative timeline (`tools/media/timeline.py`) |
|---|---|
| ![Diagram C12 — Seagoing junk cross-section and watertight bulkheads](manuscript/assets/diagrams/C12-seagoing-junk.svg) | ![Timeline B6 — Dates in the Book vs. the historical record](manuscript/assets/timelines/B6-book-vs-history.svg) |
| *Diagram C12 · Seagoing junk cross-section and watertight bulkheads, generated via [`tools/media/diagram.py`](tools/media/diagram.py)* | *Timeline B6 · Dates in the Book vs. the historical record, generated via [`tools/media/timeline.py`](tools/media/timeline.py)* |

### 4. Verify — automated checks on every PR

Contributions target the `staging` branch and pass through the staged [Book CI workflow](.github/workflows/ci.yml):

1. **Stage 1 — Manuscript lint (gating):** `scripts/lint_manuscript.py` (wrapping `tools/lint.py`) checks every chapter against the Voice Guide thresholds, citation numbering, Ramusio flags, `gazetteer.csv` place names, and `characters.yaml` personal names.
2. **Stage 2 — Pure-Python tests (gating):** `pytest -m "not toolchain"` verifies the citation, gazetteer, comparanda, edition manifest, and release-delivery tooling.
3. **Stage 3 — Editorial prose checks (report-only):** Pinned `harper-cli` (`en-GB`) and `vale` ([`.vale.ini`](.vale.ini), [`styles/`](styles/)) produce downloadable grammar and house-style reports for changed Markdown files.
4. **Stage 4 — LaTeX typesetting checks:** When manuscript or build files change, a cached slim TeX container ([`docker/Dockerfile.tex`](docker/Dockerfile.tex)) compiles Markdown through Pandoc, custom Lua filters (`tools/build/`), LuaLaTeX, and Biber, running ChkTeX and verifying there are no unresolved citations, missing glyphs, or undersized figures.

### 5. Publish — gated, reproducible releases

Publishing follows a two-branch release flow ([`editorial/PUBLISHING.md`](editorial/PUBLISHING.md), [`book-release.yml`](.github/workflows/book-release.yml); see [`research/notes/ci-publishing-postmortem.md`](research/notes/ci-publishing-postmortem.md) for architecture notes and lessons learned):

1. Bump the version in [`manuscript/edition.json`](manuscript/edition.json) on `staging` and open a release PR from `staging` to `main`.
2. Approve the `book-signoff` environment review; CI builds the full PDF and TXT proof in the pinned TeX container and records the approved proof identity.
3. Merge `staging` → `main` with a merge commit. GitHub Actions deterministically rebuilds the edition (`SOURCE_DATE_EPOCH`), compares rendered pages and text against the approved proof, verifies SHA-256 digests, and publishes the PDFs, TXT editions, and buildable LaTeX package to GitHub Releases.

---

## Repository map

| Folder | Role |
|---|---|
| [`manuscript/`](manuscript/) | Canonical Markdown for all 3 volumes, `edition.json`, `bibliography.bib`, and print-cleared `assets/` |
| [`research/`](research/) | Base reference texts (`refs/`), `gazetteer.csv`, deep-research `investigations/`, and verified `registry/` files |
| [`editorial/`](editorial/) | [Voice guide](editorial/VOICE-GUIDE.md), [lint rules](editorial/rules.yaml), [series status](editorial/SERIES-STATUS.md), [planning board](editorial/plans/README.md), and [publishing guide](editorial/PUBLISHING.md) |
| [`materials/`](materials/) | Source data for maps/diagrams/timelines, plate prompts & sidecars, character/place sheets, and visual references |
| [`tools/`](tools/) | Manuscript linter, registry utilities, media generators, Pandoc/LaTeX build scripts, and CI helpers; [`tools/local/`](tools/local/) holds the checks and scripts only this book needs |
| [`scripts/`](scripts/) | Cached manuscript-lint entrypoint used by CI |
| [`tests/`](tests/) | `pytest` suite: engine tests on a small [sample book](tests/sample-book/), and this book's own data in [`tests/local/`](tests/local/) |
| [`AGENTS.md`](AGENTS.md) | Instructions for AI agents: workflow, trust rules, and definition of done |
| [`.github/`](.github/) | CI/release workflows, [issue forms](.github/ISSUE_TEMPLATE/), and [PR templates](.github/pull_request_template.md) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contributor rules, AI disclosure & trust policy, and review workflow |
| [`docker/`](docker/) & [`styles/`](styles/) | Slim TeX CI image definition and Vale house-style rules |
| [`archive/`](archive/) | Superseded drafts, early voice experiments, and retired artwork |

---

## Collaborate & contribute

Readers, historians, copyeditors, illustrators, and developers are all welcome to contribute—full rules and checklists live in [`CONTRIBUTING.md`](CONTRIBUTING.md).

- **Ways to help:** Audit historical claims and Note citations ([`manuscript/bibliography.bib`](manuscript/bibliography.bib)), polish narrative voice and British English copyediting ([`editorial/VOICE-GUIDE.md`](editorial/VOICE-GUIDE.md)), refine programmatic maps/diagrams or supply cleared artwork ([`manuscript/assets/ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md)), or improve the lint and TeX build pipeline ([`tools/`](tools/)).
- **Clear rules & workflow:**
  1. Open an issue using our [issue templates](.github/ISSUE_TEMPLATE/) (for historical/editorial changes or media/tooling) or pick an open task on the [planning board](editorial/plans/README.md).
  2. Branch from **`staging`** (never target `main` directly), pass `make lint` and `make test` locally, and open a PR to **`staging`** using [`.github/pull_request_template.md`](.github/pull_request_template.md).
  3. Every historical claim or correction must resolve to a verifiable primary or peer-reviewed source—no invented speech, page numbers, or unverified citations.
- **AI usage disclosure:** AI assistance is welcome when **explicitly disclosed** in the issue or PR template (naming the tool/model and its role). All AI outputs are treated as *leads, not sources*: a human must verify every cited work, DOI/catalogue record, locator, quotation, and modified prose line, and preserve raw research logs or plate YAML sidecars.
- **How review works:** PRs to `staging` run automated gating checks (manuscript lint + Python tests) alongside advisory `harper-cli`, `vale`, and `chktex` typesetting checks, followed by maintainer review of sources, disclosure, and house voice. Releases from `staging` → `main` require owner `book-signoff` approval and deterministic PDF/TXT verification against the approved proof.

---

## Working locally

Run commands from the repository root (requires Python 3.11+; see [`Makefile`](Makefile) and [`tools/build/README.md`](tools/build/README.md) for all targets and local TeX dependencies):

```sh
# Fast checks (no TeX toolchain required)
make lint
make test

# Build a single volume locally (requires Pandoc, LuaLaTeX, Biber, Noto Serif)
tools/build/build.sh vol1
tools/build/build.sh txt vol1

# Full containerized proof (lint + grammar + ChkTeX + PDF/TXT via Docker)
make proof
```

All build outputs are written to the ignored `build/` directory. To enable automatic lint and bibliography-index checks on commit, install [`tools/pre-commit`](tools/pre-commit) as documented in [`tools/build/README.md`](tools/build/README.md#pre-commit-checks).

---

## Licence

The text of the book, in [`manuscript/`](manuscript/), is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The code and the project’s other text use the [Apache 2.0 licence](LICENSE). Images and quoted sources retain their individual terms. See the [media credits](manuscript/assets/ATTRIBUTIONS.md) and [reference texts](research/refs/).
