"""Acceptance lint for the manuscript.

usage: python3 tools/lint.py [files...] [-v] [--json | --md]

editorial/rules.yaml chooses the checks and holds the word lists and limits. A check that only one book
needs goes in tools/local/lint_rules.py, as a function c_<name>(doc, ctx).

With no files, lints the manuscript (vol-*/*.md except the volume READMEs).
Errors are mechanical rule breaks and decide pass/fail; warnings are heuristics
for the human voice read. Exit status 1 when any file has an error.
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import base_text  # noqa: E402
import characters  # noqa: E402
import cite_rules  # noqa: E402
import gazetteer  # noqa: E402
from paths import MANUSCRIPT as BOOK  # noqa: E402
from rules import RULES  # noqa: E402

LOCAL = Path(__file__).resolve().parent / "local"

# ---------------------------------------------------------------- parsing

def kind_of(rel):
    p = Path(rel)
    name = p.name
    if name == "README.md":
        return None
    if name.startswith(("front-", "back-")):
        return "frontback"
    return "essay" if any(e in name for e in RULES.get("essays", [])) else "narrative"


class Doc:
    def __init__(self, path, text=None):
        self.path = Path(path)
        self.rel = str(self.path.resolve().relative_to(BOOK)) if text is None else str(path)
        self.kind = kind_of(self.rel)
        self.text = self.path.read_text(encoding="utf-8") if text is None else text
        self.lines = self.text.split("\n")
        end = next((i for i, l in enumerate(self.lines) if l.startswith("## Notes")), len(self.lines))
        self.epigraph = []
        self.paras = []
        reference_end = -1
        for i, l in enumerate(self.lines[:end]):
            if i <= reference_end:
                continue
            fence = re.fullmatch(r"(:{3,}) (glossary|parallel-text)", l)
            if fence:
                reference_end = next((j for j in range(i + 1, end)
                                      if self.lines[j].strip() == fence[1]), -1)
                if reference_end != -1:
                    continue
            if l.startswith(">"):
                self.epigraph.append((i + 1, l.lstrip("> ")))
            s = l.strip()
            if not s or s.startswith(("#", ">", "**[", "---", "|", "!")):
                continue
            self.paras.append((i + 1, re.sub(r"^(- |\d+\. )", "", s)))
        self.notes = {}
        for i, l in enumerate(self.lines[end:], start=end):
            m = re.match(r"^\[(\d+)\]\s*(.*)", l)
            if m:
                self.notes.setdefault(int(m.group(1)), []).append((i + 1, m.group(2)))


def strip_quotes(t):
    t = re.sub(r"^\*[^*].*\*(\s*\[\d+\])?$", " ", t)
    return re.sub(r"\*?“[^”]*”\*?|\*?\"[^\"]*\"\*?", " ", t)


def marked_quotes(p, block=True):
    """Marked quotations in a paragraph: *“…”* spans, or (block=True) the whole paragraph in italics."""
    m = re.match(r"^\*([^*].*[^*])\*(\s*\[\d+\])?$", p)
    if m and block and not p.startswith("*Caption"):
        return [m.group(1).strip("“”\"")]
    return re.findall(r"\*[“\"]([^”\"]+)[”\"]\*", p)


def nwords(t):
    return len(re.findall(r"[\w’'-]+", t))


def sentences(t):
    return [s for s in re.split(r"(?<=[.!?])[”’\")\]]*\s+(?=[A-Z“\"(*—])", t) if nwords(s)]


# ---------------------------------------------------------------- checks
# Each check takes (doc, ctx) and yields (severity, line, message); ctx collects metrics.

def c_verbatim(doc, ctx):
    rule = RULES["base_text"]
    w, worst = [], []
    for ln, p in doc.epigraph + doc.paras:
        pw = base_text.norm(p)
        cov = base_text.coverage(pw, rule["ngram"])
        w += cov
        if len(pw) >= 60 and sum(cov) / len(pw) >= 0.7:
            worst.append(f"L{ln} {100 * sum(cov) // len(pw)}%")
    pct = round(100 * sum(w) / max(1, len(w)))
    ctx["verbatim"] = pct
    if pct > rule["verbatim_pct"]:
        yield "error", None, f"verbatim {rule['name']} {pct}% (> {rule['verbatim_pct']}%); worst: {', '.join(worst[:5]) or '—'}"


def _per_line(doc, patterns):
    for ln, p in doc.paras:
        t = strip_quotes(p)
        for pattern in patterns:
            for m in re.finditer(pattern, t):
                yield ln, m.group(0)


def banned(rule):
    """The check for one entry under `banned` in rules.yaml."""
    def check(doc, ctx):
        for ln, m in _per_line(doc, rule["patterns"]):
            yield "error", ln, rule["message"].format(m)
    return check


def c_budgets(doc, ctx):
    for rule in RULES.get("budgets", []):
        hits = [ln for ln, _ in _per_line(doc, rule["patterns"])]
        if len(hits) > rule["limit"]:
            yield "error", hits[0], rule["message"].format(
                n=len(hits), limit=rule["limit"], lines=", ".join(f"L{ln}" for ln in hits))
    rule = RULES.get("attribution")
    if not rule:
        return
    says = (r"\b(?:" + "|".join(rule["subjects"]) + r")\s+(?:also\s+|then\s+|only\s+|simply\s+)?(?:"
            + "|".join(rule["verbs"]) + r")\b(?!\s+nothing)")
    verbs = {}
    for ln, m in _per_line(doc, [says]):
        verbs.setdefault(m.split()[-1], []).append(ln)
    for v, lns in sorted(verbs.items()):
        if len(lns) > rule["limit"]:
            yield "error", lns[0], f"attribution verb “{v}” ×{len(lns)} (> {rule['limit']})"


def c_asides(doc, ctx):
    rule = RULES["asides"]
    asides = [(i, ln, p) for i, (ln, p) in enumerate(doc.paras) if p.startswith("—")]
    ctx["asides"] = len(asides)
    if len(asides) > rule["per_chapter"]:
        yield "error", asides[0][1], f"{len(asides)} asides (> {rule['per_chapter']})"
    for i, ln, p in asides:
        n = nwords(re.sub(r"\[\d+\]", "", p))
        if n > rule["words"]:
            yield "error", ln, f"aside {n} words (> {rule['words']})"
        last = (sentences(p) or [p])[-1]
        if re.search(rule["exit"], strip_quotes(last)):
            yield "error", ln, "aside ends in an exit formula"
        if i + 1 < len(doc.paras) and re.match(rule["exit"], doc.paras[i + 1][1]):
            yield "error", doc.paras[i + 1][0], "paragraph after an aside announces the return"


def c_quotes(doc, ctx):
    rule = RULES["quotes"]
    total = 0
    for ln, p in doc.paras:
        qs = marked_quotes(p)
        total += len(qs)
        if len(qs) > rule["per_paragraph"]:
            yield "error", ln, f"{len(qs)} marked quotations in one paragraph (> {rule['per_paragraph']})"
        for q in qs:
            if nwords(q) > rule["words"]:
                yield "error", ln, f"marked quotation {nwords(q)} words (> {rule['words']}): “{q[:40]}…”"
    ctx["quotes"] = total
    if total > rule["per_chapter"]:
        yield "error", None, f"{total} marked quotations (> {rule['per_chapter']})"


def c_quote_verify(doc, ctx):
    body_sev = "error" if doc.kind == "narrative" else "warning"
    items = [(ln, q, "error", "epigraph") for ln, l in doc.epigraph for q in re.findall(r"[“\"]([^”\"]+)[”\"]", l)]
    items += [(ln, q, body_sev, "quotation") for ln, p in doc.paras
              for q in marked_quotes(p, block=doc.kind != "frontback")]
    for ln, q, sev, what in items:
        verdict, missing, cov = base_text.find_quote(q)
        if verdict == "missing":
            line = doc.lines[ln - 1] + (doc.lines[ln] if ln < len(doc.lines) else "")
            if "(adapted)" in line:
                continue
            kind = "invented?" if cov < 0.5 else "misquoted"
            yield sev, ln, f"{what} not found in refs/ ({kind}, {cov:.0%} of 5-grams match): “{missing[0][:50]}”"


def c_recaps(doc, ctx):
    if doc.paras and re.search(RULES["recaps"]["open"], doc.paras[0][1]):
        yield "error", doc.paras[0][0], "opening recap"
    for ln, p in doc.paras[-2:]:
        if re.search(RULES["recaps"]["close"], p):
            yield "error", ln, f"closing recap ({nwords(p)} words)"
    for ln, p in doc.paras[1:-1]:
        if re.match(r"(So|Thus)[ ,]", p):
            yield "warning", ln, "“So/Thus …” restatement paragraph?"


def c_openers(doc, ctx):
    prev = None
    for ln, p in doc.paras:
        two = " ".join(p.split()[:2]).lower()
        if two == prev and not p.startswith("—"):
            yield "warning", ln, f"consecutive paragraphs open with “{two}”"
        prev = two


def c_length(doc, ctx):
    words = sum(nwords(re.sub(r"\[\d+\]", "", p)) for _, p in doc.paras)
    ctx["words"] = words
    lo, hi = RULES["length"][doc.kind]
    if not words and lo:
        yield RULES["length"].get("unwritten", "error"), None, "not written yet"
    elif not lo <= words <= hi:
        yield "error", None, f"narrative {words} words (outside {lo}–{hi})"


def c_sentence(doc, ctx):
    ss = [s for _, p in doc.paras for s in sentences(p)]
    avg = sum(map(nwords, ss)) / max(1, len(ss))
    ctx["avg_sentence"] = round(avg, 1)
    if avg > RULES["sentence_words"]:
        yield "warning", None, f"average sentence {avg:.1f} words (> {RULES['sentence_words']})"


def c_scaffolding(doc, ctx):
    for i, l in enumerate(doc.lines):
        for pattern in RULES["scaffolding"]:
            for m in re.finditer(pattern, l):
                yield "error", i + 1, f"scaffolding: “{m.group(0)[:40]}”"


def c_captions(doc, ctx):
    """The caption goes in the image brackets (markdown-conventions.md), not a *Caption:* paragraph."""
    prev = ""
    for i, l in enumerate(doc.lines):
        if l.startswith("*Caption:*") and prev.startswith("!["):
            yield "error", i + 1, "caption goes in the image brackets, not a *Caption:* paragraph"
        prev = l.strip() or prev


def c_headings(doc, ctx):
    """The first two headings are `# Chapter …` / `# Front Matter …` / `# Back Matter …` + `## Title`."""
    hs = [(i + 1, l) for i, l in enumerate(doc.lines) if l.startswith("#")][:2]
    if not (len(hs) == 2 and re.match(r"# (Chapter|Front Matter|Back Matter) \S", hs[0][1])
            and re.match(r"## \S", hs[1][1])):
        yield "warning", hs[0][0] if hs else None, "first two headings should be `# Chapter|Front Matter|Back Matter …` + `## Title`"


def c_citations(doc, ctx):
    body = [int(x) for _, p in doc.epigraph + doc.paras for x in re.findall(r"\[(\d+)\]", p)]
    notes = sorted(doc.notes)
    if body != list(range(1, len(body) + 1)):
        yield "error", None, f"body citations not sequential 1..n: {body[:12]}{'…' if len(body) > 12 else ''}"
    for n in sorted(set(body) - set(notes)):
        yield "error", None, f"citation [{n}] has no Note"
    for n in sorted(set(notes) - set(body)):
        yield "error", doc.notes[n][0][0], f"Note [{n}] is never cited"
    for n, entries in doc.notes.items():
        if len(entries) > 1:
            yield "error", entries[1][0], f"Note [{n}] appears {len(entries)} times"
        text = re.sub(f"[✓~✗◇?/{RULES['notes'].get('retired_markers', '')}]", " ", entries[0][1])
        if nwords(text) < RULES["notes"]["stub_words"]:
            yield "warning", entries[0][0], f"stub Note [{n}] ({nwords(text)} words)"


LEAD = re.compile(r"[✓~✗◇?](\s*/\s*[✓~✗◇?])?\s")


def c_markers(doc, ctx):
    retired = RULES["notes"].get("retired_label")
    for n, entries in doc.notes.items():
        for ln, t in entries:
            bad = [ch for ch in RULES["notes"].get("retired_markers", "") if ch in t]
            if bad:
                yield "error", ln, f"Note [{n}] uses retired marker {''.join(bad)}"
            lead = LEAD.match(t)
            if not lead:
                yield "error", ln, f"Note [{n}] does not open with a marker (✓ ~ ✗ ◇ ? or a “core / detail” pair)"
            elif t[lead.end():].lstrip().startswith(("**", "__")):
                yield "error", ln, f"Note [{n}] starts with a bold label after its marker"
            if retired and re.search(retired["pattern"], t):
                yield "error", ln, f"Note [{n}] {retired['message']}"


def c_tags(doc, ctx):
    """Chapters in the tagged folders carry exactly one tag line; nothing else carries one."""
    rule = RULES["tags"]
    head = next((i for i, l in enumerate(doc.lines) if l.startswith("---")), len(doc.lines))
    tags = [(i + 1, l.strip()) for i, l in enumerate(doc.lines[:head]) if l.startswith("**[")]
    if doc.kind == "frontback" or not doc.rel.startswith(tuple(rule["folders"])):
        for ln, l in tags:
            yield "error", ln, f"tag line {l} not allowed here ({rule['where']})"
        return
    if len(tags) != 1:
        allowed = " ".join(f"[{t}]" for t in rule["allowed"])
        yield "error", None, f"expected exactly one tag line ({allowed}), found {len(tags)}"
        return
    ln, l = tags[0]
    allowed = [f"**[{t}]**" for t in rule["allowed"]]
    if l not in allowed:
        yield "error", ln, f"tag line {l} is not one of {' '.join(allowed)}"


def c_names(doc, ctx):
    names = ctx["gazetteer"]
    seen = set()
    for ln, p in doc.paras:
        for w in re.findall(r"\b[A-Z][a-z]{4,}\b", strip_quotes(p)):
            if w in names or w in RULES["names"]["not_places"] or w in seen:
                continue
            close = difflib.get_close_matches(w, names, n=1, cutoff=0.86)
            if close and not (w.startswith(close[0]) or close[0].startswith(w)):
                seen.add(w)
                yield "warning", ln, f"“{w}” is close to gazetteer name “{close[0]}” (variant spelling?)"


def c_name_policy(doc, ctx):
    """Places and people: book form throughout; a modern/alternate form only as a gloss
    beside it, and the first mention of each book form per chapter carries a gloss."""
    if doc.kind != "narrative" or not gazetteer.in_rule_scope(doc.rel):
        return
    reported = set()
    paragraphs = [(ln, strip_quotes(p)) for ln, p in doc.paras]
    for ln, t in paragraphs:
        for alias, book in gazetteer.bare_variants(t, doc.rel):
            if (alias, ln) not in reported:
                reported.add((alias, ln))
                yield "error", ln, f"“{alias}” used bare; the book form is “{book}” (gloss it beside the book form, once)"
    for ln, row in gazetteer.missing_glosses(ctx["gaz_rows"], doc.rel, paragraphs):
        yield "error", ln, f"first mention of “{row['book_name']}” has no modern gloss ({row['modern_name'].split(',')[0]})"
    # The same policy for people (research/registry/characters.yaml).
    for ln, t in paragraphs:
        for alias, book in characters.bare_variants(t, doc.rel):
            if (alias, ln) not in reported:
                reported.add((alias, ln))
                yield "error", ln, f"“{alias}” used bare; the book form for this person is “{book}”"
    for ln, person in characters.missing_glosses(doc.rel, paragraphs):
        yield "error", ln, f"first mention of “{person['book_name']}” has no gloss ({person['gloss']})"


CHECKS = {name: banned(rule) for name, rule in RULES.get("banned", {}).items()}
_modules = [sys.modules[__name__], cite_rules]
if (LOCAL / "lint_rules.py").exists():
    sys.path.append(str(LOCAL))
    import lint_rules  # noqa: E402
    _modules.append(lint_rules)
for _module in _modules:
    CHECKS.update({name[2:]: check for name, check in vars(_module).items() if name.startswith("c_")})

PROFILES = RULES["checks"]
ALL = list(dict.fromkeys(name for names in PROFILES.values() for name in names))
if unknown := set(ALL) - set(CHECKS):
    sys.exit(f"editorial/rules.yaml lists unknown checks: {', '.join(sorted(unknown))}")


def lint(doc, ctx):
    issues = []
    for name in PROFILES[doc.kind]:
        for sev, ln, msg in CHECKS[name](doc, ctx):
            issues.append({"check": name, "severity": sev, "line": ln, "message": msg})
    return issues


# ---------------------------------------------------------------- output

def load_gazetteer():
    return sorted({w for r in gazetteer.load() for col in ("book_name", "aliases", "modern_name") for w in re.findall(r"[A-Z][a-z]{4,}", r[col])})


def default_files():
    return sorted(p for p in BOOK.glob("vol-*/*.md") if kind_of(p.name))


def run(paths):
    gaz = load_gazetteer()
    gaz_rows = gazetteer.load()
    results = []
    for path in paths:
        doc = Doc(path)
        if not doc.kind:
            continue
        ctx = {"gazetteer": gaz, "gaz_rows": gaz_rows}
        issues = lint(doc, ctx)
        metrics = {k: v for k, v in ctx.items() if k not in ("gazetteer", "gaz_rows")}
        results.append({"file": doc.rel, "kind": doc.kind, "metrics": metrics, "issues": issues,
                        "errors": sum(i["severity"] == "error" for i in issues),
                        "warnings": sum(i["severity"] == "warning" for i in issues)})
    return results


def summary(results):
    checks = {}
    for r in results:
        for sev in ("error", "warning"):
            for c in {i["check"] for i in r["issues"] if i["severity"] == sev}:
                checks.setdefault(c, {"error": 0, "warning": 0})[sev] += 1
    return {"files": len(results), "passing": sum(r["errors"] == 0 for r in results), "checks": checks}


def fmt_metrics(m):
    order = [("words", "{:,} w"), ("verbatim", "{}% verbatim"), ("quotes", "{} quotes"),
             ("asides", "{} asides")]
    return " · ".join(f.format(m[k]) for k, f in order if k in m)


def print_text(results, verbose):
    for r in results:
        status = "PASS" if not r["errors"] else "FAIL"
        print(f"{status}  {r['file']:44} E{r['errors']:<3} W{r['warnings']:<3} {fmt_metrics(r['metrics'])}")
        if verbose:
            for i in r["issues"]:
                where = f"L{i['line']}" if i["line"] else "—"
                print(f"      {i['severity']:7} {where:>5}  {i['check']:13} {i['message']}")
    s = summary(results)
    print(f"\n{s['passing']}/{s['files']} files pass.  Files failing per check (errors / warnings):")
    for c in ALL:
        if c in s["checks"]:
            print(f"  {c:14} {s['checks'][c]['error']:3} / {s['checks'][c]['warning']}")


def print_md(results):
    s = summary(results)
    print(f"# Lint baseline\n\n`python3 tools/lint.py --md` · {s['passing']}/{s['files']} files pass. "
          "Errors decide pass/fail; warnings are prompts for the human read.\n")
    print("## Summary by check\n\n| Check | Files with errors | Files with warnings |\n|---|---|---|")
    for c in ALL:
        if c in s["checks"]:
            print(f"| {c} | {s['checks'][c]['error']} | {s['checks'][c]['warning']} |")
    print("\n## Per file\n\n| File | Kind | Errors | Warnings | Words | Verbatim | Quotes | Asides | Failing checks |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in results:
        m = r["metrics"]
        failing = sorted({i["check"] for i in r["issues"] if i["severity"] == "error"})
        print(f"| {r['file']} | {r['kind']} | {r['errors']} | {r['warnings']} | {m.get('words', '')} | "
              f"{m.get('verbatim', 0)}% | {m.get('quotes', '')} | {m.get('asides', '')} | "
              f"{', '.join(failing) or '—'} |")
    print("\n## Issues\n")
    for r in results:
        if not r["issues"]:
            continue
        print(f"### {r['file']}\n")
        for i in r["issues"]:
            where = f"L{i['line']}" if i["line"] else "—"
            print(f"- **{i['severity']}** {where} `{i['check']}` {i['message']}")
        print()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("-v", "--verbose", action="store_true", help="list every issue")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--md", action="store_true", help="Markdown report (baseline format)")
    a = ap.parse_args()
    paths = [Path(f) for f in a.files] or default_files()
    results = run(paths)
    if a.json:
        print(json.dumps({"summary": summary(results), "files": results}, indent=1, ensure_ascii=False))
    elif a.md:
        print_md(results)
    else:
        print_text(results, a.verbose)
    return 1 if any(r["errors"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
