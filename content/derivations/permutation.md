# Derivation: Permutations

**Formula:** $$P(n, k) = \frac{n!}{(n-k)!},\quad 0 \le k \le n$$

## Statement

The number of ways to choose and arrange $k$ distinct items from $n$ available items, where order matters and repetition is not allowed, is

$$P(n, k) = n(n-1)(n-2)\cdots(n-k+1) = \frac{n!}{(n-k)!}.$$

Special cases: $P(n, n) = n!$ (arranging all $n$ items) and $P(n, 0) = 1$.

## Derivation

Fill $k$ ordered positions one at a time:

- 1st position: $n$ choices
- 2nd position: $n-1$ choices (one item already used)
- ...
- $k$-th position: $n-k+1$ choices

By the product rule, the total is $n(n-1)\cdots(n-k+1)$. Multiplying numerator and denominator by $(n-k)!$:

$$n(n-1)\cdots(n-k+1) = \frac{n(n-1)\cdots(n-k+1)(n-k)!}{(n-k)!} = \frac{n!}{(n-k)!}.$$

## Example

In how many ways can gold, silver, and bronze medals be awarded among 12 athletes? Order matters (medal type), and no athlete receives two medals:

$$P(12, 3) = \frac{12!}{9!} = 12 \cdot 11 \cdot 10 = 1320.$$

## Condition

Order matters and each item is used at most once (no repetition). If order does not matter, use combinations instead: dividing $P(n, k)$ by $k!$ gives $\binom{n}{k}$, because each unordered group of $k$ items was counted $k!$ times, once for each ordering.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
