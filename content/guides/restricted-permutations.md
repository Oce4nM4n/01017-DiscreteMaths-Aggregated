# Restricted permutations — guided walkthrough

## The question

How many permutations of the letters $A,B,C,D,E$ contain none of the consecutive blocks $AB$, $BC$, or $CD$? That is, count permutations of $ABCDE$ in which $A$ is not immediately followed by $B$, $B$ is not immediately followed by $C$, and $C$ is not immediately followed by $D$.

This is inclusion–exclusion over forbidden consecutive blocks — treat each forbidden block as a single "glued" item.

## Why it comes up on the exam

The 01017 exam asks for permutations with restrictions (certain items adjacent, certain orders forbidden, certain patterns excluded). These live under the topic slug `counting` and use inclusion–exclusion (`inclusion-exclusion`) over the forbidden events. The computation wins over any transcript claim — verify numerically.

## The method

1. Total permutations: $5! = 120$.
2. For each forbidden block (e.g. $AB$), glue the two letters into one super-item. Then permute 4 items: $4! = 24$ permutations contain $AB$.
3. Add back pairwise intersections (two blocks glued). E.g. $AB$ and $BC$ together force $ABC$ as one block: permute 3 items $\{ABC,D,E\}$: $3! = 6$. But $AB$ and $CD$ are disjoint blocks: permute 3 items $\{AB,CD,E\}$: $3! = 6$.
4. Subtract the triple intersection: $AB,BC,CD$ together force $ABCDE$ as one block: $1! = 1$.
5. By inclusion–exclusion, the count avoiding all three is $120 - (24+24+24) + (6+6+6) - 1$.

Note: $AB$ and $BC$ overlap (share $B$), so they merge into one triple block $ABC$. $AB$ and $CD$ are disjoint, so they form two separate blocks. This overlap/disjoint distinction is the key subtlety.

## Worked solution

### Example 1 — the original problem: avoid AB, BC, CD

Total: $5! = 120$.

Single forbidden blocks (each glued to one super-item, 4 items permuted):
- contains $AB$: $4! = 24$
- contains $BC$: $4! = 24$
- contains $CD$: $4! = 24$
Sum of singles: $72$.

Pairwise intersections:
- $AB$ and $BC$: force block $ABC$ → permute $\{ABC,D,E\}$: $3! = 6$
- $AB$ and $CD$: disjoint blocks → permute $\{AB,CD,E\}$: $3! = 6$
- $BC$ and $CD$: force block $BCD$ → permute $\{A,BCD,E\}$: $3! = 6$
Sum of pairs: $18$.

Triple intersection:
- $AB$ and $BC$ and $CD$: force block $ABCDE$ → $1! = 1$.

Avoiding all three:
$$
120 - 72 + 18 - 1 = \mathbf{64}.
$$

### Example 2 — avoid only AB and BC

Total $120$. Singles: $AB$ → 24, $BC$ → 24, sum 48. Pair: $AB$ and $BC$ force $ABC$ → $3! = 6$. Avoid both:

$$
120 - 48 + 6 = \mathbf{78}.
$$

### Example 3 — avoid AB and CD (disjoint blocks)

Total $120$. Singles: $24+24=48$. Pair: $AB$ and $CD$ disjoint → $3! = 6$. Avoid both:

$$
120 - 48 + 6 = \mathbf{78}.
$$

Same numeric answer as Example 2, but for a different reason (disjoint vs overlapping blocks both give $3!$ here, coincidentally).

### Example 4 — avoid AB, BC, CD, DE (a chain of four)

Total $120$. Singles: $4\cdot24=96$.
Pairs: adjacent pairs ($AB$&$BC$, $BC$&$CD$, $CD$&$DE$) force triples → $3!$ each, 3 of them = 18. Disjoint pairs ($AB$&$CD$, $AB$&$DE$, $BC$&$DE$) → two blocks → $3!$ each, 3 of them = 18. Sum of pairs = 36.
Triples: $AB,BC,CD$ → $ABCDE$... wait that's 4 blocks. Let me recompute: triples of forbidden blocks among $\{AB,BC,CD,DE\}$:
- $AB,BC,CD$ → force $ABCDE$... no, $ABC$ and $CD$ → $ABCD$ as one block + $E$ → $2! = 2$.
- $AB,BC,DE$ → $ABC$ block + $DE$ block → 2 blocks → $2! = 2$.
- $AB,CD,DE$ → $AB$ + $CDE$ → 2 blocks → $2! = 2$.
- $BC,CD,DE$ → $B$... $BCD$ and $DE$ → $BCDE$ block + $A$ → $2! = 2$.
Sum of triples = 8.
Quadruple: $AB,BC,CD,DE$ → $ABCDE$ one block → $1! = 1$.

Avoid all: $120 - 96 + 36 - 8 + 1 = \mathbf{53}$.

## Your turn

1. Count permutations of $ABCDE$ avoiding only the block $AB$.
2. Count permutations of $ABCD$ avoiding both $AB$ and $BC$.
3. Count permutations of $ABCDE$ avoiding $AB$ and $DE$ (disjoint blocks at opposite ends).

