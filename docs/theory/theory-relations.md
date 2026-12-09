# Theory — Relations

## Purpose

A relation is a way of saying which elements of a set are "connected" or "related" to which others. It is one of the most general ideas in discrete mathematics: **every function is a relation**, and relations are the foundation of equivalence relations (which partition sets into blocks), partial orders (which describe hierarchies), and much of the language used in counting, databases, and algorithms.

Relations let us formalise intuitive ideas like "is the same size as", "divides", "is a prerequisite for", "comes before", and "is congruent to". Understanding relations is essential for reading and writing proofs about structure, and many exam questions ask you to test whether a given relation is reflexive, symmetric, transitive, an equivalence relation, or a partial order.

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `a R b` | element a is related to element b (same as `(a,b) ∈ R`) |
| `R ⊆ A × B` | a relation R from set A to set B; a set of ordered pairs `(a,b)` |
| `R ⊆ A × A` | a relation *on* a set A (both coordinates from A) |
| `dom(R)` | domain of R: all first coordinates that appear |
| `ran(R)` | range of R: all second coordinates that appear |
| `R⁻¹` | inverse relation: `b R⁻¹ a` iff `a R b` (arrows reversed) |
| `R ∘ S` | composition: `a (R∘S) c` iff ∃b with `a S b` and `b R c` |
| `id_A` | identity relation on A: `a id_A a` for every a ∈ A |
| `[a]` | equivalence class of a: `{x ∈ A : x R a}` |
| `A/R` | quotient set: the set of all equivalence classes `{ [a] : a ∈ A }` |
| `≼` | partial order symbol (reflexive, antisymmetric, transitive) |
| `a ≺ b` | strict part: `a ≼ b` and `a ≠ b` |
| `A × B` | Cartesian product: all ordered pairs `(a,b)` with a ∈ A, b ∈ B |

---

## Core syllabus

### What a relation is

A **relation** from set `A` to set `B` is any subset of the Cartesian product `A × B`. If `R ⊆ A × A`, we say R is a relation **on** A. Since `A × B` contains all ordered pairs `(a,b)`, a relation simply picks out some of those pairs as "related".

**Size:** if `|A| = m` and `|B| = n`, then `|A × B| = mn`, so there are `2^(mn)` possible relations from A to B (each pair is either in or out). A relation on A (`|A| = n`) has `2^(n²)` possibilities.

### Functions as relations

A **function** `f : A → B` is a special kind of relation: one where every `a ∈ A` is related to **exactly one** `b ∈ B`. In terms of ordered pairs, for each `a` there is exactly one pair `(a,b)` in the relation.

- **Injective (one-to-one):** different inputs give different outputs.
- **Surjective (onto):** every element of B is an output of some input.
- **Bijective:** both injective and surjective — a perfect pairing.

These are relation properties plus the "exactly one output" restriction.

### Properties of relations on a set

For a relation `R` on a set `A`:

- **Reflexive:** every element is related to itself: `∀a ∈ A, a R a`.
- **Symmetric:** if `a R b` then `b R a`: `∀a,b, a R b ⇒ b R a`.
- **Antisymmetric:** if `a R b` and `b R a`, then `a = b`: distinct elements are related in at most one direction.
- **Transitive:** if `a R b` and `b R c`, then `a R c`: `∀a,b,c, (a R b ∧ b R c) ⇒ a R c`.

These four properties are independent — you need to check each one separately. None of reflexive, symmetric, or transitive implies any of the others.

### Equivalence relations

A relation that is **reflexive, symmetric, and transitive** is an **equivalence relation**. It captures the idea of "sameness up to some criterion".

Equivalence relations partition `A` into disjoint **equivalence classes**:
- `[a] = {x ∈ A : x R a}` — everything related to `a`.
- Every element belongs to exactly one class.
- Classes are either equal or disjoint.
- The set of all classes `A/R` forms a **partition** of `A`.

