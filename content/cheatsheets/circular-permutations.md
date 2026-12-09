# Circular Permutations cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Circular permutation | en cirkulær permutation | Arrangement of $n$ distinct objects around a circle where rotations are identified: $(n-1)!$ |
| Necklace / bracelet | halskede / armbånd | Circular arrangement where rotations AND reflections are identified: $(n-1)!/2$ for $n \ge 3$ |
| Oriented seating | orienteret siddeplads | Left and right neighbors are distinguished (clockwise vs counterclockwise matter). |
| Unoriented seating | uorienteret siddeplads | Left and right neighbors are NOT distinguished (mirror images are the same). |
| Two-table seating | to-bords siddeplads | People split between two tables, each table arranged circularly. |
| Fixing argument | fikseringsargument | Fix one object to break rotational symmetry, then arrange remaining $n-1$ linearly. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Circular arrangements | $n$ distinct objects on a circle $\Rightarrow (n-1)!$ | Seatings around a round table; rotations identified. |
| Reflections identified | $n \ge 3$ on necklace $\Rightarrow (n-1)!/2$ | Each arrangement and mirror image are the same. |
| Choose-then-arrange | $\binom nk (k-1)!$ | Choose $k$ from $n$, then seat them circularly. |
| Two-table (oriented) | $\binom{3n}{n} (n-1)! (2n-1)!$ | $3n$ people, tables of $n$ and $2n$, left/right matters. |
| Two-table (unoriented) | $\binom{3n}{n} \frac{(n-1)!}{2} \frac{(2n-1)!}{2}$ | $3n$ people, tables of $n$ and $2n$, reflections identified ($n\ge3$). |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $(n-1)!$ | Circular permutations of $n$ distinct objects (rotations identified). |
| $(n-1)!/2$ for $n\ge3$ | Circular with reflections identified (necklace/bracelet). |
| $\binom{3n}{n}(n-1)!(2n-1)!$ | Two-table seating, oriented: pick who sits at table $n$, arrange both circles. |
| $\binom{3n}{n}\frac{(n-1)!}{2}\frac{(2n-1)!}{2}$ | Two-table seating, unoriented: reflections identified within each table. |
| $n!$ | Linear arrangements of $n$ distinct objects (baseline for comparison). |

## Identities & manipulation techniques

- **Fixing argument**: To count circular arrangements, fix ONE person's seat to remove rotational symmetry. Then arrange the remaining $n-1$ people linearly in the remaining seats: $(n-1)!$.
- **Why not $n!$?**: In a circle, shifting everyone one seat over gives the same arrangement. There are $n$ such rotations, so $n!/n = (n-1)!$.
- **Necklace (reflections identified)**: Each circular arrangement has a mirror image. Since reversing the circle gives the same necklace, divide by 2: $(n-1)!/2$ (valid for $n\ge3$; for $n=2$ it's just 1).
- **Two-table seating — step by step**:
  1. Choose which $n$ of the $3n$ people sit at the smaller table: $\binom{3n}{n}$.
  2. Arrange those $n$ people around table 1 circularly: $(n-1)!$.
  3. Arrange the remaining $2n$ people around table 2 circularly: $(2n-1)!$.
  4. Multiply: $\binom{3n}{n}(n-1)!(2n-1)!$.
- **Two-table unoriented**: Same as above, but divide each circular arrangement by 2 (reflections identified): $\binom{3n}{n}\frac{(n-1)!}{2}\frac{(2n-1)!}{2}$.

## The two-table problem in detail

**Problem**: $3n$ people are seated around two tables — one with $n$ seats and one with $2n$ seats. Find the number of seatings.

**Case A — Oriented (left/right neighbor matters)**:
- Choose the $n$ people for table 1: $\binom{3n}{n}$ ways.
- Seat them around table 1: $(n-1)!$ ways (rotations identified, but left/right neighbor is preserved).
- Seat the remaining $2n$ around table 2: $(2n-1)!$ ways.
- **Total**: $\displaystyle \binom{3n}{n}(n-1)!(2n-1)!$

**Case B — Unoriented (left/right neighbor does NOT matter)**:
- Same choices, but reflections identified at each table.
- Table 1: $(n-1)!/2$ arrangements (for $n\ge3$).
- Table 2: $(2n-1)!/2$ arrangements (for $2n\ge3$).
- **Total**: $\displaystyle \binom{3n}{n}\frac{(n-1)!}{2}\frac{(2n-1)!}{2}$

**Example** ($n=2$, 6 people, tables of 2 and 4):
- Case A: $\binom62 \cdot 1! \cdot 3! = 15 \cdot 1 \cdot 6 = 90$.
- Case B: table of 2 has $1!/2$ — but $n=2 < 3$, so necklace formula doesn't apply directly; a 2-person circle with reflections identified is just 1 arrangement. Table of 4: $3!/2 = 3$. Total: $15 \cdot 1 \cdot 3 = 45$.

## N people at one table — not sharing neighbors

**Problem**: Arrange $n$ people around a table. How many arrangements where no two people share the same left and right neighbor?

**Oriented version** (left vs right matters):
- Total circular arrangements: $(n-1)!$.
- Two arrangements "share neighbors" if each person has the same left neighbor and same right neighbor in both. This means one arrangement is a rotation of the other — but rotations are already identified in circular permutations. So in the oriented case, each distinct circular arrangement already has unique neighbor pairs.
- Actually, the question is usually about **derangements of neighbors**: given a reference arrangement, how many circular arrangements give every person a different left neighbor AND a different right neighbor?
- This is the **problème des ménages** (married couples problem) variant — no simple closed form, computed via inclusion–exclusion or rook polynomials.

**Unoriented version** (left vs right does NOT matter):
- Two arrangements are "the same neighbor pattern" if each person has the same set of two neighbors, regardless of which side.
- This identifies arrangements related by reflection (reversing the circle).
- Count: $(n-1)!/2$ for $n\ge3$ (each neighbor pattern appears twice — once in each orientation — among oriented circular arrangements).

## Common exam traps

- Using $n!$ instead of $(n-1)!$ for circular arrangements. Rotations are identical — fix one person.
- Forgetting that $(n-1)!/2$ only applies for $n\ge3$; for $n=2$ it's just 1, not $1/2$.
- In two-table problems, forgetting to choose WHICH people go to which table (the $\binom{3n}{n}$ factor).
- Dividing by 2 for reflections when the problem says left/right neighbor matters (oriented) — don't divide.
- Confusing "share left AND right neighbor" with "share at least one neighbor" — these are different conditions.

## Quick self-check

1. **Circular**: 5 people at a round table. How many seatings?
   Answer: $(5-1)! = 24$.

2. **Necklace**: 6 distinct beads, reflections identified.
   Answer: $(6-1)!/2 = 60$.

3. **Two-table, oriented**: 6 people, tables of 2 and 4.
   Answer: $\binom62 \cdot 1! \cdot 3! = 15 \cdot 6 = 90$.

4. **Two-table, unoriented**: 9 people ($n=3$), tables of 3 and 6.
   Answer: $\binom93 \cdot \frac{2!}{2} \cdot \frac{5!}{2} = 84 \cdot 1 \cdot 60 = 5040$.

## Related

- Topic guide: `/topics/counting/`
- Guide: `/guides/circular-seating/`
- Guide: `/guides/odd-even-subsets/`
- Derivation: [Circular arrangement](../derivations/circular-arrangement.md)
- Derivation: [Two-table seating](../derivations/two-table-seating.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
