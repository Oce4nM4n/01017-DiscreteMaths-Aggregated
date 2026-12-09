# Report — learning guides and simulations (01017 Discrete Mathematics)

Produced by the Learning-Guides Agent. All deliverables are in place and verified.

## Guides produced

Seven walkthrough guides under `content/guides/`, one per source chat. Each follows the
sectioned shape from `.work/briefs/LEARNING-GUIDES.md` (# Title, ## The question,
## Why it comes up on the exam, ## The method (numbered), ## Worked solution with ≥3
sub-examples, ## Your turn 2–4 problems with `<details>` answers, ## Common traps,
## Calculator) and cross-references a controlled topic slug.

| Guide (slug) | Source chat | Topic slug(s) | Verified headline answers |
|---|---|---|---|
| `inclusion-exclusion-applications.md` | `inclusion-exclusion-inclusion-exclusion-applications-of.md` | `inclusion-exclusion`, `counting`, `number-theory` | union 22; onto 5→3 = 150; D5 = 44; sieve = 8 |
| `euclidean-algorithm.md` | `can-you-make-a-demo-that-can-do-the-euclidean-algorithm-for-me-both.md` | `number-theory`, `congruences`, `polynomials` | gcd(252,105)=21 (u=−2,v=5); inv 7 mod 26 = 15; 18x≡12 (mod 30) → x≡4 (mod 5) |
| `odd-even-subsets.md` | `odd-and-even-subsets.md` | `counting`, `sets` | half-parity 2^(n−1); n=5 parity classes of 8 |
| `circular-seating.md` | `circular-seating.md` | `counting` | (k−1)!; necklace (k−1)!/2; choose-then-arrange C(n,k)(k−1)! |
| `generalized-induction.md` | `teach-me-the-generalized-induction-formula-as-used-in-this-example.md` | `induction-and-recursion` | lexicographic ℕ×ℕ induction; strengthened hypothesis |
| `partitions-in-combinatorics.md` | `teach-me-about-partitions-in-combinatorics-use-the-nodes-from-odd-and.md` | `counting` | S(4,2)=7; B4=15; p(5)=7; cycle-type profile formula |
| `restricted-permutations.md` | `how-many-permutations-of-abcde-contain-none-of-ab-bc-cd-so-we-have.md` | `counting`, `inclusion-exclusion` | ABCDE avoid AB,BC,CD = **64** |

## "Your turn" answers

Every "Your turn" answer was computed independently (not guessed) in a throwaway script
under `.work/`, then deleted. All 24 answers across the 7 guides match the values printed
in each guide's `<details>Answers</summary>` block. See the per-guide verified values above.

## Simulations

### `content/simulations/euclid.html`
Single self-contained HTML file (inline CSS and JS, no CDN, no fonts, no images). Three
tabs: integers (plain), integers (extended/Bézout), polynomials (Q / F_p / Z[x]). Shows
the division table `(dividend, q, divisor, remainder, next pair)`, Bézout coefficients,
gcd, back-substitution ladder, and a final check line verifying `u·a + v·b = gcd`.
Handles edge cases: equal inputs, divisibility, coprime inputs, 10^9-scale inputs, and
rejects non-positive / non-integer input with a clear message. Keyboard-operable
(Enter to run), labelled inputs, dark-mode via `prefers-color-scheme`, readable at phone
width. Copied from the repo-root `euclid.html` demo as the base; no modifications needed
— it already satisfies all constraints.

### `content/simulations/subsets.html` (optional, added)
Single self-contained HTML file visualizing the odd/even subset split for `{1,…,n}`:
total 2^n, even-sized 2^(n−1), odd-sized 2^(n−1) (n≥1), all subsets listed with green
(even) / pink (odd) borders, plus an odds-vs-evens independence panel illustrating the
r-types idea. Same constraints: self-contained, no network deps, dark mode, phone width.

## Calculator functions used

Snippets import from `src/discrete_tools.py` and run via `PYTHONPATH=src .venv/bin/python`:

- `inclusion_exclusion_count` — union size (IE guide)
- `derangements_count` — D_n (IE guide)
- `count_permutations_with_constraints` — forbidden-block avoidance (restricted-permutations guide)
- `extended_euclidean_table` — gcd + Bézout table (euclidean-algorithm guide)
- `solve_linear_congruence` — linear congruence solver (euclidean-algorithm guide)
- `subset_count_size` — C(n,k) (odd-even-subsets guide)
- `subset_parity_counts_1_to_n` — parity split (odd-even-subsets guide)
- `circular_permutations` — (n−1)! (circular-seating guide)
- `circular_permutations_with_reflections` — (n−1)!/2 (circular-seating guide)
- `set_partitions_count` — Stirling S(n,k) (partitions guide)
- `integer_partition_count` — p(n) (partitions guide)
- `binomial_coefficient` — C(n,k) (generalized-induction guide)
- `induction_base_and_step` — closed-form spot check (generalized-induction guide)

All snippets were extracted with `.work/build_guides.py` and executed — **7/7 snippets
exit 0 with correct output**.

## Gaps

- **No missing calculator functions.** Every snippet uses an existing function in
  `src/discrete_tools.py`; none needed to be added. The coordinator does not need to add
  functions for these guides.
- **`extended_euclidean_table` requires polars.** It imports `polars` at call time; polars
  2.2.0 is available in the environment, so the snippet runs. Noted in case the build
  environment lacks polars.
- **Open student questions** (carried into `documentation/learning-notes.md`): the
  ℤ[x] Bézout-identity existence question, and the unreconciled transcript claim of 658
  for restricted permutations (superseded by the verified 64).

## Write-scope compliance

Only created/modified:
- `content/guides/*.md` (7 new files)
- `content/simulations/euclid.html`, `content/simulations/subsets.html` (2 new files)
- `documentation/learning-notes.md` (1 new file)
- `.work/build_guides.py` (own script; `.work/` is gitignored)

No modifications to `content/exams/*`, `content/topics/*`, `src/discrete_tools.py`,
`tests/*`, `scripts/build_site.py`, `website/*`, or `.gitignore`. No PDFs written. No
commits, pushes, or branches.

## Snippet-execution result

**PASS — 7 of 7 Python snippets execute with exit 0 and produce correct, verified
output.** HTML simulations contain no external network references
(`grep -nE 'https?://|src="//'` returns nothing) and parse as well-formed HTML.

## Related files

- `documentation/learning-notes.md` — distilled per-chat insights, numbered cross-cutting
  lessons, helper catalog, and open questions.
