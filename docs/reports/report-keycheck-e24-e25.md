# Answer Key Audit Report: E24 and E25 Exam Banks

**Repo:** `/home/ocean/Documents/DiscreteMaths/DiscreteMaths`  
**Files audited:** `content/exams/e24.json`, `content/exams/e25.json`  
**Ground truth:** PDF renders (`.work/render/e24/`, `.work/render/e25/`), extracted text (`.work/exam_text/e24.txt`, `.work/exam_text/e25.txt`), mathematical derivation  
**Date:** 2026-12-08  

---

## Executive Summary

| Exam | Top-level Questions | Radio Rows (gradable units) | BLOCKER Defects | MAJOR Defects | MINOR Defects | Verified Correct |
|------|---------------------|------------------------------|-----------------|---------------|---------------|------------------|
| E24  | 26                  | 42                           | 3               | 2             | 1             | 23               |
| E25  | 21                  | 41                           | 5               | 0             | 1             | 16               |
| **Total** | **47**          | **83**                       | **8**           | **2**         | **2**         | **39**           |

**BLOCKER** = wrong answer or wrong statement (mathematically incorrect)  
**MAJOR** = incoherent solution (solution contradicts recorded answer)  
**MINOR** = formatting/design issue (e.g., top-level answer for only one part of multi-part question)

---

## Detailed Findings

### E24 — 01017 Discrete Mathematics E24 Exam (Autumn 2024)

#### BLOCKER Defects

| ID | Field | Current Value | Correct Value | Evidence | Explanation |
|----|-------|---------------|---------------|----------|-------------|
| **e24-q4** | `statement` (b) | `$K_{2n}$ has $2\binom{n}{2}+n$ edges` | `$K_{2n}$ has $2\binom{n}{2}+n^2$ edges` | PDF p6 (rendered): superscript 2 on `n` visible in `p-06.png`; `.work/exam_text/e24.txt` shows `n` (layout lost superscript) | `2\binom{n}{2}+n^2 = n(n-1)+n^2 = 2n^2-n = n(2n-1) = \binom{2n}{2}`, so (a),(b),(c) are all identical and true. Repo omitted `^2` making (b) false. |
| **e24-q4** | `correct_answer` | `(a) and (c) are true, but (b) is false` | `(a) and (b) and (c) are all true` | Mathematical derivation above | With correct statement (b), all three statements equal $\binom{2n}{2}$; the correct option is the 2nd one. |
| **e24-q14** | `parts[1].correct_option` (R₂) | `none of these` | `a partial ordering` | PDF p13 grid: R₂ = `{(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(1,2),(3,4),(5,6),(1,6)}` — reflexive, antisymmetric, transitive | R₂ is a partial order (in fact two disjoint chains). The recorded `correct_option` contradicts the part's own `solution` which states "R₂ is a partial order." |
| **e24-q26** | `parts[0].correct_option` (at least one box empty) | `none of these` | `n^(n+1) - n!*C(n+1,2)` | Options list includes this as 3rd option; derivation: total `n^{n+1}` minus onto `n!\binom{n+1}{2}` | Part 1 asks "If at least one box is empty"; answer is total minus no-empty = `n^{n+1} - n!\binom{n+1}{2}` which IS in options. Repo incorrectly chose "none of these". |

#### MAJOR Defects (Solution ↔ Answer Incoherence)

| ID | Field | Issue |
|----|-------|-------|
| **e24-q14** | `parts[1].solution` vs `correct_option` | Solution explicitly states "R₂ is a partial order." but `correct_option` is `none of these` — direct contradiction. |
| **e24-q26** | `parts[0].solution` vs `correct_option` | Solution correctly derives `n^{n+1} - n!\binom{n+1}{2}` but `correct_option` is `none of these` — the derived answer IS the 3rd option. |

#### MINOR Defects

