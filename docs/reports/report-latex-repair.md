# LaTeX repair report — 01017 Discrete Mathematics exam-prep repo

**Date:** 2026-12-09
**Scope (allowed paths only):** `content/exams/*.json`, `.work/build_workthroughs.py`, `content/workthroughs/*`, `.work/gen_md_twins.py`, `content/exams/*.md`, `.work/briefs/`.
**Untouched (per hard rules):** `src/discrete_tools.py`, `tests/`, `website/`, `scripts/build_site.py`, `.gitignore`, no commits/branches/PRs, no PDFs.

## Summary

Every LaTeX formula in the repaired exam banks now lives inside matched math delimiters (`$...$`, `\(...\)`, `$$...$$`, `\[...\]`) so it renders offline. Bare-LaTeX leaks: **0**. All 240 workthroughs regenerated; all 8 exam `.md` mirrors regenerated.

## T1 — Exam JSON bare-LaTeX repairs (content/exams/*.json)

Six banks repaired: `e19`, `e21`, `e23`, `e24`, `e25`, `sample2011`. Files written with `json.dumps(indent=2, ensure_ascii=False) + "\n"` to preserve original formatting exactly.

### e19
- q17 solution[1]: collapsed the mangled `f(n+1) = \sum ... $\frac{...}$ ...` interleaving into one clean `$...$` span.
- q19 solution[1]: wrapped each `a·b = t ≡ 1` product/congruence in `$...$`.
- q20 solution[1]: wrapped `2 | 4`, `17x ≡ 2 (mod 22)`, `17·13 = 221 ≡ 1`, `x ≡ ...`, and the `34·4`/`34·26` checks in `$...$`.

### e21
- q34–q38 statement: wrapped `f(n) = \sum_{k=0}^{n} (2k + 1) = (n+1)^2` in `$...$` and removed the trailing `\\` line-break artifact.

### e23
- q1–q4 statement: restored the mangled induction-statement text with clean `$f(n) = ...$`, `$f(n) = \frac{n(n+1)(2n+1)}{6}$` spans (kept the per-question fragment selector).
- q25 solution[0]: wrapped `D_6 = 6! \sum ...` in `$...$`.
- q27 options + correct_answer + solution[0]/solution[2]: converted `$\sum...\binom...\ $` interleaving to `$\\sum_{k=1}^{n} \\binom{n}{k}\\, k$` etc. `correct_answer` kept byte-identical to its chosen option (`options[0]`).

### e24
- q20 options + correct_answer + solution[0]/solution[2]: converted the `\binom nk \binom m{m+2-k}` fragments to `$\\sum_{k=2}^{n} \\binom{n}{k}\\binom{m}{m+2-k}$`. `correct_answer` kept byte-identical to `options[1]`.

### e25
- q1: wrapped `-\binom{10}{5}2^5` in parts[*].options[0], parts[*].correct_option, and top-level correct_answer (was the broken `-$\binom{10}{5}$2^5`, now `$-\binom{10}{5}2^5$`). correct_option stays byte-identical to options[0] in every part.
- q1 part options[1]/[2]/[5]/[6]: wrapped the previously-bare distractor math (`\binom{10}{5}2^{15}`, etc.) in `$...$`.
- q14 parts[1].correct_option: wrapped `\binom{99}{49}` → `$\binom{99}{49}$`.

### sample2011
- q2 statement: wrapped `1/(1−4x^2) = \sum_{i=0}^{\infty} a_i x^i` (fixed the `$\infty$` fragment).
- q2 solution[1]/[2]: wrapped the `1/(1−2x) = \sum ...` and `a_i = \frac{1}{2}(...)` fragments.
- q4 solution[0]/[2]: wrapped `r·110 + s·38` and `r·110 + s·38 = 2(...)` fragments.

## T2 — `.work/build_workthroughs.py`

- Normalized all TOPIC_CONFIG formulae (all 13 topics) to plain `$...$` inline-math spans. Mixed/broken delimiters (e.g. `$...\\)`, `\(...\)` inside a `$...$` opener, leading `\\(` with no `$`, `\land` in plain text) were converted to proper `$...$` spans; pure-text formulae with LaTeX commands (`Reflexive \land ...`) wrapped as `\text{...} \land \text{...}`.
- Hardened `answer_for_strategy` to strip a single surrounding `$`/`$$` pair so the bare answer sits inside the strategy's `\( ... \)` span — consistent delimiters, no nested dollars, no bare LaTeX.
- Regenerated all 240 workthroughs (`content/workthroughs/<question-id>.md`); deterministic, byte-identical on re-run. Report at `.work/briefs/report-workthroughs.md`.

## T3 — `.work/gen_md_twins.py`

Regenerated all 8 exam Markdown mirrors (`content/exams/e16.md … sample2011.md`) from the repaired JSON.

## Verification

`.work/verify_math.py` (snapshot re-initialised to the post-repair state):

| Check | Result |
|---|---|
| text fields with bare LaTeX (all fields) | 0 |
| correct_answer fields still leaking | 0 |
| unbalanced `$$` regions | 0 |
| `((...))` placeholder steps | 0 |
| correct_answer violations vs snapshot | 0 |
| question-count violations | 0 |
| fields with odd `$` count | 0 |
| MD mirrors (exams/guides/topics/cheatsheets) | all bare=0, unbalanced=0, placeholders=0 |

Independent throwaway sweep (`.work/sweep_latex.py`, own strip-math regex): **0 bare-LaTeX leaks** across every statement/correct_answer/solution/option/part field; `correct_option` byte-identical to its part option; `correct_answer` byte-identical to its chosen option for the repaired questions.

## Remaining (pre-existing, out of scope)

`verify_math.py` reports **41 solution last-line violations** (e.g. `e16 q7`, `e19 q6`). These are cases where `correct_answer` is not a literal substring of the final solution line (answer embedded in a sentence or a larger math span). They are not bare-LaTeX/delimiter defects, pre-date this repair, and were left untouched per scope. The workthroughs "missing formulae" report lists formulae absent from the topic guides — a pre-existing reporting quirk (the guide parser strips the `$` delimiters), not a render defect.

## Files changed

- `.work/fix_exam_latex.py` (rewritten; targeted JSON repairs)
- `.work/fix_exam_latex_2.py` (e25/sample2011 repairs)
- `content/exams/{e19,e21,e23,e24,e25,sample2011}.json`
- `.work/build_workthroughs.py` (formulae + answer_for_strategy)
- `content/workthroughs/*` (240 files, regenerated)
- `content/exams/{e16,e19,e20,e21,e23,e24,e25,sample2011}.md` (8 mirrors, regenerated)
- `.work/sweep_latex.py` (throwaway verification)
- `.work/briefs/report-latex-repair.md` (this report)
