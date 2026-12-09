# Derivation: Least common multiple formula

**Formula:** $$\operatorname{lcm}(a, b) = \frac{|ab|}{\gcd(a, b)},\quad a, b \ne 0$$

## Statement

For non-zero integers $a, b$, the least common multiple — the smallest positive integer that is a multiple of both $a$ and $b$ — satisfies

$$\gcd(a, b) \cdot \operatorname{lcm}(a, b) = |ab|.$$

## Derivation

Write the prime factorizations

$$a = \pm \prod_p p^{\alpha_p}, \qquad b = \pm \prod_p p^{\beta_p}$$

(with finitely many non-zero exponents). Then

- $\gcd(a, b) = \prod_p p^{\min(\alpha_p, \beta_p)}$ — take the smaller exponent for each prime.
- $\operatorname{lcm}(a, b) = \prod_p p^{\max(\alpha_p, \beta_p)}$ — take the larger exponent for each prime.

For each prime $p$, $\min(\alpha_p, \beta_p) + \max(\alpha_p, \beta_p) = \alpha_p + \beta_p$. Multiplying over all primes:

$$\gcd(a, b) \cdot \operatorname{lcm}(a, b) = \prod_p p^{\alpha_p + \beta_p} = |ab|,$$

hence $\operatorname{lcm}(a, b) = |ab| / \gcd(a, b)$.

## Example

$\gcd(12, 18) = 6$, so

$$\operatorname{lcm}(12, 18) = \frac{|12 \cdot 18|}{6} = \frac{216}{6} = 36.$$

Check: multiples of 12 are 12, 24, 36, ...; multiples of 18 are 18, 36, ...; the first common one is 36. ✓

## When to use

To compute an lcm from a gcd (cheaply, via Euclid's algorithm). Needed when adding or comparing fractions, solving systems of congruences with different moduli, and in the intersection step of inclusion-exclusion ($\operatorname{lcm}(6, 9) = 18$ appears in the E19 q15 example).

**Related workthroughs:** E16 q17.

**Formula explorer:** [number-theory](../formula-explorer/number-theory.md)
