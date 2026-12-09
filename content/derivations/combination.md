# Derivation: Combinations

**Formula:** $$\binom{n}{k} = \frac{n!}{k!(n-k)!},\quad 0 \le k \le n$$

## Statement

The number of ways to choose $k$ distinct items from $n$ available items, where order does NOT matter and repetition is not allowed ("$n$ choose $k$"), is

$$\binom{n}{k} = \frac{n!}{k!(n-k)!}.$$

Special cases: $\binom{n}{0} = \binom{n}{n} = 1$ and $\binom{n}{k} = \binom{n}{n-k}$.

## Derivation

Start from the $P(n, k)$ ordered selections (see permutations). Each unordered group of $k$ items was counted once for every possible ordering of those $k$ items, i.e. $k!$ times. Since all orderings of a group are distinct ordered selections but represent the same unordered group, divide by $k!$:

$$\binom{n}{k} = \frac{P(n, k)}{k!} = \frac{n!}{(n-k)!\,k!}.$$

## Example

How many 5-card hands can be dealt from a standard 52-card deck? Order in the hand does not matter:

$$\binom{52}{5} = \frac{52!}{5!\,47!} = \frac{52 \cdot 51 \cdot 50 \cdot 49 \cdot 48}{5 \cdot 4 \cdot 3 \cdot 2 \cdot 1} = 2\,598\,960.$$

## Condition

Order does not matter and each item is used at most once. If order matters, use $P(n, k)$. If items may be repeated, use counting with repetition ($m^n$ for sequences, or stars and bars for multisets).

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
