# Binomial theorem formulae

## F25 · Binomial theorem: `(a+b)ⁿ = Σₖ₌₀ⁿ C(n,k)·aⁿ⁻ᵏ·bᵏ`

**Conditions.** Expand (a+b)ⁿ; a,b any numbers; n non-negative integer.

**Variables.** `a,b` = terms, `n` = power, `k` = index.

**When it applies.** "Expand (a+b)ⁿ", "coefficient of aⁿ⁻ᵏbᵏ".

**Why.** Choose b from exactly k of the n factors and a from the other n−k → C(n,k) ways → term C(n,k)aⁿ⁻ᵏbᵏ.

**Special case.** `(1+x)ⁿ = Σ C(n,k) xᵏ` (set a=1, b=x).

**Example.** `(a+b)³ = a³ + 3a²b + 3ab² + b³`.

**Pascal.** C(n,k) = C(n−1,k−1) + C(n−1,k).

**Trap.** Exponents sum to n; coefficient is C(n,k) not P(n,k).

**Links.** derivation: `../derivations/binomial-theorem.md`; topic: binomial-theorem.
