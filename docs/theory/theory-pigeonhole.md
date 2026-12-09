# Theory — Pigeonhole Principle

## Purpose

The pigeonhole principle is the simplest counting argument — yet one of the most powerful. It states: **if you put more objects into fewer containers, some container must hold more than one**. It is remarkable because it proves **existence without construction**: it shows that *some* configuration must exist, without telling you which one or how to find it.

This makes it ideal for exam questions of the form "show that some configuration must exist" or "prove that at least two things must share a property". It appears in combinatorics, number theory, graph theory, and computer science (hashing, load balancing).

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `n` objects, `m` containers | n items ("pigeons"), m boxes ("holes") |
| `n > m` | more objects than containers — the basic setup |
| `⌈n/m⌉` | ceiling of n/m: the smallest integer ≥ n/m |
| `⌊n/m⌋` | floor of n/m: the largest integer ≤ n/m |
| `PHP` | (basic) pigeonhole principle |
| `GPP` | generalised pigeonhole principle |
| `n ≥ m(k−1) + 1` | condition to guarantee k objects in one container |

---

## Core syllabus

### Basic form

If `n` objects are placed into `m` containers and `n > m`, then **at least one container contains at least two objects**.

**Contrapositive:** if every container holds at most one object, then `n ≤ m`. (Equivalently: an injection from an n-set to an m-set exists only if `n ≤ m`.)

### Generalised form

If `n` objects are placed into `m` containers, then **at least one container contains at least `⌈n/m⌉` objects**.

**Equivalent guarantee form:** to guarantee that some container holds at least `k` objects, you need `n > m·(k−1)`, i.e. `n ≥ m(k−1) + 1` objects.

**Why the ceiling:** if you spread objects as evenly as possible, each container gets `⌊n/m⌋` or `⌈n/m⌉`. The fullest container has at least `⌈n/m⌉`.

### Strengthened / contrapositive uses

- To show some container has **≥ k**: assume every container has at most `k−1`, so total `≤ m(k−1)`. If `n > m(k−1)`, contradiction.
- To show **n ≤ m**: show no container can hold 2 (each holds at most 1), so total `≤ m`; if `n > m`, contradiction.

---

## Intuition & why — building from fundamentals

**Basic form by contradiction:** suppose every container holds at most 1 object. Then the total number of objects is at most `m` (one per container). But we have `n > m` objects — contradiction. So some container holds ≥ 2.

**Generalised form by contradiction:** suppose every container holds at most `⌈n/m⌉ − 1` objects. Then the total is at most `m·(⌈n/m⌉ − 1)`. Since `⌈n/m⌉ − 1 < n/m`, we get `m·(⌈n/m⌉ − 1) < n`. But we have `n` objects — contradiction. So some container holds ≥ `⌈n/m⌉`.

**Worst-case reasoning:** To *guarantee* a condition, assume the most even distribution possible (objects spread out to avoid the condition), then show even that fails. This is why the principle is about guarantees, not typical cases.

**Existence, not construction:** PHP proves *that* some box has multiple items, but not *which* box or how to find it. If you need to identify the box, you need additional information.

**Why it's not just "obvious":** the power is in applying it to cleverly chosen "objects" and "containers". The hard part of a PHP problem is usually defining what counts as a pigeon and what counts as a hole.

**Comparison with inclusion–exclusion:** PHP gives existence guarantees and lower bounds; IEP gives exact counts. They are complementary counting tools.

---

## Worked examples

### Example 1 — Basic PHP: 10 pigeons, 9 holes

10 pigeons (`n = 10`) into 9 holes (`m = 9`). Since `10 > 9`, some hole has ≥ 2 pigeons.

This is the classic statement. It tells us nothing about which hole or how the pigeons are distributed — only that at least one hole is shared.

### Example 2 — Generalised: 100 people, 12 months

100 people (`n = 100`) assigned to birth months (`m = 12`). Some month has at least `⌈100/12⌉ = ⌈8.33…⌉ = 9` people.

So in any group of 100 people, at least 9 share a birth month. (The most even distribution: 4 months with 9 people and 8 months with 8, totaling 4·9 + 8·8 = 36 + 64 = 100.)

