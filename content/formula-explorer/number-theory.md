# Formula explorer: Number Theory

This page collects the number-theoretic formulas used across the number-theory workthroughs (E16 q17).

---

## 1. Division algorithm

**Formula:** $$a = bq + r,\quad 0 \le r < |b|$$

**Variables:** $a$ is the dividend (integer), $b$ is the divisor (non-zero integer), $q$ is the quotient (integer), $r$ is the remainder (integer).

**Conditions:** $b \ne 0$; the remainder satisfies $0 \le r < |b|$ (non-negative and strictly smaller than $|b|$).

**When it applies:** To divide any integer $a$ by any non-zero integer $b$, producing a unique quotient and remainder. This is the core step of Euclid's algorithm.

**Why it works:** The remainder condition $0 \le r < |b|$ makes the quotient and remainder unique. Without it, there would be infinitely many ways to write $a = bq + r$.

**Derivation:** [division-algorithm](../derivations/division-algorithm.md)

---

## 2. Divisibility

**Formula:** $$a \mid b \iff \exists q \in \mathbb{Z},\ b = aq$$

**Variables:** $a, b$ are integers; $q$ is an integer witness.

**Conditions:** $a \ne 0$ (division by zero is undefined). $a \mid b$ reads "a divides b" or "b is a multiple of a".

**When it applies:** To express that one integer divides another without remainder. $a \mid b$ means $b/a$ is an integer.

**Derivation:** [divisibility](../derivations/divisibility.md)

---

## 3. Bézout's identity (extended Euclidean algorithm)

**Formula:** $$\gcd(a, b) = sa + tb,\quad s, t \in \mathbb{Z}$$

**Variables:** $a, b$ are integers (not both zero); $s, t$ are the Bézout coefficients (integers); $\gcd(a, b)$ is the greatest common divisor (største fælles divisor, sfd).

**Conditions:** $a, b$ not both zero. The coefficients $s, t$ are not unique, but the extended Euclidean algorithm produces one valid pair.

**When it applies:** To express the gcd as an integer linear combination of $a$ and $b$. Used to solve linear Diophantine equations and to find modular inverses.

**Why it works:** Euclid's algorithm repeatedly replaces $(a, b)$ with $(b, a \bmod b)$. Each remainder is an integer combination of the original $a$ and $b$, so the last non-zero remainder (the gcd) is also such a combination. Back-substitution recovers $s$ and $t$.

**Derivation:** [bezout-identity](../derivations/bezout-identity.md)

---

## 4. Least common multiple

**Formula:** $$\operatorname{lcm}(a, b) = \frac{|ab|}{\gcd(a, b)}$$

**Variables:** $a, b$ are non-zero integers.

**Conditions:** $a, b \ne 0$.

**When it applies:** To compute the least common multiple from the gcd. Useful when adding fractions or solving systems of congruences with different moduli.

**Derivation:** [lcm-formula](../derivations/lcm-formula.md)

---

## 5. Euclid's lemma

**Formula:** $$p \mid ab \Rightarrow p \mid a \text{ or } p \mid b\quad\text{for prime } p$$

**Variables:** $p$ is a prime number; $a, b$ are integers.

**Conditions:** $p$ must be prime. The conclusion does NOT hold for composite $p$ (e.g. $4 \mid 2\cdot 2$ but $4 \nmid 2$ and... actually $4 \mid 2$ is false; better example: $4 \mid 2\cdot 6 = 12$ but $4 \nmid 2$ and $4 \nmid 6$).

**When it applies:** To reason about prime factors of products. If a prime divides a product, it must divide at least one of the factors.

**Derivation:** [euclids-lemma](../derivations/euclids-lemma.md)

---

## Related

- Topic guide: [Number Theory](../topics/number-theory.md)
- Cheatsheet: [Number Theory](../cheatsheets/number-theory.md)
- Notebook: [number_theory.ipynb](../notebooks/number_theory.ipynb)
- Calculator: extended_euclidean_table
