# Derivation: Divisibility

**Formula:** $$a \mid b \iff \exists q \in \mathbb Z,\ b = aq$$

## Statement

For integers $a, b$ with $a \ne 0$, "$a$ divides $b$" (written $a \mid b$, read "a divides b" or "b is a multiple of a") means there exists an integer $q$ such that $b = aq$. Equivalently, $b/a$ is an integer, or the remainder when $b$ is divided by $a$ is 0.

## Basic properties

From $b = aq$ follow immediately:

1. **Reflexivity:** $a \mid a$ (take $q = 1$).
2. **Transitivity:** if $a \mid b$ and $b \mid c$, then $a \mid c$. ($b = aq$, $c = br = aqr$.)
3. **Linearity:** if $a \mid b$ and $a \mid c$, then $a \mid (sb + tc)$ for any integers $s, t$. ($sb + tc = a(sq + tr)$.)
4. **Comparison:** if $a \mid b$ and $b \ne 0$, then $|a| \le |b|$.

## Connection to the division algorithm

The division algorithm says that for $a \ne 0$ there are unique integers $q, r$ with $b = aq + r$ and $0 \le r < |a|$. Then $a \mid b$ exactly when the remainder $r = 0$.

## Example

- $7 \mid 21$ since $21 = 7 \cdot 3$ ($q = 3$).
- $7 \nmid 22$ since $22 = 7 \cdot 3 + 1$ (remainder 1).
- $-4 \mid 12$ since $12 = (-4) \cdot (-3)$; divisibility ignores signs.

## When to use

To express that one integer divides another without remainder. Divisibility is the foundation of gcd, lcm, Euclid's lemma, prime factorization, and modular arithmetic ($a \equiv b \pmod m$ means $m \mid (a-b)$).

**Related workthroughs:** E16 q17.

**Formula explorer:** [number-theory](../formula-explorer/number-theory.md)
