# Theory — Inclusion–exclusion

## Purpose
Count the size of a union of overlapping sets by adding singles, subtracting pairwise
intersections, adding back triples, … alternating signs so every element is counted
exactly once.

## Notation

| Symbol | Meaning |
|---|---|
| `|A ∪ B ∪ C|` | size of union |
| `A∩B` | intersection |

## Core syllabus

### 2 sets
`|A ∪ B| = |A| + |B| − |A∩B|`.

### 3 sets
`|A ∪ B ∪ C| = Σ|single| − Σ|pairwise| + |A∩B∩C|`.

### k sets (general)
`|∪ Aᵢ| = Σ|single| − Σ|pair| + Σ|triple| − … + (−1)ᵏ⁺¹|∩ all|`.

## Why it works

An element in exactly r sets contributes C(r,1) − C(r,2) + C(r,3) − … + (−1)ʳ⁺¹C(r,r) = 1 (binomial identity). So every element, no matter how many sets it's in, ends up counted exactly once.

### "None" via complement
Elements with NONE of several properties = total − |union|. This is how derangements arise: n! permutations minus those fixing ≥1 object.

## Worked examples

**Example.** |A|=10,|B|=8,|C|=7, |A∩B|=3,|A∩C|=2,|B∩C|=2, |A∩B∩C|=1.
Union = 10+8+7 − 3−2−2 + 1 = 25−7+1 = **19**.

**Example.** Derangements Dₙ: start n!, subtract permutations fixing object i (C(n,1)(n−1)!), add back those fixing two (C(n,2)(n−2)!), … → Dₙ = n!·Σ(−1)ᵏ/k!.

## Common traps
- Forgetting to add back the triple intersection for 3+ sets.
- Applying 2-set formula to overlapping 3 sets (undercounts).
- Confusing "at least one" (union) with "none" (complement of union).

## Core vs extension
**Core:** 2-set, 3-set, general k-set IE; "none" via complement.
**Extension:** IE for counting surjections, derangements, forbidden positions.

## Links
- Derivation: `../derivations/inclusion-exclusion.md`
- Formula explorer: `../formula-explorer/sets.md`
- Simulation: `../../content/simulations/sim-inclusion-exclusion.html`
- Topic guide: `../../content/topics/inclusion-exclusion.md`
