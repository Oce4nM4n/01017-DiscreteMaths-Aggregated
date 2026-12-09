# Report — Exam Agent B: e20 and sample2011

## Question counts

| exam_id | questions | ids | source |
|---|---|---|---|
| `e20` | 51 | e20-q1 … e20-q51 | `01017 E20 Eksamen Noter - Efteråret 2020.pdf` |
| `sample2011` | 8 | sample2011-q1 … sample2011-q8 | `Sample Exam 1 for Discrete Mathematics (Course 01017) - Dec 2011.pdf` |

Counts match the dump and the PDFs exactly (59 questions total). Multi-part problems were decomposed into one entry per numbered sub-problem (e.g. e20-q15…q20 are the six formalization items of one problem; e20-q21…q26 are the seven proof-ordering sentences of one proof).

## Answer provenance

- All 59 `correct_answer` values come from the official key carried by `.work/exam_questions_dump.txt` ("Opgaver og Løsninger" / "LØSNINGER").
- 0 answers had to be derived from scratch.
- Every numeric answer was independently verified by computation (throwaway script under `.work/`, since deleted): f(4)=54, (4!)^4=331776, 2·C(96,2)−1=9119, extended-Euclid table entries a=1/b=120/c=5/sfd=60 for (720,300), congruence systems for a=0/1/2, modular inverses mod 17 (6, 3, 5, −2≡15), polynomial gcd facts (root 1/2, deg 1, remainder 4x²−4x+1), sample2011 partial fractions A=B=1/2 and series coefficients. All agreed with the published key.
- Questions not parsed: none.
- Wrong answers in the published key: none found.

## Calculator gaps

Two dump `calc` values name functions that do not exist in `src/discrete_tools.py`; per the write-scope constraint I did not modify `src/discrete_tools.py` or `tests/`, so those questions have `"calculator": null` and the gaps are listed here for the coordinator to add centrally:

| exam | question | missing function | desired signature | use |
|---|---|---|---|---|
| e20 | e20-q29 | `combinations_count` | `combinations_count(n: int, k: int) -> int` → `math.comb(n, k)` | `2 * combinations_count(96, 2) - 1 = 9119` |
| e20 | e20-q43 … e20-q46 | `mod_inverse` | `mod_inverse(a: int, m: int) -> int` (raise/return None when gcd(a,m)≠1) | inverses mod 17: 3→6, 6→3, 7→5, 8→−2 |

All other calculators reference existing functions: `extended_euclidean_table` (e20-q36…q39, sample2011-q3), `congruences_system_solver` (e20-q40…q42), `polynomial_gcd` (e20-q47…q51). Verified present via `hasattr` on the imported module.

## Verification

- `json.tool` parses both `content/exams/e20.json` and `content/exams/sample2011.json`.
- All ids unique, sequential, matching `<exam_id>-q<N>`; every topic slug in the controlled vocabulary; every `calculator` null or a real function; every question has non-empty `solution` and `correct_answer`.
- `content/exams/e20.md` has 51 `## Question` sections and `content/exams/sample2011.md` has 8 — one per question, matching the JSON.
- `.venv/bin/python -m pytest tests/ -q`: **91 passed**. `src/discrete_tools.py` and `tests/test_discrete_tools.py` were not touched.

## Notes on cleanup applied

- pdftotext artifacts fixed: LaTeX `\\` line breaks → newlines, `\%` → `%`, `flger` → `følger` (dropped ø, e.g. e20-q15…q20 statements; q27 was already correct in the dump).
- e20-q1…q14 statements prefixed with the circled tableau mark they judge (marks A–N, identified from the official solutions).
- No PDF files written; `.gitignore` untouched; no commits, pushes, or branches.
