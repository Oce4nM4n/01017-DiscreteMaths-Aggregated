# Report: Python calculators (`src/discrete_tools.py`)

Status: complete. 91 public callables, 117 passing pytest tests
(`.venv/bin/python -m pytest tests/ -q` → `117 passed`).

All calculators follow the same contract: **you plug in the known parts and it
computes the remaining part**, and where an exam question has several plausible
options, the calculator tells you *which options survive* rather than just
returning a number.

---

## 1. Binomial / combinatorics toolbox (new)

The user asked specifically for calculators that *simplify* binomial and
combinatorial expressions and that print **example values for several values of
n** so a manual computation can be sanity-checked. These are the functions that
do that.

| Function | Signature | What it does |
|---|---|---|
| `binomial_simplify` | `(n, k) -> dict` | Simplifies C(n,k): exact value, factorial form, product form, symmetry check, the `C(n,k)=0` convention. |
| `binomial_expansion` | `(n, x=1, y=1) -> dict` | Expands $(x+y)^n$ term by term (coefficient + monomial), plus the numeric value at (x,y). |
| `binomial_expansion_coefficients` | `(n) -> list[int]` | Just the coefficient row of $(x+y)^n$. |
| `binomial_identity_check` | `(n, m, r) -> dict` | Checks Vandermonde's identity in **both** index conventions and reports the lower limit `a = r - min(n,m)`. |
| `multiset_coefficient` | `(n, k) -> dict` | C(n+k-1, k) — choosing k items from n types with repetition. |
| `hockey_stick` | `(n, r) -> dict` | $\sum_{i=r}^{n}\binom{i}{r}=\binom{n+1}{r+1}$, computed both ways and compared. |
| `binom_row` | `(n) -> list[int]` | Row n of Pascal's triangle. |
| `binom_sanity_check` | `(n, k) -> dict` | Computes C(n,k) three independent ways (iterative product, `math.comb`, factorial ratio) and reports whether they agree. |
| `binomial_coefficient_series` | `(n) -> dict[int,int]` | All C(n,k) for k = 0..n. |
| `binomial_example_table` | `(values=None) -> list[dict]` | **The sanity-check table**: for each n in `values`, one row with Pascal row, n!, derangements, partitions, multiset coefficient, circular permutations, surjections onto 2, and an `agrees` flag. |
| `choose_arrange_breakdown` | `(n, k, r) -> dict` | "Choose then arrange": C(n,k) · P(k,r), with the factorial-ratio form `n!/((n-k)!(k-r)!)`. |
| `circular_permutation_count` | `(n, distinguish_left_right=True, rotations_identical=True) -> dict` | Round-table counting under all four conventions — this is the E24/E25 round-table question family. |
| `surjection_count` | `(n, k) -> dict` | Onto functions, by inclusion–exclusion **and** by the Stirling sum, with an `agrees` check. |
| `derangement_count` | `(n) -> dict` | D(n) by inclusion–exclusion and by the recurrence, with an `agrees` check. |

### Worked example table (n = 0..8)

Printed by `binomial_example_table([0,1,2,3,4,5,6,7,8])`:

| n | Pascal row | n! | derangements | partitions | multiset C(n+2,2) | circular (n-1)! | surjections onto 2 |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 2 | 1 2 1 | 2 | 1 | 2 | 3 | 1 | 2 |
| 3 | 1 3 3 1 | 6 | 2 | 3 | 6 | 2 | 6 |
| 4 | 1 4 6 4 1 | 24 | 9 | 5 | 10 | 6 | 14 |
| 5 | 1 5 10 10 5 1 | 120 | 44 | 7 | 15 | 24 | 30 |
| 6 | 1 6 15 20 15 6 1 | 720 | 265 | 11 | 21 | 120 | 62 |
| 7 | 1 7 21 35 35 21 7 1 | 5040 | 1854 | 15 | 28 | 720 | 126 |
| 8 | 1 8 28 56 70 56 28 8 1 | 40320 | 14833 | 22 | 36 | 5040 | 254 |

Every row reports `agrees: True` — the independent computations match.

### Spot checks (exact output)

```
>>> binom_sanity_check(10, 3)
{'iterative_product': 120, 'math_comb': 120, 'factorial_ratio': 120, 'agrees': True,
 'convention': 'Three independent computations of C(n,k)'}

>>> binomial_simplify(10, 3)
{'value': 120, 'defined': True, 'convention': 'C(n,k)=0 for k<0 or k>n', 'symmetry': True,
 'factorial_form': '10! / (3! * 7!)', 'product_form': '(10 * 9 * 8) / 3!'}

>>> hockey_stick(10, 3)
{'sum': 330, 'closed_form': 330, 'agrees': True,
 'convention': 'Sum from i=r to n of C(i,r) = C(n+1, r+1)'}

>>> multiset_coefficient(10, 3)
{'value': 220, 'closed_form': 'C(10 + 3 - 1, 3) = 12! / (3! * 9!)', ...}

>>> choose_arrange_breakdown(10, 3, 2)
{'choose': 120, 'arrange': 6, 'product': 720, 'factorial_ratio': 720, ...}

>>> circular_permutation_count(20)
{'value': 121645100408832000, 'formula': '(n-1)!',
 'convention': 'Rotations identical, left/right distinguished (no reflection symmetry)'}

>>> surjection_count(5, 3)
{'inclusion_exclusion': 150, 'stirling_sum': 150, 'value': 150, 'agrees': True,
 'convention': 'k! * S(n,k) = sum_{j=0}^{k} (-1)^j C(k,j) (k-j)^n'}

>>> derangement_count(5)
{'inclusion_exclusion': 44, 'recursive': 44, 'value': 44, 'agrees': True,
 'convention': 'D(n) = n! * sum_{k=0}^{n} (-1)^k/k! = (n-1)(D(n-1)+D(n-2))'}

>>> binomial_expansion(4)
{'terms': [{'k':0,'coefficient':1,'monomial':'x^4'}, {'k':1,'coefficient':4,'monomial':'4*x^3*y'},
           {'k':2,'coefficient':6,'monomial':'6*x^2*y^2'}, {'k':3,'coefficient':4,'monomial':'4*x*y^3'},
           {'k':4,'coefficient':1,'monomial':'y^4'}],
 'value': 16, 'coefficients': [1, 4, 6, 4, 1]}
```

