# Derivation: Geometric series

**Formula:** $$\sum_{k=0}^{n} r^k = \frac{r^{n+1} - 1}{r - 1}\quad\text{for } r \ne 1$$

## Derivation

Let $S = 1 + r + r^2 + \cdots + r^n$.

Multiply both sides by $r$:

$$rS = r + r^2 + r^3 + \cdots + r^{n+1}$$

Subtract the second equation from the first. Most terms cancel (telescoping):

$$S - rS = (1 + r + r^2 + \cdots + r^n) - (r + r^2 + \cdots + r^{n+1})$$
$$S(1 - r) = 1 - r^{n+1}$$

Solve for $S$:

$$S = \frac{1 - r^{n+1}}{1 - r} = \frac{r^{n+1} - 1}{r - 1}$$

This division by $1 - r$ (equivalently $r - 1$) is valid only when $r \ne 1$.

## Special case: r = 1

If $r = 1$, every term is $1$, so the sum is $\sum_{k=0}^{n} 1 = n + 1$. The formula gives $0/0$, which is why we exclude $r = 1$.

## When to use

To sum a geometric progression $1 + r + r^2 + \cdots + r^n$. Common in recurrence solutions, financial mathematics, and algorithm analysis.

**Related workthroughs:** E16 q15–q16, E19 q16–q18 (appears in formula lists).

**Formula explorer:** [induction-and-recursion](../formula-explorer/induction-and-recursion.md)
