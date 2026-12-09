# Report: Interactive Discrete-Math Calculators

**Scope (per coordinator adjustment):**
- `website/assets/js/calculators.js` (new — computation core + DOM layer)
- `website/assets/css/site.css` (appended calculator styles only)
- `website/solvers.html` (new — self-contained static page)
- `.work/verify_calculators.py` (new — JS vs Python cross-check harness)
- `.work/briefs/report-interactive-calculators.md` (this file)

**Not edited (per hard constraints):** `scripts/build_site.py`, `website/assets/js/site.js`, `src/**`, `content/**`, `tests/**`, `.gitignore`, `README.md`. No commits, no pushes, no branches. No PDFs. Works offline from `file://` with no CDN, no network, no build step.

## Verification summary

`.work/verify_calculators.py` drives the JS core through Node (`module.exports`) and compares each result against the equivalent `src/discrete_tools.py` call.

**Result: 25/25 checks agreed.**

## Calculator inventory

### Number theory & congruences

| # | Calculator | Inputs (defaults) | Output format | Python equivalent | Verify |
|---|------------|-------------------|---------------|-------------------|--------|
| 1 | gcd(a, b) | a=48, b=18 | gcd value; quotient/remainder/Bézout table | `extended_euclidean_table(48, 18)` | YES |
| 2 | extended_gcd(a, b) | a=240, b=46 | Bézout identity `gcd = s·a + t·b`; table | `extended_euclidean_table(240, 46)` | YES |
| 3 | mod_inverse(a, m) | a=3, m=11 | inverse value, or "no inverse" with reason | `mod_inverse(3, 11)` | YES |
| 4 | linear_congruence(a, b, m) | a=6, b=3, m=27 | residue, period, solution set mod m | `solve_linear_congruence(6, 3, 27)` | YES |
| 5 | crt(system) | (2,3),(3,5),(2,7) | x ≡ r (mod M); per-congruence steps | `crt_general([(2,3),(3,5),(2,7)])` | YES |
| 6 | euler_phi(n) | n=60 | φ(n); prime factorisation; per-factor steps | `euler_totient(60)` | YES |
| 7 | mod_pow(a, e, m) | a=2, e=10, m=1000 | a^e mod m; repeated-squaring steps | `mod_power(2, 10, 1000)` | YES |

### Combinatorics & counting

| # | Calculator | Inputs (defaults) | Output format | Python equivalent | Verify |
|---|------------|-------------------|---------------|-------------------|--------|
| 8 | binomial(n, k) | n=10, k=3 | C(n,k); Pascal row context; symmetry | `binomial_simplify(10, 3)` | YES |
| 9 | permutation(n, k) | n=8, k=3 | P(n,k) = n!/(n-k)! | `permutations_count(8, 3)` | YES |
| 10 | multiset(n, k) | n=5, k=3 | C(n+k−1, k); interpretation | `multiset_coefficient(5, 3)` | YES |
| 11 | choose_arrange(n, k, r) | n=10, k=5, r=2 | C(n,k)·P(k,r); factorial ratio | `choose_arrange_breakdown(10, 5, 2)` | YES |
| 12 | derangements(n) | n=5 | D(n); IE and recurrence cross-check | `derangement_count(5)` | YES |
| 13 | surjections(n, k) | n=5, k=3 | onto maps; k!·S(n,k); IE vs Stirling | `surjection_count(5, 3)` | YES |
| 14 | inclusion_exclusion | \|A\|=10,\|B\|=12,\|C\|=8; intersections 3,2,4 | \|A∪B∪C|; signed term list | `inclusion_exclusion_union([A,B,C])` | YES |
| 15 | hockey_stick(n, r) | n=7, r=3 | Σ C(i,r) = C(n+1,r+1); term list | `hockey_stick(7, 3)` | YES |
| 16 | binomial_expansion(n) | n=4 | (x+y)^n terms with coefficients | `binomial_expansion(4)` | YES |

### Pigeonhole, graph theory & relations

