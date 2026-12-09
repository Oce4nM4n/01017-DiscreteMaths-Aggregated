# Theory — Inclusion–exclusion principle

## Purpose

The inclusion–exclusion principle (IEP) answers a simple-sounding question: *how many elements are in the union of several overlapping sets?* If sets are disjoint, you just add their sizes. But when they overlap, adding double-counts the shared elements. IEP fixes this by alternately adding and subtracting intersections so that **every element is counted exactly once**.

It is one of the most powerful counting techniques because it turns "count the union" (hard, because of overlaps) into "count intersections" (often easier). It also gives us a clean way to count elements with **none** of several properties — which is exactly how derangements (permutations with no fixed point) are counted.

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `A, B, C, …` | sets |
| `|A|` | cardinality (number of elements) of set A |
| `A ∪ B` | union: elements in A or B or both |
| `A ∩ B` | intersection: elements in both A and B |
| `A₁, A₂, …, Aₙ` | a collection of n sets |
| `∪ Aᵢ` | union of all the sets |
| `∩ Aᵢ` | intersection of all the sets |
| `Σ|single|` | sum of the sizes of the individual sets |
| `Σ|pair|` | sum of the sizes of all pairwise intersections |
| `Σ|triple|` | sum of the sizes of all triple intersections |
| `N` | total number of elements in the universe |
| `N(None)` | number of elements with none of several properties |
| `Dₙ` | number of derangements of n objects |

---

## Core syllabus

### Two sets

$$|A \cup B| = |A| + |B| - |A \cap B|$$

**Why subtract:** when you add `|A| + |B|`, elements in `A ∩ B` get counted twice (once in `|A|`, once in `|B|`). Subtracting `|A ∩ B|` removes the extra copy, leaving each element counted exactly once.

### Three sets

$$|A \cup B \cup C| = |A| + |B| + |C| - |A\cap B| - |A\cap C| - |B\cap C| + |A\cap B\cap C|$$

Pattern: add singles, subtract pairwise intersections, add back the triple intersection.

**Why add back the triple:** elements in all three sets were counted 3 times in the singles, then subtracted 3 times in the pairwise terms (they appear in all 3 pairwise intersections), so net count is 0. Adding `|A∩B∩C|` brings them back to 1.

### General k-set formula

$$|A_1 \cup A_2 \cup \cdots \cup A_n| = \sum |A_i| - \sum |A_i \cap A_j| + \sum |A_i \cap A_j \cap A_k| - \cdots + (-1)^{n+1} |A_1 \cap A_2 \cap \cdots \cap A_n|$$

Pattern: alternate signs. The term with `r` sets has sign `(-1)ʳ⁺¹` (positive for odd `r`, negative for even `r`).

### Why it works — the element-by-element argument

Take any element `x` that belongs to exactly `r` of the sets. Count how many times `x` is counted by the formula:

- In `Σ|single|`: counted `C(r,1)` times (once for each set containing x)
- In `Σ|pair|`: subtracted `C(r,2)` times (once for each pair of sets containing x)
- In `Σ|triple|`: added `C(r,3)` times
- …continuing up to `C(r,r)` with sign `(-1)ʳ⁺¹`

Total count for x:

$$C(r,1) - C(r,2) + C(r,3) - \cdots + (-1)^{r+1}C(r,r)$$

Using the binomial identity `(1−1)ʳ = Σₖ₌₀ʳ (-1)ᵏ C(r,k) = 0`, we get:

$$C(r,1) - C(r,2) + \cdots + (-1)^{r+1}C(r,r) = 1$$

So **every element, no matter how many sets it's in, ends up counted exactly once.** That's the whole principle in one line.

### "None" via complement — counting elements with no properties

If we want elements that have **none** of several properties `P₁, …, Pₙ`, let `Aᵢ` = set of elements with property `Pᵢ`. Then:

$$N(\text{none}) = N - |A_1 \cup A_2 \cup \cdots \cup A_n|$$

