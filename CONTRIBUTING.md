# Contributing to *The Book of the Million*

Thank you for helping build an open-source, historically grounded retelling of Marco Polo’s *Le Devisement dou monde*. This repository treats an illustrated, scholarly book like a software codebase: canonical Markdown, machine-checked registries, transparent source trails, and reproducible print builds.

---

## Ways to collaborate

- **Historical & citation review:** Verify claims, dates, and locators in chapter Notes, expand [`manuscript/bibliography.bib`](manuscript/bibliography.bib), or cross-check registries in [`research/registry/`](research/registry/).
- **Prose & editorial refinement:** Polish narrative flow, readability, and British English copyediting while preserving the house voice in [`editorial/VOICE-GUIDE.md`](editorial/VOICE-GUIDE.md).
- **Maps, diagrams, timelines & plates:** Improve programmatic SVG/PDF figures in [`tools/media/`](tools/media/), supply cleared public-domain artworks, or author period-tradition plates under [`materials/plates/`](materials/plates/) with credits in [`manuscript/assets/ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md).
- **Build, lint & CI tooling:** Maintain manuscript checks, citation tooling, Pandoc/LuaLaTeX filters, and GitHub Actions workflows in [`tools/`](tools/) and [`.github/workflows/`](.github/workflows/).

---

## Ground rules & editorial standards

1. **Sources over assumptions.** Invent no speech, itinerary, private thoughts, page numbers, DOIs, or quotations. Every historical claim, correction, or bibliography addition must follow [`research/investigations/README.md`](research/investigations/README.md) and resolve to a verifiable work in [`manuscript/bibliography.bib`](manuscript/bibliography.bib).
2. **Measurable voice & naming discipline.** All edits to [`manuscript/`](manuscript/) must pass `make lint` ([`tools/lint.py`](tools/lint.py), with the word lists and limits in [`editorial/rules.yaml`](editorial/rules.yaml)), which enforces:
   - ≤ 15% verbatim 7-gram overlap with Yule–Cordier
   - 0 archaisms or book first-person interjections outside marked quotes
   - Sequential Note anchors (`[1]`, `[2]`, …) matched 1:1 with `## Notes`, each opening with a reliability marker (`✓`, `~`, `✗`, `◇`, or `?`)
   - Consistent book/modern first-mention glosses against [`research/gazetteer.csv`](research/gazetteer.csv) and [`research/registry/characters.yaml`](research/registry/characters.yaml)
3. **Media & licensing.** Print figures placed under [`manuscript/assets/`](manuscript/assets/) must be vector (SVG/PDF) or ≥ 1,350 px wide for full-width rasters, adhere to [`editorial/plans/illustration-style-guide.md`](editorial/plans/illustration-style-guide.md), and carry full provenance and licence details in [`manuscript/assets/ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md).

---

## AI usage disclosure & trust policy

AI tools are part of this project’s workflow—used as constrained assistants for external deep-research leads, voice-guided drafting, and period-tradition illustration plates—**never** as an unchecked authority.

If you use AI tools in a contribution, point them at [`AGENTS.md`](AGENTS.md) and follow these rules:

1. **Disclose all AI usage.** State which tool/model you used and what role it played in the [issue form](.github/ISSUE_TEMPLATE/) or [pull request template](.github/pull_request_template.md).
2. **Leads, not sources.** Treat AI research output as a *lead, not a source*. Never submit unverified AI citations, page numbers, DOIs, or quotations. A human must resolve every cited work against a real catalogue record, DOI, or scan and verify every quoted passage before opening a PR.
3. **Preserve audit trails.** Keep raw deep-research outputs untouched in [`research/investigations/results/`](research/investigations/results/) for research runs, and include prompt files and YAML sidecars in [`materials/plates/`](materials/plates/) for generated artwork (which must be credited as modern illustrations).
4. **Human read required.** You are responsible for reading every modified prose line, Note, or code change yourself before requesting review.

---

## Review & release process

1. **Open an issue or pick a task.** Use the templates in [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) to propose historical corrections, editorial edits, visual additions, or tooling fixes—or pick an open item from the [planning board](editorial/plans/README.md).
2. **Branch from `staging`.** Always create feature or fix branches from **`staging`**. Do not open direct feature PRs against `main`.
3. **Run local checks.** Before pushing, run from the repository root:
   ```sh
   make lint
   make test
   ```
   If you edit [`manuscript/bibliography.bib`](manuscript/bibliography.bib), regenerate the index and stage it:
   ```sh
   python3 tools/sources_index.py
   ```
4. **Open a Pull Request to `staging`.** Fill out [`.github/pull_request_template.md`](.github/pull_request_template.md), including links to verified sources and your AI usage disclosure.
5. **Automated CI & human review:**
   - **Stage 1 — Manuscript lint (gating):** [`scripts/lint_manuscript.py`](scripts/lint_manuscript.py) checks voice rules, citations, Ramusio flags, and place/person naming.
   - **Stage 2 — Pure-Python tests (gating):** `pytest -m "not toolchain"` validates the registries, citation tools, and release scripts.
   - **Stage 3 — Editorial prose checks (advisory):** Pinned `harper-cli` (`en-GB`) and `vale` generate downloadable grammar and house-style reports for changed Markdown files.
   - **Stage 4 — LaTeX typesetting checks:** When `manuscript/`, `tools/build/`, or `docker/` change, the slim TeX container generates `.tex` and runs `chktex`.
   - **Maintainer review:** A maintainer reviews historical accuracy, source verification, AI disclosure, prose voice, and visual/layout quality before merging into `staging`.
6. **Edition releases (`staging` → `main`).** Releases follow [`editorial/PUBLISHING.md`](editorial/PUBLISHING.md) and [`.github/PULL_REQUEST_TEMPLATE/release.md`](.github/PULL_REQUEST_TEMPLATE/release.md), requiring `book-signoff` approval and deterministic proof verification before publishing to GitHub Releases. See [`research/notes/ci-publishing-postmortem.md`](research/notes/ci-publishing-postmortem.md) for the CI and release architecture notes.
