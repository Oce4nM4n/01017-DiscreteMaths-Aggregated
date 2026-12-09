# Notebook Build Report — DTU 01017 Discrete Mathematics

**Date:** 2026-12-08  
**Status:** Complete against the live content bank at the final content re-read.

## Deliverables written

| File | Markdown cells | Code cells | Saved size |
|---|---:|---:|---:|
| `notebooks/01017_exam_prep.ipynb` | 584 | 271 | 732,666 bytes |
| `notebooks/01017_exam_solutions.ipynb` | 497 | 241 | 609,946 bytes |
| `notebooks/01017_cheatsheet.ipynb` | 15 | 1 | 12,369 bytes |

The main notebook contains all 14 required topic sections, the runtime
calculator catalogue, all worked exam questions, and the self-test. The
exam-solutions notebook contains every current question ID. The cheatsheet has
one formula table per topic.

Gitignored build support used:

- `.work/build_notebooks.py` — nbformat generator.
- `.work/exam_code.py` — question-specific executable computations.
- `.work/execute_notebooks.py` — in-place kernel execution and output saving.
- `.work/validate_notebooks.py` — structural and execution-output validation.

## Execution and verification method

`jupyter nbconvert` is not installed in this environment. Execution therefore
used `nbclient.client.NotebookClient` from `.work/execute_notebooks.py`, with
the repository as the kernel working directory, a 600-second per-cell timeout,
and `nbformat.write` to persist the real kernel outputs.

Fresh execution results:

- `01017_exam_prep.ipynb`: 271/271 code cells executed, 0 errors.
- `01017_exam_solutions.ipynb`: 241/241 code cells executed, 0 errors.
- `01017_cheatsheet.ipynb`: 1/1 code cell executed, 0 errors.

The final validator run confirmed:

- Valid nbformat 4.5 JSON for all three files.
- Fresh sequential `execution_count` values and no empty code-cell outputs.
- No error outputs and each file below 2 MB.
- No network imports and no PDF-reading/writing code.
- All 14 topic structures and required topic/website links.
- All 76 public source-defined calculators called and catalogued.
- All 240 live exam IDs present in both the main and exam-solutions notebooks.

Additional checks:

- A separate `grep` verification checked all 76 public source function names:
  `grep_checked=76 missing_source=0 not_called=0`.
- A separate live-ID/notebook-ID comparison reported `live_unique=240` and
  `notebook_unique=240`, with no missing or extra IDs.
- `python -m pytest tests/ -q`: **94 passed in 1.10s**.

## Exam-question coverage

The final live bank contains **240 questions**:

| Exam | Questions |
|---|---:|
| E16 | 20 |
| E19 | 26 |
| E20 | 51 |
| E21 | 50 |
| E23 | 38 |
| E24 | 26 |
| E25 | 21 |
| Sample 2011 | 8 |
| **Total** | **240** |

Every one has tailored executable code, printed output, and structured markdown
reasoning in `01017_exam_solutions.ipynb`. E24's live records consolidate the
earlier 42 single-part questions into 26 multi-part records, and E25's live
numbering contains 21 questions; both mappings were reconciled against the
live statements before the final build.

## Missing calculators

There are **no missing calculators referenced by the current live exam JSON**.
The current content uses existing calculators for the questions previously
associated with `congruence_linear`, `binomial_term_coefficient`, and
`pigeonhole_min_boxes`, so no workaround was needed for those names.

One dependency concern remains: `extended_euclidean_table` and
`polynomial_extended_euclidean_table` import `polars`. Polars 2.2.0 is
installed in the current virtual environment and both helpers execute, but
`polars` is not declared in `requirements.txt` or `pyproject.toml`.

## Content errors and ambiguities found

The protected content files were not modified. The notebooks explicitly flag
the following issues and compute the directly verified result where needed:

1. **E16 Q4:** the instruction asks for a countermodel to
   `exists y forall x P(x,y) -> forall x exists y P(x,y)`, but that implication
   is valid; the same witness `y` works for every `x`.
2. **E21 Q22/Q23:** the extracted prompts end with “F/G er korrekt” while
   their recorded answers are “No”; this is understandable as a yes/no
   judging prompt but is ambiguous in isolation.
3. **E21 Q31/Q39/Q41:** the stored solution steps are only 32–34 characters
   long, below the repository cross-check's 40-character reasoning threshold.
4. **E24 Q14:** the R1 part is recorded as “none of these”, although R1 is
   transitive, antisymmetric, and non-reflexive. The R3 solution incorrectly
   calls R3 reflexive/total; R3 is neither reflexive nor transitive.
5. **E24 Q17:** the top-level parenthetical “rotating counts as different”
   conflicts with the first part's `19!/2`; the three parts actually use three
   distinct seating conventions.
6. **E24 Q26:** the first part is recorded as “none of these”, although
   `n^(n+1) - n! C(n+1,2)` is explicitly listed and is the correct count.
7. **E25 Q12:** the extracted options render `a/b` as `ab`.
8. **E25 Q17:** the rendered option `(3n)!/2(n!)` conflicts with the derived
   oriented-neighbour count `(3n)!/(2n^2)`.
9. **E25 Q19:** the first part is keyed as requiring multiple edges, but
   `(5,5,5,5)` versus `(4,4,4,4,4)` is the simple graph `K_{4,5}`.
10. **E25 Q20:** the displayed summation has an unknown upper bound and
    incompatible ordinary-binomial terms; the recorded key is `a=n-r`, while
    the extracted equality itself is not valid as rendered.
11. **E25 Q21:** the first relation is a total/well order, not “partial order
    but not total order”; the third relation is non-transitive, not a partial
    order; and the fourth stored solution is truncated.

One source-library concern also surfaced while checking E25/E24 relations:
`classify_relation` can attach a “Hasse / covering relation” label to a
non-transitive relation. The notebook therefore prints the raw relation
properties and an independent property-based classification alongside the
helper result; `src/discrete_tools.py` was not changed.

## Constraints honored

- No PDF files were written or edited.
- No notebook cell accesses the network.
- No commits, pushes, or branches were created.
- `src/discrete_tools.py`, `tests/`, `content/exams/*.json`,
  `content/topics/*.md`, and `.gitignore` were not modified by this work.
- All three notebooks were written programmatically with nbformat and
  executed with real saved outputs.

## Remaining concerns

- The live bank currently has 240 questions. The older cross-check helper
  still expects E24=42 and E25=22, so its count warning is stale relative to
  the current content files.
- `polars` should be declared if the extended-Euclidean table helpers are part
  of the supported notebook runtime.
- The content inconsistencies listed above should be corrected by their owning
  content workflow; this notebook task intentionally left those files intact.