| # | Calculator | Inputs (defaults) | Output format | Python equivalent | Verify |
|---|------------|-------------------|---------------|-------------------|--------|
| 17 | pigeonhole(items, boxes) | items=10, boxes=3 | ⌊items/boxes⌋+1; "some box holds at least" | `pigeonhole_min_boxes(boxes, minShare)` | YES |
| 18 | graph_counts(n) | n=5 | labelled simple graphs 2^C(n,2); trees n^(n−2) | `complete_graph_info(5)` | YES |
| 19 | composition(n) | n=5 | 2^(n−1) compositions | `2 ** (n - 1)` (no direct helper) | YES |
| 20 | stirling_bell(n, k) | n=6, k=3 | S(n,k); B(n) = Σ S(n,k) | `set_partitions_count(6, 3)` | YES |

### Logic & induction

| # | Calculator | Inputs (defaults) | Output format | Python equivalent | Verify |
|---|------------|-------------------|---------------|-------------------|--------|
| 21 | truth_table(formula) | formula="p ∧ q" | all valuations → T/F; tautology/contradiction/contingency | `truth_table_logic("p ∧ q")` | YES |
| 22 | induction_step | f(0)=0, a=2, k=10 | closed form f(n)=f0+a·n; verified over 0..k | `induction_base_and_step(lambda n: ..., n_max=k)` | YES |

### Polynomials

| # | Calculator | Inputs (defaults) | Output format | Python equivalent | Verify |
|---|------------|-------------------|---------------|-------------------|--------|
| 23 | polynomial_division | f(x)="x^2+3x+2", g(x)="x+1" | quotient q(x), remainder r(x); f = q·g + r | `polynomial_divide("x**2+3*x+2", "x+1")` | YES |
| 24 | polynomial_gcd | f(x)="x^2-1", g(x)="x^2+2x+1" | monic gcd(f, g) over ℚ; Euclidean steps | `polynomial_gcd("x**2-1", "x**2+2*x+1")` | YES |
| 25 | bezout_polynomials | f(x)="x^2-1", g(x)="x^2+2x+1" | s·f + t·g = gcd; coefficients s, t | `polynomial_extended_gcd("x**2-1", "x**2+2*x+1")` | YES |

## Per-calculator requirements

Every calculator:
- **Labelled inputs with defaults** — each input has a `<label>` and a default value.
- **Calculate button** — form submission triggers the compute; a Clear button resets defaults.
- **Result + working** — the answer is shown prominently; below it, a "Working" section lists steps or a table (e.g. Euclidean quotient table, truth-table rows, Pascal row).
- **Friendly validation** — empty fields, non-numeric input, out-of-range values (negative k, k > n, modulus ≤ 0) produce inline field-level error messages instead of throwing.
- **Python equivalent** — every result card shows `from discrete_tools import ...; ...` so students can reproduce in a notebook.
- **375px responsive** — `@media (max-width: 375px)` stacks the calculator grid to one column, single-column forms, larger inputs.
- **Light/dark theming** — uses existing CSS custom properties (`--bg, --surface, --text, --muted, --border, --accent, --danger, --correct, --focus-ring, --radius, --shadow`); inherits the site's theme from `localStorage` `dm-theme` / `prefers-color-scheme`.

## Files

- `website/assets/js/calculators.js` — pure computation core (Node-runnable, exported as `module.exports` and `window.calculatorsCore`) + DOM layer (25 calculator specs, rendered into `#calculators-root`).
- `website/assets/css/site.css` — appended `.calculator-category`, `.calculator-card`, `.calculator-grid`, `.calculator-form`, `.calc-field`, `.calc-button`, `.calc-result`, `.calc-answer`, `.calc-working`, `.calc-error`, `.calc-python` styles; `@media (max-width: 375px)` block.
- `website/solvers.html` — mirrors `index.html` shell (header/nav/search/theme-toggle/footer), lede intro, `#calculators-root`, links only `assets/js/calculators.js` (no `site.js`).
- `.work/verify_calculators.py` — runs each JS function through Node, compares with `src/discrete_tools.py`, prints YES/NO table, exits non-zero on any disagreement.
