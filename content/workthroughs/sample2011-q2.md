# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 2

**Question id:** sample2011-q2
**Topic:** counting
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** $a_i = \frac{1}{2}(2^i + (-2)^i)$

## The question

2. Bestem en talfølge a0, a1, a2, ... således at $1/(1-4x^2) = \sum_{i=0}^{\infty} a_i x^i$.

## Strategy

This is a counting question. Decide whether order matters (product rule / permutation \(P(n,k)\)) or not (combination \(\binom nk\)), split mutually exclusive cases with the sum rule, and handle circular arrangements with \((n-1)!\). The answer is $a_i = \frac{1}{2}(2^i + (-2)^i)$.

## Step-by-step solution

1. From part 1: 1/(1-4x^2) = 1/2 * 1/(1-2x) + 1/2 * 1/(1+2x).
2. Using $1/(1-2x) = \sum 2^i x^i$ and $1/(1+2x) = \sum (-2x)^i$.
3. So $a_i = \frac{1}{2}(2^i + (-2)^i)$.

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
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 2
