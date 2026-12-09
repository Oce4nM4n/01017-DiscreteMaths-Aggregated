# Partitions in combinatorics — guided walkthrough

## The question

How many ways can you split a set into blocks (set partitions, counted by Bell and Stirling numbers), and how many ways can you write an integer as a sum of positive integers (integer partitions)? And how do these connect to circular seating — the cycle type of a permutation? This guide covers set partitions, integer partitions, and the cycle-type bridge between them.

## Why it comes up on the exam

The 01017 exam asks for Stirling numbers of the second kind $S(n,k)$, Bell numbers $B_n$, integer partitions $p(n)$, and cycle-type counting of permutations — topic slug `counting` (with `relations` for equivalence classes induced by partitions). The profile formula for counting permutations of a given cycle type is a standard exam computation.

## The method

**Set partitions:** A partition of an $n$-element set into exactly $k$ non-empty unordered blocks is counted by the Stirling number of the second kind $S(n,k)$. The Bell number $B_n=\sum_{k=0}^n S(n,k)$ counts all set partitions (any number of blocks).

**Integer partitions:** $p(n)$ counts the ways to write $n$ as a sum of positive integers, order ignored (non-increasing). A partition's *profile* records how many parts of each size: $1^{m_1}2^{m_2}\cdots$ with $\sum j\,m_j=n$.

**Cycle-type bridge:** A permutation's cycles are like circular seatings of its blocks — a block of size $j$ can be seated in a circle in $(j-1)!$ ways. The number of permutations of $n$ with profile $1^{m_1}2^{m_2}\cdots$ is

$$\frac{n!}{\prod_j (j!)^{m_j}\,m_j!}.$$

The denominator divides out: within each block of size $j$, the $j!$ orderings collapse to $(j-1)!$ cycles (factor $j$), and the $m_j$ blocks of the same size are unordered (factor $m_j!$), giving $j^{m_j}m_j!$ per size — equivalently the formula above.

## Worked solution

### Example 1 — set partitions of $\{1,2,3,4\}$ into 2 blocks

$S(4,2)=7$ — the 7 partitions are:

$$
\{\{1\},\{2,3,4\}\},\ \{\{2\},\{1,3,4\}\},\ \{\{3\},\{1,2,4\}\},\ \{\{4\},\{1,2,3\}\},\ 
\{\{1,2\},\{3,4\}\},\ \{\{1,3\},\{2,4\}\},\ \{\{1,4\},\{2,3\}\}.
$$

So **7** ways to split 4 elements into 2 non-empty unordered blocks.

### Example 2 — Bell number $B_4$

$B_4 = S(4,0)+S(4,1)+S(4,2)+S(4,3)+S(4,4) = 0+1+7+6+1 = 15$.

So **15** set partitions of a 4-element set (any number of blocks).

### Example 3 — integer partitions of 5

The partitions of 5 (non-increasing):

$$5,\ 4+1,\ 3+2,\ 3+1+1,\ 2+2+1,\ 2+1+1+1,\ 1+1+1+1+1.$$

So $p(5)=\mathbf{7}$.

### Example 4 — cycle type of permutations of 4

How many permutations of 4 elements have cycle type $(2,2)$ — i.e. two 2-cycles? Profile $m_2=2$, all other $m_j=0$:

$$
\frac{4!}{(2!)^2\cdot 2!} = \frac{24}{4\cdot 2} = \frac{24}{8} = 3.
$$

These are $(1\,2)(3\,4)$, $(1\,3)(2\,4)$, $(1\,4)(2\,3)$ — **3** permutations.

### Example 5 — cycle type $(3,1)$ of permutations of 4

Profile $m_3=1, m_1=1$:

$$
\frac{4!}{(3!)^1\cdot 1!\cdot(1!)^1\cdot 1!} = \frac{24}{6} = 4.
$$

So **4** permutations of cycle type $(3,1)$ — the 3-cycles fixing one point.

## Your turn

1. Compute $S(5,2)$ (partitions of 5 elements into 2 blocks).
2. Compute $B_3$ (all set partitions of a 3-element set).
3. How many permutations of 5 elements have cycle type $(2,2,1)$ — two 2-cycles and one fixed point?

<details>
<summary>Answers</summary>

