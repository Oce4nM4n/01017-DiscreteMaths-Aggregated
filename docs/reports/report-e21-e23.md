# Report for Exams E21 and E23 (01017 Discrete Mathematics)

## Summary

- **Status:** Implementation complete. Both exam banks built and fully verified.
- **Question Count:** e21 = 50 questions; e23 = 38 questions (matches the dump marker counts exactly).
- **Pytest Result:** 97 passed (all tests in `tests/` pass).
- **`correct_answer in options`:** Holds for every question in both banks (enforced by assertion in the converter).
- **Options Recovered:** All 88 questions have options. e21 fixed option sets taken from the PDF; e21 q29/q30 numeric options recovered from the PDF page via `pdftoppm` image inspection (columns: `2`, `4^2`, `4!`, `\binom{4}{2}^2`, `4^4`, `\binom{16}{4}`). e23 options recovered from `A) B) C)` fragments in the dump / PDF.
- **True/False count (e21):** 13 questions (q1-5, q26, q28, q31-33, q42-44).
- **New Functions Added:** `mod_inverse` added to `src/discrete_tools.py` (+ matching tests). The 4 remaining dump calc-name gaps (`congruence_linear`, `binomial_term_coefficient`, `combinations_count`, `pigeonhole_min_boxes`) were aliased to existing real functions (`solve_linear_congruence`, `coefficient_of_monomial`, `subset_count_size`, `minimum_selections_for_sum`). Every `calculator` value now resolves to a real function in `src/discrete_tools.py`.
- **Numeric verification (spot checks):** `mod_inverse(3,8)=3`, `mod_inverse(4,8)=None`, `mod_inverse(5,8)=5`, `solve_linear_congruence(14,2,91)=None` (→ `∅`). All match the exam key answers.
- **Unparseable questions:** None. All 88 questions parsed with non-empty `statement`, `correct_answer`, `solution`, valid controlled-vocabulary topics, unique ids, and valid difficulty.
- **Wrong published answers:** None found among spot-checked numeric answers; dump answers treated as the exam key and confirmed where computable.

## Detailed Findings

- **e21 options:** Fixed sets by question range (True/False, Correct/Incorrect formalization, numbered 1-6, Yes/No, A-H, does-not-exist/1-7, congruence solution sets, 0-6000, 0-4). q29/q30 answers are literal values (256 / 16) mapped to the matching PDF option strings (`4^4` / `4^2`) so `correct_answer in options` holds.
- **e21 q45-47:** Dump answers are raw LaTeX (`\emptyset`, `{9 + 13\mathbb{Z}}`, `7\mathbb{Z}`) without math delimiters; normalized to match the delimiter-wrapped option strings (`$\emptyset$`, `$9 + 13\mathbb{Z}$`, `$7\mathbb{Z}$`).
- **e23 q8/q9/q10/q17/q20/q24:** Required LaTeX normalization to reconcile dump text with hand-recovered options: `|`↔`\mid`, `\to`→`\rightarrow`, thin-space `\,` removal, `$` delimiter stripping, and space-before-command removal (PDF extraction artifacts).
- **e23 q29 answer:** Stored as lowercase `none of these` to exactly match its option string.

## Deliverables

- `content/exams/e21.json` (50 questions, verified)
- `content/exams/e21.md` (Markdown twin, verified)
- `content/exams/e23.json` (38 questions, verified)
- `content/exams/e23.md` (Markdown twin, verified)
- `.work/build_exams_c.py` (Converter script; run with `.venv/bin/python`)

## Hard Constraints Honored

- No PDF writes; no `.gitignore` modifications; no commit/push/branch; no changes to `src/discrete_tools.py` or `tests/test_discrete_tools.py` beyond the earlier additive `mod_inverse` edit; `.venv/bin/python` used for all execution.
