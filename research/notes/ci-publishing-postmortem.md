# CI / Publishing Postmortem — *The Book of the Million*

Record of problems, quirks, and fixes encountered while standing up the
five-stage publishing pipeline (content → code → editorial → LaTeX → sign-off
→ release) and publishing `v1.0.0-rc.2`. Written so we don't repeat them.

## Release actually shipped

- Tag: `v1.0.0-rc.2` (prerelease)
- URL: https://github.com/Israel-Laguan/marco-polo-reimagined/releases/tag/v1.0.0-rc.2
- Assets: 3 PDFs, 3 TXTs, LaTeX zip, `SHA256SUMS`
- Published manually (see §6) after the CI publish job repeatedly failed on an
  artifact digest mismatch.

## 1. Sign-off gate: proof identifier mismatch

**Symptom:** `ValueError: Add the completed owner checklist for this proof, then
approve book-signoff` even though the owner approved the `book-signoff`
environment.

**Cause:** The owner's checklist comment carried `Proof: <run>.<attempt> <head>`,
but the code compared the **attempt** exactly. Re-running jobs increments the
attempt, so a comment saying `...826.3` could never match a proof recorded as
attempt `2`. Re-running also changed the head SHA (because a merge advanced
staging), invalidating run+head together.

**Fixes:**
- `tools/edition.py`: match the comment on **run id + head SHA only**; the
  attempt in the comment is informational (`PROOF_LINE = re.compile(r"Proof: (\d+)\.\d+ (\S+)")`).
- Later, made the comment **optional** entirely: an approved `book-signoff`
  review alone gates; a matching comment is still validated when present, but
  stale/missing comments no longer block. This removed the repeated
  "post the proof line each run" friction.

**Lesson:** Never bind a human approval gate to a value that changes on every
re-run (attempt number). Bind to stable identity (run id + head SHA) and prefer
the platform's own approval (environment review) as the gate.

## 2. ghcr image name must be lowercase

**Symptom:** `failed to configure registry cache exporter: invalid reference
format: repository name (Israel-Laguan/marco-polo-tex) must be lowercase`.

**Cause:** The GitHub owner `Israel-Laguan` contains an uppercase `L`; ghcr
requires lowercase repository names.

**Fix:** Lowercase the owner before building tag/cache refs:
`echo "owner=$(echo '${{ github.repository_owner }}' | tr '[:upper:]' '[:lower:]')"`.

**Lesson:** Always lowercase `github.repository_owner` when constructing ghcr
references. Applies to both `ci.yml` and `docker-tex-image.yml`.

## 3. Shallow checkout missing the PR head

**Symptom:** `fatal: bad object <sha>` from `git show -s --format=%ct <head>`
in `github_release.py prepare`.

**Cause:** The sign-off job checked out with the default `fetch-depth: 1`,
which only fetches the merge commit; the PR head commit is absent.

**Fix:** `fetch-depth: 2` on the sign-off checkout (matching the other jobs).

**Lesson:** Any job that resolves `pr["head"]["sha"]` via git needs at least
depth 2. Prefer `fetch-depth: 0` when in doubt.

## 4. Version guard blocked retries

**Symptom:** `ValueError: Bump the edition version before opening a release PR`
on a staging→main PR even though the previous publish failed and the version
was never actually released.

**Cause:** The guard compared `version_key(version) <= version_key(main's version)`.
After a failed publish, main already contained the new version, so a retry was
treated as "not newer".

**Fix:** Allow retrying the same version when it has no release/tag yet:
only require a bump when the version is strictly older than main's, or when
`v<version>` already has a release/tag. A genuinely published version still
requires a bump.

**Lesson:** Distinguish "version already published" from "version present on
main but never published". Retry paths need the former, not the latter.

## 5. Approved proof lacked `volumes` → publish `KeyError`

**Symptom:** Publish failed with `KeyError: 'volumes'` in
`build_edition.py` release mode (`result[key] != proof["volumes"][name][key]`).

**Cause:** `approved.json` was created during sign-off (before the full build),
so it was a copy of `proof.json` *without* volumes. The release rebuild compares
against `proof["volumes"]`.

**Fixes (belt and braces):**
- `ci.yml` build job: regenerate `approved.json` from `proof.json` **after**
  `summarize` (which merges volumes), instead of reusing the sign-off copy.
