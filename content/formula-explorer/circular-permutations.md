# Formula explorer: Circular Permutations

This page collects the circular permutation and two-table seating formulas used across the counting workthroughs.

---

## 1. Circular arrangements (oriented)

**Formula:** $$(n-1)!$$

**Variables:** $n$ is the number of distinct objects arranged around a circle.

**Conditions:** Rotations of the same arrangement are considered identical (only relative/cyclic order matters). Left and right neighbors are distinguished.

**When it applies:** To count seatings around a round table or objects on a circle where shifting everyone one seat over gives the same arrangement.

**Derivation:** [Circular arrangement](../derivations/circular-arrangement.md)

---

## 2. Circular arrangements — reflections identified (necklace/bracelet)

**Formula:** $$\frac{(n-1)!}{2}\quad(n \ge 3)$$

**Variables:** $n$ is the number of distinct objects.

**Conditions:** $n \ge 3$. Rotations AND reflections are considered the same (mirror images identified).

**When it applies:** To count necklaces, bracelets, or round-table seatings where flipping the arrangement over gives the same result. For $n=2$, the count is 1 (not $1/2$).

**Derivation:** [Circular arrangement (necklace)](../derivations/circular-arrangement-necklace.md)

---

## 3. Choose-then-arrange circularly

**Formula:** $$\binom nk (k-1)!$$

**Variables:** $n$ is the total pool; $k$ is the number chosen and seated circularly; $1 \le k \le n$.

**Conditions:** Choose $k$ distinct items from $n$, then arrange them in a circle.

**When it applies:** To count circular arrangements of a subset chosen from a larger group.

---

## 4. Two-table seating — oriented

**Formula:** $$\binom{3n}{n} (n-1)! (2n-1)!$$

**Variables:** $3n$ people total; one table seats $n$, the other seats $2n$.

**Conditions:** Left and right neighbor matters (oriented). Tables are distinct (one is the $n$-seat table, the other is the $2n$-seat table).

**When it applies:** To seat $3n$ people at two circular tables of sizes $n$ and $2n$, where orientation matters.

**Derivation:** [Two-table seating](../derivations/two-table-seating.md)

---

## 5. Two-table seating — unoriented

**Formula:** $$\binom{3n}{n} \frac{(n-1)!}{2} \frac{(2n-1)!}{2}$$

**Variables:** $3n$ people total; one table seats $n$, the other seats $2n$.

**Conditions:** $n \ge 3$ (so the necklace formula applies at both tables). Reflections are identified (left/right neighbor does not matter).

**When it applies:** To seat $3n$ people at two circular tables of sizes $n$ and $2n$, where mirror images at each table are considered the same.

---

## 6. Linear arrangements (baseline)

**Formula:** $$n!$$

**Variables:** $n$ is the number of distinct objects.

**Conditions:** Objects arranged in a row; each position is distinct.

**When it applies:** Baseline for comparison — circular arrangements reduce this by a factor of $n$ because $n$ rotations are identified.

---

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Circular permutations](../cheatsheets/circular-permutations.md)
- Derivation: [Circular arrangement](../derivations/circular-arrangement.md)
- Derivation: [Circular arrangement (necklace)](../derivations/circular-arrangement-necklace.md)
- Derivation: [Two-table seating](../derivations/two-table-seating.md)
