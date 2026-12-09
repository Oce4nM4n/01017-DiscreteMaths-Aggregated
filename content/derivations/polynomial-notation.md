# Derivation: Polynomial notation and degree

**Formula:** $$P(x) = a_n x^n + \cdots + a_1 x + a_0,\quad \deg P = n$$

## Statement

A polynomial in one variable $x$ over a coefficient field (e.g. $\mathbb Q$, $\mathbb R$, or $\mathbb Z_p$) has the form

$$P(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_1 x + a_0,$$

where $a_0, \ldots, a_n$ are coefficients and $a_n \ne 0$. Its degree is $\deg P = n$, the highest power of $x$ with a non-zero coefficient. The coefficient $a_n$ is the leading coefficient; $a_k = [x^k]P(x)$ denotes the coefficient of $x^k$; $a_0$ is the constant term.

## Conventions

- **Zero polynomial:** $P(x) = 0$ has no non-zero coefficient, so its degree is undefined in the usual sense; by convention $\deg 0 = -1$ (sometimes $-\infty$).
- **Constant polynomials:** $P(x) = c \ne 0$ have degree 0.

## Examples

- $P(x) = 3x^4 - 2x^2 + 7$: degree 4, leading coefficient 3, constant term 7.
- $P(x) = 5$: degree 0.
- $P(x) = 0$: degree $-1$ by convention.

## When to use

The degree controls the maximum number of roots (at most $\deg P$ over a field), the end behaviour, and the complexity of operations such as addition, multiplication, and division. It appears in the root-factor theorem, polynomial division, and the degree-of-product rule.

**Related workthroughs:** E16 q19–q20, E19 q21–q26.

**Formula explorer:** [polynomials](../formula-explorer/polynomials.md)
