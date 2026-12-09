# Derivation: Counting principles

## 1. Product rule

**Formula:** $$n_1 \cdot n_2 \cdot \cdots \cdot n_m$$

If a procedure has $m$ independent steps and step $i$ has $n_i$ options, the total number of outcomes is the product. This is because each choice at step 1 can be paired with each choice at step 2, etc., giving an $m$-dimensional grid of size $n_1 \times n_2 \times \cdots \times n_m$.

**Condition:** Steps must be independent (number of options at each step does not depend on prior choices).

## 2. Sum rule

**Formula:** $$N_1 + N_2 + \cdots + N_t$$

If outcomes split into $t$ mutually exclusive (disjoint) cases with sizes $N_1, \ldots, N_t$, the total is the sum.

**Condition:** Cases must be disjoint (no overlap); otherwise you'd double-count.

## 3. Permutations

**Formula:** $$P(n, k) = \frac{n!}{(n-k)!}$$

Choose and arrange $k$ distinct items from $n$, where order matters:
- First position: $n$ options
- Second position: $n-1$ options
- ...
- $k$-th position: $n-k+1$ options

Product: $n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}$.

**Condition:** Order matters, no repetition.

## 4. Combinations

**Formula:** $$\binom{n}{k} = \frac{n!}{k!(n-k)!}$$

Choose $k$ items from $n$ where order does NOT matter. Start from $P(n, k)$ ordered selections, then divide by $k!$ because each unordered group of $k$ items was counted $k!$ times (once for each ordering).

**Condition:** Order does not matter, no repetition.

**Key distinction:** Use $\binom{n}{k}$ when the hand/group is unordered (e.g. a card hand, a committee). Use $P(n, k)$ when order matters (e.g. a race ranking, a code).

## 5. Circular arrangements

**Formula:** $$(n-1)!$$

Arrange $n$ distinct objects around a circle. Fix one object's position (to remove rotational symmetry), then arrange the remaining $n-1$ linearly: $(n-1)!$.

**Condition:** Rotations are considered the same arrangement.

## 6. Subsets

**Formula:** $$2^n$$

Each of $n$ elements is either in or out of a subset: 2 choices per element, independent, giving $2^n$ total subsets.

## 7. Inclusion-exclusion (two sets)

**Formula:** $$|A \cup B| = |A| + |B| - |A \cap B|$$

Add the sizes of $A$ and $B$, but elements in $A \cap B$ were counted twice, so subtract $|A \cap B|$ once.

**Example (E19 q15):** Multiples of 6 or 9 in $\{1, \ldots, 180\}$:
- $|A| = \lfloor 180/6 \rfloor = 30$
- $|B| = \lfloor 180/9 \rfloor = 20$
- $|A \cap B| = \lfloor 180/\text{lcm}(6,9) \rfloor = \lfloor 180/18 \rfloor = 10$
- $|A \cup B| = 30 + 20 - 10 = 40$

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
