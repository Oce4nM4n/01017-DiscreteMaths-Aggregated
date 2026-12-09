# Theory — Binomial theorem

## Purpose
Expand `(a+b)ⁿ` into a sum of terms `C(n,k)·aⁿ⁻ᵏ·bᵏ`. Central to counting and algebra.

## Notation

| Symbol | Meaning |
|---|---|
| `C(n,k)` or `binom nk` | binomial coefficient |
| `(a+b)ⁿ` | binomial expansion |

## Core syllabus

### Binomial theorem
`(a+b)ⁿ = Σₖ₌₀ⁿ C(n,k)·aⁿ⁻ᵏ·bᵏ`.

### Why
`(a+b)ⁿ = (a+b)(a+b)…(a+b)` (n factors). A term `aⁿ⁻ᵏbᵏ` arises by choosing `b` from exactly k factors and `a` from n−k factors: C(n,k) ways → coefficient C(n,k).

### Special case
`(1+x)ⁿ = Σ C(n,k) xᵏ` (a=1, b=x). Setting x=1: `2ⁿ = Σ C(n,k)` (total subsets). Setting x=−1: `0 = Σ (−1)ᵏ C(n,k)` (alternating sum = 0 for n≥1).

### Pascal's identity
`C(n,k) = C(n−1,k−1) + C(n−1,k)` — split on whether a distinguished factor contributes a or b.

## Worked examples

**Example.** `(a+b)³ = C(3,0)a³ + C(3,1)a²b + C(3,2)ab² + C(3,3)b³ = a³+3a²b+3ab²+b³`.

**Example.** Coefficient of `x²` in `(1+x)⁵`: `C(5,2) = 10`.

## Connections
- `Σ C(n,k) = 2ⁿ` → total subsets of n-set.
- Binomial coefficients count k-subsets — same as C(n,k).
- Appears in derangement formula Dₙ = n!·Σ(−1)ᵏ/k!.

## Common traps
- Exponents must sum to n (aⁿ⁻ᵏbᵏ).
- Coefficient is C(n,k), not P(n,k).
- `(1+x)ⁿ` vs `(x+1)ⁿ` — same, but order of terms differs.

## Core vs extension
**Core:** expansion, coefficient, (1+x)ⁿ, Pascal, ΣC(n,k)=2ⁿ.
**Extension:** generalized binomial (non-integer n), binomial distribution, generating functions.

## Links
- Derivation: `../derivations/binomial-theorem.md`
- Formula explorer: `../formula-explorer/binomial.md`
- Topic guide: `../../content/topics/binomial-theorem.md`
