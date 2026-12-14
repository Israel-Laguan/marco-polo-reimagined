## Summary & Scope

Describe what changed, why, and which volumes, registries, media assets, or tooling files it affects.

- Closes #

## Sources & Verification

Link the relevant primary/scholarly sources, spikes, or proof pages supporting this change.

- [ ] `make lint` passes locally (`52/52` manuscript files)
- [ ] `make test` passes locally (`pytest -m "not toolchain"`)
- [ ] If `manuscript/bibliography.bib` changed, ran `python3 tools/sources_index.py` and staged `research/registry/sources.md`
- [ ] If `manuscript/assets/` changed, updated `manuscript/assets/ATTRIBUTIONS.md` with source and licence details

## AI Usage Disclosure

Check all that apply and name the tool/model below:

- [ ] No AI tools were used in this PR
- [ ] AI used for research leads only — every cited work, DOI/catalogue record, page locator, and quotation was verified by a human against the actual source
- [ ] AI used for prose drafting, copyediting, or code — every modified line was reviewed and edited by a human
- [ ] AI used for visual plates — period references, YAML sidecar, and modern-illustration attribution are included

**Tool / model & scope (if any):**

## Review Notes

Note any advisory `harper-cli`, `vale`, or `chktex` items or open questions for the reviewer.

> **Release PRs (`staging` → `main`):** Use [`.github/PULL_REQUEST_TEMPLATE/release.md`](.github/PULL_REQUEST_TEMPLATE/release.md) and follow [`editorial/PUBLISHING.md`](editorial/PUBLISHING.md).