Apply IEP to the union, subtract from the total `N`. This is how derangements arise: `Aᵢ` = permutations where object `i` stays in its original position; "none" = permutations where no object stays fixed.

---

## Intuition & why — building from fundamentals

**Overlap is the enemy.** The naive sum `|A| + |B|` works only when sets are disjoint. Overlaps cause double-counting, so we must correct.

**The correction is systematic.** Subtract pairwise intersections to remove double-counting. But this over-corrects: elements in three sets were removed too many times, so add back triples. Then over-corrects the other way for elements in four sets, so subtract quadruples… The alternation never stops being "add, subtract, add, subtract" until every element lands on exactly 1.

**It's a telescoping balance.** Think of each element with membership count `r`. The binomial identity guarantees the weighted sum of its memberships collapses to exactly 1. The principle works because the binomial coefficients are *designed* to do this collapsing.

**"None" is the complement of "at least one."** `|∪ Aᵢ|` counts elements with at least one property. `N − |∪ Aᵢ|` counts elements with zero properties. This duality is why the same formula serves both "at least one" and "none" questions.

**Comparison with the pigeonhole principle:** PHP gives existence guarantees ("some box has ≥2"); IEP gives exact counts ("exactly how many are in the union"). They are complementary tools.

---

## Worked examples

### Example 1 — Two sets (students taking languages)

In a class, 30 students take French (`|F| = 30`), 25 take Spanish (`|S| = 25`), and 12 take both (`|F ∩ S| = 12`). How many take French or Spanish (or both)?

$$|F \cup S| = 30 + 25 - 12 = 43$$

So 43 students take at least one of the two languages. Without subtracting 12, we'd have said 55 — wrong, because the 12 bilingual students were counted twice.

### Example 2 — Three sets

Let `|A| = 10`, `|B| = 8`, `|C| = 7`, with `|A∩B| = 3`, `|A∩C| = 2`, `|B∩C| = 2`, and `|A∩B∩C| = 1`. Find `|A ∪ B ∪ C|`.

Add singles: `10 + 8 + 7 = 25`
Subtract pairwise: `25 − 3 − 2 − 2 = 18`
Add triple: `18 + 1 = 19`

$$|A \cup B \cup C| = 19$$

**Sanity check by element type:**
- Only A: `10 − 3 − 2 + 1 = 6`
- Only B: `8 − 3 − 2 + 1 = 4`
- Only C: `7 − 2 − 2 + 1 = 4`
- A∩B only: `3 − 1 = 2`
- A∩C only: `2 − 1 = 1`
- B∩C only: `2 − 1 = 1`
- All three: `1`

Total: `6 + 4 + 4 + 2 + 1 + 1 + 1 = 19` ✓

### Example 3 — "None" via complement (multiples of 2, 3, or 5)

How many integers from 1 to 100 are divisible by **none** of 2, 3, 5?

Let `A` = multiples of 2, `B` = multiples of 3, `C` = multiples of 5, within `{1,…,100}`.

`|A| = ⌊100/2⌋ = 50`, `|B| = ⌊100/3⌋ = 33`, `|C| = ⌊100/5⌋ = 20`
`|A∩B| = multiples of 6 = ⌊100/6⌋ = 16`
`|A∩C| = multiples of 10 = ⌊100/10⌋ = 10`
`|B∩C| = multiples of 15 = ⌊100/15⌋ = 6`
`|A∩B∩C| = multiples of 30 = ⌊100/30⌋ = 3`

Union:
`50 + 33 + 20 − 16 − 10 − 6 + 3 = 74`

So 74 numbers are divisible by 2, 3, or 5. Numbers divisible by none:

`100 − 74 = 26`

### Example 4 — Derangements D₄

A derangement of `{1,2,3,4}` is a permutation where no element stays in its original position. Count via IEP.

Total permutations: `4! = 24`.

Let `Aᵢ` = permutations fixing element `i`. We want permutations fixing none: `24 − |A₁∪A₂∪A₃∪A₄|`.

