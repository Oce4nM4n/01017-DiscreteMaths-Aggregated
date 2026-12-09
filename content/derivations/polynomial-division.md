# Derivation: Polynomial division and root-factor theorem

## 1. Polynomial division

**Formula:** $$N = QM + R,\quad \deg R < \deg M$$

### Statement

For any polynomials $N$ and $M \ne 0$ over a field, there exist unique polynomials $Q$ (quotient) and $R$ (remainder) such that $N = QM + R$ and either $R = 0$ or $\deg R < \deg M$.

### Why it works

It is the polynomial analogue of integer division. You repeatedly subtract multiples of $M$ from $N$ to cancel the leading term, until what remains has smaller degree than $M$.

## 2. Euclid's algorithm for polynomials

Repeatedly apply division: replace $(N, M)$ with $(M, R)$. Since degrees strictly decrease, the process terminates when the remainder is $0$. The last non-zero remainder is a greatest common divisor of $N$ and $M$ (unique up to multiplication by a non-zero constant).

**Example (E16 q19):** $N(x) = 8x^3 + 20x + 8$, $M(x) = 4x^3 + 8x + 4$.
- $8x^3 + 20x + 8 = 2(4x^3 + 8x + 4) + 4x$, so $R_1 = 4x$.
- $4x^3 + 8x + 4 = (x^2 + 2)(4x) + 4$, so $R_2 = 4$.
- $4x = x \cdot 4 + 0$.
Last non-zero remainder: $4$, a non-zero constant. So the monic gcd is $1$; $N$ and $M$ are coprime.

## 3. Root-factor theorem

**Formula:** $$x - x_0 \mid P(x) \iff P(x_0) = 0$$

### Proof

Divide $P(x)$ by $(x - x_0)$: $P(x) = (x - x_0)Q(x) + r$ where $r$ is a constant (remainder, since divisor has degree 1). Evaluate at $x_0$: $P(x_0) = (x_0 - x_0)Q(x_0) + r = r$. So the remainder $r = P(x_0)$. Hence $(x - x_0) \mid P(x)$ iff remainder is $0$ iff $P(x_0) = 0$.

### Multiplicity

If $P(x_0) = P'(x_0) = 0$ but $P''(x_0) \ne 0$, then $x_0$ is a double root (multiplicity 2): $(x - x_0)^2 \mid P(x)$.

## 4. Degree of a product

**Formula:** $$\deg(PQ) = \deg P + \deg Q$$

The leading term of $PQ$ is the product of the leading terms of $P$ and $Q$, so degrees add. Fails for the zero polynomial ($\deg 0 = -1$ by convention).

## 5. Rational root theorem

**Formula:** $$a/b \text{ (in lowest terms) is a root of } P(x) = c_n x^n + \cdots + c_0 \;\Rightarrow\; a \mid c_0 \text{ and } b \mid c_n$$

For an integer polynomial, any rational root (in lowest terms) has numerator dividing the constant term and denominator dividing the leading coefficient.

**Related workthroughs:** E16 q19–q20, E19 q21–q26.

**Formula explorer:** [polynomials](../formula-explorer/polynomials.md)
