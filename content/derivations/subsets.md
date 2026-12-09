# Derivation: Subsets of a set

**Formula:** $$2^n$$

## Statement

An $n$-element set has exactly $2^n$ subsets, including the empty set $\emptyset$ and the set itself.

## Derivation

To form a subset, go through the $n$ elements one by one and decide for each whether it is included or excluded:

- Element 1: 2 choices (in or out)
- Element 2: 2 choices
- ...
- Element $n$: 2 choices

The choices are independent, so by the product rule the total number of subsets is

$$2 \cdot 2 \cdot \cdots \cdot 2 = 2^n.$$

Equivalently, subsets of an $n$-element set are in one-to-one correspondence with bitstrings of length $n$ (membership indicators), of which there are $2^n$.

## Example

The set $\{a, b, c\}$ has $2^3 = 8$ subsets:

$\emptyset, \{a\}, \{b\}, \{c\}, \{a, b\}, \{a, c\}, \{b, c\}, \{a, b, c\}$.

## When to use

To count all subsets of a finite set — e.g. all possible committees from a group of people, all feature combinations of a product, all states of $n$ switches. It also explains why the power set $\mathcal P(A)$ has size $2^{|A|}$.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
