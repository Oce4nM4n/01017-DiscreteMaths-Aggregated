# Topic math repair — findings report

Repo: `/home/ocean/Documents/DiscreteMaths/DiscreteMaths`
Branch: `main` (working tree only; no commits, no pushes, no branches created)
Date: 2026-12-09

## Scope (per hard rules)
Only these files were touched:
- `content/topics/*.md`
- `content/cheatsheets/*.md`
- `docs/key-points.md`
- `docs/exam-cross-reference.md`
- `.work/staged_congruence_fractions.md` (read only, source of the splice)

Not touched: `scripts/build_site.py`, `src/discrete_tools.py`, `tests/`, `website/`, `content/exams/`, `content/workthroughs/`, `.gitignore`. No PDFs written.

## TASK 1 — broken formula lines fixed

### `content/topics/pigeonhole.md`
**Line 160** (heading "Pigeonhole on functions to a smaller codomain"):
- Before: `$|X|>|Y|$ forces any :X\to Y$ non-injective ...` — the `:X\to Y$` span was missing its opening `$` (and its `f`), and `\to` had been mangled to a literal tab + `o`. `$|X|>|Y|$` used raw cardinality bars.
- After: `$\lvert X\rvert>\lvert Y\rvert$ forces any $f:X\to Y$ non-injective: ... $\lvert X\rvert$ inputs, $\lvert Y\rvert$ outputs.`

**Line 162** (example):
- Before: `1. :\{1,\dots,8\}\to\{1,\dots,5\}$ injective? - No: >5$ forces a collision.` — missing opening `$`/`f`, and `>5$` unclosed.
- After: `1. $f:\{1,\dots,8\}\to\{1,\dots,5\}$ injective? - No: $8>5$ forces a collision.`

**Line 175** (Formula table row):
- Before: `| $|X|>|Y|\Rightarrow f:X\to Y$ not injective | ... |` — raw `|` cardinality bars inside `$...$` in a table cell.
- After: `| $\lvert X\rvert>\lvert Y\rvert\Rightarrow f:X\to Y$ not injective | ... |`

### `docs/key-points.md`
**Line 207** (W13-B4 red flag):
- Before: `- Missing that a multiplicity-2 root appears in both $f$ and $f'.` — the apostrophe terminated the span early (`$f` ... `$f'` unclosed), giving an odd `$` count on the line.
- After: `- Missing that a multiplicity-2 root appears in both $f$ and $f'.$` — apostrophe now inside the span as `$f'$`.

### Cross-file convention (`\lvert`/`\rvert` instead of raw `|` inside math in table rows)
Made `relations.md`, `pigeonhole.md`, `inclusion-exclusion.md` consistent with the convention already used in most of `inclusion-exclusion.md`:
- `content/topics/inclusion-exclusion.md` lines 209–212 (Formula table): `$|A\cup B|=...$`, `$|A\cup B\cup C|=$...`, `$(-1)^{|J|+1}$`, `$|A_i|...$` → `\lvert`/`\rvert` throughout (the `\left|`/`\right|` sizing bars on line 211 were kept; only the raw cardinality `|J|` was converted).
- `content/topics/relations.md` line 173: `$2^{|A|^2}$` and `$|A|$-element set` → `2^{\lvert A\rvert^2}` and `$\lvert A\rvert$-element set`.

## TASK 2 — staged congruence content spliced in

Source: `.work/staged_congruence_fractions.md` (read only; not modified).

**`content/cheatsheets/congruences.md`** — appended the full staged section "## Manipulating $\frac{a}{b}$ and $ab \equiv cd$ modulo $m$" (fraction identity, two directions of cross-multiplication, cancellation rules, cancelling cheat table, inverse-not-reciprocal, reducing before computing, self-check, exam traps), inserted after the "## Identities & manipulation techniques" material and immediately before "## Common exam traps". Heading is unique (no slug collision).

**`content/topics/congruences.md`** — added a new condensed section "## Fractions and cross-multiplication modulo m" (fraction identity, the two cross-multiplication directions with legal conditions, cancellation rules, exam traps) placed after "More congruence facts" and before "## Formulas". Heading is unique (no slug collision).

All added formulas use matched `$...$`/`$$...$$` delimiters and `\lvert`/`\rvert` rather than raw `|` inside math.

## Verification

### Custom math audit (throwaway script, deleted after use)
For every `.md` in `content/topics/`, `content/cheatsheets/`, `docs/key-points.md`, `docs/exam-cross-reference.md`: stripped all matched math spans (`$...$`, `$$...$$`, `\(...\)`, `\[...\]`) and asserted the remainder contains no `$` and none of `\sum \frac \binom \land \lor \le \ge \rightarrow \odot \forall \exists \cdot \mid \subseteq \cup \cap \setminus \emptyset \mathbb \Rightarrow \iff \lvert \rvert \lceil \rceil`.
- Before fixes: 2 offenders (`pigeonhole.md:160`, `key-points.md:207`), plus 6 table rows with raw `|` inside math.
- After fixes: **0 offenders**.

### `.venv/bin/python .work/verify_cheatsheets.py`
**PASS** — all 14 cheatsheets OK (including the modified `congruences.md`), 0 warnings.

### `.venv/bin/python .work/verify_key_points.py`
**ALL CHECKS: PASS** — 240/240 qids mapped, paper counts OK, topic frequencies OK, no control chars, all xref bullets defined in key-points.

### `.venv/bin/python scripts/build_site.py`
**Build succeeds** — "Built 8 exam pages, 14 topic guides, 240 questions, and 522 search records. Site validation passed."
- Remaining LaTeX warnings: **256**, all exclusively from `website/pages/exam-*.html` and `website/pages/workthrough-*.html` (owned by other agents).
- **Zero warnings from any topic guide, cheatsheet, `docs/key-points.md`, or `docs/exam-cross-reference.md`** — the target files are clean.

## Anything not fixed and why
Nothing. All identified defects in the permitted files are resolved, and the build is clean for the owned file set. The remaining 256 build warnings belong to exam/workthrough pages and are explicitly outside this task's scope (other agents own them).
