# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 2

**Question id:** sample2011-q2
**Topic:** counting
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** $a_i = \frac{1}{2}(2^i + (-2)^i)$

## The question

2. Bestem en talfølge a0, a1, a2, ... således at $1/(1-4x^2) = \sum_{i=0}^{\infty} a_i x^i$.

## Strategy

This is a counting question. Decide whether order matters (product rule / permutation \(P(n,k)\)) or not (combination \(\binom nk\)), split mutually exclusive cases with the sum rule, and handle circular arrangements with \((n-1)!\). The answer is $a_i = \frac{1}{2}(2^i + (-2)^i)$.

## How to recognize this question
Look for "how many ways", arrange, order, choose, select, committee, hand, circular/round table, necklace/bracelet, identical items into boxes, "no fixed point", "exactly k", "together/adjacent", "separated/not adjacent". These signal permutations, combinations, circular arrangements, stars & bars, derangements, or adjacency restrictions.
## Generalizable procedure
1. Identify the counting model: ordered or unordered, with or without repetition, distinct or identical objects.
2. Choose the rule: sum rule for alternatives (OR), product rule for sequential independent choices (AND).
3. Circular arrangements: rotations identified \(\to (n-1)!\); reflections also identified (bracelet) \(\to (n-1)!/2\).
4. Identical into distinct boxes: empty allowed \(\binom{n+m-1}{m-1}\); nonempty \(\binom{n-1}{m-1}\).
5. Adjacent: glue the pair (block method) and multiply by internal swaps.
6. Not adjacent: total minus adjacent (complement).
7. No fixed point: derangement \(D_n\); exactly k fixed: \(\binom{n}{k}D_{n-k}\).
## Step-by-step solution

1. From part 1: 1/(1-4x^2) = 1/2 * 1/(1-2x) + 1/2 * 1/(1+2x).
2. Using $1/(1-2x) = \sum 2^i x^i$ and $1/(1+2x) = \sum (-2x)^i$.
3. So $a_i = \frac{1}{2}(2^i + (-2)^i)$.

## Why this works
The sum rule counts alternatives because the cases are disjoint. The product rule multiplies because each combination of independent choices produces a unique outcome. Dividing by k! in combinations removes the k! internal orderings that permutations count separately. Circular division by n removes the n rotations of each arrangement.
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

## Search terms / keywords
counting, permutations, combinations, circular arrangement, stars and bars, derangement, adjacency, sum rule, product rule, binomial coefficient, multinomial
## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Notebook: [counting.ipynb](../notebooks/counting.ipynb)
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 2
