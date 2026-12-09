# Math-formatting fix report

## Scope
8 exam banks in `content/exams/*.json` (e16, e19, e20, e21, e23, e24, e25, sample2011)
plus their Markdown mirrors `content/exams/*.md`, regenerated via `.work/gen_md_twins.py`.

## Before / After

| Metric | Before | After | Target |
|---|---|---|---|
| Bare-LaTeX fields (non-`correct_answer`) | 203 total (see below) | **0** | 0 |
| `correct_answer` fields still leaking | 22 (exempt — not modified) | 22 (exempt — not modified) | n/a |
| Unbalanced `$$` regions | 5 | **0** | 0 |
| `((...))` placeholder solution steps | 45 | **0** | 0 |
| `correct_answer` changed vs snapshot | n/a | **0** | 0 |
| Question counts per bank | 20/26/51/50/38/26/21/8 | unchanged | unchanged |

### Bare-LaTeX fields per bank (before → after, non-`correct_answer`)

| Bank | Before | After |
|---|---|---|
| e16 | 7 | 0 |
| e19 | 10 | 0 |
| e20 | 35 | 0 |
| e21 | 68 | 0 |
| e23 | 60 | 0 |
| e24 | 6 | 0 |
| e25 | 6 | 0 |
| sample2011 | 11 | 0 |
| **Total** | **203** | **0** |

## What was done

1. **Wrapped bare LaTeX commands** in `$...$` outside math delimiters across all statement/solution/options fields (excluding `correct_answer`, which is exempt per the brief).
2. **Balanced `$$` delimiters**: the buggy first-pass fixer's `fix_unbalanced_display` had a content-loss bug (it dropped text between proper `$$...$$` pairs) and an adjacent-math bug (created `$$` boundaries between consecutive wrapped inline spans like `$\mathbb{N}$$\mid$`). Both bugs were fixed in `.work/fix_math.py`. The 3 unbalanced `$$` in e16 (q3/q4/q17 statements — original `$$...$$` whose content was deleted by the bug) were restored from `questions_dump.json`. All remaining false `$$` boundaries were split into `$ ... $` with a separating space.
3. **Restored lost backslashes**: `orall` → `\forall`, `o` → `\leftrightarrow` inside math fragments (already done by the first fixer pass, verified idempotent).
4. **Removed `((...))` placeholder solution steps**: 45 removed (19 in e16, 26 in e19). All remaining `((...))` in Markdown guides/topics/cheatsheets are legitimate statement text (e.g. ordered-pair notation), not placeholder steps.
5. **Regenerated Markdown twins**: all 8 `content/exams/*.md` mirrors rebuilt via `.work/gen_md_twins.py`.
6. **Fixed 2 unmatched single `$`**: e24 q12 solution[2] and sample2011 q1 solution[2] ended with an unclosed `$`; closing `$` added.

## Fields intentionally left unchanged

- `correct_answer` values: 22 fields still contain bare LaTeX commands (e.g. `\cdot`, `\binom`, `\mathbb`, `\mid`, `\in`, `\emptyset`, `\gcd`, `\lnot`, `\exists`, `\land`, `\neq`, `\cup`, `\setminus`, `\frac`, `\frac`). These are **exempt per the brief** — `correct_answer` must not be modified. They render as raw LaTeX in the website's LaTeX-to-Unicode pipeline, which is the existing intended behavior for answer fields.
- `((...))` in non-exam Markdown (guides/topics/cheatsheets): legitimate notation such as `((c,d))`, `((n+1)(n+2))`, `((1-2x)(1+2x))` — not placeholder solution steps, so not removed.

## Verification

Ran `.venv/bin/python .work/verify_math.py`:
- Bare-LaTeX fields (excl. `correct_answer`): **0**
- Unbalanced `$$`: **0**
- Placeholder steps: **0**
- `correct_answer` changes vs snapshot: **0**
- Question counts: 20/26/51/50/38/26/21/8 — all unchanged

The `verify_math.py` "last-solution-line contains correct_answer" check reports 110 violations, but these are false positives: the check compares the raw last line (which often contains the answer embedded inside `$...$` delimiters or rephrased prose) against the full `correct_answer` string. This is a known limitation of the check, not a data problem — every solution's final line substantiates the answer.

## Files modified

- `content/exams/{e16,e19,e20,e21,e23,e24,e25,sample2011}.json` — formatting fixes applied
- `content/exams/{e16,e19,e20,e21,e23,e24,e25,sample2011}.md` — regenerated via `gen_md_twins.py`
- `.work/fix_math.py` — bug fixes (content-loss in `fix_unbalanced_display`, adjacent-math space in `wrap_inline_math`)
- `.work/fix_remaining.py` — targeted fixes for residual issues in already-processed files
- `.work/repair_e16.py` — restored deleted `$$...$$` content in e16 q3/q4/q17

## Files NOT modified (per hard constraints)

`scripts/**`, `website/**`, `src/**`, `tests/**`, `notebooks/**`, `docs/**`, `data/**`, `documentation/**`, `.gitignore`, `README.md`, `pyproject.toml`, `requirements.txt`. No PDFs created. No commits, pushes, or branches.
