# Inclusion–exclusion — guided walkthrough

## The question

How do you count the size of a union of overlapping sets without double-counting — and the related problems of counting onto functions, derangements (no fixed points), and the prime-counting sieve? Inclusion–exclusion is the standard 01017 exam tool for all of these.

## Why it comes up on the exam

The 01017 exam regularly asks for a union of three sets, the number of onto functions between finite sets, or a derangement count. These all live under the topic slug `inclusion-exclusion` (closely related to `counting` and `number-theory`), and they all use the same alternating sum, so one method carries you across several question types.

## The method

1. Write down the universe size $N$ and each bad property as a set $A_i$ (elements that *have* property $i$).
2. Add the single-set sizes $\sum |A_i|$.
3. Subtract the pairwise intersections $\sum |A_i\cap A_j|$.
4. Add back the triple intersections $\sum |A_i\cap A_j\cap A_k|$.
5. Keep alternating signs until you reach the intersection of all sets.
6. For "none of the properties," subtract the union from the universe: $N_{\text{none}} = N - |A_1\cup\cdots\cup A_n|$.

The signs alternate: $+$ for odd-sized intersections, $-$ for even-sized intersections. Every element lying in exactly $r$ of the sets ends up counted exactly once.

## Worked solution

### Example 1 — union of three sets

Three sets $A, B, C$ with

$$|A|=10,\quad |B|=12,\quad |C|=8,$$
$$|A\cap B|=4,\quad |A\cap C|=3,\quad |B\cap C|=2,\quad |A\cap B\cap C|=1.$$

Find $|A\cup B\cup C|$.

$$
\begin{aligned}
|A\cup B\cup C|
&= |A|+|B|+|C|
   -|A\cap B|-|A\cap C|-|B\cap C|
   +|A\cap B\cap C|\\
&= 10+12+8-4-3-2+1\\
&= 22.
\end{aligned}
$$

So the union contains **22** elements.

### Example 2 — onto functions

Count the onto (surjective) functions from a 5-element set to a 3-element set. Total functions: $3^5 = 243$. Subtract functions missing at least one element of the codomain:

$$
\begin{aligned}
\text{onto}
&= 3^5 - \binom{3}{1}2^5 + \binom{3}{2}1^5 - \binom{3}{3}0^5\\
&= 243 - 3\cdot 32 + 3\cdot 1 - 0\\
&= 243 - 96 + 3\\
&= 150.
\end{aligned}
$$

So there are **150** onto functions.

### Example 3 — derangements of 5 elements

A derangement is a permutation with no fixed points. The formula

$$D_n = n!\sum_{k=0}^{n}\frac{(-1)^k}{k!}
= n! - \binom{n}{1}(n-1)! + \binom{n}{2}(n-2)! - \cdots$$

gives, for $n=5$:

$$
\begin{aligned}
D_5
&= 5! - \binom51 4! + \binom52 3! - \binom53 2! + \binom54 1! - \binom55 0!\\
&= 120 - 5\cdot 24 + 10\cdot 6 - 10\cdot 2 + 5\cdot 1 - 1\\
&= 120 - 120 + 60 - 20 + 5 - 1\\
&= 44.
\end{aligned}
$$

So **44** of the 120 permutations of 5 elements are derangements.

### Example 4 — prime-counting sieve

Count the integers in $\{1,\dots,30\}$ not divisible by 2, 3, or 5. Let $A_2,A_3,A_5$ be the multiples of each prime within 30.

$$
\begin{aligned}
N_{\text{none}}
&= 30 -\Big(\lfloor\tfrac{30}{2}\rfloor+\lfloor\tfrac{30}{3}\rfloor+\lfloor\tfrac{30}{5}\rfloor\Big)
   +\Big(\lfloor\tfrac{30}{6}\rfloor+\lfloor\tfrac{30}{10}\rfloor+\lfloor\tfrac{30}{15}\rfloor\Big)
   -\lfloor\tfrac{30}{30}\rfloor\\
