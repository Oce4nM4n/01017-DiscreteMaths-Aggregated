# Topics-A report — six core cheatsheets

## Files written

| File | Slug | Main coverage |
|---|---|---|
| `content/topics/logic-and-proofs.md` | `logic-and-proofs` | Propositions, connectives, quantifiers, implication equivalences, and proof methods |
| `content/topics/sets.md` | `sets` | Set operations, complements, identities, cardinality, and option elimination |
| `content/topics/functions.md` | `functions` | Well-definedness, injectivity, surjectivity, bijections, images, and composition |
| `content/topics/number-theory.md` | `number-theory` | Divisibility, primes, factorizations, gcd/lcm, Euclid's algorithm, and Bézout coefficients |
| `content/topics/congruences.md` | `congruences` | Modular inverses, linear congruences, CRT, solution periods, and Fermat's little theorem |
| `content/topics/induction-and-recursion.md` | `induction-and-recursion` | Weak/strong induction, recurrences, structural induction, and sum identities |

Each file follows the required heading order and contains key facts, a
`Formula | When to use` table, fully reasoned worked examples, one runnable
calculator snippet, Danish terminology, and concrete multiple-choice traps.
The formulas and examples were cross-checked against Rosen 8th edition and
Beelen et al.

## Calculator additions

Added `solve_linear_congruence(a, b, m)` to `src/discrete_tools.py`.

- Returns `(residue, period)` for `x ≡ residue (mod period)`.
- Returns `None` when `gcd(a, m)` does not divide `b`.
- Uses the reduced modulus `m / gcd(a, m)` as the solution period.
- Raises `ValueError` for a non-positive modulus.

Added the corresponding pytest coverage in `tests/test_discrete_tools.py`.
The implementation was developed test-first: the targeted test first failed
because the function was absent, then passed after the additive implementation.

## Verification

- Every fenced Python snippet was executed in a separate Python process with
  `PYTHONPATH=src`; all six passed.
- The new solver was checked against brute force for all tested
  `-20 <= a,b <= 20` and `1 <= m < 30`.
- Structural and mathematical spot-check scripts passed for all six topics.
- `rtk git diff --check` passed.
- `.venv/bin/python -m pytest tests/ -q` → **69 passed in 1.40s**.

## Concerns

No unresolved content concerns remain. The shared working tree contains
concurrent uncommitted work from other agents; it was left intact, and the
calculator/test changes in this assignment are additive only. No commit, push,
branch, PDF, or `.gitignore` change was made.