Conversely, **every partition of A arises from exactly one equivalence relation** (relate two elements iff they're in the same block). This is a one-to-one correspondence between equivalence relations and partitions.

### Partial orders

A relation that is **reflexive, antisymmetric, and transitive** is a **partial order**, and `(A, ≼)` is called a **poset**.

- **Comparable:** `a` and `b` are comparable if `a ≼ b` or `b ≼ a`.
- **Incomparable:** neither `a ≼ b` nor `b ≼ a`.
- **Total order (linear order):** a partial order where every pair is comparable.
- **Chain:** a subset where every pair is comparable (a totally ordered subset).
- **Antichain:** a subset where no two distinct elements are comparable.

---

## Intuition & why — building from fundamentals

**Relations generalise functions.** A function says "each input has exactly one output". A relation drops the "exactly one" requirement — an input can relate to zero, one, or many outputs. This extra generality is what makes relations able to express "divides", "is congruent to mod m", "is a prerequisite for", etc.

**Why equivalence classes partition A (the three properties do different jobs):**
- **Reflexivity** guarantees `a ∈ [a]`, so every element is in *some* class (no element is left out).
- **Symmetry** guarantees that if `b ∈ [a]` then `a ∈ [b]`, so classes are consistent — if you're in my class, I'm in yours.
- **Transitivity** guarantees that classes don't partially overlap: if `b ∈ [a]` and `c ∈ [b]`, then `c ∈ [a]`, so any two classes that share an element are actually the *same* class.

Together these mean every element lies in exactly one class, and classes are either identical or disjoint — precisely a partition.

**Why antisymmetry rules out cycles.** In a partial order, if `a ≼ b` and `b ≼ a` then `a = b`. So you can't have `a ≼ b ≼ c ≼ a` with distinct elements — that would force `a = b = c`. This gives the relation a well-defined "direction" or hierarchy, which is why partial orders model prerequisites, "less than or equal", divisibility, and subset inclusion.

**Composition chains relations.** `R ∘ S` means "do S, then R". The identity `id_A` is the "do nothing" relation. The inverse `R⁻¹` reverses all arrows. Composition is associative: `(R ∘ S) ∘ T = R ∘ (S ∘ T)`.

---

## Worked examples

### Example 1 — Congruence modulo 2 (an equivalence relation)

Let `R` on `{1,2,3}` be `a R b` iff `a ≡ b (mod 2)` (same parity).

- **Reflexive:** `a ≡ a (mod 2)` for every a. ✓
- **Symmetric:** if `a ≡ b (mod 2)` then `b ≡ a (mod 2)`. ✓
- **Transitive:** if `a ≡ b` and `b ≡ c (mod 2)`, then `a ≡ c (mod 2)`. ✓

So R is an equivalence relation.

**Equivalence classes:**
- `[1] = {1, 3}` (both odd)
- `[2] = {2}` (even)

**Quotient set:** `A/R = {{1,3}, {2}}` — a partition into 2 blocks (odd and even).

### Example 2 — "Divides" relation (a partial order, not total)

Let `|` mean "divides" on `A = {1,2,3,4,6,12}`: `a | b` iff a divides b.

- **Reflexive:** `a | a` for every a. ✓
- **Antisymmetric:** if `a | b` and `b | a` (positive integers), then `a = b`. ✓
- **Transitive:** if `a | b` and `b | c`, then `a | c`. ✓

So `|` is a partial order.

**Not a total order:** 2 and 3 are incomparable — `2 ∤ 3` and `3 ∤ 2`. So not every pair is comparable.

### Example 3 — Testing a small relation

Let `R = {(1,2), (2,1), (2,2)}` on `A = {1,2}`. Is it reflexive, symmetric, transitive?

- **Symmetric:** `(1,2) ∈ R` and `(2,1) ∈ R`; `(2,2)` is its own reverse. ✓ Symmetric.
- **Reflexive:** need `(1,1)` and `(2,2)`. `(1,1)` is missing. ✗ Not reflexive.
- **Transitive:** check all chains. `(1,2)` and `(2,1)` are in R, so transitivity requires `(1,1)` — but `(1,1) ∉ R`. ✗ Not transitive.

So R is symmetric only.

### Example 4 — Equivalence relation from a partition

Let `A = {1,2,3,4,5}` with partition `{{1,3,5}, {2,4}}`. Define `a R b` iff a and b are in the same block.

- Reflexive: a is in the same block as itself. ✓
- Symmetric: if a is in b's block, b is in a's block. ✓
- Transitive: if a,b share a block and b,c share a block, then a,c share that block. ✓

Equivalence classes: `[1] = [3] = [5] = {1,3,5}`, `[2] = [4] = {2,4}`. This recovers the original partition — illustrating the one-to-one correspondence between equivalence relations and partitions.

### Example 5 — Composition of relations

Let `R = {(1,2),(2,3)}` and `S = {(2,1),(3,2)}` on `{1,2,3}`. Find `R ∘ S` ("do S then R").

`a (R∘S) c` iff ∃b with `a S b` and `b R c`:
- `1 S 2` and `2 R 3` → `1 (R∘S) 3`. So `(1,3)`.
- `2 S 1`, but no pair starts with 1 in R → nothing.
- `3 S 2` and `2 R 3` → `3 (R∘S) 3`. So `(3,3)`.

`R ∘ S = {(1,3), (3,3)}`.

---

## Connections — how this topic links to the rest of the course

- **Functions:** every function is a relation; injective/surjective/bijective refine the relation idea (theory-functions.md).
- **Number theory:** congruence modulo m is the canonical equivalence relation (theory-number-theory.md).
- **Sets:** equivalence classes form partitions; partitions are a set concept.
- **Graphs:** a relation on a set can be drawn as a directed graph (vertices = elements, edges = related pairs). Partial orders relate to Hasse diagrams and topological sorting.
- **Counting:** equivalence classes let us count by grouping ("count one representative per class").
- **Algebra (extension):** congruence relations modulo an ideal lead to quotient structures.

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| Confusing symmetric with antisymmetric | Symmetric allows both `a R b` and `b R a`; antisymmetric forbids both unless `a = b`. | Check the exact wording: symmetric = both directions allowed; antisymmetric = both directions ⇒ same element. |
| Forgetting reflexivity | The empty relation on a nonempty set is symmetric and transitive but **not** reflexive. | Always check `a R a` for every element first. |
| Thinking every partial order is total | Incomparable elements exist (e.g. 2 and 3 under "divides"). | Look for a pair where neither direction holds. |
| Assuming reflexive + symmetric ⇒ transitive | These are independent properties; you need transitivity separately. | Example 3 above: symmetric but not transitive. |
| Mixing up composition order | `R ∘ S` means "do S first, then R" (right-to-left, like functions). | Remember `(R∘S)(a) = R(S(a))`; apply S first. |
| Assuming every partition gives the same relation | Each partition gives a *different* equivalence relation (relate = same block). | The correspondence is one-to-one but not one-to-many. |

---

## Core vs extension

**Core syllabus (examined):**
- Definition of a relation; functions as relations
- Reflexive, symmetric, antisymmetric, transitive
- Equivalence relations; equivalence classes; quotient set `A/R`
- Equivalence relations ↔ partitions (one-to-one correspondence)
- Partial orders; posets; comparable/incomparable; total orders
- Inverse `R⁻¹` and composition `R ∘ S`
- Domain and range

**Extension (useful, not usually examined in depth):**
- n-ary relations (more than 2 coordinates — the basis of relational databases)
- Reflexive, symmetric, transitive closures
- Lattices (posets where every pair has a meet and join)
- Hasse diagrams and topological sorting
- Relational algebra (selection, projection, join)

---

## Links

- Topic guide: `../../content/topics/relations.md`
- Number theory: `theory-number-theory.md` (congruence mod m as equivalence)
- Functions: `theory-functions.md`
- Graphs: `theory-graphs.md` (relations as directed graphs)
- Simulations: none (relations are structural; see logic-proofs for proof technique)
