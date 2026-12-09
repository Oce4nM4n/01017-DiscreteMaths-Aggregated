# Formula explorer: Subset Parity

This page collects the subset-counting formulas with parity constraints, used across counting workthroughs including the 99-integers problem.

---

## 1. Total subsets

**Formula:** $$2^n$$

**Variables:** $n$ is the number of elements in the set.

**Conditions:** Each element is independently included or excluded.

**When it applies:** To count all subsets (including empty and full) of an $n$-element set.

---

## 2. Even/odd sized subsets

**Formula:** $$\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}\quad(n\ge1)$$

**Variables:** $n$ is the number of elements; $k$ is the subset size.

**Conditions:** $n\ge1$.

**When it applies:** To count subsets of a given parity of size. Exactly half are even-sized, half odd-sized.

**Proof:** $(1+1)^n = \sum\binom nk = 2^n$ and $(1-1)^n = \sum(-1)^k\binom nk = 0$. Adding/subtracting gives each parity sum $=2^{n-1}$.

---

## 3. Odd number of odd elements

**Formula:** $$2^{O-1}\cdot 2^E = 2^{O+E-1}\quad(O\ge1)$$

**Variables:** $O$ = count of odd numbers in the universe, $E$ = count of even numbers.

**Conditions:** $O\ge1$.

**When it applies:** To count subsets containing an odd number of odd elements (any number of even elements).

**Reasoning:** Choose odd-sized subset from $O$ odds ($2^{O-1}$ ways), choose any subset from $E$ evens ($2^E$ ways).

---

## 4. Even number of odd elements

**Formula:** $$2^{O-1}\cdot 2^E = 2^{O+E-1}\quad(O\ge1)$$

**Variables:** $O$ = count of odd numbers, $E$ = count of even numbers.

**Conditions:** $O\ge1$.

**When it applies:** To count subsets containing an even number of odd elements.

---

## 5. Odd number of even elements

**Formula:** $$2^O\cdot 2^{E-1} = 2^{O+E-1}\quad(E\ge1)$$

**Variables:** $O$ = count of odd numbers, $E$ = count of even numbers.

**Conditions:** $E\ge1$.

**When it applies:** To count subsets containing an odd number of even elements.

---

## 6. Even number of even elements

**Formula:** $$2^O\cdot 2^{E-1} = 2^{O+E-1}\quad(E\ge1)$$

**Variables:** $O$ = count of odd numbers, $E$ = count of even numbers.

**Conditions:** $E\ge1$.

**When it applies:** To count subsets containing an even number of even elements.

---

## The 99-integers example

**Universe**: $\{1,2,\dots,99\}$ with $O=50$ odds, $E=49$ evens.

| Question | Calculation | Answer |
|---|---|---|
| Odd # of odd elements | $2^{49}\times 2^{49}$ | $2^{98}$ |
| 49 elements | $\binom{99}{49}$ | $\binom{99}{49}$ |
| Odd # of odd AND even # of even | $2^{49}\times 2^{48}$ | $2^{97}$ |
| Odd # of even AND even # of odd | $2^{48}\times 2^{49}$ | $2^{97}$ |

---

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Subset parity](../cheatsheets/subset-parity.md)
- Guide: [Odd-even subsets](../guides/odd-even-subsets.md)
- Topic: [Binomial theorem](../topics/binomial-theorem.md)