### Bug found and fixed during this pass

`choose_arrange_breakdown(n, k, r)` was computing `P(r, k)` (arrange k things
chosen from r) instead of `P(k, r)` (arrange r of the k chosen), so
`choose_arrange_breakdown(10, 3, 2)` returned `arrange=0, product=0` instead of
`6` and `720`. Fixed: `arrange = P(k, r)`, `product = C(n,k)·P(k,r)`, and
`factorial_ratio = n!/((n-k)!(k-r)!)` (previously `None` whenever `r != k`, and
wrong when it was not). The test was updated to the corrected semantics.

---

## 2. Option-matching calculators (exam-shaped)

These take the *options as printed on the exam* and tell you which ones are true,
which is what a multiple-choice exam actually needs.

| Function | Signature | Purpose |
|---|---|---|
| `match_answers` | `(correct_value, options) -> list[str]` | Which options match a computed value. |
| `check_totient_options` | `(option_expressions) -> dict[str,bool]` | Truth value of each totient option (E21/E25 totient family). |
| `coefficient_matches_options` | `(expression, powers, options) -> list[str]` | Which options equal the extracted monomial coefficient. |
| `coefficient_of_monomial` | `(expression, powers) -> sympy.Expr` | Coefficient of $x^a y^b$ in an expression. |
| `find_equivalent_set_options` | `(target, options, sets, universal_set) -> list[str]` | Which set options are equivalent to the target. |
| `empty_set_option_truths` | `() -> dict[str,bool]` | Truth values of the standard empty-set options. |
| `evaluate_set_expression` | `(expression, sets, universal_set) -> set` | Evaluate a set expression. |
| `classify_linear_function_descriptor` | `(descriptor) -> dict` | Classify a linear function from its description. |

---

## 3. Number theory, congruences, CRT

`is_prime`, `primes_below`, `lcm`, `mod_inverse`, `divide_with_remainder`,
`solve_linear_congruence` (returns the solution **and** the modulus), 
`congruences_system_solver` (CRT), `extended_euclidean_table` (full Bézout table),
`euler_totient` via `totient_prime_product`, `sum_of_powers`.

## 4. Logic and proofs

`logic_evaluate`, `logic_truth_table`, `tautology_checker`.

## 5. Sets, functions, relations

`classify_function_finite`, `classify_relation` (now correct on the
Hasse/covering-relation case), `is_reflexive`, `is_irreflexive`, `is_symmetric`,
`is_antisymmetric`, `is_transitive`, `is_equivalence_relation`, `is_partial_order`,
`is_total_order`, `is_well_order`, `is_covering_relation`.

## 6. Counting beyond binomial

`combinations_count`, `permutations_count`, `get_combinations`, `get_r_combinations`,
`get_permutations`, `get_r_permutations`, `count_permutations_with_constraints`,
`count_permutations_subsequence`, `circular_permutations`,
`circular_permutations_with_reflections`, `circular_seating_with_gap`,
`seating_count_two_tables`, `surjection_count`, `derangement_count`,
`derangements_count`, `get_derangements`, `inclusion_exclusion_count`,
`subset_count_size`, `subset_parity_counts_1_to_n`, `integer_partition_count`,
`integer_partitions`, `partition_of_n_into_k_parts`, `set_partitions`,
`set_partitions_count`, `minimum_selections_for_sum`.

## 7. Graphs

`complete_graph_info`, `graph_edge_count` (handshake lemma),
`graph_euler_trail_conditions`, `graph_has_hamiltonian_cycle`,
`degree_sequence_is_graphical`, `hypercube_info`, `hypercube_vertices`,
`hypercube_edges`, `bipartite_degree_check`, `cantor_schroeder_bernstein_bijection`.

## 8. Polynomials

`PolynomialGCD`, `PolynomialExtendedGCD`, `polynomial_gcd`,
`polynomial_extended_gcd`, `polynomial_extended_euclidean_table`.

## 9. Induction and recursion

`induction_base_and_step`, `recursion_evaluate`, `recursive_piecewise_value`.

## 10. Pigeonhole

`pigeonhole_minimum_draws`, `pigeonhole_minimum_holes`.

---

## Where these are surfaced

- **Website**: `website/calculators.html` — every public function is listed with
  its signature, what it computes, and when to reach for it during the exam.
- **Notebooks**: `notebooks/01017_binomial_and_combinatorics.ipynb` (new) teaches
  the binomial/combinatorics toolbox with worked example tables;
  `notebooks/01017_exam_prep.ipynb` and `notebooks/01017_exam_solutions.ipynb`
  exercise the calculators against real exam questions.

## Usage

```bash
.venv/bin/python -c "
import sys; sys.path.insert(0, 'src')
from discrete_tools import binomial_example_table, surjection_count
for row in binomial_example_table([4,5,6]):
    print(row)
print(surjection_count(5, 3))
"
```

## Rules honoured

- No PDF files written.
- `.gitignore` not modified.
- No commits, pushes or branches created by this task.
