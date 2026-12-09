# Theory — Sets

## Purpose

A **set** is simply a collection of distinct objects, treated as a single thing. Sets are the most basic language in mathematics: they let us say "these objects belong together" and then manipulate the collection as a whole.

**Why it matters.** Nearly everything in this course is defined in terms of sets. A function is a set of input–output pairs. A relation is a set of pairs. A graph is a set of vertices and a set of edges. Counting problems are really "how many elements does this set have?" questions. Set algebra (union, intersection, complement, distributivity, De Morgan) is the toolkit for manipulating collections precisely, and inclusion–exclusion is the core counting technique that comes from it.

You do not need to know advanced set theory — just the algebra of sets, how to count subsets, and how to count unions — but you need to be fluent.

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `{a, b, c}` | A set with elements a, b, c | `{1, 2, 3}` |
| `x ∈ A` | x is an element (member) of set A | `2 ∈ {1, 2, 3}` |
| `x ∉ A` | x is not an element of A | `4 ∉ {1, 2, 3}` |
| `∅` | The **empty set**: the set with no elements | `{}` |
| `U` | The **universal set**: everything under discussion | all students in the class |
| `A ⊆ B` | **Subset**: every element of A is also in B (A may equal B) | `{1, 2} ⊆ {1, 2, 3}` |
| `A ⊂ B` | Often used for subset; some authors use it for *proper* subset (A ≠ B) | check your course convention |
| `A = B` | Sets are equal: exactly the same elements | `{1, 2} = {2, 1}` |
| `A ∪ B` | **Union**: elements in A or B (or both) | `{1,2} ∪ {2,3} = {1,2,3}` |
| `A ∩ B` | **Intersection**: elements in both A and B | `{1,2} ∩ {2,3} = {2}` |
| `A \ B` | **Set difference**: elements in A but not in B | `{1,2,3} \ {2} = {1,3}` |
| `Ā` or `Aᶜ` or `U \ A` | **Complement of A**: everything in U that is not in A | if U = {1,2,3}, Ā = {3} |
| `2^A` or `P(A)` | **Powerset of A**: the set of all subsets of A | `2^{{1,2}} = {∅, {1}, {2}, {1,2}}` |
| `|A|` | **Cardinality**: the number of elements in A | `|{1,2,3}| = 3` |
| `n(A)` | Another notation for cardinality | n(A) = 3 |

**Order and repetition do not matter** in a set: `{1, 2, 1} = {1, 2}` and `{1, 2} = {2, 1}`. A set is defined entirely by its members.

**Subtle point:** `∅` is not the same as `{∅}`. The empty set has no elements; `{∅}` has one element — namely the empty set. Think of `∅` as an empty box, and `{∅}` as a box containing an empty box.

## Core syllabus

### 1. Set equality and membership

Two sets are equal when they have exactly the same elements:
$$A = B \iff (\forall x)(x \in A \leftrightarrow x \in B).$$

To prove `A = B`, prove both inclusions: `A ⊆ B` (take arbitrary x ∈ A, show x ∈ B) and `B ⊆ A`. This is the **double-inclusion** method, and it is the set version of proving `p ↔ q` by proving both `p → q` and `q → p`.

### 2. Set algebra (the laws)

These hold for all sets A, B, C within a universal set U:

**Identity:** `A ∪ ∅ = A`, `A ∩ U = A`
**Complement:** `A ∪ Ā = U`, `A ∩ Ā = ∅`
**Idempotent:** `A ∪ A = A`, `A ∩ A = A`
**Commutative:** `A ∪ B = B ∪ A`, `A ∩ B = B ∩ A`
**Associative:** `(A ∪ B) ∪ C = A ∪ (B ∪ C)`, similarly for `∩`
**Distributive:**
$$A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$$
$$A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$$
**De Morgan:**
$$\overline{A \cup B} = \bar A \cap \bar B,\qquad \overline{A \cap B} = \bar A \cup \bar B$$
**Absorption:** `A ∪ (A ∩ B) = A`, `A ∩ (A ∪ B) = A`
**Set difference:** `A \ B = A ∩ Ā`

**Why these laws mirror logic:** union corresponds to `∨` (or), intersection to `∧` (and), complement to `¬` (not), and subset to `→` (implies). So set algebra is just Boolean logic applied to membership.

### 3. Set difference as intersection with complement

$$A \setminus B = A \cap \bar B.$$

*Why:* `x ∈ A \ B` means "x ∈ A and x ∉ B," which is exactly "x ∈ A and x ∈ Ā," i.e. `x ∈ A ∩ Ā`. This identity is the bridge between set difference and the more familiar union/intersection/complement operations, and it is what lets you simplify complicated difference expressions.

