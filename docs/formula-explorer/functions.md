# Functions formulae

## F27 · All functions: `mⁿ`

**Conditions.** n-element domain → m-element codomain; each domain element independently picks one of m outputs.

**Variables.** `n` = domain size, `m` = codomain size.

**When it applies.** "Functions from {1..n} to {1..m}", distinct balls into distinct boxes (any number per box).

**Why.** n independent choices, each m options → mⁿ. Exponent is n (domain/balls).

**Example.** `{1,2,3} → {a,b}` = 2³ = 8.

**Trap.** Exponent is domain size n, not codomain m. So 2³ not 3².

---

## F6 · Injective functions: `P(m,n) = m!/(m−n)!` (m≥n); 0 if n>m

**Conditions.** n→m, outputs distinct (one-to-one).

**Variables.** `n` = domain, `m` = codomain.

**When it applies.** "Injective / one-to-one / distinct outputs / one per box".

**Why.** Assign domain element 1: m options, element 2: m−1, … element n: m−n+1 → product.

**Example.** `{1,2,3} → {a,b,c,d}` injective = P(4,3) = 24.

**Trap.** If n>m → 0 (pigeonhole).

---

## F18 · Surjective functions: `Σⱼ₌₀ᵐ (−1)ʲ·C(m,j)·(m−j)ⁿ`

**Conditions.** n→m onto; every codomain value hit.

**Why.** Total mⁿ minus functions missing ≥1 value (inclusion–exclusion over missing values).

**Example.** `{1,2,3} → {a,b}` onto = 2³ − C(2,1)·1³ = 8−2 = 6.

**Links.** derivation: `../derivations/functions-injections-surjections.md`.

---

## Summary: which function count?

| Condition | Formula |
|---|---|
| Any function n→m | mⁿ |
| Injective (distinct outputs) | P(m,n), 0 if n>m |
| Surjective (onto, every value hit) | IE formula F18 |
| Bijective (n=m) | n! |
