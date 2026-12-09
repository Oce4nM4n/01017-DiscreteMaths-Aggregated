# Derivation — Derangements Dₙ via inclusion–exclusion

## What we're deriving

`Dₙ` = number of permutations of `n` objects with **no fixed point** (no object in its original position).

```
Dₙ = n! · Σₖ₌₀ⁿ (−1)ᵏ/k!  ≈  n!/e
D₁=0, D₂=1, D₃=2, D₄=9, D₅=44
```

## First principles

Start from all `n!` permutations. We want to exclude permutations where any object stays fixed. Use inclusion–exclusion over the properties `Pᵢ`: "object i is fixed".

## Step-by-step reasoning

1. Universe: `n!` permutations.
2. For a chosen set of `k` objects to be fixed: arrange the other `n−k` freely → `(n−k)!` permutations. Choose which `k` objects: `C(n,k)`.
3. By inclusion–exclusion, subtract single fixes, add back double fixes, subtract triple fixes, … alternating:

```
Dₙ = n! − C(n,1)(n−1)! + C(n,2)(n−2)! − … + (−1)ⁿ C(n,n)·0!
```

4. Simplify each term: `C(n,k)·(n−k)! = n!/k!`. So:

```
Dₙ = n! · Σₖ₌₀ⁿ (−1)ᵏ/k!
```

5. Divide by `n!`: `Dₙ/n! = Σₖ₌₀ⁿ (−1)ᵏ/k! → e⁻¹ = 1/e` as n grows.

## Recurrence (equivalent)

`Dₙ = (n−1)(Dₙ₋₁ + Dₙ₋₂)`, with `D₁=0, D₂=1`. Derive by considering where object 1 goes.

## Numeric example

`D₄ = 4!·(1 − 1 + 1/2 − 1/6 + 1/24) = 24·(9/24) = 9`. ✓

## How to adapt when conditions change

| Condition | Formula |
|---|---|
| No fixed point (derangement) | `Dₙ` |
| Exactly `k` fixed points | `C(n,k)·Dₙ₋ₖ` |
| At least one fixed point | `n! − Dₙ` |
| Partial derangement with forbidden positions | inclusion–exclusion over forbidden slots |

## Exam reconstruction (1 minute)

1. "Nobody gets their own / no fixed point / derangement" → **Dₙ**.
2. "Exactly k people get their own" → choose which k: `C(n,k)`, derange the rest: `× Dₙ₋ₖ`.
3. Small n? List or use recurrence. Large n? `Dₙ/n! ≈ 1/e`.
4. Trap: `D₁ = 0`, not 1.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/counting.md`
- Simulation: `../../content/simulations/sim-derangement.html`