1. $S(5,2) = 2^{5-1}-1 = 15$ (or $S(5,2)=S(4,1)+2S(4,2)=1+2\cdot7=15$). Answer: **15**.
2. $B_3 = S(3,0)+S(3,1)+S(3,2)+S(3,3) = 0+1+3+1 = \mathbf{5}$.
3. Profile $m_2=2, m_1=1$: $\dfrac{5!}{(2!)^2\cdot2!\cdot(1!)^1\cdot1!} = \dfrac{120}{4\cdot2} = \dfrac{120}{8} = \mathbf{15}$.

</details>

## Formulae used

- Stirling numbers of the second kind $S(n,k)$: partitions of an $n$-element set into exactly $k$ non-empty unordered blocks; recurrence $S(n,k)=k\,S(n-1,k)+S(n-1,k-1)$, with $S(0,0)=1$, $S(n,0)=S(0,n)=0$ for $n>0$.
- Bell number: $B_n=\sum_{k=0}^n S(n,k)$ — all set partitions of an $n$-element set.
- Integer partitions $p(n)$: ways to write $n$ as a non-increasing sum of positive integers; order ignored.
- Cycle-type profile formula: permutations of $n$ with profile $1^{m_1}2^{m_2}\cdots$ ($\sum j\,m_j=n$) number
  $$\frac{n!}{\prod_j (j!)^{m_j}\,m_j!}.$$
- Cycle bridge: a block of size $j$ becomes $(j-1)!$ cycles; $m_j$ equal-sized blocks are unordered, giving the $m_j!$ denominator.

## Additional worked examples

### Example 6 — Stirling recurrence: compute $S(5,2)$ two ways

- Direct formula $S(n,2)=2^{n-1}-1$: $S(5,2)=2^4-1=\mathbf{15}$.
- Recurrence check: $S(5,2)=2\cdot S(4,2)+S(4,1) = 2\cdot7+1 = 15$. ✓

### Example 7 — exam-style MCQ: Bell vs Stirling

**Question.** $B_4$ counts set partitions of a 4-element set. Which value is it?

- (A) 7
- (B) 14
- (C) 15
- (D) 16

**Solution.** $B_4 = S(4,1)+S(4,2)+S(4,3)+S(4,4) = 1+7+6+1 = \mathbf{15}$ (the $S(4,0)=0$ term is empty). Option (A) 7 is just $S(4,2)$ — exactly $2$ blocks; option (D) 16 is $2^4$, the number of subsets, not partitions.

**Answer: (C).**

## Common traps

- **Confusing $S(n,k)$ with $p(n)$.** $S(n,k)$ is for *labelled* elements split into blocks; $p(n)$ is for an integer written as a sum. They give different numbers (e.g. $S(4,2)=7$ and $p(4)=5$ happen to differ).
- **Forgetting blocks are unordered.** The $m_j!$ factor in the cycle-type denominator accounts for the blocks of the same size being interchangeable — omitting it overcounts.
- **Bell vs Stirling.** $B_n$ sums over all $k$; $S(n,k)$ is for exactly $k$ blocks. Read the question carefully.
- **Integer partitions are order-independent.** $3+2$ and $2+3$ are the same partition; list them non-increasing to avoid duplicates.

## Exam traps

- **$S(n,k)$ vs $p(n)$.** $S(n,k)$ handles *labelled* elements into blocks; $p(n)$ handles an integer as a sum — different numbers ($S(4,2)=7$, $p(4)=5$).
- **Blocks are unordered** — the $m_j!$ factor in the cycle-type denominator exists because same-size blocks are interchangeable; omitting it overcounts.
- **Bell sums over all $k$; Stirling is exactly $k$ blocks** — read the question carefully.
- **Integer partitions list non-increasing** to avoid counting $3+2$ and $2+3$ twice.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Topic guide: [Relations](../topics/relations.md) — equivalence classes induced by partitions
- Other guides: [circular-seating](./circular-seating.md) (cycles are circular seatings of blocks — the $(j-1)!$ bridge), [restricted-permutations](./restricted-permutations.md) (permutations with constraints)

## Calculator

```python
from discrete_tools import set_partitions_count, integer_partition_count

# Example 1: S(4,2) = 7.
print(set_partitions_count(4, 2))   # -> 7

# Example 3: p(5) = 7.
print(integer_partition_count(5))   # -> 7

# Your turn Q3: cycle type (2,2,1) of S_5 -> 15 (computed via the profile formula).
import math
print(math.factorial(5) // ((2**2) * math.factorial(2) * (1**1) * math.factorial(1)))   # -> 15
```