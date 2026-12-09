# Odd and even subsets — guided walkthrough

## The question

Of all $2^n$ subsets of $\{1,\dots,n\}$, how many have even size and how many have odd size? More generally, if you split elements into types and track the parity of the count in each type, how big is each parity class? This is the "half-parity" principle and the $r$-types theorem.

## Why it comes up on the exam

The 01017 exam asks for the number of even-sized subsets, parity arguments, and counting by independent binary properties — topic slugs `counting` and `sets`. The central trick (toggle one fixed element to pair even with odd) is a classic exam technique because it avoids summing binomial coefficients.

## The method

**Half-parity principle:** For $n\ge1$, exactly half of the $2^n$ subsets have even size and half have odd size: $2^{n-1}$ each. Proof: fix an element $x$; toggling membership of $x$ pairs every even-sized subset with a distinct odd-sized subset, so the two classes are equal and sum to $2^n$.

**Independence of parts:** Split $\{1,\dots,n\}$ into odds and evens. Choosing the odd part and the even part independently means parities multiply.

**$r$-types theorem:** With $r$ independent binary properties, each of the $2^r$ parity classes has size $2^{n-r}$ (for $n\ge r$ and all properties non-trivial).

## Worked solution

### Example 1 — even-sized subsets of $\{1,2,3,4,5\}$

Total subsets: $2^5=32$. By half-parity, even-sized $=2^{5-1}=16$ and odd-sized $=16$.

Check by summing: $\binom50+\binom52+\binom54 = 1+10+5=16$. ✓

### Example 2 — subsets with an even number of odd elements

Universe $\{1,\dots,5\}$: odd elements $\{1,3,5\}$ (3 of them), even elements $\{2,4\}$ (2 of them).

Choose an even-sized subcollection of the 3 odd elements: $\binom30+\binom32 = 1+3 = 4$ ways. Choose any subcollection of the 2 even elements: $2^2=4$ ways. Total $=4\cdot4=16$.

So **16** subsets contain an even number of odd elements.

### Example 3 — $r$-types with $r=2$ on $\{1,\dots,5\}$

Two independent binary properties: (parity of #odd-elements) and (parity of #even-elements). The theorem gives $2^r=4$ classes, each of size $2^{n-r}=2^{5-2}=8$:

- odd #odd, odd #even: $2^{3-1}\cdot2^{2-1}=4\cdot2=8$
- odd #odd, even #even: $4\cdot2=8$
- even #odd, odd #even: $4\cdot2=8$
- even #odd, even #even: $4\cdot2=8$

Total $8+8+8+8=32=2^5$. ✓

### Example 4 — subsets of $\{1,\dots,6\}$ with odd size

$n=6\ge1$, so odd-sized subsets $=2^{6-1}=32$. (Even-sized also 32, total 64.)

## Your turn

1. How many subsets of $\{1,\dots,7\}$ have even size?
2. How many subsets of $\{1,\dots,7\}$ contain an odd number of odd elements?
3. On $\{1,\dots,5\}$, with $r=2$ independent parity properties, what is the size of each class and how many classes are there?

<details>
<summary>Answers</summary>

1. $2^{7-1}=\mathbf{64}$ (half of $2^7=128$).
2. Odd elements are $\{1,3,5,7\}$ (4 of them); even # of them is not what's asked — we want **odd** number of odd elements: $\binom41+\binom43=4+4=8$ ways for the odd part, times any subset of the 3 even elements $\{2,4,6\}$: $2^3=8$. Total $8\cdot8=\mathbf{64}$.
3. $2^r=4$ classes, each of size $2^{5-2}=\mathbf{8}$ (total $32$).

</details>

## Formulae used

- Half-parity principle ($n\ge1$): exactly $2^{n-1}$ even-sized and $2^{n-1}$ odd-sized subsets of $\{1,\dots,n\}$; proof by toggling one fixed element pairs the two classes bijectively.
- Sum check: $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$.
- Independence of parts: split into odds and evens; choosing each part independently makes parities multiply.
- $r$-types theorem: $r$ independent non-trivial binary properties give $2^r$ parity classes, each of size $2^{n-r}$ (for $n\ge r$).
- $n=0$ exception: the only subset is $\varnothing$ (even-sized), so the half-and-half split fails.

## Additional worked examples

### Example 5 — even size AND even number of odd elements, on $\{1,\dots,5\}$

Odd elements $\{1,3,5\}$ (3 of them), even elements $\{2,4\}$ (2 of them).
- Even # of odd elements: $\binom30+\binom32 = 1+3 = 4$ ways (sizes 0 or 2).
- To keep total size even, the even part must also have even size: $\binom20+\binom22 = 1+1 = 2$ ways.
- Total: $4\cdot2 = \mathbf{8}$ for "even #odd + even #even". The other same-parity case, odd #odd + odd #even: $(\binom31+\binom33)\cdot\binom21 = 4\cdot2 = 8$. Grand total $8+8=\mathbf{16}$ — which equals the total number of even-sized subsets of $\{1,\dots,5\}$ ($2^{5-1}=16$), as it must: even total size means both parts have the same parity. ✓

### Example 6 — exam-style MCQ: the $n=0$ edge case

**Question.** How many even-sized subsets does the empty set $\{ \}$ have?

- (A) 0
- (B) 1
- (C) 2
- (D) $2^{-1}$

**Solution.** The half-parity formula $2^{n-1}$ needs $n\ge1$. For $n=0$ there is exactly one subset, $\varnothing$, and it is even-sized. So the answer is **1**, not 0.

**Answer: (B).** The trap is blindly applying $2^{n-1}=2^{-1}$.

## Common traps

- **Applying half-parity to $n=0$.** The empty set has exactly one subset (itself, even-sized), so the "half and half" split fails for $n=0$. The principle needs $n\ge1$.
- **Confusing "even-sized subset" with "subset of even elements".** These are different: one is about cardinality, the other about which elements are chosen.
- **Forgetting the even part is free.** When counting by parity of the odd elements, the even elements can be chosen arbitrarily — multiply by $2^{\#\text{evens}}$.
- **Assuming all $r$-types classes are nonempty.** If a property is trivial (e.g. no odd elements), that class collapses; the theorem needs each property to split the set nontrivially.

## Exam traps

- **Half-parity needs $n\ge1$** — the empty set is a single even-sized subset, not half of anything.
- **Even-sized $\neq$ even elements** — cardinality parity vs element parity are different questions.
- **The even part is free** when counting by parity of odd elements — multiply by $2^{\#\text{evens}}$.
- **$r$-types classes collapse** for trivial properties — each property must split the set nontrivially.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Topic guide: [Sets](../topics/sets.md)
- Other guides: [inclusion-exclusion-applications](./inclusion-exclusion-applications.md) (both use complement-style counting), [partitions-in-combinatorics](./partitions-in-combinatorics.md) (binomial coefficients reappear)

## Calculator

```python
from discrete_tools import subset_count_size, subset_parity_counts_1_to_n

# Example 1: even-sized subsets of {1..5} = C(5,0)+C(5,2)+C(5,4) = 16.
print(subset_count_size(5, 0) + subset_count_size(5, 2) + subset_count_size(5, 4))   # -> 16

# Example 3: parity split for n=5 -> each r=2 class is 8, 4 classes total.
print(subset_parity_counts_1_to_n(5))   # -> {'odd_even_and_even_odd': 8, 'odd_odd_and_even_even': 8, 'odd_odd': 16}
```
