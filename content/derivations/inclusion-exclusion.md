# Derivation: Inclusion-exclusion (two sets)

**Formula:** $$|A \cup B| = |A| + |B| - |A \cap B|$$

## Statement

For finite sets $A$ and $B$, the size of their union is the sum of their individual sizes minus the size of their intersection:

$$|A \cup B| = |A| + |B| - |A \cap B|.$$

## Derivation

Adding $|A| + |B|$ counts every element of $A \cup B$, but elements in the overlap $A \cap B$ are counted twice — once in $|A|$ and once in $|B|$. Elements outside the intersection are counted once, as desired. Subtracting $|A \cap B|$ corrects the double count:

$$|A \cup B| = \underbrace{|A| + |B|}_{\text{intersection counted twice}} - \underbrace{|A \cap B|}_{\text{remove the duplicate count}}.$$

## General form

For $n$ finite sets $A_1, \ldots, A_n$:

$$|A_1 \cup \cdots \cup A_n| = \sum_i |A_i| - \sum_{i<j} |A_i \cap A_j| + \sum_{i<j<k} |A_i \cap A_j \cap A_k| - \cdots + (-1)^{n-1} |A_1 \cap \cdots \cap A_n|.$$

Single intersections are added, pairs subtracted, triples added back, and so on — each element is counted exactly once overall.

## Example (E19 q15)

Multiples of 6 or 9 in $\{1, \ldots, 180\}$:

- $|A| = \lfloor 180/6 \rfloor = 30$ (multiples of 6)
- $|B| = \lfloor 180/9 \rfloor = 20$ (multiples of 9)
- $|A \cap B| = \lfloor 180/\operatorname{lcm}(6,9) \rfloor = \lfloor 180/18 \rfloor = 10$ (multiples of 18)

$$|A \cup B| = 30 + 20 - 10 = 40.$$

So 40 of the numbers are multiples of 6 or 9.

## When to use

To count elements in a union of overlapping sets — whenever simply adding the sizes would double-count the overlap. The two-set version handles cases like "multiples of 6 or 9"; the general form extends to any number of overlapping categories.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
