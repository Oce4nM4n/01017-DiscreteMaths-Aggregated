# Derivation: Stirling numbers of the second kind

**Formula:** $$S(n, k) = k\,S(n-1, k) + S(n-1, k-1)$$

## Statement

$S(n,k)$ is the number of ways to split $n$ labeled (distinguishable) elements into $k$ nonempty, unlabeled (indistinguishable) blocks. It answers the "distinguishable objects, indistinguishable slots" cell of the objects-in-slots matrix when exactly $k$ slots are used and none is empty.

## Derivation

Consider the element labeled $n$ in a partition of $\{1, \ldots, n\}$ into $k$ blocks. Exactly one of two cases holds:

1. **$\{n\}$ is a block by itself.** Removing it leaves a partition of the remaining $n-1$ elements into $k-1$ nonempty blocks: $S(n-1,k-1)$ ways.
2. **$n$ shares a block with other elements.** First partition $\{1, \ldots, n-1\}$ into $k$ blocks ($S(n-1,k)$ ways), then choose which of the $k$ blocks receives element $n$: $k$ choices.

The two cases are disjoint and exhaustive, hence

$$S(n, k) = k\,S(n-1, k) + S(n-1, k-1).$$

## Base cases

- $S(n, 1) = 1$: all elements in one block.
- $S(n, n) = 1$: every element is a block on its own.
- $S(n, 2) = 2^{n-1}-1$: choose a nonempty proper subset for one block; the complement is the other; swapping the two blocks gives the same partition, so $(2^n-2)/2 = 2^{n-1}-1$.
- $S(0, 0) = 1$; $S(n, 0) = 0$ for $n \ge 1$; $S(n, k) = 0$ if $k > n$ or $k < 0$.

## Connections

**Surjections.** An onto function from an $n$-element set to a $k$-element set has preimages forming $k$ nonempty unlabeled blocks; the $k$ codomain elements then label the blocks in $k!$ ways:

$$\text{surjections } n \to k = k!\,S(n, k) = \sum_{j=0}^{k}(-1)^j\binom kj (k-j)^n,$$

where the last expression is inclusion–exclusion over the codomain elements left unused.

**Bell numbers.** Allowing any number of nonempty blocks:

$$B_n = \sum_{k=0}^{n} S(n, k)$$

counts all set partitions of an $n$-element set (e.g. $B_4 = 1+7+6+1 = 15$).

## Example

Compute $S(6,3)$. Known values: $S(5,2) = 2^{4}-1 = 15$ and $S(5,3) = 25$. Then

$$S(6,3) = 3\cdot S(5,3) + S(5,2) = 3\cdot25 + 15 = 90.$$

So six distinct students can be split into exactly three nonempty indistinguishable project groups in 90 ways.

**Formula explorer:** [objects-in-slots](../formula-explorer/objects-in-slots.md)
**Cheatsheet:** [Objects in Slots cheatsheet](../pages/cheatsheet-objects-in-slots.html)
