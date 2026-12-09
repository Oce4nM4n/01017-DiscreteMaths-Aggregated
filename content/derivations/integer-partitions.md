# Derivation: Integer partitions

**Formula:** $$p(n, k) = p(n-1, k-1) + p(n-k, k)$$

## Statement

$p(n)$ is the number of ways to write $n$ as a sum of positive integers where order is ignored ($3+2$ and $2+3$ are the same partition of 5). $p(n,k)$ is the number of partitions of $n$ into exactly $k$ parts. This is the "indistinguishable objects, indistinguishable slots" cell of the objects-in-slots matrix: identical balls into identical boxes, with the box sizes given by the parts (empty boxes add no new cases).

## Derivation of the recurrence

Split the partitions of $n$ into exactly $k$ parts according to whether they contain a part equal to 1:

1. **Contains a 1.** Remove that part; what remains is a partition of $n-1$ into exactly $k-1$ parts: $p(n-1,k-1)$ ways. Re-inserting the removed 1 is the inverse operation, so this is a bijection.
2. **All parts are at least 2.** Subtract 1 from each of the $k$ parts; the result is a partition of $n-k$ into exactly $k$ positive parts: $p(n-k,k)$ ways. Adding 1 back to each part is the inverse.

The two cases are disjoint and exhaustive, so

$$p(n, k) = p(n-1, k-1) + p(n-k, k),$$

with base cases $p(n,1) = p(n,n) = 1$, $p(n,k) = 0$ for $k > n$ or $k < 1$, and $p(0,0) = 1$. The total is $p(n) = \sum_{k=1}^{n} p(n,k)$.

There is no known simple closed form for $p(n)$; values are computed with the recurrence, from the generating function below, or — for very large $n$ — via the Hardy–Ramanujan–Rademacher exact convergent series.

## Generating function

A part of size $i$ may be used $0, 1, 2, \ldots$ times, contributing

$$1 + x^i + x^{2i} + \cdots = \frac{1}{1-x^i}.$$

Multiplying over all possible part sizes gives

$$\sum_{n\ge0} p(n)\,x^n = \prod_{i=1}^{\infty} (1-x^i)^{-1} = (1-x)^{-1}(1-x^2)^{-1}(1-x^3)^{-1}\cdots$$

The coefficient of $x^n$ in this product is exactly $p(n)$.

## Conjugate partitions

Flipping a partition's Ferrers diagram turns rows into columns, giving a bijection between partitions of $n$ into at most $k$ parts and partitions of $n$ whose largest part is at most $k$. Hence "identical objects into at most $k$ indistinguishable slots" is counted by $p(n,\le k) = \sum_{j=1}^{k} p(n,j)$, computable from the same recurrence table.

## Examples

$p(4) = 5$: $4$, $3+1$, $2+2$, $2+1+1$, $1+1+1+1$.

$p(8,3) = p(7,2) + p(5,3)$. Now $p(7,2) = 3$ ($6+1, 5+2, 4+3$) and $p(5,3) = 2$ ($3+1+1, 2+2+1$), so $p(8,3) = 5$: $6+1+1$, $5+2+1$, $4+3+1$, $4+2+2$, $3+3+2$.

$p(7) = 15$.

**Formula explorer:** [objects-in-slots](../formula-explorer/objects-in-slots.md)
**Cheatsheet:** [Objects in Slots cheatsheet](../pages/cheatsheet-objects-in-slots.html)
