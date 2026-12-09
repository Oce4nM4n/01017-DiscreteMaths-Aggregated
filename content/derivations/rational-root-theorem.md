# Derivation: Rational root theorem

**Formula:** $$a/b \text{ (in lowest terms) is a root of } P(x) = c_n x^n + \cdots + c_0 \;\Rightarrow\; a \mid c_0 \text{ and } b \mid c_n$$

## Statement

Let $P(x) = c_n x^n + \cdots + c_1 x + c_0$ be a polynomial with integer coefficients ($c_n \ne 0$). If $a/b$ is a rational root of $P$ written in lowest terms ($\gcd(a, b) = 1$, $b > 0$), then

$$a \mid c_0 \qquad\text{and}\qquad b \mid c_n.$$

That is, the numerator divides the constant term and the denominator divides the leading coefficient.

## Derivation

Since $a/b$ is a root,

$$c_n (a/b)^n + c_{n-1} (a/b)^{n-1} + \cdots + c_1 (a/b) + c_0 = 0.$$

Multiply by $b^n$:

$$c_n a^n + c_{n-1} a^{n-1} b + \cdots + c_1 a b^{n-1} + c_0 b^n = 0.$$

**Showing $a \mid c_0$:** move the constant term to the right:

$$c_0 b^n = -\bigl(c_n a^n + c_{n-1} a^{n-1} b + \cdots + c_1 a b^{n-1}\bigr).$$

Every term on the right contains a factor $a$, so $a \mid c_0 b^n$. Since $\gcd(a, b) = 1$, we have $\gcd(a, b^n) = 1$, hence $a \mid c_0$ (Euclid's lemma: if $a \mid c_0 b^n$ and $\gcd(a, b) = 1$, then $a \mid c_0$).

**Showing $b \mid c_n$:** move the leading term to the right:

$$c_n a^n = -\bigl(c_{n-1} a^{n-1} b + \cdots + c_1 a b^{n-1} + c_0 b^n\bigr).$$

Every term on the right contains a factor $b$, so $b \mid c_n a^n$. Since $\gcd(a, b) = 1$, $\gcd(b, a^n) = 1$, hence $b \mid c_n$.

## Example

$P(x) = 2x^2 - 5x + 3$. Possible rational roots: numerators divide $c_0 = 3$ ($\pm 1, \pm 3$), denominators divide $c_n = 2$ ($1, 2$). Candidates:

$$\pm 1,\ \pm 3,\ \pm \tfrac12,\ \pm \tfrac32.$$

Testing: $P(1) = 2 - 5 + 3 = 0$, so $1$ is a root. Indeed $2x^2 - 5x + 3 = (2x - 3)(x - 1)$, whose roots are $1$ and $3/2$ — both in the candidate list. ✓

## Condition

The polynomial must have integer coefficients and the candidate root must be written in lowest terms ($\gcd(a, b) = 1$). The theorem lists possible rational roots; not every candidate is an actual root (each must be tested by substitution).

## When to use

To generate a finite list of candidate rational roots of an integer polynomial, which can then be tested by substitution or synthetic division. Used together with the root-factor theorem ($x - x_0 \mid P(x) \iff P(x_0) = 0$) to factor polynomials over $\mathbb Q$.

**Related workthroughs:** E16 q19–q20, E19 q21–q26.

**Formula explorer:** [polynomials](../formula-explorer/polynomials.md)