<details>
<summary>Answers</summary>

1. Avoid $AB$: total $120$ minus those containing $AB$ ($4! = 24$) = $\mathbf{96}$.
2. Permutations of $ABCD$ ($4! = 24$ total). Avoid $AB$ and $BC$: singles $3!+3!=6+6=12$; pair $AB$&$BC$ force $ABC$ block → permute $\{ABC,D\}$: $2! = 2$. Avoid both: $24-12+2 = \mathbf{14}$.
3. Avoid $AB$ and $DE$ (disjoint): total $120$; singles $24+24=48$; pair $AB$&$DE$ disjoint → two blocks → permute $\{AB,C,DE\}$: $3! = 6$. Avoid both: $120-48+6 = \mathbf{78}$.

</details>

## Formulae used

- Total permutations of $n$ distinct items: $n!$.
- Glue method: a required consecutive block of length $k$ counts as one super-item, so $k$ items become $n-k+1$ items: $(n-k+1)!$ permutations contain the block.
- Two disjoint forbidden blocks of lengths $k_1,k_2$: two super-items → $(n-k_1-k_2+2)!$.
- Two overlapping blocks (share a letter, e.g. $AB$ and $BC$): they merge into one block of length $k_1+k_2-1$ → $(n-(k_1+k_2-1)+1)!$.
- Inclusion–exclusion over forbidden events $E_i$ ("contains block $i$"): avoid-all $= n! - \sum|E_i| + \sum|E_i\cap E_j| - \sum|E_i\cap E_j\cap E_k| + \cdots$.
- Overlap vs disjoint: merging changes the item count, so the intersection size depends on which blocks overlap — this is the key subtlety.

## Additional worked examples

### Example 5 — avoid AB, BC, CD, DE with a different split (chain vs disjoint pairs)

Reusing Example 4's numbers: singles $4\cdot24=96$; pairs: 3 adjacent (triple, $3!=6$ each) and 3 disjoint (two blocks, $3!=6$ each) → $36$; triples: 4 triples each forcing 2 blocks → $2!=2$ each → $8$; quadruple: $1!=1$. Avoid-all: $120-96+36-8+1=\mathbf{53}$.

### Example 6 — exam-style MCQ: glue changes the item count

**Question.** Permutations of $ABCDE$ containing both $AB$ and $BC$:

- (A) 6
- (B) 12
- (C) 24
- (D) 48

**Solution.** $AB$ and $BC$ share $B$, so they merge into one block $ABC$. The items to permute are $\{ABC, D, E\}$ — 3 items — giving $3! = \mathbf{6}$. Treating them as two separate blocks would wrongly give 4 items $\{AB,BC,D,E\}$ → $4! = 24$. The merge changes the item count, which is exactly the overlap/disjoint subtlety.

**Answer: (A).**

## Common traps

- **Treating $AB$ and $BC$ as independent.** They share $B$, so gluing both gives one triple block $ABC$, not two separate blocks. This changes the item count.
- **The "658" error.** $5! = 120$, so any answer above 120 (like 658) is impossible — it must be a miscount. The computation gives 64.
- **Forgetting the triple intersection.** With three forbidden blocks you must add back the singles, subtract the pairs, and add/subtract the triple correctly: $+ - +$.
- **Disjoint vs overlapping blocks.** Disjoint forbidden blocks ($AB$, $CD$) give two super-items; overlapping ones ($AB$, $BC$) give one merged block. Count the resulting items carefully.

## Exam traps

- **Overlapping blocks merge** — $AB$ and $BC$ share $B$, so gluing both gives one triple block $ABC$, not two blocks; the item count drops by 2, not 1.
- **The "658" error** — any answer above $5!=120$ is impossible; it's a miscount.
- **Don't forget the triple intersection** — the signs go $+ - + -$ as you add more forbidden events.
- **Same numeric answer ≠ same reason** — disjoint and overlapping pairs can both give $3!$ for length-2 blocks, coincidentally; justify the item count each time.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Topic guide: [Inclusion-exclusion](../topics/inclusion-exclusion.md) — the forbidden events are an IE application
- Workthrough: [01017 E23 Q25 — derangements](../workthroughs/e23-q25.md) (derangements = permutations avoiding fixed-point blocks)
- Other guides: [inclusion-exclusion-applications](./inclusion-exclusion-applications.md) (same IE machinery), [partitions-in-combinatorics](./partitions-in-combinatorics.md) (cycle types of permutations)

## Calculator

```python
from discrete_tools import count_permutations_with_constraints

# Example 1: permutations of ABCDE avoiding AB, BC, CD -> 64.
print(count_permutations_with_constraints(
    'ABCDE', must_not_contain_any=['AB', 'BC', 'CD']))   # -> 64

# Example 2: avoiding AB and BC -> 78.
print(count_permutations_with_constraints(
    'ABCDE', must_not_contain_any=['AB', 'BC']))   # -> 78

# Your turn Q2: permutations of ABCD avoiding AB and BC -> 14.
print(count_permutations_with_constraints(
    'ABCD', must_not_contain_any=['AB', 'BC']))   # -> 14
```