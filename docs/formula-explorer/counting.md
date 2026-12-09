# Counting formulae & cases

Detailed reference for every counting formula family, including all case variants.
Each entry: conditions, variables, when/why it applies, two worked examples, related formulas.

---

## F1 · Factorial: `n!`

**Conditions.** n distinct objects arranged in a row; order matters; all n used; no replacement.

**Variables.** `n` = number of distinct objects.

**When it applies.** Ordering n distinct objects in a sequence (books on a shelf, race results).

**Why.** n choices for the first slot, n−1 for the second, …, 1 for the last → n·(n−1)·…·1 = n!.

**Examples.**
1. Order 4 distinct books on a shelf: `4! = 24`.
2. Order 0 objects (empty arrangement): `0! = 1` (one way to arrange nothing).

**Related.** P(n,k) = n!/(n−k)! generalizes to selecting k of n. Circular (n−1)! = n!/n.

**Links.** derivation: `../derivations/permutations-combinations.md`; topic: `../../content/topics/counting.md`.

---

## F2 · Permutation: `P(n,k) = n!/(n−k)!`

**Conditions.** n distinct objects; choose and order k of them; no replacement; order matters.

**Variables.** `n` = pool size, `k` = number selected/ordered.

**When it applies.** "First/second/third", president-VP-secretary, ranking, any ordered selection.

**Why.** k slots; slot 1 has n options, slot 2 has n−1, … slot k has n−k+1 → product = n!/(n−k)!.

**Examples.**
1. President, VP, secretary from 8 people: `P(8,3) = 8·7·6 = 336`.
2. Arrange 3 of 5 books on a display shelf: `P(5,3) = 5·4·3 = 60`.

**Related.** C(n,k) = P(n,k)/k! (drop order). n! = P(n,n).

**Trap.** Order matters → P; order doesn't → C. "Committee" = C; "officers" = P.

**Links.** derivation: `../derivations/permutations-combinations.md`; topic: `../../content/topics/counting.md`.

---

## F3 · Combination: `C(n,k) = n!/(k!(n−k)!)`

**Conditions.** n distinct objects; choose k unordered; no replacement; order doesn't matter.

**Variables.** `n` = pool size, `k` = number chosen.

**When it applies.** "Choose / select / committee / hand / subset" where roles are identical.

**Why.** P(n,k) counts ordered; each unordered group counted k! times → divide by k!.

**Examples.**
1. Choose 3 of 7 students: `C(7,3) = 35`.
2. Choose 5 cards from 52: `C(52,5) = 2,598,960`.

**Related.** Symmetry C(n,k)=C(n,n−k). Multichoose C(n+k−1,k) for replacement.

**Trap.** Don't use P when order irrelevant (overcounts by k!). Don't use C when order matters (undercounts).

**Links.** derivation: `../derivations/permutations-combinations.md`; topic: `../../content/topics/counting.md`.

---

## F7 · Circular arrangement (rotations identified): `(n−1)!`

**Conditions.** n distinct objects around a circle; rotations regarded as identical; reflections still distinct; n≥1.

**Variables.** `n` = number of distinct objects/seats.

**When it applies.** Round table, necklace where clasp fixes orientation, "relative order matters".

**Why.** n! linear arrangements; each circular seating = n rotations → divide by n → n!/n = (n−1)!. Equivalently fix one object, arrange n−1 relative to it.

**Examples.**
1. Seat 6 people at a round table: `(6−1)! = 120`.
2. Seat 4 people around a table: `(4−1)! = 6`.

**Related.** Bracelet (n−1)!/2 if reflections identified. Row n! if seats numbered.

**Trap.** Don't answer n! for a plain round table — rotations identified means (n−1)!.

**Links.** derivation: `../derivations/circular-arrangements.md`; sim: `../../content/simulations/sim-circular.html`.

---

## F8 · Bracelet / necklace: `(n−1)!/2` (n≥3)

**Conditions.** n distinct objects; rotations AND reflections identified; flipping allowed; n≥3.

**Variables.** `n` = number of distinct objects.

**When it applies.** Necklace/bracelet that can be turned over; "clockwise = counterclockwise".

**Why.** Each circular seating counted twice (clockwise and counter-clockwise) → divide circular count by 2.

**Examples.**
1. Bracelet with 6 distinct beads: `(6−1)!/2 = 60`.
2. Necklace with 4 beads, flipping allowed: `(4−1)!/2 = 3`.

**Related.** Circular (n−1)! if reflections distinct.

**Trap.** Only divide by 2 if the problem says flipping/necklace/bracelet. Ordinary round-table seating keeps reflections distinct.

