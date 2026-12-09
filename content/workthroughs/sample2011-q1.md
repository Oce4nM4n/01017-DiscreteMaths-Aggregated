# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 1

**Question id:** sample2011-q1
**Topic:** counting
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** A = 1/2, B = 1/2

## The question

1. Skriv 1/(1 − 4x^2) på formen A/(1 − 2x) + B/(1 + 2x) for visse tal A og B.

## Strategy

This is a counting question. Decide whether order matters (product rule / permutation \(P(n,k)\)) or not (combination \(\binom nk\)), split mutually exclusive cases with the sum rule, and handle circular arrangements with \((n-1)!\). The answer is A = 1/2, B = 1/2.

## Step-by-step solution

1. 1 - 4x^2 = (1 - 2x)(1 + 2x). Set 1/((1-2x)(1+2x)) = A/(1-2x) + B/(1+2x).
2. Multiplying: 1 = A(1+2x) + B(1-2x). x = 1/2 gives A = 1/2; x = -1/2 gives B = 1/2.
3. A = 1/2, B = 1/2. $A = 1/2, B = 1/2$

## Formulae used

- $n_1 n_2 \cdots n_m$
- $N_1 + N_2 + \cdots + N_t$
- $P(n, k) = \dfrac{n!}{(n-k)!}$
- $\binom nk = \dfrac{n!}{k!(n-k)!}$
- $(n-1)!$
- $2^n$
- $m^n$
- $\dfrac{m!}{(m-n)!}$ for $m \ge n$

## Common traps

- Using \(\binom nk\) when order matters; a permutation is needed for ordered selections.
- Using \(P(n,k)\) when order does not matter; the extra \(k!\) overcounts unordered groups.
- Dividing by the wrong symmetry factor (e.g. treating rotations as distinct in a circular arrangement).

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Notebook: [counting.ipynb](../notebooks/counting.ipynb)
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 1
