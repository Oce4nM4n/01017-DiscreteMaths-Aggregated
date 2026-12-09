# Theory — Relations

## Purpose

A relation on a set says which elements are "related" to which others. Relations
generalise functions (every function is a relation) and are the foundation of
equivalence relations, partitions, and partial orders — all of which appear in
exam questions about counting, structure and proof.

## Notation

| Symbol | Meaning |
|---|---|
| `a R b` | element a is related to element b (same as `(a,b) ∈ R`) |
| `R ⊆ A × B` | relation R from set A to set B (set of ordered pairs) |
| `dom(R)`, `ran(R)` | domain and range of R |
| `R⁻¹` | inverse relation: `b R⁻¹ a` iff `a R b` |
| `R ∘ S` | composition: `a (R∘S) c` iff ∃b with `a S b` and `b R c` |
| `id_A` | identity relation on A: `a id_A a` for all a∈A |
| `[a]` | equivalence class of a: `{x : x R a}` |
| `A/R` | quotient set: set of all equivalence classes |
| `≼` | partial order (reflexive, antisymmetric, transitive) |

## Core syllabus

### Relations and their properties

A relation `R` on a set `A` is:
- **Reflexive:** ∀a∈A, `a R a`. Every element related to itself.
- **Symmetric:** ∀a,b, `a R b` ⇒ `b R a`.
- **Antisymmetric:** ∀a,b, if `a R b` and `b R a` then `a = b`. Distinct elements are related in at most one direction.
- **Transitive:** ∀a,b,c, `a R b` and `b R c` ⇒ `a R c`.

### Equivalence relations

A relation that is reflexive, symmetric AND transitive is an **equivalence
relation**. It partitions A into disjoint equivalence classes; each class is a
block where all members are mutually related. The classes form a partition of A,
and every partition arises from exactly one equivalence relation.

### Partial orders

A relation that is reflexive, antisymmetric AND transitive is a **partial
order**; `(A, ≼)` is a **poset**. Elements a,b are **comparable** if `a≼b` or
`b≼a`, otherwise **incomparable**. A **total order** is a partial order where
every pair is comparable.

### Functions as relations

A function `f: A → B` is a relation where each a∈A is related to exactly one
b∈B. Injective/surjective/bijective are relation properties plus uniqueness.

## Intuition & why

- **Equivalence = "sameness up to a chosen criterion":** congruence mod m, same
  parity, same birthday, same colour — all equivalence relations. The classes are
  the maximal sets of mutually-indistinguishable items under that criterion.
- **Why equivalence classes partition A:** reflexivity puts a in its own class;
  symmetry makes classes overlap-free or identical; transitivity makes membership
  consistent. So every element lies in exactly one class.
- **Partial order = "hierarchy / precedence":** `≤` on numbers, `⊆` on sets,
  "divides" on integers, prerequisite structure on courses. Antisymmetry rules
  out cycles, so a poset has a well-defined direction.
- **Composition chains relations:** `R ∘ S` = "do S then R"; identity is the
  do-nothing relation; inverse undoes the direction.

## Worked examples

**Example.** R on {1,2,3} given by `a R b` iff `a ≡ b (mod 2)`.
- Reflexive: a≡a(mod2) ✓. Symmetric: a≡b ⇒ b≡a ✓. Transitive: a≡b, b≡c ⇒ a≡c ✓.
- Equivalence relation. Classes: [1]=[3]={1,3} (odd), [2]={2} (even).
- Quotient A/R = {{1,3},{2}} — a partition into 2 blocks.

**Example.** "Divides" relation `|` on {1,2,3,4,6,12}.
- Reflexive (a|a), antisymmetric (a|b and b|a ⇒ a=b for positive), transitive (a|b,b|c ⇒ a|c).
- Partial order, NOT total: 2 and 3 are incomparable (2∤3 and 3∤2).

**Example.** Is `R = {(1,2),(2,1),(2,2)}` on {1,2} symmetric? Reflexive? Transitive?
- Symmetric: (1,2)↔(2,1) ✓.
- Not reflexive: (1,1) missing.
- Transitive: check (1,2)&(2,1)⇒need(1,1), missing → not transitive.

## Connections

- Equivalence relation ⇔ partition of A (one-to-one correspondence).
- Functions are relations with single-valued outputs; injective/surjective/bijective refine this.
- Partial orders connect to lattices, Hasse diagrams, topological sorting.
- Congruence modulo m is the canonical equivalence relation used in number theory.

## Common traps

- Confusing symmetric with antisymmetric: symmetric allows both directions; antisymmetric forbids both directions unless a=b.
- Forgetting reflexivity when testing equivalence (empty relation on nonempty set is symmetric+transitive but NOT reflexive).
- Thinking every partial order is total (incomparable elements exist).
- Assuming transitive from reflexive+symmetric (need the third property independently).

## Core vs extension

**Core:** relation properties (reflexive/symmetric/antisymmetric/transitive),
equivalence relations, equivalence classes, partitions, partial orders,
functions as relations.
**Extension:** n-ary relations, relational composition algebra, closures
(reflexive/transitive closure), lattices, Hasse diagrams, topological sort.

## Links
- Topic guide: `../../content/topics/relations.md`
- Number theory: `theory-number-theory.md` (congruence mod m as equivalence)
- Functions: `theory-functions.md`
- Simulations: none (relations are structural; see logic-proofs for proof technique)
