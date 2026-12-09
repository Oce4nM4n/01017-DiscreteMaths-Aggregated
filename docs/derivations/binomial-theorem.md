# Derivation — Binomial theorem

## What we're deriving

`(a + b)ⁿ = Σₖ₌₀ⁿ C(n,k) aⁿ⁻ᵏ bᵏ`.

## First principles

`(a+b)ⁿ = (a+b)(a+b)…(a+b)` (n factors). Expanding means choosing `a` or `b` from each factor.

## Step-by-step reasoning

1. To get a term `aⁿ⁻ᵏ bᵏ`, choose `b` from exactly `k` of the `n` factors and `a` from the other `n−k`.
2. Number of ways to choose which `k` factors contribute `b`: `C(n,k)`.
3. Each such choice gives `aⁿ⁻ᵏ bᵏ`, and all such terms are identical, so add them: `C(n,k)·aⁿ⁻ᵏ bᵏ`.
4. Sum over `k = 0 … n`:

```
(a+b)ⁿ = Σₖ₌₀ⁿ C(n,k) aⁿ⁻ᵏ bᵏ.
```

## Pascal connection

`C(n,k) = C(n−1,k−1) + C(n−1,k)` — split on whether a particular factor contributes `a` or `b`.

## Numeric example

`(a+b)³ = C(3,0)a³ + C(3,1)a²b + C(3,2)ab² + C(3,3)b³ = a³ + 3a²b + 3ab² + b³`. ✓

## Exam reconstruction (1 minute)

1. "Expand (a+b)ⁿ" or "coefficient of aⁿ⁻ᵏbᵏ" → binomial theorem.
2. Coefficient of `aⁿ⁻ᵏbᵏ` is `C(n,k)`.
3. `(1+x)ⁿ = Σ C(n,k) xᵏ` — set `a=1, b=x`.
4. Trap: exponents sum to n; coefficient is `C(n,k)` not `P(n,k)`.

## Links

- Topic guide: `../../content/topics/binomial-theorem.md`
