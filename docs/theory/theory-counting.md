# Theory — Counting

## Purpose
Counting answers "how many ways?" by identifying the objects, whether order matters,
whether repetition is allowed, and which restrictions hold — then choosing the right
rule. Everything here follows from two rules: the sum rule and the product rule.

## Notation

| Symbol | Meaning |
|---|---|
| `n!` | n factorial = n·(n−1)·…·1 |
| `P(n,k)` | permutations of k from n = n!/(n−k)! |
| `C(n,k)` or `binom nk` | combinations of k from n = n!/(k!(n−k)!) |
| `Dₙ` | derangements of n |
| `mⁿ` | functions from n-set to m-set |
| `∪, ∩, \` | union, intersection, set difference |

## Core syllabus

### Sum rule
If a task can be done in one of t mutually exclusive ways, with Nᵢ ways for alternative i, the total is N₁+…+Nₜ. Use for "OR / either/or" where cases don't overlap.

### Product rule
For m sequential independent choices with n₁,…,nₘ options, total = n₁·…·nₘ. Use for "AND / then / sequence". If a later choice depends on an earlier one, split into cases first.

### Bijection principle
Two finite sets have the same size iff there's a one-to-one correspondence. Count an awkward set by matching it to an easier one.

### Permutations & combinations
- `P(n,k) = n!/(n−k)!` — ordered selection of k distinct from n.
- `C(n,k) = n!/(k!(n−k)!)` — unordered selection of k from n.
- `C(n,k) = C(n,n−k)` (symmetry: choosing k to include = choosing n−k to exclude).

### Circular arrangements
- Rotations identified: `(n−1)!`.
- Reflections also identified (bracelet, n≥3): `(n−1)!/2`.

### Functions & distributions
- All functions n→m: `mⁿ` (exponent is domain size n).
- Injective n→m: `P(m,n)`, 0 if n>m.
- Distinct balls, distinct boxes, any number: `mⁿ`.
- Identical balls, distinct boxes, empty allowed: `C(n+m−1, m−1)` (stars & bars).
- Identical balls, distinct boxes, nonempty: `C(n−1, m−1)` (n≥m).

### Derangements
`Dₙ = n!·Σₖ₌₀ⁿ(−1)ᵏ/k! ≈ n!/e` — permutations with no fixed point. D₁=0, D₂=1, D₃=2, D₄=9.

### Powerset
2ⁿ subsets of an n-set; 2ⁿ−1 nonempty.

## Intuition & why

- **Sum vs product:** sum counts *alternatives* (pick one case); product counts *sequential independent choices* (pick one from each step). "Committee with 2 math OR 3 math" → add. "2 math AND 1 other" → multiply.
- **Why divide by k! in C(n,k):** P(n,k) counts each unordered group k! times (all internal orderings); divide to remove the uniform overcount.
- **Why (n−1)! circular:** each circular seating appears n times among linear arrangements (n rotations) → divide by n. Or fix one object to kill rotation.
- **Stars & bars:** n identical stars + (m−1) bars; choose bar positions → C(n+m−1, m−1).

## Worked examples

**Example.** Committee of 3 from 4 math + 3 other students, at least 2 math.
- Exactly 2 math: C(4,2)·C(3,1) = 6·3 = 18. Exactly 3 math: C(4,3)·C(3,0) = 4. Disjoint → add: 18+4 = **22**.

**Example.** 6 people round table, rotations same: **(6−1)! = 120**, not 720.

**Example.** 5 identical candies, 3 distinct children: **C(7,2) = 21**.

## Connections
- Combinations with repetition = stars & bars = C(n+k−1,k).
- Derangements via inclusion–exclusion from n!.
- C(n,k) = P(n,k)/k!.

## Common traps
- Using C(n,k) when order matters (committee vs officers).
- Applying product rule to dependent later choices (case-split first).
- Answering n! for round table (use (n−1)!).
- Confusing mⁿ with nᵐ (exponent = domain/balls).
- Computing 2ⁿ−1 when empty set allowed (use 2ⁿ).

## Core vs extension
**Core:** sum/product rule, P(n,k), C(n,k), mⁿ, (n−1)!, stars & bars, Dₙ, powerset.
**Extension:** multinomial, surjections, exactly-k-fixed-points, restricted permutations with multiple adjacency constraints.

## Links
- Derivations: `../derivations/sum-product-rule.md`, `permutations-combinations.md`, `circular-arrangements.md`, `derangements.md`, `stars-and-bars.md`, `functions-injections-surjections.md`
- Formula explorer: `../formula-explorer/counting.md`
- Simulations: `../../content/simulations/sim-circular.html`, `sim-adjacency.html`, `sim-derangement.html`, `sim-balls-boxes.html`
- Topic guide: `../../content/topics/counting.md`
