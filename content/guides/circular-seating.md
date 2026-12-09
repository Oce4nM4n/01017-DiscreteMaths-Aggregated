# Circular seating — guided walkthrough

## The question

In how many ways can $k$ people be seated around a round table, where rotations of the same arrangement are identical but reflections (clockwise vs counterclockwise order) count as different? And how does this change when you first choose which $k$ of $n$ people sit, or when reflections are identified (necklace/bracelet style)?

## Why it comes up on the exam

The 01017 exam asks for circular permutations, "choose then seat" problems, and variants where reflections are identified. These sit under the topic slug `counting` and are a standard two-stage counting pattern: choose the people, then arrange them cyclically.

## The method

1. **Circular permutations of $k$ distinct people:** $(k-1)!$. Fix one person's seat to break rotational symmetry, then permute the remaining $k-1$ people in the remaining seats linearly.
2. **Reflections identified (necklace/bracelet):** $(k-1)!/2$ for $k\ge3$, because each arrangement and its mirror image were counted separately in $(k-1)!$.
3. **Choose then arrange:** choose the $k$ people from $n$ ($\binom nk$ ways), then seat them cyclically ($(k-1)!$ ways): total $\binom nk(k-1)!$.
4. Two-stage problems multiply; the circular step always contributes $(k-1)!$ (or half that for reflections identified).

## Worked solution

### Example 1 — 5 people around a round table

Fix person A's seat to remove rotational symmetry. Arrange the other 4 people in the remaining seats: $4! = 24$.

So **24** distinct circular seatings. (Equivalently $5!/5 = 24$: divide linear arrangements by the 5 rotations.)

### Example 2 — choose 3 of 6 people and seat them at a round table

Stage 1: choose the 3 people: $\binom63 = 20$.
Stage 2: seat the 3 chosen cyclically: $(3-1)! = 2! = 2$.

Total: $20\cdot2 = \mathbf{40}$.

### Example 3 — 6 beads on a necklace (reflections identified)

Linear arrangements of 6 distinct beads: $6!$. Around a circle up to rotation: $5! = 120$. Up to rotation *and* reflection: $5!/2 = 60$.

So **60** distinct necklaces. (For $k\le2$, reflection identification changes nothing; the $(k-1)!/2$ formula applies for $k\ge3$.)

### Example 4 — 4 people at a round table, two specific people must sit together

Glue the two people together as one block. Now arrange 5 entities (the block + 3 individuals) around the table: $(5-1)! = 4! = 24$. The block itself has 2 internal orders. Total: $24\cdot2 = 48$.

So **48** seatings.

## Your turn

1. How many circular seatings of 6 distinct people?
2. Choose 4 of 8 people and seat them at a round table.
3. How many distinct bracelets (reflections identified) can be made from 6 distinct beads?

<details>
<summary>Answers</summary>

1. $(6-1)! = 5! = \mathbf{120}$.
2. $\binom84\cdot(4-1)! = 70\cdot6 = \mathbf{420}$.
3. $(6-1)!/2 = 120/2 = \mathbf{60}$.

</details>

## Formulae used

- Circular permutations of $k$ distinct people: $(k-1)!$ — fix one person's seat to break rotational symmetry, permute the other $k-1$ linearly; equivalently $k!/k$.
- Reflections identified (necklace/bracelet): $(k-1)!/2$ for $k\ge3$ (for $k\le2$ the mirror is the same arrangement anyway).
- Choose then arrange: $\binom nk(k-1)!$ — choose $k$ of $n$ people, then seat them cyclically.
- Indistinguishable tables: divide by $m!$ when $m$ identical round tables share the same role (each table's arrangements were counted $m!$ times, once per labeling of the tables).
- Block / gluing method: entities that must sit together count as one block; multiply by the block's internal orders ($2!$ for a pair).
- Multiplication principle: two-stage problems multiply — choose first, then arrange.

## Additional worked examples

### Example 5 — 8 people, two specific people must NOT sit together

Total circular seatings of 8 people: $(8-1)! = 7! = 5040$. Seatings where the two specific people sit together: glue them as one block → 7 entities around the table: $(7-1)! = 6! = 720$, times 2 internal orders = 1440. Subtract:

$$5040 - 1440 = \mathbf{3600}.$$

So **3600** seatings keep them apart.

### Example 6 — exam-style MCQ: necklaces with repeated beads

**Question.** How many distinct bracelets can be made from 4 beads where 2 are red and 2 are blue (reflections identified)?

- (A) 2
- (B) 3
- (C) 4
- (D) 6

**Solution.** This is *not* $(4-1)!/2 = 3$ — that formula needs 4 *distinct* beads. With repeated colors, enumerate the circular patterns up to rotation and reflection:

1. RRBB adjacent (the two reds adjacent; equivalently the two blues adjacent) — one pattern.
2. RBRB alternating — one pattern.

So there are **2** distinct bracelets.

**Answer: (A).** Option (B) 3 would be the distinct-bead answer $(4-1)!/2$; it wrongly treats identical beads as distinct.

### Example 7 — indistinguishable tables

Seat 6 people at 2 identical round tables, 3 at each table (tables have no labels). Choose 3 of 6 for table 1: $\binom63 = 20$, but swapping the table labels gives the same arrangement, so divide by $2!$: $20/2 = 10$ splits. Each table of 3 seats $(3-1)! = 2$ ways. Total: $10\cdot2\cdot2 = \mathbf{40}$.

## Exam traps

- **The formula $(k-1)!/2$ needs distinct beads/people** — with repeated colors it under/over-counts; enumerate patterns instead.
- **Indistinguishable tables divide by $m!$** — forgetting this double-counts table labelings.
- **Choose before you arrange:** $\binom nk(k-1)!$ — the circular factor applies to the chosen subset only.
- **Together-block:** one block = one entity around the table, so the entity count drops by 1; multiply by internal orders.
- **Not-apart = total minus together** — compute total circular seatings, then subtract the glued-block count.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Topic guide: [Counting](../topics/counting.md) — binomial coefficients used in the choose stage
- Other guides: [restricted-permutations](./restricted-permutations.md) (block method reappears as forbidden-consecutive gluing), [euclidean-algorithm](./euclidean-algorithm.md) (both guides share the "fix one thing to remove symmetry" idea)

## Calculator

- **Forgetting to divide by rotations.** Linear count $k!$ overcounts circular seatings by a factor of $k$; the answer is $(k-1)!$, not $k!$.
- **Confusing reflections with rotations.** Rotations are *always* identified in circular seating; reflections are identified only in the necklace/bracelet variant.
- **Order of stages.** You must choose the people *before* applying the circular-arrangement factor; $\binom nk(k-1)!$, not $(k-1)!\binom nk$ applied backwards.
- **The together-block trick.** When two people must sit together, treat them as one block (so $(k-1)$ entities around the table) and multiply by the block's internal $2!$ orders.

## Calculator

```python
from discrete_tools import circular_permutations, circular_permutations_with_reflections

# Example 1: 5 people around a table -> 4! = 24.
print(circular_permutations(5))   # -> 24

# Example 3: 6 beads, reflections identified -> 5!/2 = 60.
print(circular_permutations_with_reflections(6))   # -> 60

# Example 5: 8 people, two not together -> total minus together: 7! - 2*6!
import math
print(math.factorial(7) - 2*math.factorial(6))   # -> 3600
```