- `github_release.select_approval`: recover `volumes` from the sibling
  `proof.json` when `approved.json` lacks them (handles artifacts built before
  the fix).
- `build_edition` release mode: fall back to sibling `proof.json` /
  `proof-files.json` when `approved.json` has no volumes.

**Lesson:** An artifact that is "approved" must carry the same payload the
verifier expects (volumes/hashes), not just identity metadata. Generate the
final approved artifact *after* the build that produces those metrics.

## 6. Artifact digest mismatch on large downloads

**Symptom:** `actions/download-artifact` failed with `digest-mismatch: error`
on the 443 MB `book-release-*` artifact, repeatedly.

**Cause:** Transient GitHub artifact-storage issue on large artifacts (not
code-related).

**Workaround:** Downloaded the artifact locally with `gh run download` and ran
`tools/ci/github_release.py publish` manually. The release was created
successfully.

**Lesson:** Large artifacts are flaky. Consider splitting or reducing artifact
size, or publishing directly from the build job. Re-running the whole workflow
(refreshing the artifact) did not help here; manual download did.

## 7. Manual publish needed `GITHUB_EVENT_PATH`

**Symptom:** Running `github_release.py publish` locally failed with
`KeyError: 'GITHUB_EVENT_PATH'`.

**Cause:** `main()` reads the event file unconditionally, even for `publish`,
which doesn't need it.

**Workaround:** Set `GITHUB_EVENT_PATH` to a dummy JSON file.

**Lesson:** Either guard the event read behind the steps that need it, or
document the env var requirement. Minor; left as-is.

## 8. "Why rebuild if the PDF already exists?"

The publish step rebuilds from the merge commit and compares pages/hashes against
the approved proof. This guarantees the published files are byte-identical to what
was approved and catches drift between the approved proof and the published
artifact. The approved proof already contains the PDFs/TXTs; publish re-verifies
and packages them. Rebuild cost is the price of reproducibility.

## 9. Toolchain tests in a pure-Python job

**Symptom:** `test_abbreviations_build.py` and `test_preview_citations.py`
failed in the fast `code` stage because they invoke `pandoc`/`latexmk` with no
skip guard.

**Fix:** Mark them `@pytest.mark.toolchain` (via `pytestmark`) and run
`pytest -m "not toolchain"` in the fast stage; the heavy stage runs
`pytest -m toolchain`. `pyproject.toml` declares the marker.

**Lesson:** Tag tests by their runtime dependency so a lightweight stage can skip
them instead of failing.

## 10. Paths filter + required checks

**Symptom:** A pure `paths:` trigger can leave a required check unreported for
PRs that touch neither path, blocking them.

**Fix:** Include `.github/**` in the paths so workflow/CI edits still trigger,
and document that the required check name must be updated in both rulesets when
renaming jobs (e.g. `Manuscript checks and proof` → `LaTeX checks`).

**Lesson:** When renaming a required check, update the rulesets in the same PR.

## 11. Monolithic Docker image was the bottleneck

The original image bundled TeX Live + fonts + pandoc + poppler + chktex +
LanguageTool (Java, ~1–4 GB RAM, ~16 GB n-grams). Split into:
- A slim, Java-free TeX image (`docker/Dockerfile.tex`) published to ghcr with
  `type=registry,compression=zstd,mode=max` (bypasses the 10 GB Actions cache
  quota and branch isolation).
- Native `ubuntu-latest` stages for content/code/editorial using `uv` + `pytest`.
- LanguageTool demoted to an optional manual/release audit (cached ZIP only, no
  n-grams in Actions cache).

**Lesson:** Keep the heavy image for what actually needs it (LaTeX); run
everything else natively with a package cache.

## 12. `approved()` test expectations after making the comment optional

When the comment became optional, tests asserting "wrong run/head → False"
became "True" (comment ignored, approval gates). Updated those assertions and
added a no-comment case. The unchecked-item case still returns False because a
matching comment is validated when present.

## Quick checklist for the next release

1. Bump `manuscript/edition.json` version (or rely on the retry guard if the
   previous attempt never published).
2. Merge staging → main PR; approve `book-signoff` (no comment needed).
3. Let the post-sign-off build produce the approved proof.
4. Merge → publish creates the release. If `digest-mismatch` hits, download the
   artifact locally and run `github_release.py publish` with
   `GITHUB_EVENT_PATH` set.
5. Verify with `gh release view <tag>`.
