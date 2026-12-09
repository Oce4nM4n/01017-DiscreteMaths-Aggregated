# Formula explorer: Induction and Recursion

This page collects the induction principles and summation identities used across the induction-and-recursion workthroughs (E16 q15–q16, E19 q16–q18).

---

## 1. Principle of mathematical induction

**Formula:** $$[P(b) \land \forall k \ge b\, (P(k) \Rightarrow P(k+1))] \Rightarrow \forall n \ge b\, P(n)$$

**Variables:** $b$ is the base value (usually $0$ or $1$); $P(n)$ is a property (predicate) of the natural number $n$; $k$ is an arbitrary fixed integer with $k \ge b$.

**Conditions:** The domain is $\mathbb{N}$ (or $\{b, b+1, b+2, \ldots\}$). You must prove two things:
1. **Base case:** $P(b)$ is true.
2. **Inductive step:** For an arbitrary fixed $k \ge b$, assuming $P(k)$ (the inductive hypothesis), you derive $P(k+1)$.

**When it applies:** To prove a statement holds for all natural numbers $n \ge b$. It works because the natural numbers are well-ordered: if the base holds and each step pushes truth to the next number, truth "dominoes" through all $n \ge b$.

**Why it works:** Suppose $P(n)$ failed for some $n \ge b$. Let $n_0$ be the smallest such counterexample. Since $P(b)$ holds, $n_0 > b$. Then $P(n_0 - 1)$ holds (by minimality of $n_0$), and the inductive step with $k = n_0 - 1$ gives $P(n_0)$, contradiction. So no counterexample exists.

**Derivation:** [induction-principle](../derivations/induction-principle.md)

---

## 2. Sum of the first n positive integers

**Formula:** $$\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$$

**Variables:** $n$ is a positive integer; $k$ is the summation index.

**Conditions:** $n \ge 1$ (also valid for $n = 0$, giving $0$).

**When it applies:** To add up $1 + 2 + \cdots + n$ quickly without adding term by term.

**Derivation:** [arithmetic-sum](../derivations/arithmetic-sum.md)

---

## 3. Sum of the first n squares

**Formula:** $$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

**Variables:** $n$ is a positive integer; $k$ is the summation index.

**Conditions:** $n \ge 1$.

**When it applies:** To add up $1^2 + 2^2 + \cdots + n^2$.

**Derivation:** [sum-of-squares](../derivations/sum-of-squares.md)

---

## 4. Geometric series

**Formula:** $$\sum_{k=0}^{n} r^k = \frac{r^{n+1} - 1}{r - 1}\quad\text{for } r \ne 1$$

**Variables:** $r$ is the common ratio (any real number except $1$); $n$ is a non-negative integer; $k$ is the summation index.

**Conditions:** $r \ne 1$. If $r = 1$, the sum is simply $n + 1$ (since each term is $1$).

**When it applies:** To sum a geometric progression $1 + r + r^2 + \cdots + r^n$.

**Derivation:** [geometric-series](../derivations/geometric-series.md)

---

## Related

- Topic guide: [Induction and Recursion](../topics/induction-and-recursion.md)
- Cheatsheet: [Induction and Recursion](../cheatsheets/induction-and-recursion.md)
- Notebook: [induction_recursion.ipynb](../notebooks/induction_recursion.ipynb)