| ID | Field | Issue |
|----|-------|-------|
| **e24-q3, q11, q14, q15, q17, q23, q26** | `correct_answer` (top-level) | Multi-part grid questions have a top-level `correct_answer` that only matches one part (e.g., q3 top-level = part 5's answer). This is a schema design issue, not a mathematical error. |

#### Verified Correct (23 questions)
**e24-q1, q2, q3, q5, q6, q7, q8, q9, q10, q11, q12, q13, q15, q16, q17, q18, q19, q20, q21, q22, q23, q24, q25** — all statements, options, answers, solutions, and parts mathematically verified.

---

### E25 — 01017 Discrete Mathematics E25 Exam (Autumn 2025)

#### BLOCKER Defects

| ID | Field | Current Value | Correct Value | Evidence | Explanation |
|----|-------|---------------|---------------|----------|-------------|
| **e25-q12** | `statement` | `x = ab` | `x = a/b` | PDF p14 (`p-14.png`): fraction bar visible; `.work/exam_text/e25.txt` shows `x = ab` (layout lost fraction bar) | The statement reads "for every positive rational number x there are positive integers a and b such that x = a/b and gcd(a,b)=1". The repo has `x = ab` (concatenation/product) which is mathematically wrong. |
| **e25-q12** | `parts[0].correct_option` | `x = ab` | `x = a/b` | Same as above | The correct option in the repo also replicates the transcription error. |
| **e25-q17** | `correct_answer` / `parts[0].correct_option` | `(3n)!/2(n!)` | `(3n)!/2n2` (i.e., `(3n)!/(2n^2)`) | Derivation: choose n people for small table `C(3n,n)`, seat oriented: `(n-1)!` and `(2n-1)!`. Product = `(3n)!/(n!(2n)!) * (n-1)!(2n-1)! = (3n)!/(n·2n) = (3n)!/(2n^2)` | The 5th option `(3n)!/2n2` likely means `(3n)!/(2n^2)`. The 1st option `(3n)!/2(n!)` means `(3n)!/(2·n!)` which is different (e.g., n=3: 18 vs 12). Repo picked the wrong option. |
| **e25-q19** | `parts[0].correct_option` (V₁: 5,5,5,5; V₂: 4,4,4,4,4) | `the graph exists but only if we allow multiple edges` | `the graph exists without multiple edges` | Sums: 20=20. Each V₁ vertex degree 5 = |V₂|, so K_{4,5} is a SIMPLE bipartite graph with these degrees. | Gale–Ryser: with multiple edges allowed, condition is sum equality (satisfied). But a simple graph (K_{4,5}) already realizes this — multiple edges NOT required. |
| **e25-q20** | `statement` (formula) | `\binom{m+n}{r} = \sum_{k=a}^{?} \binom{r-k}{m} \binom{k}{n}` | `\binom{m+n}{r} = \sum_{k=a}^{?} \binom{m}{r-k} \binom{n}{k}` (standard Vandermonde) | PDF p22: formula printed as `C(m+n r) = sum C(r-k m) C(k n)` — but this has TOP/BOTTOM swapped vs standard identity. As written, NO `a` makes it true (terms require `k≥n` and `k≤r-m` but `r-m < n` by constraint `0<m<r<n`). | The formula in the repo is mathematically broken (binomial arguments swapped). The intended identity is Vandermonde: `C(m+n, r) = sum_k C(m, r-k) C(n, k)` with lower limit `a = r-m`. |
| **e25-q20** | `correct_answer` | `a = n-r` | `a = r-m` (for corrected standard form) | Standard Vandermonde: `C(m+n, r) = sum_{k=r-m}^{r} C(m, r-k) C(n, k)` — lower limit `r-m`. With constraint `0<m<r<n`, `r-m > 0`. | Repo answer `n-r` is negative (since `r<n`), impossible for summation index. |
| **e25-q21** | `parts[0].correct_option` (total order a<b<c<d) | `partial order but not total order` | `well-order` (or `total order but not well-order` is wrong — it IS a well-order) | Relation: all self-loops + (a,b),(a,c),(a,d),(b,c),(b,d),(c,d). Reflexive, antisymmetric, transitive, TOTAL (every pair comparable). Finite total order = well-order. | The most specific correct classification is `well-order` (also `total order but not well-order` is FALSE). `partial order but not total order` is incorrect — it IS total. |
| **e25-q21** | `parts[2].correct_option` (strict chain a<b<c<d) | `partial order but not total order` | `None of these` | Relation: `(a,b),(b,c),(c,d)` — irreflexive. Under standard (reflexive) definition of partial order, this is NOT a partial order. | It is a strict partial order. The options use non-strict definitions (reflexive required). Correct choice is `None of these`. |
| **e25-q21** | `parts[3].correct_option` (d<c only) | `None of these` | `partial order but not total order` | Relation: all self-loops + `(d,c)`. Reflexive, antisymmetric, transitive (only dRc and cRc ⇒ dRc). Partial order, not total. | This IS a partial order (d < c, a,b isolated). `None of these` is incorrect. |

#### MINOR Defects

| ID | Field | Issue |
|----|-------|-------|
| **e25-q1, q4, q7, q13, q14, q17, q19, q21** | `correct_answer` (top-level) | Multi-part grid questions have top-level `correct_answer` matching only one part (design issue). |

#### Verified Correct (16 questions)
**e25-q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q13, q14, q15, q16, q18** — all statements, options, answers, solutions, and parts mathematically verified.

---

## Per-Exam Summary

### E24 Summary
- **Questions:** 26 top-level, 42 radio rows
- **BLOCKERs:** 3 (q4 statement+answer, q14 R₂ part, q26 part 1)
- **MAJORs:** 2 (q14 R₂ solution/answer conflict, q26 part 1 solution/answer conflict)
- **MINORs:** 1 (top-level answer design for multi-part questions)
- **Fully correct:** 23/26 questions (88%)

### E25 Summary
- **Questions:** 21 top-level, 41 radio rows
- **BLOCKERs:** 5 (q12 statement+option, q17 answer, q19 part 1, q20 statement+answer, q21 parts 1/3/4)
- **MAJORs:** 0
- **MINORs:** 1 (top-level answer design for multi-part questions)
- **Fully correct:** 16/21 questions (76%)

---

## BLOCKER IDs (for Coordinator)

**E24:** `e24-q4`, `e24-q14` (R₂ part), `e24-q26` (part 1)  
**E25:** `e25-q12`, `e25-q17`, `e25-q19` (part 1), `e25-q20`, `e25-q21` (parts 1,3,4)

---

## Verification Methodology

1. **Statement fidelity:** Compared repo `statement` and `options` against `.work/exam_text/` (pdftotext -layout) and rendered PNGs (`.work/render/*/p-*.png`) for fraction bars, superscripts, and grid layouts.
2. **Mathematical derivation:** Every answer independently derived using combinatorics, number theory, graph theory, logic, etc. Verified with Python/sympy where applicable.
3. **Solution coherence:** Checked that each `solution` array logically derives the recorded `correct_answer` / `correct_option`.
4. **Parts coherence:** For multi-part (grid) questions, verified each part's `correct_option` is in the part's `options` and justified by the part's `solution`.
5. **Topic validation:** All `topic` arrays use only allowed values from the 14-topic taxonomy.

---

## Recommendations

1. **Fix E24-q4:** Update statement (b) to include `n^2` (superscript) and change `correct_answer` to `"(a) and (b) and (c) are all true"`.
2. **Fix E24-q14:** Change R₂ part `correct_option` to `"a partial ordering"`; update top-level `correct_answer` if it maps to R₂.
3. **Fix E24-q26:** Change part 1 `correct_option` to `"n^(n+1) - n!*C(n+1,2)"` (3rd option).
4. **Fix E25-q12:** Change statement and correct_option from `x = ab` to `x = a/b` (fraction).
5. **Fix E25-q17:** Change `correct_answer` and part 1 `correct_option` to `"(3n)!/2n2"` (5th option, meaning `(3n)!/(2n^2)`).
6. **Fix E25-q19:** Change part 1 `correct_option` to `"the graph exists without multiple edges"`.
7. **Fix E25-q20:** Either correct the formula to standard Vandermonde form `\sum \binom{m}{r-k}\binom{n}{k}` with answer `a = r-m`, or mark as `NEEDS-HUMAN` if the PDF truly prints the swapped form.
8. **Fix E25-q21:** Part 1 → `well-order`; Part 3 → `None of these`; Part 4 → `partial order but not total order`.
9. **Schema improvement:** For multi-part grid questions, consider removing top-level `correct_answer` or making it a summary object mapping part labels to answers.

---

*End of report*
