# Derivation: Division algorithm

**Formula:** $$a = bq + r,\quad 0 \le r < |b|$$

## Statement

For any integers $a$ (dividend) and $b \ne 0$ (divisor), there exist unique integers $q$ (quotient) and $r$ (remainder) such that $a = bq + r$ and $0 \le r < |b|$.

## Why the remainder condition matters

The condition $0 \le r < |b|$ makes the quotient and remainder **unique**. Without it, we could write $7 = 2 \cdot 2 + 3$ or $7 = 2 \cdot 3 + 1$ or $7 = 2 \cdot 1 + 5$, etc. Requiring $0 \le r < 2$ forces $r = 1$ and $q = 3$.

## Connection to Euclid's algorithm

Euclid's algorithm computes $\gcd(a, b)$ by repeated application:
1. Divide $a$ by $b$: $a = bq + r$, $0 \le r < b$.
2. Replace $(a, b)$ with $(b, r)$.
3. Repeat until the remainder is $0$; the last non-zero remainder is $\gcd(a, b)$.

This works because $\gcd(a, b) = \gcd(b, r)$: any common divisor of $a$ and $b$ divides $r = a - bq$, and any common divisor of $b$ and $r$ divides $a = bq + r$.

**Related workthroughs:** E16 q17 (extended Euclidean algorithm).

**Formula explorer:** [number-theory](../formula-explorer/number-theory.md)