- `|Aᵢ| = 3! = 6` each (fix i, permute rest): 4 sets → `4·6 = 24`
- `|Aᵢ∩Aⱼ| = 2! = 2` each: `C(4,2) = 6` pairs → `6·2 = 12`
- `|Aᵢ∩Aⱼ∩Aₖ| = 1! = 1` each: `C(4,3) = 4` triples → `4·1 = 4`
- `|A₁∩A₂∩A₃∩A₄| = 0! = 1`

Union: `24 − 12 + 4 − 1 = 15`
None: `24 − 15 = 9`

So `D₄ = 9`. Check formula: `D₄ = 4!·(1 − 1 + 1/2 − 1/6 + 1/24) = 24·(9/24) = 9` ✓

The 9 derangements: 2143, 2341, 2413, 3142, 3412, 3421, 4123, 4312, 4321.

### Example 5 — Integers not divisible by 2 or 3, from 1 to 30

`|A| = ⌊30/2⌋ = 15`, `|B| = ⌊30/3⌋ = 10`, `|A∩B| = ⌊30/6⌋ = 5`

Union (divisible by 2 or 3): `15 + 10 − 5 = 20`
None (divisible by neither): `30 − 20 = 10`

These are: 1, 5, 7, 11, 13, 17, 19, 23, 25, 29 — exactly 10 numbers ✓

---

## Connections — how this topic links to the rest of the course

- **Binomial theorem:** the element-counting argument uses the binomial identity `Σ(-1)ᵏ C(r,k) = 0`. The derangement formula `Dₙ = n!·Σ(−1)ᵏ/k!` is essentially a binomial sum.
- **Counting / sets:** IEP is a core counting technique alongside the sum rule, product rule, and complements.
- **Probability (extension):** the probability of a union of events uses the same pattern: `P(A∪B∪C) = ΣP − ΣP(∩) + …`.
- **Number theory (extension):** counting integers not divisible by any of several primes — related to Euler's totient function and the sieve of Eratosthenes.
- **Rook polynomials / forbidden positions (extension):** counting permutations avoiding certain positions is an IEP application.

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| Forgetting to add back the triple intersection (3+ sets) | Elements in all 3 sets end up counted 0 times. | Remember the sign pattern: `+ − + − …`; odd number of sets → add. |
| Applying the 2-set formula to 3 sets | Undercounts elements in all three; misses the `+|A∩B∩C|` term. | Use the general formula whenever there are 3 or more sets. |
| Confusing "at least one" (union) with "none" (complement) | `N − |∪ Aᵢ|` vs `|∪ Aᵢ|` are different questions. | Read the question: "none" means subtract union from total. |
| Missing some pairwise intersections | With n sets there are `C(n,2)` pairs; forgetting one biases the result. | List all pairs systematically: (1,2), (1,3), …, (n−1,n). |
| Sign error on the last term | The sign of the n-way intersection is `(-1)ⁿ⁺¹`. | Check: 2 sets → subtract; 3 sets → add; 4 sets → subtract. |

---

## Core vs extension

**Core syllabus (examined):**
- 2-set formula `|A∪B| = |A| + |B| − |A∩B|`
- 3-set formula with triple intersection added back
- General k-set alternating formula
- Element-counting justification via binomial identity
- "None" via complement: `N − |∪ Aᵢ|`
- Derangements `Dₙ = n!·Σ(−1)ᵏ/k!`

**Extension (useful, not usually examined in depth):**
- IEP in probability (union of events)
- Surjections: number of surjections from n-set to k-set via IEP
- Forbidden positions / rook polynomials
- Euler's totient function via sieving
- Number of integers not divisible by any of several primes

---

## Links

- Derivation: `../derivations/inclusion-exclusion.md`
- Formula explorer: `../formula-explorer/sets.md`
- Simulation: `../../content/simulations/sim-inclusion-exclusion.html`
- Topic guide: `../../content/topics/inclusion-exclusion.md`
