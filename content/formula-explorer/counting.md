# Formula explorer: Counting

This page collects the counting formulas used across the counting workthroughs (E19 q14–q15).

---

## 1. Product rule (multiplication principle)

**Formula:** $$n_1 \cdot n_2 \cdot \cdots \cdot n_m$$

**Variables:** $n_i$ is the number of choices for the $i$-th independent step of a procedure.

**Conditions:** The steps are independent (the number of choices at each step does not depend on earlier choices).

**When it applies:** To count the total number of outcomes of a multi-step procedure: multiply the number of options at each step.

**Derivation:** [Product rule](../derivations/product-rule.md)


---

## 2. Sum rule (addition principle)

**Formula:** $$N_1 + N_2 + \cdots + N_t$$

**Variables:** $N_i$ is the number of outcomes in the $i$-th mutually exclusive case.

**Conditions:** The cases must be disjoint (no outcome belongs to more than one case).

**When it applies:** To count outcomes that split into several non-overlapping cases: add the sizes of the cases.

**Derivation:** [Sum rule](../derivations/sum-rule.md)


---

## 3. Permutations (ordered selection without replacement)

**Formula:** $$P(n, k) = \frac{n!}{(n-k)!}$$

**Variables:** $n$ is the number of distinct items; $k$ is the number of items selected and arranged in order; $0 \le k \le n$.

**Conditions:** Order matters; each item can be used at most once.

**When it applies:** To count ordered arrangements (sequences) of $k$ distinct items chosen from $n$.

**Derivation:** [Permutations](../derivations/permutation.md)


---

## 4. Combinations (unordered selection without replacement)

**Formula:** $$\binom{n}{k} = \frac{n!}{k!(n-k)!}$$

**Variables:** $n$ is the number of distinct items; $k$ is the number of items selected; $0 \le k \le n$. Reads "$n$ choose $k$".

**Conditions:** Order does NOT matter; each item can be used at most once.

**When it applies:** To count unordered groups (subsets) of size $k$ chosen from $n$ items. The division by $k!$ removes the overcounting from order.

**Derivation:** [Combinations](../derivations/combination.md)


---

## 5. Circular arrangements

**Formula:** $$(n-1)!$$

**Variables:** $n$ is the number of distinct objects arranged around a circle.

**Conditions:** Rotations of the same arrangement are considered identical (only relative order matters).

**When it applies:** To count seatings around a round table or objects on a circle, where shifting everyone one seat over gives the same arrangement.

**Derivation:** [Circular arrangements](../derivations/circular-arrangement.md)


---

## 6. Subsets of a set

**Formula:** $$2^n$$

**Variables:** $n$ is the number of elements in the set.

**Conditions:** Each element is either included or not included in a subset.

**When it applies:** To count all subsets (including the empty set and the full set) of an $n$-element set.

**Derivation:** [Subsets of a set](../derivations/subsets.md)


---

## 7. Functions / sequences with repetition

**Formula:** $$m^n$$

**Variables:** $n$ is the number of positions (choices to make); $m$ is the number of options per position.

**Conditions:** Each position is independent and options may be reused (with replacement).

**When it applies:** To count sequences of length $n$ over an alphabet of $m$ symbols, or functions from an $n$-element set to an $m$-element set.

**Derivation:** [Functions and sequences with repetition](../derivations/functions-sequences.md)


---

## 8. Injections (ordered selection without replacement, alternative form)

**Formula:** $$\frac{m!}{(m-n)!}\quad\text{for } m \ge n$$

**Variables:** $m$ is the number of available values; $n$ is the number of positions; $m \ge n$.

**Conditions:** Order matters; no value may be reused.

**When it applies:** To count injective functions from an $n$-element domain to an $m$-element codomain (same as $P(m, n)$).

**Derivation:** [Injections (one-to-one functions)](../derivations/injection.md)


---

## 9. Inclusion-exclusion (two sets)

**Formula:** $$|A \cup B| = |A| + |B| - |A \cap B|$$

**Variables:** $A, B$ are finite sets.

**Conditions:** None beyond finiteness.

**When it applies:** To count elements in the union of two sets by adding the individual sizes and subtracting the overlap (which was counted twice).

**General form:** $$|A_1 \cup \cdots \cup A_n| = \sum |A_i| - \sum |A_i \cap A_j| + \sum |A_i \cap A_j \cap A_k| - \cdots$$

**Derivation:** [Inclusion-exclusion (two sets)](../derivations/inclusion-exclusion.md)


---

## Related

- Notebook: [counting.ipynb](../notebooks/counting.ipynb)
- Simulation: [balls and boxes](../simulations/sim-balls-boxes.html), [inclusion-exclusion](../simulations/sim-inclusion-exclusion.html)
- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
