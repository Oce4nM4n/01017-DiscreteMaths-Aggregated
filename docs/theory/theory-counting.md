# Theory — Counting

## Purpose

Counting answers the question "How many ways are there?" The trick is rarely to list everything and tally it by hand. Instead, you identify the objects being counted, ask whether order matters, whether repetition is allowed, and what restrictions apply — then choose the right rule.

Everything in this course follows from **two rules**: the sum rule (for alternatives) and the product rule (for sequential independent choices). From these two rules come permutations, combinations, functions, arrangements around a circle, stars and bars, derangements, and more.

**Why it matters.** Counting is the heart of combinatorics and underlies probability (you need the number of outcomes to compute a probability), the analysis of algorithms (how many steps?), and many discrete structures. Fluency with `P(n, k)`, `C(n, k)`, `mⁿ`, and stars-and-bars is expected.

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `n!` | **n factorial**: `n·(n−1)·…·1`, with `0! = 1` | `4! = 24` |
| `P(n, k)` | **Permutations**: ordered selection of k distinct items from n | `P(5,2) = 20` |
| `C(n, k)` or `binom(n,k)` | **Combinations**: unordered selection of k items from n | `C(5,2) = 10` |
| `Dₙ` | **Derangements**: permutations of n with no fixed point | `D₄ = 9` |
| `mⁿ` | Functions from an n-set to an m-set | `2³ = 8` |
| `∪, ∩, \` | Union, intersection, set difference (from sets) | — |
| `n`, `k`, `m` | Sizes of sets / numbers of items / number of boxes | — |

**Factorial convention:** `0! = 1` (there is exactly one way to arrange zero things: do nothing). This makes formulas like `C(n, n) = n!/(n!·0!) = 1` work.

## Core syllabus

### 1. The sum rule

If a task can be done in one of `t` **mutually exclusive** (non-overlapping) ways, and alternative `i` can be done in `Nᵢ` ways, then the total number of ways is
$$N_1 + N_2 + \dots + N_t.$$

Use the sum rule for **"OR" / either/or** situations where the cases do not overlap. "Mutually exclusive" is essential: if cases overlap, adding double-counts the overlap — that's exactly what inclusion–exclusion corrects (see sets).

*Why:* Each outcome belongs to exactly one alternative, so counting each alternative separately and adding counts every outcome exactly once.

### 2. The product rule

For `m` sequential choices where choice `i` has `nᵢ` options and the options do not depend on earlier choices (independent), the total is
$$n_1 \cdot n_2 \cdot \dots \cdot n_m.$$

Use the product rule for **"AND" / then / sequence** situations. If a later choice *depends* on an earlier one, split into cases first so that within each case the choices are independent, then apply the product rule inside each case and add across cases (sum rule).

*Why:* For each option of the first choice, there are `n₂` options for the second, giving `n₁·n₂` pairs; then `n₃` for each pair, etc.

### 3. The bijection principle

Two finite sets have the same size **iff** there is a one-to-one correspondence (bijection) between them. To count an awkward set, match it element-for-element with an easier-to-count set.

*Why:* A bijection pairs every element of one set with exactly one element of the other, so they must have the same number of elements. This is the idea behind `C(n, k) = C(n, n−k)` (choosing k to include = choosing n−k to exclude) and many shortcuts.

### 4. Permutations and combinations

**Permutations `P(n, k)`:** the number of ordered selections of k distinct items from n.
$$P(n, k) = \frac{n!}{(n-k)!} = n \cdot (n-1) \cdot \dots \cdot (n-k+1).$$

*Why:* For the first position you have n options, the second n−1 (cannot reuse), … the kth position `n−k+1` options. Multiply.

**Combinations `C(n, k)`:** the number of unordered selections of k items from n.
$$C(n, k) = \binom{n}{k} = \frac{n!}{k!(n-k)!}.$$

*Why divide by k!?* `P(n, k)` counts each unordered group of k items exactly k! times (once for each internal ordering). Every group appears uniformly k! times, so divide by k! to remove the overcount: `C(n, k) = P(n, k)/k!`.

**Symmetry:** `C(n, k) = C(n, n−k)`. Choosing k items to include is the same as choosing n−k items to leave out — a bijection.

Relationship: `P(n, k) = C(n, k) · k!` (choose the group, then order it).

### 5. Circular arrangements

When k items are arranged around a circle and **rotations are considered the same**, the count is `(k − 1)!`.

*Why:* Each circular arrangement appears `k` times among linear arrangements (once for each rotation — you could start reading at any of the k positions). So divide the linear count `k!` by `k`: `k!/k = (k−1)!`. Equivalently, fix one item at a position to kill the rotation, then arrange the remaining k−1 linearly.

If **reflections are also identified** (a bracelet that can be flipped, k ≥ 3), divide by 2 as well: `(k − 1)! / 2`.

### 6. Functions and distributions

**All functions from an n-set to an m-set:** `mⁿ`. Each of the n domain elements chooses one of m outputs — n independent m-way choices (product rule). The exponent is the domain size n.

**Injective functions n → m:** `P(m, n)` if `n ≤ m`, else 0 (pigeonhole).

These reappear as distributions:
- **Distinct balls, distinct boxes, any number per box:** `mⁿ` (each ball chooses a box — a function from balls to boxes).
- **Distinct balls, distinct boxes, at most one per box:** `P(m, n)` (injective) — only if `n ≤ m`.

### 7. Stars and bars (identical balls, distinct boxes)

**n identical balls into m distinct boxes, empty boxes allowed:**
$$\binom{n + m - 1}{m - 1} = \binom{n + m - 1}{n}.$$

**n identical balls into m distinct boxes, no empty boxes (each box nonempty), n ≥ m:**
$$\binom{n - 1}{m - 1}.$$

*Why (stars and bars):* Represent the n identical balls as `n` stars in a row. To split them into m boxes, place `m − 1` identical bars in the gaps between/around stars; the stars before bar 1 go to box 1, between bar 1 and 2 to box 2, etc. You have `n + m − 1` positions total and choose where the `m − 1` bars go: `C(n + m − 1, m − 1)`. Every choice of bar positions gives a valid distribution and vice versa — a bijection.

For nonempty boxes: first put one ball in each box (uses m balls), then distribute the remaining `n − m` balls freely: `C((n−m) + m − 1, m − 1) = C(n − 1, m − 1)`.

### 8. Derangements

`Dₙ` = number of permutations of n items with **no fixed point** (no item stays in its original position).
$$D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} \approx \frac{n!}{e}.$$

Values: `D₁ = 0`, `D₂ = 1`, `D₃ = 2`, `D₄ = 9`, `D₅ = 44`.

*Why (inclusion–exclusion):* Start with all `n!` permutations. Subtract those fixing at least one position: choose j positions to fix (`C(n, j)`), permute the rest `((n−j)!)`, and alternate signs so permutations fixing multiple positions are counted correctly. This gives the sum above. As n grows, `Dₙ/n! → 1/e ≈ 0.368` — about 37% of random permutations have no fixed point.

### 9. Powerset

An n-set has `2ⁿ` subsets (each element independently in or out — product rule with n binary choices). Nonempty subsets: `2ⁿ − 1`. Subsets of size exactly k: `C(n, k)`.

## Intuition & why

**Sum vs product:** Sum counts **alternatives** ("pick exactly one of these cases"); product counts **sequential independent choices** ("pick one from step 1 AND one from step 2"). "A committee with 2 math majors OR 3 math majors" → add the cases. "A committee with 2 math majors AND 1 other student" → multiply.

**Why divide by k! in C(n, k):** Ordered selection counts every unordered group k! times, once per internal order. Since the overcount is uniform (exactly k! for every group), dividing by k! is exact — no approximation, no case needed.

**Why (n−1)! for circles:** Rotations don't create new arrangements. Each circle corresponds to k linear lists (one per starting point), so divide linear arrangements `k!` by `k`. Or fix one person to remove rotational freedom.

**Why stars and bars:** Identical balls mean only the *counts per box* matter, not which ball. Bars mark the boundaries between boxes in a line of stars; choosing bar positions bijects to distributions.

**Where multiplication/division/subtraction/symmetry come from:** Multiplication (product rule) builds combinations by independent steps; division corrects uniform overcounting (combinations from permutations, circular from linear); subtraction corrects overlap (inclusion–exclusion, complement counting); symmetry (`C(n,k)=C(n,n−k)`, `(B∪C)\A`) lets you count the easier side.

**Complement counting:** Often easiest to count "total − none." "At least one" = total − "none." This is a set idea applied to counting.

## Worked examples

### Example 1 — Committee with "at least" (sum rule)

A committee of 3 is chosen from 4 math students and 3 other students, with **at least 2 math** students.

The cases are disjoint (exactly 2 math vs exactly 3 math), so add:

- Exactly 2 math: choose 2 of 4 math and 1 of 3 others: `C(4,2) · C(3,1) = 6 · 3 = 18`.
- Exactly 3 math: choose 3 of 4 math and 0 of 3 others: `C(4,3) · C(3,0) = 4 · 1 = 4`.

Total: `18 + 4 = 22`. ✓

### Example 2 — Circular table

6 people sit around a round table; rotations count as the same.

`(6 − 1)! = 5! = 120`, **not** `6! = 720`.

Each circular seating appears 6 times among linear seatings (6 rotations), so `720 / 6 = 120`. ✓

If the table has a "head seat" (rotations distinguished), it would be `6! = 720` — always check whether rotations are identified.

### Example 3 — Stars and bars

5 identical candies distributed to 3 distinct children (a child may get zero).

`C(5 + 3 − 1, 3 − 1) = C(7, 2) = 21`. ✓

If each child must get at least one: `C(5 − 1, 3 − 1) = C(4, 2) = 6`.

### Example 4 — Functions vs injections (the exponent trap)

Functions `{1, 2, 3} → {a, b}`: `2³ = 8` (exponent = domain size 3).

Injective `{1, 2, 3} → {a, b, c, d}`: `P(4, 3) = 4·3·2 = 24`.

Injective `{1, 2, 3, 4, 5} → {a, b}`: 0 (5 inputs, 2 outputs — pigeonhole forces a repeat).

### Example 5 — Complement counting ("at least one")

How many of the 2⁴ = 16 subsets of `{a, b, c, d}` contain at least one of `a` or `b`?

Count the complement: subsets containing **neither** a nor b are subsets of `{c, d}`: `2² = 4` (`∅`, `{c}`, `{d}`, `{c,d}`).

So subsets with at least one of a or b = `16 − 4 = 12`.

Check by inclusion–exclusion: sets containing a: 2³ = 8; containing b: 8; containing both: 2² = 4. Union: `8 + 8 − 4 = 12`. ✓ Both methods agree.

## Connections — how counting links to other topics

- **Sets:** Powerset 2ⁿ; subsets of size k = C(n, k); inclusion–exclusion for unions (the `|A ∪ B|` formula corrects double-counting, exactly the overlap issue in the sum rule). Set difference `A \ B` underpins complement counting ("total − none").
- **Functions:** `mⁿ` is all functions n → m; `P(m, n)` injective functions; surjective functions via inclusion–exclusion (number-theory/style formula). Distributing distinct balls into distinct boxes = counting functions.
- **Number theory:** gcd appears in counting reduced fractions / Euler's totient φ(m) (count residues coprime to m); derangements `Dₙ ≈ n!/e`.
- **Logic:** Bijection principle is logical (one-to-one correspondence). Counting proofs often need careful case analysis (logic).
- **Induction:** Many counting identities (`sum of first n`, `C(n,k)` recurrences, derangement recurrence) are proved by induction. The number of subsets 2ⁿ is proved by induction on n.
- **Congruences:** The number of solutions to `ax ≡ b (mod m)` is `gcd(a, m)` when solvable — a counting statement using gcd.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Using `C(n, k)` when order matters | Confusing committee (unordered) with officers (ordered) | Ask: does swapping two chosen items create a different outcome? If yes → permutations `P`. |
| Product rule on dependent later choices | Later options depend on earlier ones | Split into cases so choices are independent within each case; multiply inside, add across. |
| Answering `n!` for a round table | Forgets rotations identified | Use `(n − 1)!` when rotations are the same; `n!` only if seats are labeled. |
| Confusing `mⁿ` with `nᵐ` | Not sure which is the exponent | Exponent = domain/balls size: each ball (domain element) picks a box (codomain value). |
| `2ⁿ − 1` when empty is allowed | Forgets to include the empty set | Powersets: `2ⁿ` total; `2ⁿ − 1` nonempty or proper (check which is asked). |
| Double-counting overlapping cases in sum rule | Cases aren't actually disjoint | Ensure mutual exclusivity; if overlap, use inclusion–exclusion (`|A∪B| = |A|+|B|−|A∩B|`). |
| Forgetting `0! = 1` | Treats 0! as 0 | Remember `0! = 1`; it makes edge cases (`C(n,0)`, `C(n,n)`) work. |
| Stars and bars with distinct balls | Applies identical-balls formula to distinct balls | Stars and bars is for *identical* balls; distinct balls → `mⁿ` (functions). |

## Core vs extension

**Core (examined):** sum rule and product rule; when to use each (AND vs OR; independent vs dependent choices); bijection principle; `P(n, k)` and `C(n, k)` with derivations (divide by k!); symmetry `C(n,k) = C(n,n−k)`; circular arrangements `(n−1)!` (and `/2` for reflections); functions `mⁿ`; injective `P(m, n)` (0 if n>m); stars and bars `C(n+m−1, m−1)` (empty allowed) and `C(n−1, m−1)` (nonempty); derangements `Dₙ`; powerset `2ⁿ`; complement counting.

**Extension (useful, not core):** multinomial coefficients; surjections onto unlabeled boxes (Stirling numbers); exactly-k-fixed-points; restricted permutations with multiple adjacency/inclusion constraints; generating functions; recurrence solutions via characteristic equations.

## Links

- Derivations: `../derivations/sum-product-rule.md`, `../derivations/permutations-combinations.md`, `../derivations/circular-arrangements.md`, `../derivations/derangements.md`, `../derivations/stars-and-bars.md`, `../derivations/functions-injections-surjections.md`
- Formula explorer: `../formula-explorer/counting.md`
- Simulations: `../../content/simulations/sim-circular.html`, `../../content/simulations/sim-adjacency.html`, `../../content/simulations/sim-derangement.html`, `../../content/simulations/sim-balls-boxes.html`
- Topic guide: `../../content/topics/counting.md`
