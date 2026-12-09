# Topic concept maps

How the 01017 Discrete Mathematics topics connect: what each topic builds on, what
it leads to, and which core ideas recur. Use this to plan study order and to see
where a technique from one topic reappears in another.

Each entry: **Prerequisites** (read first) → **Topic** → **Leads to / recurs in**.

## Full topic map

```
Foundations
├─ Logic & proofs          (connectives, quantifiers, validity, proof technique)
│     └─ used in: every topic (proofs, derivations, correctness)
├─ Sets                    (set algebra, union/intersection, powerset, 2ⁿ)
│     └─ leads to: functions, relations, counting, inclusion-exclusion
├─ Functions               (mⁿ, injective P(m,n), surjection IE, composition)
│     ├─ prerequisites: sets, logic
│     └─ leads to: counting, relations, cardinality/CSB
├─ Relations               (reflexive/symmetric/transitive, equivalence, partial order)
│     ├─ prerequisites: sets, logic, functions
│     └─ leads to: graphs (posets), counting (partitions)
├─ Counting                (sum/product rule, P(n,k), C(n,k), mⁿ, stars & bars, Dₙ)
│     ├─ prerequisites: sets, functions, logic
│     └─ leads to: binomial, inclusion-exclusion, derangements, probability sims
├─ Induction & recursion   (base + step, strong induction, structural induction)
│     ├─ prerequisites: logic
│     └─ leads to: correctness of recurrences, tree/graph arguments, polynomials
├─ Number theory           (divisibility, primes, gcd, Bézout, Euclid's lemma)
│     ├─ prerequisites: logic, sets
│     └─ leads to: congruences, CRT, polynomials
├─ Congruences             (modular arithmetic, linear congruences, CRT)
│     ├─ prerequisites: number theory
│     └─ leads to: polynomials (mod irreducible → fields), cryptography-ish examples
├─ Binomial theorem        ((a+b)ⁿ, Pascal, C(n,k)aⁿ⁻ᵏbᵏ)
│     ├─ prerequisites: counting (C(n,k))
│     └─ leads to: algebra, series (extension)
├─ Inclusion–exclusion     (union alternating sum, derangements Dₙ)
│     ├─ prerequisites: sets, counting
│     └─ leads to: surjections, probability (deranged fraction → 1/e)
├─ Polynomials             (division, factor/remainder theorems, gcd via Euclid, roots)
│     ├─ prerequisites: number theory (gcd, Euclid), functions
│     └─ leads to: algebra/fields (extension)
├─ Graphs                  (vertices/edges, degree, handshaking, trees n−1, bipartite)
│     ├─ prerequisites: sets, functions, induction
│     └─ leads to: relations (posets), counting (C(n,2) edges), algorithms (extension)
└─ Pigeonhole / CSB        (collision guarantees; injections both ways ⇒ bijection)
      ├─ prerequisites: sets, functions, logic
      └─ leads to: cardinality, countable vs uncountable, ℝ uncountable
```

## Recurring core ideas (the "red threads")

These ideas appear in multiple topics — mastering one helps you recognise the others:

- **Sum vs product:** alternatives (add) vs sequential independent choices (multiply).
  Appears in: counting, probability, binomial coefficients.
- **Bijection / one-to-one correspondence:** count an awkward set by matching it to an
  easier one. Appears in: counting (C(n,k)=C(n,n−k)), functions, relations
  (equivalence classes), CSB.
- **Division to remove overcount:** each object counted k times → divide by k!.
  Appears in: C(n,k)=P(n,k)/k!, circular (n−1)! from n!/n, bracelet /2.
- **Complement:** count total − bad cases. Appears in: derangements, adjacency
  separated, "none of several," surjections via IE.
- **Inclusion–exclusion:** |A∪B| = |A|+|B|−|A∩B|, alternating sum for unions.
  Appears in: sets, derangements, surjections, probability sims.
- **Euclidean recursion:** reduce (gcd, polynomial gcd, division algorithm, induction).
  Appears in: number theory, congruences (CRT), polynomials, induction.
- **Base + step:** prove the smallest case, then propagate. Appears in: induction,
  recursion, Euclidean algorithms, tree properties.

## Suggested study order

1. Logic & proofs → Sets → Functions (the language everything else is written in).
2. Counting → Induction & recursion → Binomial theorem (core techniques).
3. Number theory → Congruences → Polynomials (the algebra/number-theory toolkit).
4. Relations → Graphs → Pigeonhole / CSB (structure and cardinality).
5. Inclusion–exclusion weaves through steps 2–4 (derangements, surjections, probability).

## Cross-topic examples of the same idea

| Idea | Counting | Relations | Functions | Graphs | CSB |
|---|---|---|---|---|---|
| Bijection | C(n,k)=C(n,n−k) | equivalence classes partition A | injective+sjective = bijective | graph isomorphism | injections both ways ⇒ bijection |
| Divide away symmetry | (n−1)! = n!/n | — | — | automorphism group size | — |
| Base + step | — | — | — | tree: add a leaf | induction on chains (CSB proof) |
| Complement / avoid bad | derangements, separated pairs | — | non-injective = collision | non-edges | — |
