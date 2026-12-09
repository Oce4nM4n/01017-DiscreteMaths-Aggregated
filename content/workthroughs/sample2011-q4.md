# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 4

**Question id:** sample2011-q4
**Topic:** number-theory
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Nej

## The question

2. Findes der heltal r og s så 1 = r $\cdot$ 110 + s $\cdot$ 38?

## Strategy

This is a number-theory question. Run the Euclidean algorithm with \(a = bq + r,\ 0 \le r < |b|\), track the Bézout coefficients via \(r_i = s_i a + t_i b\), and read off \(\gcd(a,b) = sa + tb\). The result is Nej.

## Step-by-step solution

1. Any integer combination $r\cdot110 + s\cdot38$ is a multiple of gcd(110, 38) = 2.
2. Since 1 is not divisible by 2, no such integers r, s exist.
3. Equivalently, $r\cdot110 + s\cdot38 = 2(r\cdot55 + s\cdot19)$ is always even, while 1 is odd.
4. Final answer: Nej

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
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 4
