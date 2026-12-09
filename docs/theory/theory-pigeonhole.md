# Theory — Pigeonhole Principle

## Purpose

The pigeonhole principle is the simplest counting argument with surprising power:
if you put more objects into fewer containers, some container must hold more than
one. It proves existence without constructing anything — ideal for "show that
some configuration must exist" exam questions.

## Notation

| Symbol | Meaning |
|---|---|
| `n` objects into `m` containers | n items ("pigeons"), m boxes ("holes") |
| `⌈n/m⌉` | ceiling of n/m (smallest integer ≥ n/m) |
| `PHP` | pigeonhole principle |
| `GPP` | generalised pigeonhole principle |

## Core syllabus

### Basic form

If n objects are placed into m containers and n > m, then at least one container
contains at least two objects. Contrapositive: if every container holds at most
one object, then n ≤ m.

### Generalised form

If n objects are placed into m containers, then at least one container contains
at least ⌈n/m⌉ objects. Equivalently, to guarantee k objects in one container,
need n > m·(k−1), i.e. n ≥ m·(k−1)+1 objects.

### Strengthened / contrapositive uses

- To show some container has ≥ k: use n > m(k−1).
- To show all containers have ≤ k−1 is impossible: assume each ≤ k−1, total ≤ m(k−1) < n, contradiction.

## Intuition & why

- **Basic:** if every container held at most 1, total ≤ m < n — contradiction, so some container holds ≥2.
- **Generalised:** if every container held at most ⌈n/m⌉−1, total ≤ m(⌈n/m⌉−1) ≤ n−1 < n — contradiction. So some container holds ≥ ⌈n/m⌉.
- **Existence, not construction:** PHP proves *that* some box has multiple items, but not *which* one or how to find it.
- **Worst-case reasoning:** to guarantee a condition, assume the most even distribution possible and show it still fails.

## Worked examples

**Example.** 10 pigeons, 9 holes → some hole has ≥2 pigeons (n=10>m=9). Basic PHP.

**Example.** 100 people, 12 months → some month has ≥ ⌈100/12⌉ = ⌈8.33⌉ = 9 people. Generalised: ceil(100/12)=9.

**Example.** How many socks to guarantee a matching pair from 5 colours? Worst case: one of each colour (5 socks, no pair). The 6th sock must match one. Answer: 6 = m+1 where m=5 colours, k=2 → n ≥ 5·(2−1)+1 = 6.

**Example.** How many cards from a 52-card deck (4 suits) to guarantee 3 of one suit? To guarantee k=3 in one of m=4 suits: n ≥ 4·(3−1)+1 = 9. Worst case: 2 of each suit (8 cards), 9th gives 3 of one suit.

**Example.** Among any 5 integers, two have the same remainder mod 4. 5 integers (n=5) into 4 residue classes mod 4 (m=4), n>m → two share a class → their difference divisible by 4.

## Connections

- Connects to functions: n > m ⇒ no injection from n-set to m-set (so not all functions are injective).
- Underlies "at least one" guarantees in Ramsey theory (extension) and combinatorics.
- Complements inclusion-exclusion: PHP gives existence lower bounds, IE gives exact counts.
- Connects to graph theory (degree sequences, graph existence) and number theory (residue classes).

## Common traps

- Confusing "some container has ≥2" with "every container has ≥2" — PHP only guarantees one overloaded container.
- Using basic PHP when generalised is needed (need k items, not just 2).
- Forgetting the contrapositive: to prove n≤m, show no container can hold 2.
- Applying PHP to infinite sets without care (basic form needs finite n>m).

## Core vs extension

**Core:** basic form (n>m ⇒ collision), generalised form (⌈n/m⌉), contrapositive
form, worst-case guarantees (socks/cards), residue-class collisions.
**Extension:** Ramsey theory, probabilistic method, infinite pigeonhole,
van der Waerden-type results, multidimensional PHP.

## Links
- Topic guide: `../../content/topics/pigeonhole.md`
- Functions: `theory-functions.md` (injective n→m impossible when n>m)
- Counting: `theory-counting.md` (sum/product rule context)
- Number theory: `theory-number-theory.md` (residue classes mod m)
