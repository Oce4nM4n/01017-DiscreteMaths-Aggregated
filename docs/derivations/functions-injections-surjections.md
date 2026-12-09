# Derivation — Functions, injections, surjections

## What we're deriving

- All functions `A → B` (|A|=n, |B|=m): `mⁿ`.
- Injective functions: `P(m,n) = m!/(m−n)!` (m ≥ n), else `0`.
- Surjective (onto) functions: `Σⱼ₌₀ᵐ (−1)ʲ C(m,j)(m−j)ⁿ` (inclusion–exclusion).

## First principles

A function assigns each of `n` domain elements to one of `m` codomain elements. Choices are independent across domain elements.

## Step-by-step reasoning

### All functions

Each of the `n` domain elements independently has `m` output choices → `m·m·…·m` (n factors) = `mⁿ`. **The exponent is n (domain size), not m.**

### Injective

Outputs must be distinct. Assign to domain element 1: `m` options; element 2: `m−1`; … element n: `m−n+1`. Product = `m·(m−1)·…·(m−n+1) = P(m,n) = m!/(m−n)!`. If `n > m`, impossible → `0` (pigeonhole).

### Surjective — inclusion–exclusion

Total functions `mⁿ`. Subtract functions missing at least one codomain value. Property Qⱼ: "value j is not in the image". For a chosen set of j missing values, functions map into the remaining `m−j` values: `(m−j)ⁿ`. Choose which j values missing: `C(m,j)`.

```
Surjections = Σⱼ₌₀ᵐ (−1)ʲ C(m,j)(m−j)ⁿ.
```

## Numeric example

Functions `{1,2,3} → {a,b}`: `2³ = 8`. (Not `3²=9` — exponent is domain size 3.)

Injective `{1,2,3} → {a,b,c,d}`: `P(4,3) = 4·3·2 = 24`.

## Exam reconstruction (1 minute)

1. "Functions from n-element set to m-element set" → `mⁿ`.
2. "Injective / one-to-one / distinct outputs" → `P(m,n)`; `0` if `n>m`.
3. "Surjective / onto / every value hit" → inclusion–exclusion formula.
4. Trap: exponent is domain size n; check `n≤m` for injective.

## Links

- Topic guide: `../../content/topics/functions.md`