&= 30 -(15+10+6) + (5+3+2) - 1\\
&= 30 - 31 + 10 - 1\\
&= 8.
\end{aligned}
$$

These are $1,7,11,13,17,19,23,29$ — eight numbers (seven primes plus 1).

## Your turn

Attempt these, then check against the answers below.

1. Three sets $A,B,C$ have $|A|=15$, $|B|=12$, $|C|=10$, pairwise intersections $|A\cap B|=5$, $|A\cap C|=4$, $|B\cap C|=3$, and triple intersection $|A\cap B\cap C|=2$. Find $|A\cup B\cup C|$.
2. Count the onto functions from a 4-element set to a 2-element set.
3. How many permutations of 4 elements are derangements ($D_4$)?
4. How many integers in $\{1,\dots,30\}$ are divisible by none of 2, 3, 5? (Same universe as Example 4, but answer the "divisible by none" count directly — compare with Example 4's complement framing.)

<details>
<summary>Answers</summary>

1. $15+12+10-5-4-3+2 = \mathbf{27}$.
2. $2^4-\binom21 1^4 = 16-2 = \mathbf{14}$.
3. $D_4 = 4!-\binom41 3!+\binom42 2!-\binom43 1!+\binom44 0! = 24-24+12-4+1 = \mathbf{9}$.
4. Same computation as Example 4: $\mathbf{8}$ integers are divisible by none of 2, 3, 5 (the other 22 are divisible by at least one).

</details>

## Formulae used

- Union of $n$ sets: $\displaystyle |A_1\cup\cdots\cup A_n| = \sum_{\emptyset\ne S\subseteq\{1,\dots,n\}} (-1)^{|S|+1}\left|\bigcap_{i\in S} A_i\right|$.
- Elements in none of the sets: $N_{\text{none}} = N - |A_1\cup\cdots\cup A_n|$.
- Onto functions from an $m$-element set to an $n$-element set: $\displaystyle \sum_{k=0}^{n}(-1)^k\binom nk(n-k)^m$.
- Derangements: $\displaystyle D_n = \sum_{k=0}^{n}(-1)^k\binom nk(n-k)! = n!\sum_{k=0}^{n}\frac{(-1)^k}{k!} \approx \left\lfloor \frac{n!}{e}+\frac12\right\rfloor$.
- Recurrence: $D_n=(n-1)(D_{n-1}+D_{n-2})$, with $D_0=1$, $D_1=0$.
- Rencontres numbers: permutations of $n$ with exactly $r$ fixed points $= \binom nr D_{n-r}$.
- Injective functions $m\to n$: $\frac{n!}{(n-m)!}$; bijective when $m=n$: $n!$.
- Restricted permutations (forbidden consecutive blocks): glue each block into a super-item, then IE over the glued events; overlapping blocks need care — a block can merge with a neighbor.

## Additional worked examples

### Example 5 — derangements of 6 elements via the recurrence

$D_6 = 5(D_5+D_4) = 5(44+9) = 5\cdot53 = \mathbf{265}$.

Check against the closed form: $6!\sum_{k=0}^6\frac{(-1)^k}{k!} = 720(1-1+\tfrac12-\tfrac16+\tfrac1{24}-\tfrac1{120}+\tfrac1{720}-\tfrac1{5040}) = 265$. ✓

### Example 6 — rencontres: permutations of 7 with exactly 2 fixed points

Choose the 2 fixed points: $\binom72 = 21$. Derange the remaining 5: $D_5 = 44$. Total: $21\cdot44 = \mathbf{924}$.

(Chat self-correction: an earlier draft had 630 here; the correct value is $\binom72 D_5 = 924$.)

### Example 7 — exam-style MCQ: onto functions 4→2

**Question.** How many onto functions are there from a 4-element set to a 2-element set?

- (A) 12
- (B) 14
- (C) 16
- (D) 2

**Solution.** Total functions: $2^4 = 16$. Subtract the two constant functions (all to one element): $16-2 = \mathbf{14}$. Equivalently IE: $2^4 - \binom21 1^4 = 16-2 = 14$.

**Answer: (B).** Option (C) 16 counts *all* functions, not just onto ones.

### Example 8 — union of four sets (workthrough tie-in)

From the 01017 E24 Q6 workthrough: subsets of $\{1,\dots,30\}$... actually this guide's Example 4 already covers the prime sieve; see the Related section for the E24 Q6 workthrough (union of 4 sets, answer 595).

## Exam traps

- **Forgetting the triple intersection.** With three sets, subtracting all pairwise intersections over-subtracts elements in all three — add $|A\cap B\cap C|$ back once.
- **Mixing up "onto" with "into".** Onto means every codomain element is hit; the complement is "misses at least one element," which is where IE enters.
- **Derangement sign errors.** The sum alternates starting with $n!$ positive; don't drop the final $(-1)^n\binom nn 0!$ term.
- **The sieve counts 1.** "Not divisible by 2, 3, or 5" includes 1 — the count is one more than the prime count.
- **Rencontres trap:** $\binom nr D_{n-r}$ — choose fixed points *and* derange the rest; forgetting either factor gives the wrong answer.

## Related

- Topic guide: [Inclusion-exclusion](../topics/inclusion-exclusion.md)
- Cheatsheet: [Inclusion-exclusion](../cheatsheets/inclusion-exclusion.md)
- Topic guide: [Counting](../topics/counting.md)
- Workthrough: [01017 E24 Q6 — union of 4 sets (answer 595)](../workthroughs/e24-q6.md)
- Workthrough: [01017 E23 Q25 — derangements $D_6=265$](../workthroughs/e23-q25.md)
- Workthrough: [01017 E24 Q21 — derangements ending 1,2,3 ($3!(4!-3!)=108$)](../workthroughs/e24-q21.md)
- Workthrough: [01017 E20 Q29 — subsets containing R1 or R2 (9119)](../workthroughs/e20-q29.md)
- Other guides: [restricted-permutations](./restricted-permutations.md) (IE over forbidden blocks), [euclidean-algorithm](./euclidean-algorithm.md) (linear congruence $18x\equiv12\pmod{30}$ appears as "Your turn" Q3 in both places)

## Calculator

- **Forgetting the triple intersection.** With three sets, subtracting all pairwise intersections over-subtracts the elements in all three — you must add $|A\cap B\cap C|$ back once.
- **Mixing up "onto" with "into".** Onto means every codomain element is hit; the complement is "misses at least one codomain element," which is where inclusion–exclusion enters.
- **Derangement sign errors.** The derangement sum alternates starting with $n!$ positive — do not drop the final $(-1)^n\binom{n}{n}0!$ term.
- **The sieve counts 1 too.** In the prime-counting example, "not divisible by 2, 3, or 5" includes 1, which is not prime — so the count is one more than the prime count.

## Calculator

```python
from discrete_tools import inclusion_exclusion_count, derangements_count, count_permutations_with_constraints

# Union of Example 1: Venn regions A-only=4, B-only=7, C-only=4,
# AB-only=3, AC-only=2, BC-only=1, ABC=1  -> union 22.
A = {1, 2, 3, 4, 5, 7, 8, 9, 10, 100}
B = {1, 2, 3, 6, 11, 12, 13, 14, 15, 16, 17, 100}
C = {4, 5, 6, 18, 19, 20, 21, 100}
print(inclusion_exclusion_count([A, B, C]))   # -> 22

# Derangements of 5 elements.
print(derangements_count(5))                  # -> 44

# Restricted permutations (IE over forbidden consecutive blocks).
print(count_permutations_with_constraints(
    'ABCDE', must_not_contain_any=['AB', 'BC', 'CD']))   # -> 64
```