**Links.** derivation: `../derivations/circular-arrangements.md`; sim: `../../content/simulations/sim-circular.html`.

---

## F11 · Derangement: `Dₙ = n!·Σₖ₌₀ⁿ (−1)ᵏ/k!`

**Conditions.** n distinct objects; permutation with NO fixed point (no object in original position).

**Variables.** `n` = number of objects.

**When it applies.** "Nobody gets their own", "derangement", "permutation without fixed points".

**Why.** Inclusion–exclusion over "object i fixed": start n!, subtract single fixes C(n,1)(n−1)!, add back double fixes C(n,2)(n−2)!, … → n!·Σ(−1)ᵏ/k! ≈ n!/e.

**Examples.**
1. D₄ = 24·(1−1+1/2−1/6+1/24) = 9.
2. D₅ = 44 (D₅/5! = 44/120 ≈ 0.367 → 1/e).

**Related.** Exactly k fixed points: C(n,k)·Dₙ₋ₖ. Recurrence Dₙ=(n−1)(Dₙ₋₁+Dₙ₋₂).

**Trap.** D₁=0 (one object must fix itself), not 1. Dₙ ≠ (n−1)!.

**Links.** derivation: `../derivations/derangements.md`; sim: `../../content/simulations/sim-derangement.html`.

---

## F12 · Exactly k fixed points: `C(n,k)·Dₙ₋ₖ`

**Conditions.** n distinct objects; exactly k objects fixed, remaining n−k deranged.

**Variables.** `n` = total objects, `k` = number fixed.

**When it applies.** "Exactly k people get their own notebook/hat back".

**Why.** Choose which k are fixed: C(n,k). Derange the other n−k: Dₙ₋ₖ. Multiply (independent).

**Examples.**
1. Exactly 1 of 4 gets own hat: `C(4,1)·D₃ = 4·2 = 8`.
2. Exactly 2 of 5 fixed: `C(5,2)·D₃ = 10·2 = 20`.

**Related.** Dₙ (k=0). At least one fixed: n! − Dₙ.

**Links.** derivation: `../derivations/derangements.md`.

---

## F9 · Stars & bars, empty allowed: `C(n+m−1, m−1)`

**Conditions.** n identical balls, m distinct boxes, boxes may be empty.

**Variables.** `n` = identical balls, `m` = distinct boxes.

**When it applies.** "Identical candies to distinct children", "solutions to x₁+…+xₘ=n in nonnegative integers".

**Why.** n stars + (m−1) bars; choose bar positions among n+m−1 symbols → C(n+m−1, m−1).

**Examples.**
1. 5 identical candies, 3 distinct children: `C(5+3−1,3−1) = C(7,2) = 21`.
2. 3 identical balls, 4 distinct boxes: `C(3+4−1,4−1) = C(6,3) = 20`.

**Related.** Nonempty version C(n−1,m−1). Distinct balls → mⁿ.

**Trap.** Distinct balls → mⁿ (exponent = balls). Identical → stars & bars. Don't swap n and m.

**Links.** derivation: `../derivations/stars-and-bars.md`; sim: `../../content/simulations/sim-balls-boxes.html`.

---

## F10 · Stars & bars, nonempty: `C(n−1, m−1)` (n≥m)

**Conditions.** n identical balls, m distinct boxes, every box nonempty.

**Variables.** `n` = identical balls, `m` = distinct boxes, need n≥m.

**When it applies.** "Each child gets at least one", "positive integer solutions".

**Why.** Reserve 1 ball per box (uses m), distribute remaining n−m freely: C((n−m)+m−1, m−1) = C(n−1, m−1). If n<m → 0.

**Examples.**
1. 5 identical candies, 3 children, each ≥1: `C(5−1,3−1) = C(4,2) = 6`.
2. 3 identical balls, 5 boxes, each ≥1: impossible → `0` (3<5).

**Links.** derivation: `../derivations/stars-and-bars.md`.

---

## F13 · Multinomial: `n!/(m₁!·…·mᵣ!)`

**Conditions.** n objects, r types, mᵢ indistinguishable objects of type i, Σmᵢ=n.

**Variables.** `n` = total objects, `mᵢ` = count of type i.

**When it applies.** "Arrange letters of [word] with repeated letters", colored balls with repeats.

**Why.** n! distinct arrangements; divide by mᵢ! for each type's internal permutations (uniform overcount).

**Examples.**
1. "MISSISSIPPI" (M=1,I=4,S=4,P=2): `11!/(1!·4!·4!·2!) = 34,650`.
2. "AAA": `3!/3! = 1`.

**Links.** derivation: `../derivations/multinomial.md`.

---

