# Theory — Sets

## Purpose
Sets and set algebra: union, intersection, complement, difference, distributivity,
powerset, inclusion-exclusion. The language for talking about collections.

## Notation

| Symbol | Meaning |
|---|---|
| `∪, ∩, \, ⊂, ⊆` | union, intersection, difference, subset |
| `Ā, Aᶜ` | complement of A |
| `∅` | empty set |
| `U` | universal set |
| `2^A` or `P(A)` | powerset of A |
| `|A|` | cardinality (size) of A |

## Core syllabus

### Set algebra
- `A \ B = A ∩ Ā` (set difference = intersection with complement).
- Distributivity: `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)`; `(B\A) ∪ (C\A) = (B ∪ C) \ A`.
- De Morgan: `¬(A∪B) = Ā∩B̄`, `¬(A∩B) = Ā∪B̄`.
- `A ∪ B = B ∪ A`, `A ∩ B = B ∩ A` (commutative); associative laws.

### Powerset
- n-element set has 2ⁿ subsets (each element independently in/out).
- Nonempty subsets: 2ⁿ−1.

### Inclusion–exclusion (2 sets)
`|A ∪ B| = |A| + |B| − |A∩B|` (intersection double-counted → subtract once).

## Why it works

- **Set difference as complement:** `x ∈ A\B` iff `x∈A` and `x∉B` iff `x∈A∩Ā`.
- **Distributivity:** expand via `X\Y = X∩¬Y` and Boolean distributivity, or prove by double inclusion (each side ⊆ the other).
- **Powerset 2ⁿ:** each of n elements makes an independent in/out choice.

## Worked examples

**Example.** `(B\A) ∪ (C\A) = ?`
`(B∩Ā) ∪ (C∩Ā) = (B∪C)∩Ā = (B∪C)\A`. Factor out Ā via distributivity.

**Example.** `A ∩ (B ∪ C) = ?` → `(A∩B) ∪ (A∩C)` by distributivity.

**Example.** Subsets of {a,b,c} = 2³ = 8; nonempty = 7.

## Connections
- Inclusion–exclusion generalizes to 3+ sets (alternating sum).
- Powerset relates to binary strings (each subset ↔ inclusion indicator).
- Set difference underpins "A and B not adjacent" complement counting.

## Common traps
- `(U−(A∩B)) ∩ (U−(A∩C))` is NOT `A∩(B∪C)` — it simplifies to `¬A ∪ (¬B∩¬C)`.
- Confusing complement side: `Ā∩(B∪C)` ≠ `A∩(B∪C)`.
- `|A∪B| ≠ |A|+|B|` unless disjoint.

## Core vs extension
**Core:** union/intersection/difference/complement, distributivity, De Morgan, powerset, 2-set IE.
**Extension:** 3-set+ IE, Cartesian products, indexed families, countable/uncountable.

## Links
- Derivation: `../derivations/inclusion-exclusion.md`
- Formula explorer: `../formula-explorer/sets.md`
- Topic guide: `../../content/topics/sets.md`