Example of its use:
$$(B \setminus A) \cup (C \setminus A) = (B \cap \bar A) \cup (C \cap \bar A) = (B \cup C) \cap \bar A = (B \cup C) \setminus A.$$
We factored out `\bar A` using distributivity — just like factoring `¬A` in logic: `(B∧¬A) ∨ (C∧¬A) = (B∨C)∧¬A`.

### 4. Powerset

The **powerset** `2^A` (or `P(A)`) is the set of *all* subsets of A, including ∅ and A itself.

If `|A| = n`, then `|2^A| = 2^n`.

*Why:* To build a subset, go through each of the n elements and make an independent binary choice: in or out. Two choices per element, n elements, so `2 · 2 · … · 2 = 2^n` subsets.

**Nonempty subsets:** `2^n − 1` (all subsets except the empty one).
**Subsets of size exactly k:** `C(n, k)` (see counting) — this connects sets to combinations.

### 5. Inclusion–exclusion (2 sets)

$$|A \cup B| = |A| + |B| - |A \cap B|.$$

*Why it works:* `|A| + |B|` counts elements in A once and elements in B once. Elements in the intersection `A ∩ B` belong to both, so they get counted **twice**. Since we want each element of the union counted exactly once, subtract the intersection once to correct the double count.

**When the intersection is empty (disjoint sets):** `|A ∪ B| = |A| + |B|` — the sum rule for disjoint cases. This is why "add the alternatives" works only when cases do not overlap.

Inclusion–exclusion generalizes to 3 sets:
$$|A \cup B \cup C| = |A| + |B| + |C| - |A∩B| - |A∩C| - |B∩C| + |A∩B∩C|,$$
and further by an alternating sum (extension; see core vs extension below).

## Intuition & why

**Why union needs the intersection term:** Draw a Venn diagram. `|A|` counts the whole A-circle; `|B|` counts the whole B-circle; the overlapping lens gets counted in both. Adding `|A| + |B|` double-counts the lens, so subtract `|A ∩ B|` once to restore single counting. This is the whole idea of inclusion–exclusion: include all the individual pieces, then exclude the overlaps that were counted multiple times.

**Why distributivity holds:** You can prove it by double inclusion (each side is a subset of the other), or mechanically: replace `X \ Y` with `X ∩ ¬Y` and apply the distributive law of Boolean logic. Since set algebra is logic applied to membership, the laws carry over directly.

**Why powerset is 2ⁿ:** Each element is an independent in/out switch. n switches, 2 positions each → 2ⁿ configurations. This is exactly the product rule from counting: n sequential independent choices with 2 options each.

**Why set difference distributes over union:** `(B \ A) ∪ (C \ A)` asks for elements that are in (B or C) but not in A. That is `(B ∪ C) \ A`. Factoring out `\bar A` is the same move as `¬A ∧ (B ∨ C) = (¬A ∧ B) ∨ (¬A ∧ C)` in logic.

## Worked examples

### Example 1 — Simplifying a set-difference expression

Simplify `(B \ A) ∪ (C \ A)`.

Step 1: rewrite differences using `X \ Y = X ∩ ¬Y`:
$$(B \cap \bar A) \cup (C \cap \bar A).$$

Step 2: factor out `\bar A` using distributivity (`∩` distributes over `∪`... here we factor the common `\bar A`):
$$(B \cup C) \cap \bar A.$$

Step 3: convert back to difference:
$$(B \cup C) \setminus A.$$

So `(B \ A) ∪ (C \ A) = (B ∪ C) \ A`. In words: "in B or C but not A" equals "in (B or C) but not A." ✓

### Example 2 — Verifying De Morgan with a Venn diagram

Claim: `\overline{A ∪ B} = \bar A ∩ \bar B`.

`x ∈ \overline{A ∪ B}` means x is not in A ∪ B, i.e. x is in neither A nor B. That means x ∉ A and x ∉ B, i.e. x ∈ \bar A and x ∈ \bar B, i.e. x ∈ \bar A ∩ \bar B. Both sides describe exactly the region outside both circles. ✓

By the same token, `\overline{A ∩ B} = \bar A ∪ \bar B`: outside the overlap means outside A or outside B (or both).

### Example 3 — Powerset of a small set

List all subsets of `{a, b, c}`.

There are n = 3 elements, so 2³ = 8 subsets:

- Size 0: `∅`
- Size 1: `{a}`, `{b}`, `{c}`
- Size 2: `{a, b}`, `{a, c}`, `{b, c}`
- Size 3: `{a, b, c}`

Total: 1 + 3 + 3 + 1 = 8 = 2³. Nonempty subsets: 8 − 1 = 7.