### Example 3 — Socks: guarantee a matching pair

You have socks in 5 colours. How many socks must you grab to guarantee a matching pair?

Worst case: you pick one of each colour — 5 socks, no pair. The 6th sock must match one of the 5 already picked.

Using the formula: `k = 2` (want 2 of one colour), `m = 5` colours. Need `n ≥ m(k−1) + 1 = 5(1) + 1 = 6`. **Answer: 6 socks.**

### Example 4 — Cards: guarantee 3 of one suit

From a standard 52-card deck (4 suits), how many cards to guarantee 3 of the same suit?

`k = 3`, `m = 4` suits. Need `n ≥ m(k−1) + 1 = 4·2 + 1 = 9`.

Worst case: 2 cards of each suit = 8 cards, no suit has 3. The 9th card gives some suit 3 cards. **Answer: 9 cards.**

### Example 5 — Residue classes: difference divisible by 4

Among any 5 integers, two have a difference divisible by 4.

Each integer has a remainder mod 4: `0, 1, 2, or 3` — that's `m = 4` residue classes (containers). We have `n = 5` integers (objects). Since `5 > 4`, two integers fall in the same residue class: `a ≡ b (mod 4)`, so `a − b ≡ 0 (mod 4)` — their difference is divisible by 4.

### Example 6 — Points in a square

Five points are placed inside a square of side length 2. Show that two points are within distance √2 of each other.

Divide the square into 4 smaller squares of side 1 (the containers). We have 5 points (objects) into 4 small squares. By PHP, some small square contains 2 points. The maximum distance between two points in a unit square is the diagonal: `√(1²+1²) = √2`. So those two points are within √2. ✓

---

## Connections — how this topic links to the rest of the course

- **Functions:** `n > m` means no injection from an n-set to an m-set exists — so not every function between finite sets is injective (theory-functions.md).
- **Counting:** PHP is a counting technique alongside sum/product rules and complements (theory-counting.md).
- **Number theory:** residue classes mod m are containers; PHP shows collisions in hashing and modular arithmetic (theory-number-theory.md).
- **Graph theory:** degree sequences and graph existence can be argued via PHP (theory-graphs.md).
- **Inclusion–exclusion:** PHP gives existence/lower bounds; IEP gives exact counts. Complementary tools.
- **Ramsey theory (extension):** PHP is the seed of Ramsey theory — "any sufficiently large structure contains some order".

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| "Some container has ≥ 2" vs "every container has ≥ 2" | PHP guarantees only *one* overloaded container, not all. | Read carefully: PHP says "at least one". |
| Using basic PHP when generalised is needed | Basic gives 2 items; if you need k items, use `⌈n/m⌉` or `n ≥ m(k−1)+1`. | Match the guarantee to the question (2 vs k). |
| Forgetting the contrapositive | To prove `n ≤ m`, show no container can hold 2. | PHP's contrapositive is often the easier direction. |
| Applying PHP to infinite sets carelessly | Basic form needs finite `n > m`; infinite cases need the infinite PHP. | Check finiteness; use infinite PHP for infinite settings. |
| Picking the wrong containers | The hard part is defining objects and holes well. | Think about what property forces a collision (remainders, colours, regions, etc.). |

---

## Core vs extension

**Core syllabus (examined):**
- Basic form: `n > m` ⇒ some container has ≥ 2
- Generalised form: some container has ≥ `⌈n/m⌉`
- Guarantee form: `n ≥ m(k−1) + 1` to get k in one container
- Contrapositive: injection n→m impossible when `n > m`
- Worst-case examples (socks, cards)
- Residue-class collisions mod m

**Extension (useful, not usually examined in depth):**
- Ramsey theory
- Probabilistic method
- Infinite pigeonhole principle
- Multidimensional PHP
- Van der Waerden-type results
- Hashing and load balancing (computer science)

---

## Links

- Topic guide: `../../content/topics/pigeonhole.md`
- Functions: `theory-functions.md` (injective n→m impossible when n>m)
- Counting: `theory-counting.md` (sum/product rule context)
- Number theory: `theory-number-theory.md` (residue classes mod m)
- Simulation: `../../content/simulations/sim-balls-boxes.html`
