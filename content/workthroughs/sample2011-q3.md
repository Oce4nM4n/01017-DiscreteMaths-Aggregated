# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 3

**Question id:** sample2011-q3
**Topic:** number-theory
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** sfd(110, 38) = 2, r = 9, s = -26

## The question

1. Udfør Euklids udvidede algoritme på tallene 110 og 38. Find sfd(110, 38) og tal r og s så sfd(110, 38) = r $\cdot$ 110 + s $\cdot$ 38.

## Strategy

This is a number-theory question. Run the Euclidean algorithm with \(a = bq + r,\ 0 \le r < |b|\), track the Bézout coefficients via \(r_i = s_i a + t_i b\), and read off \(\gcd(a,b) = sa + tb\). The result is sfd(110, 38) = 2, r = 9, s = -26.

## Step-by-step solution

1. Euclid: 110 = 2 $\cdot$ 38 + 34, 38 = 1 $\cdot$ 34 + 4, 34 = 8 $\cdot$ 4 + 2, so gcd(110, 38) = 2.
2. Back-substitution: 2 = 34 - 8 $\cdot$ 4 = ... = 9 $\cdot$ 110 - 26 $\cdot$ 38.
3. sfd(110, 38) = 2, r = 9, s = -26. sfd(110, 38) = 2, r = 9, s = -26

## Formulae used

- $a = bq + r,\quad 0 \le r < |b|$
- $a \mid b \iff \exists q \in \mathbb Z,\, b = aq$
- $\gcd(a, b) = sa + tb,\quad s, t \in \mathbb Z$
- $\operatorname{lcm}(a, b) = \dfrac{|ab|}{\gcd(a, b)}$
- $p \mid ab \Rightarrow p \mid a \text{ or } p \mid b$ for prime $p$

## Common traps

- Getting the sign of the remainder wrong: the remainder must satisfy \(0 \le r < |b|\).
- Splitting a composite divisibility as if it were prime; Euclid's lemma applies only to primes.
- Losing track of the Bézout coefficients across the Euclidean-algorithm table rows.

## Related

- Topic guide: [Number Theory](../topics/number-theory.md)
- Cheatsheet: [Number Theory](../cheatsheets/number-theory.md)
- Notebook: [number_theory.ipynb](../notebooks/number_theory.ipynb)
- Calculator: extended_euclidean_table
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 3
