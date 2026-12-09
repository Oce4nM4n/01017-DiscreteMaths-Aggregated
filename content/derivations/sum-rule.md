# Derivation: Sum rule (addition principle)

**Formula:** $$N_1 + N_2 + \cdots + N_t$$

## Statement

If a set of outcomes splits into $t$ mutually exclusive (disjoint) cases, and case $i$ contains $N_i$ outcomes, then the total number of outcomes is

$$N_1 + N_2 + \cdots + N_t.$$

## Derivation

Since the cases are disjoint, no outcome belongs to more than one case. Counting the outcomes case by case therefore counts every outcome exactly once: case 1 contributes $N_1$, case 2 contributes $N_2$, ..., case $t$ contributes $N_t$, for a total of $\sum_{i=1}^{t} N_i$. In set notation, for disjoint sets $A_1, \ldots, A_t$,

$$|A_1 \cup \cdots \cup A_t| = |A_1| + \cdots + |A_t|.$$

## Condition

The cases must be disjoint — no outcome may appear in two cases. If cases overlap, adding double-counts the shared outcomes; use inclusion-exclusion instead.

## Example

A committee member must be chosen either from 8 mathematics staff or from 6 computer science staff, with no person in both groups. Total number of choices: $8 + 6 = 14$.

If one person belonged to both groups, $8 + 6 = 14$ would count them twice; the correct count would be $8 + 6 - 1 = 13$ (inclusion-exclusion).

## When to use

To count outcomes that fall into separate, non-overlapping categories — e.g. numbers in one range or another, committees of one size or another, passwords of one length or another. It is the counting analogue of adding the sizes of disjoint sets.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
