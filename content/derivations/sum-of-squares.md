# Derivation: Sum of the first n squares

**Formula:** $$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

## Statement

The sum of the squares of the first $n$ positive integers is

$$1^2 + 2^2 + \cdots + n^2 = \frac{n(n+1)(2n+1)}{6}.$$

## Derivation (by induction)

**Base case ($n = 1$):** Left side $= 1^2 = 1$. Right side $= \frac{1 \cdot 2 \cdot 3}{6} = 1$. ✓

**Inductive step:** Assume the formula holds for $n = k$:

$$1^2 + \cdots + k^2 = \frac{k(k+1)(2k+1)}{6}.$$

Add $(k+1)^2$ to both sides:

$$1^2 + \cdots + k^2 + (k+1)^2 = \frac{k(k+1)(2k+1)}{6} + (k+1)^2.$$

Factor out $(k+1)$:

$$= \frac{(k+1)\bigl[k(2k+1) + 6(k+1)\bigr]}{6}
= \frac{(k+1)(2k^2 + k + 6k + 6)}{6}
= \frac{(k+1)(2k^2 + 7k + 6)}{6}.$$

Factor $2k^2 + 7k + 6 = (k+2)(2k+3)$:

$$= \frac{(k+1)(k+2)(2k+3)}{6}
= \frac{(k+1)\bigl((k+1)+1\bigr)\bigl(2(k+1)+1\bigr)}{6},$$

which is the formula with $n = k+1$. Hence the identity holds for all $n \ge 1$.

## Example

For $n = 5$:

$$1^2 + 2^2 + 3^2 + 4^2 + 5^2 = 1 + 4 + 9 + 16 + 25 = 55.$$

Formula: $\frac{5 \cdot 6 \cdot 11}{6} = 5 \cdot 11 = 55$. ✓

## When to use

To add up squared terms quickly without summing term by term — e.g. variances, sums of squared errors, or figures in induction-and-recursion workthroughs. It pairs with $\sum_{k=1}^n k = n(n+1)/2$ and the geometric series formula.

**Related workthroughs:** E16 q15–q16, E19 q16–q18.

**Formula explorer:** [induction-and-recursion](../formula-explorer/induction-and-recursion.md)
