# Derivation: Root-factor theorem and rational root theorem

**Formulas:** $$x - x_0 \mid P(x) \iff P(x_0) = 0$$ and $$a/b \text{ root (lowest terms)} \;\Rightarrow\; a \mid c_0,\ b \mid c_n$$

## Root-factor theorem (detailed)

Divide $P(x)$ by $(x - x_0)$. Since the divisor has degree 1, the remainder $r$ is a constant:

$$P(x) = (x - x_0)Q(x) + r$$

Substitute $x = x_0$:

$$P(x_0) = (x_0 - x_0)Q(x_0) + r = 0 + r = r$$

So the remainder equals $P(x_0)$. Therefore $(x - x_0)$ divides $P(x)$ (remainder 0) exactly when $P(x_0) = 0$.

## Rational root theorem

Let $P(x) = c_n x^n + \cdots + c_1 x + c_0$ with integer coefficients, and let $a/b$ be a rational root in lowest terms ($\gcd(a, b) = 1$, $b > 0$).

Then $P(a/b) = 0$, so:

$$c_n \frac{a^n}{b^n} + c_{n-1} \frac{a^{n-1}}{b^{n-1}} + \cdots + c_0 = 0$$

Multiply by $b^n$:

$$c_n a^n + c_{n-1} a^{n-1} b + \cdots + c_1 a b^{n-1} + c_0 b^n = 0$$

Move all terms except the last to one side... Actually, consider the equation mod $a$: every term except $c_0 b^n$ contains a factor of $a$, so $a \mid c_0 b^n$. Since $\gcd(a, b) = 1$, we have $\gcd(a, b^n) = 1$, so $a \mid c_0$.

Similarly mod $b$: every term except $c_n a^n$ contains a factor of $b$, so $b \mid c_n a^n$. Since $\gcd(b, a) = 1$, we have $b \mid c_n$.

## Condition: lowest terms

The theorem requires $a/b$ in lowest terms. Example: $2/4 = 1/2$; if you don't reduce, $a = 2$ need not divide $c_0$ even though $1 \mid c_0$ always.

**Related workthroughs:** E16 q19–q20, E19 q21–q26.

**Formula explorer:** [polynomials](../formula-explorer/polynomials.md)
