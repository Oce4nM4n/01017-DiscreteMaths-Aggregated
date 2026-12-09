# Derivation: Degree of a product

**Formula:** $$\deg(PQ) = \deg P + \deg Q,\quad P, Q \ne 0$$

## Statement

For non-zero polynomials $P$ and $Q$ over a field (an integral domain), the degree of the product is the sum of the degrees:

$$\deg(PQ) = \deg P + \deg Q.$$

## Derivation

Write

$$P(x) = a_n x^n + \cdots + a_0,\quad a_n \ne 0,\quad n = \deg P,$$
$$Q(x) = b_m x^m + \cdots + b_0,\quad b_m \ne 0,\quad m = \deg Q.$$

The product's leading term comes from multiplying the two leading terms:

$$(a_n x^n)(b_m x^m) = (a_n b_m) x^{n+m}.$$

Since the coefficient field has no zero divisors, $a_n \ne 0$ and $b_m \ne 0$ imply $a_n b_m \ne 0$. All other products $a_i x^i \cdot b_j x^j$ have degree $i + j < n + m$ (because $i \le n$, $j \le m$, with at least one strict), so none can cancel the leading term. Hence $\deg(PQ) = n + m = \deg P + \deg Q$.

## Why the condition matters

The rule fails for the zero polynomial: with $\deg 0 = -1$ by convention, $\deg(P \cdot 0) = \deg 0 = -1$, while $\deg P + \deg 0 = \deg P - 1 \ne -1$ unless $\deg P = 0$. So both factors must be non-zero.

## Example

$P(x) = 3x^2 + 1$ (degree 2), $Q(x) = 2x^3 - x$ (degree 3). Then $PQ$ has degree $2 + 3 = 5$. Indeed,

$$PQ = (3x^2+1)(2x^3-x) = 6x^5 - 3x^3 + 2x^3 - x = 6x^5 - x^3 - x,$$

whose leading term $6x^5$ confirms degree 5.

## When to use

To predict the degree of a product without expanding it — useful for root counting (a product of factors has degree equal to the sum of factor degrees), polynomial division, and checking factorizations in the polynomials workthroughs.

**Related workthroughs:** E16 q19–q20, E19 q21–q26.

**Formula explorer:** [polynomials](../formula-explorer/polynomials.md)
