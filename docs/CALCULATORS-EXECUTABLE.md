# Task: the missing calculator functions + make every notebook execute cleanly

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): `src/discrete_tools.py`, `tests/test_discrete_tools.py`,
`notebooks/**`, `.work/build_notebooks.py`, `.work/execute_notebooks.py`,
`requirements.txt`, `pyproject.toml`, and new files under `.work/` that you create.
Do NOT touch content/, website/, scripts/build_site.py, docs/, .gitignore.
Do NOT commit, push, or create branches.  DO NOT WRITE ANY PDF FILES.

## Context
Eleven topic notebooks were just imported into `notebooks/`:
`binomial_theorem, congruences, counting, graph_theory, inclusion_exclusion,
induction_recursion, logic_proofs, number_theory, polynomials, relations,
sets_functions`.
They each start with `from discrete_tools import *` and then call functions that do
not exist in `src/discrete_tools.py`, so they currently fail with `NameError`.

`matplotlib` HAS NOW been installed into `.venv` (3.11.2) and added to
`requirements.txt` / `pyproject.toml`, so the `ModuleNotFoundError: matplotlib`
failures should be gone. Check that first.

## Work

1. Run the executor to get the exact current failure list:
   `.venv/bin/python .work/execute_notebooks.py`
   and collect every `NameError` with the notebook and cell index.

2. **Add the missing calculator functions to `src/discrete_tools.py`.** For each
   missing name, implement it properly — same house style as the existing
   functions (docstring, input validation, a dict or a plain value returned,
   a `convention` note where the definition is ambiguous). Do NOT stub them with
   `pass`/`return None`: each must compute the right thing. The families needed
   (names as used by the notebooks):
   - counting: `permutations_count_r`, `stars_and_bars`, `pigeonhole_min_boxes`
   - graphs: `complete_graph`, `cycle_graph`, `complement_graph`, `is_connected`,
     `verts`, `edges`, `adjacency_matrix`, `degree_sequence`, `bfs_levels`
   - inclusion–exclusion: `inclusion_exclusion_union`, `onto_functions_count`,
     `derangements_inclusion_exclusion`
   - induction/recursion: `verify_identity`, `summation_identity_check`, `fibonacci`
   - logic: `truth_table_logic`, `is_contradiction`, `logical_equivalence`,
     `valid_argument`, `truth_table`
   - number theory: `prime_factorization`, `euler_totient`
   - polynomials: `polynomial_divide`, `polynomial_roots`, `remainder_theorem`,
     `factor_theorem_check`, `lagrange_interpolation`
   - relations: `relation_matrix`, `reflexive_closure`, `equivalence_classes`,
     `hasse_edges`
   - sets/functions: `power_set`, `image_of`, `compose_functions`,
     `onto_functions_count`, `preimage_of`
   Read the notebook cells first to see the exact expected signature and return
   shape for each name — the notebooks already assume one. Match it.
   NOTE: `euler_totient` is referenced by a notebook; check whether the module
   already has a totient under a different name (`totient_prime_product`) — if so,
   add `euler_totient(n)` as a general totient and keep both.

3. **Add tests** in `tests/test_discrete_tools.py` for every new function:
   at least one correct value, one edge case, and one error/validation case where
   it makes sense. The suite must stay green.

4. **Make every notebook execute with 0 errors** and store its outputs:
   - `.venv/bin/python .work/execute_notebooks.py` must end with all 16 notebooks OK
     (15 existing + `01017_binomial_and_combinatorics.ipynb`).
   - After a function is added, re-run the executor; if a notebook still fails,
     read the cell and decide whether the cell is wrong (fix the cell, and say so)
     or the function is wrong (fix the function). Never delete a cell silently and
     never fake an output.
   - The plotting cells must actually produce a figure (use `matplotlib.use("Agg")`
     and `plt.show()`); with Agg, `plt.show()` produces no output, so make the cell
     `display(plt)` or save to `BytesIO` and `display` it — whatever the cell
     already does. Do not leave a cell that silently does nothing.
   - Where the notebook prints a value, make sure the printed value is CORRECT
     (verify a few by hand: Fibonacci, Stirling-ish surjection counts, complete
     graph edge counts, power sets, equivalence classes, polynomial division).

5. **Verify** with nbformat: for every notebook under `notebooks/`, count code cells
   whose `execution_count` is None and whose outputs contain an `error` output.
   Both counts must be 0 for every notebook.

## Constraints
- `src/discrete_tools.py` currently has exactly ONE definition of `mod_inverse`
  (do not add a second) and `choose_arrange_breakdown(n, k, r)` computes
  `arrange = P(k, r)`, `product = C(n,k) * P(k,r)` and
  `factorial_ratio = n!/((n-k)!(k-r)!)`. Keep those semantics.
- Do not modify `.gitignore`. Do not write PDFs.

## Report
The list of functions added (with signature), the test count before/after, the exact
output of the final executor run, the per-notebook error counts (all zero), and any
notebook cell you had to correct (with the old and new content).