Notice the sizes follow the binomial row 1, 3, 3, 1 — subsets of size k are exactly `C(3, k)`. This is the sets ↔ combinations connection.

### Example 4 — Inclusion–exclusion with numbers

In a class of 40 students, 25 take mathematics, 20 take physics, and 12 take both. How many take mathematics or physics (or both)?

Let M = math students, P = physics students.
$$|M ∪ P| = |M| + |P| - |M ∩ P| = 25 + 20 - 12 = 33.$$

So 33 students take at least one of the two subjects, and 40 − 33 = 7 take neither.

Check the trap: if we had just added 25 + 20 = 45, we'd be wrong — that double-counts the 12 students in both subjects. The intersection subtraction fixes exactly that.

### Example 5 — Complement counting via inclusion–exclusion

How many of the 8 subsets of `{a, b, c}` contain at least one of a or b?

Easier: count the complement — subsets containing **neither** a nor b. Those are subsets of `{c}` only: `∅` and `{c}`, so 2.

Subsets with at least one of a or b = total − neither = 8 − 2 = 6.

Equivalently by inclusion–exclusion: sets containing a: 4 (`{a}`, `{a,b}`, `{a,c}`, `{a,b,c}`); sets containing b: 4; sets containing both: 2 (`{a,b}`, `{a,b,c}`). Union: 4 + 4 − 2 = 6. ✓ Both methods agree.

## Connections — how sets link to other topics

- **Logic:** Set operations are connectives applied to membership: ∪ ↔ `∨`, ∩ ↔ `∧`, complement ↔ `¬`, difference ↔ `∧ ¬`. Set equality `A = B` is `∀x (x∈A ↔ x∈B)` — a quantified biconditional. Double inclusion is the set version of proving both directions of an implication.
- **Functions:** A function f: A → B is a set of pairs `(a, b)` with each a appearing once. Image `f(A)` and preimage `f⁻¹(S)` are sets; injectivity/surjectivity are statements about sets of outputs.
- **Number theory:** Multiples of 3 form a set; divisibility statements compare sets of multiples. gcd/lcm can be phrased in set terms (common divisors, common multiples).
- **Counting:** Powerset size 2ⁿ, subsets of size k = C(n, k), inclusion–exclusion for unions — all counting fundamentals. "At least one" problems use complement counting (total − none), a direct set idea.
- **Relations & graphs:** A relation on A is a subset of A × A; a graph is (V, E) with E a set of pairs.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Thinking `{1, 2, 1}` has 3 elements | Repetition feels like it should count | Repetition and order do not matter in sets: `{1,2,1} = {1,2}`. |
| Confusing `∅` with `{∅}` | Both look like "nothing" | `∅` has 0 elements; `{∅}` has 1 element (the empty set). |
| Writing `|A ∪ B| = |A| + |B|` always | Forgets overlap | Only valid when A and B are disjoint; otherwise subtract `|A ∩ B|`. |
| Assuming `A ⊆ B` means `A ⊂ B` (proper) | Notation varies | Some texts use `⊂` for proper subset; check convention, or write `⊆` and state "possibly equal." |
| Distributing wrong: `(U − (A∩B)) ∩ (U − (A∩C))` | Complement of intersection ≠ intersection of complements misapplied | Use De Morgan: `¬(A∩B) = ¬A ∪ ¬B`, so this is `(¬A ∪ ¬B) ∩ (¬A ∪ ¬C)`, not something involving A positively. |
| Thinking complement depends only on A | Forgetting the universe U | Complement `Ā = U \ A` changes if U changes. Always fix U. |
| Forgetting ∅ and A in the powerset | "Subsets" feels like "proper subsets" | The powerset includes ∅ and A itself: 2ⁿ total. Proper subsets: 2ⁿ − 1 (excluding A), nonempty: 2ⁿ − 1 (excluding ∅). |

## Core vs extension

**Core (examined):** elements, membership, equality; ∅, universal set; ⊆ and set equality via double inclusion; union, intersection, complement, difference; identity/complement/idempotent/commutative/associative/distributive laws; De Morgan; `A \ B = A ∩ Ā`; powerset and 2ⁿ (and 2ⁿ − 1 nonempty); inclusion–exclusion for 2 sets and its "why" (double counting).

**Extension (useful, not core):** inclusion–exclusion for 3+ sets (alternating sum); Cartesian products and ordered pairs; indexed families of sets; countable vs uncountable sets; Russell's paradox and axiomatic set theory.

## Links

- Derivation: `../derivations/inclusion-exclusion.md`
- Formula explorer: `../formula-explorer/sets.md`
- Topic guide: `../../content/topics/sets.md`
- Simulation: `../../content/simulations/sim-inclusion-exclusion.html`
