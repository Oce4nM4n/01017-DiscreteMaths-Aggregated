# Formula explorer: Polynomials

This page collects the polynomial formulas used across the polynomials workthroughs (E16 q19–q20, E19 q21–q26).

---

## 1. Polynomial notation and degree

**Formula:** $$P(x) = a_n x^n + \cdots + a_1 x + a_0,\quad \deg P = n$$

**Variables:** $a_0, \ldots, a_n$ are coefficients (in $\mathbb{Q}$, $\mathbb{R}$, or a field); $a_n \ne 0$; $n$ is the degree; $[x^k]P(x) = a_k$ is the coefficient of $x^k$.

**Conditions:** $a_n \ne 0$ (otherwise the degree is lower). The zero polynomial $P(x) = 0$ is assigned degree $\deg 0 = -1$ by convention (or sometimes $-\infty$).

**When it applies:** To describe any polynomial and read off its degree and coefficients.

**Derivation:** [Polynomial notation and degree](../derivations/polynomial-notation.md)


---

## 2. Polynomial division (division algorithm for polynomials)

**Formula:** $$N = QM + R,\quad \deg R < \deg M$$

**Variables:** $N, M, Q, R$ are polynomials; $M \ne 0$ is the divisor; $Q$ is the quotient; $R$ is the remainder.

**Conditions:** $M \ne 0$; the remainder $R$ must have strictly smaller degree than $M$ (or $R = 0$).

**When it applies:** To divide one polynomial by another, analogous to integer division. Euclid's algorithm for polynomials repeatedly applies this: replace $(N, M)$ with $(M, R)$ until the remainder is $0$; the last non-zero remainder is a gcd.


---

## 3. Root-factor theorem

**Formula:** $$x - x_0 \mid P(x) \iff P(x_0) = 0$$

**Variables:** $x_0$ is a candidate root (number in the coefficient field); $P(x)$ is a polynomial.

**Conditions:** Works over any field (e.g. $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{Z}_p$).

**When it applies:** To connect roots (zeros) of a polynomial with its linear factors. If $x_0$ is a root, then $(x - x_0)$ is a factor; conversely, if $(x - x_0)$ is a factor, then $x_0$ is a root.

**Why it works:** Divide $P(x)$ by $(x - x_0)$: $P(x) = (x - x_0)Q(x) + r$ where $r = P(x_0)$ is the remainder (a constant). So $P(x_0) = 0$ iff the remainder is $0$ iff $(x - x_0)$ divides $P(x)$.


---

## 4. Degree of a product

**Formula:** $$\deg(PQ) = \deg P + \deg Q$$

**Variables:** $P, Q$ are non-zero polynomials.

**Conditions:** $P, Q \ne 0$. (Fails if either is the zero polynomial, since $\deg 0 = -1$.)

**When it applies:** To predict the degree of a product without multiplying out. The leading term of $PQ$ is the product of the leading terms of $P$ and $Q$.

**Derivation:** [Degree of a product](../derivations/degree-of-product.md)


---

## 5. Rational root theorem

**Formula:** $$a/b \text{ (in lowest terms) is a rational root of } P(x) = c_n x^n + \cdots + c_0 \;\Rightarrow\; a \mid c_0 \text{ and } b \mid c_n$$

**Variables:** $a/b$ is a rational number in lowest terms ($\gcd(a, b) = 1$); $c_0, \ldots, c_n$ are integer coefficients.

**Conditions:** The polynomial has integer coefficients; the root is written in lowest terms.

**When it applies:** To list all possible rational roots of an integer polynomial: candidates are $\pm$ (divisor of constant term) / (divisor of leading coefficient).

**Derivation:** [Rational root theorem](../derivations/rational-root-theorem.md)


---

## Degree

**Concept:** The degree of a nonzero polynomial $P(x) = a_n x^n + \cdots + a_0$ with $a_n \ne 0$ is $n$, the highest power of $x$ with a nonzero coefficient. Written $\deg P = n$. The zero polynomial has degree $-1$ (or $-\infty$) by convention.

**When it applies:** Determines the maximum number of roots, the end behavior, and the complexity of polynomial operations.

## Division

**Concept:** Polynomial division (division algorithm): for polynomials $N$ and $M$ ($M \ne 0$), there exist unique polynomials $Q$ (quotient) and $R$ (remainder) such that $N = QM + R$ with $\deg R < \deg M$ or $R = 0$.

**When it applies:** Euclid's algorithm for polynomials repeatedly applies this: replace $(N, M)$ with $(M, R)$ until the remainder is $0$; the last non-zero remainder is a greatest common divisor.

## Root factor theorem

**Concept:** $x - x_0 \mid P(x)$ if and only if $P(x_0) = 0$. A number $x_0$ is a root (zero) of $P$ exactly when $(x - x_0)$ is a factor of $P$.

**When it applies:** Connects roots with linear factors; used to factor polynomials by finding one root at a time.

## Multiplicity

**Concept:** The multiplicity of a root $x_0$ is the largest $k$ such that $(x - x_0)^k \mid P(x)$. A root of multiplicity $k$ means $(x - x_0)^k$ divides $P$ but $(x - x_0)^{k+1}$ does not.

**When it applies:** A root of multiplicity $k$ contributes $k$ to the total count of roots (counted with multiplicity). The fundamental theorem of algebra says a degree-$n$ polynomial has exactly $n$ complex roots counted with multiplicity.

## Related

- Notebook: [polynomials.ipynb](../notebooks/polynomials.ipynb)
- Calculator: polynomial_gcd
- Topic guide: [Polynomials](../topics/polynomials.md)
- Cheatsheet: [Polynomials](../cheatsheets/polynomials.md)