## F14 · Adjacency, row, together: `2·(n−1)!`

**Conditions.** n distinct objects in a row; two specified A,B adjacent.

**Variables.** `n` = total objects.

**When it applies.** "A and B sit together / next to each other in a row".

**Why.** Glue A,B into one block → (n−1) entities → (n−1)! arrangements; A/B swap inside block: ×2.

**Examples.**
1. 5 people in a row, A and B together: `2·4! = 48`.
2. 6 people, A and B together: `2·5! = 240`.

**Related.** Not adjacent: n! − 2·(n−1)!.

**Links.** derivation: `../derivations/sum-product-rule.md` (block method); sim: `../../content/simulations/sim-adjacency.html`.

---

## F15 · Adjacency, row, NOT together: `n! − 2·(n−1)!`

**Conditions.** n distinct objects in a row; A and B not adjacent.

**Why.** Total n! minus together cases 2·(n−1)!.

**Examples.**
1. 5 people, A and B separated: `120 − 48 = 72`.

**Links.** sim: `../../content/simulations/sim-adjacency.html`.

---

## F16 · Adjacency, circle, together: `2·(n−2)!` (n≥2)

**Conditions.** n distinct around a circle; A and B adjacent.

**Why.** Circular block: (n−1) entities around circle = (n−2)!; ×2 internal swap.

**Examples.**
1. 5 at round table, A and B together: `2·3! = 12`.

**Links.** sim: `../../content/simulations/sim-adjacency.html`.

---

## F17 · Adjacency, circle, NOT together: `(n−1)! − 2·(n−2)!`

**Conditions.** n distinct around a circle; A and B not adjacent.

**Why.** Circular total (n−1)! minus together 2·(n−2)!.

**Examples.**
1. 5 at round table, A and B separated: `4! − 2·3! = 24 − 12 = 12`.

**Links.** sim: `../../content/simulations/sim-adjacency.html`.

---

## F18 · Surjections (onto): `Σⱼ₌₀ᵐ (−1)ʲ·C(m,j)·(m−j)ⁿ`

**Conditions.** n-element domain → m-element codomain, every codomain value hit.

**Variables.** `n` = domain size, `m` = codomain size.

**When it applies.** "Onto function / surjection / every value used".

**Why.** Total mⁿ; inclusion–exclusion over "value j missing": subtract C(m,1)(m−1)ⁿ, add C(m,2)(m−2)ⁿ, …

**Examples.**
1. `{1,2,3} → {a,b}` onto: `2³ − C(2,1)·1³ = 8 − 2 = 6`.
2. `{1,2,3,4} → {a,b}` onto: `2⁴ − 2·1⁴ = 16 − 2 = 14`.

**Related.** All functions mⁿ. Injective P(m,n).

**Links.** derivation: `../derivations/functions-injections-surjections.md`.

---

## F4/F5 · Functions: `mⁿ`

**Conditions.** n-element domain → m-element codomain; each domain element independently picks one of m outputs.

**Variables.** `n` = domain size, `m` = codomain size.

**When it applies.** "Functions from {1..n} to {1..m}", "distinct balls into distinct boxes any number".

**Why.** n independent choices, each with m options → mⁿ. Exponent is n (domain/balls), not m.

**Examples.**
1. `{1,2,3} → {a,b}`: `2³ = 8`.
2. 4 distinct toys, 3 distinct boxes: `3⁴ = 81`.

**Trap.** Confusing mⁿ with nᵐ — exponent is number of independent choosers (domain/balls).

**Links.** derivation: `../derivations/functions-injections-surjections.md`; sim: `../../content/simulations/sim-balls-boxes.html`.

---

## F26 · Powerset: `2ⁿ`

**Conditions.** All subsets of an n-element set (including ∅ and itself).

**Variables.** `n` = set size.

**When it applies.** "How many subsets", binary strings of length n.

**Why.** Each element independently in or out → 2ⁿ.

**Examples.**
1. Subsets of {a,b,c}: `2³ = 8`.
2. Binary strings length 4: `2⁴ = 16`.

**Links.** topic: `../../content/topics/sets.md`.

---

## F19 · Inclusion–exclusion, 2 sets: `|A|+|B|−|A∩B|`

**Conditions.** Two finite sets; want size of union.

**Why.** |A|+|B| double-counts A∩B → subtract once.

**Examples.**
1. |A|=10,|B|=8,|A∩B|=3 → union = 15.

**Related.** 3-set: Σsingle − Σpair + triple. Sets topic guide.

**Links.** derivation: `../derivations/inclusion-exclusion.md`; sim: `../../content/simulations/sim-inclusion-exclusion.html`.

---
