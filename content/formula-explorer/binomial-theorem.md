# Formula explorer: Binomial theorem

This page collects the binomial theorem formulas used across the binomial theorem workthroughs and the counting topic.

---

## 1. Binomial theorem

**Formula:** $$(x+y)^n = \sum_{k=0}^n \binom nk x^{n-k}y^k$$

**Second convention:** $$(a+b)^n = \sum_{k=0}^n \binom nk a^k b^{n-k}$$

**Variables:** $n\ge0$ an integer; $x,y$ (or $a,b$) arbitrary numbers; $k$ indexes the term, counting how many of the second factor are chosen.

**Conditions:** $n$ a nonnegative integer.

**When it applies:** To expand a binomial power, to identify the coefficient of a monomial, and to prove identities by substituting convenient values.

---

## 2. Binomial coefficient

**Formula:** $$\binom nk = \frac{n!}{k!(n-k)!} = \frac{n(n-1)\cdots(n-k+1)}{k!}$$

**Variables:** $n$ total number of items; $k$ number chosen, $0\le k\le n$; reads "$n$ choose $k$".

**Conditions:** $0\le k\le n$; by convention $\binom nk=0$ outside this range.

**When it applies:** To count unordered selections of $k$ items from $n$, and as the coefficient in the binomial theorem.

**Derivation:** [Combinations](../derivations/combination.md)

---

## 3. Pascal's identity

**Formula:** $$\binom{n+1}{k} = \binom n{k-1} + \binom nk \qquad\text{equivalently}\qquad \binom nk = \binom{n-1}{k-1} + \binom{n-1}{k}$$

**Variables:** $n,k$ integers with the binomial coefficients in range.

**Conditions:** Standard boundary convention $\binom n{-1}=\binom n{n+1}=0$.

**When it applies:** To compute binomial coefficients recursively and to build Pascal's triangle row by row.

---

## 4. Symmetry

**Formula:** $$\binom nk = \binom n{n-k}$$

**Variables:** $0\le k\le n$.

**Conditions:** None beyond the coefficient being defined.

**When it applies:** To flip the orientation of a general term, e.g. switching between $x^{n-k}y^k$ and $x^k y^{n-k}$ conventions.

---

## 5. Boundary values

**Formula:** $$\binom n0=\binom nn=1,\qquad \binom n1=\binom n{n-1}=n$$

**Variables:** $n\ge1$ for the last equalities.

**Conditions:** None.

**When it applies:** Immediate from the factorial definition or from symmetry; useful as base cases.

---

## 6. Sum of binomial coefficients

**Formula:** $$\sum_{k=0}^n \binom nk = 2^n$$

**Variables:** $n\ge0$.

**Conditions:** None.

**When it applies:** To count all subsets of an $n$-element set (each element independently in or out), obtained by setting $x=y=1$ in the binomial theorem.

---

## 7. Alternating sum

**Formula:** $$\sum_{k=0}^n (-1)^k \binom nk = 0 \qquad (n\ge1)$$

**Variables:** $n\ge1$.

**Conditions:** Holds for $n\ge1$; for $n=0$ the sum is $1$.

**When it applies:** To prove equal numbers of even- and odd-sized subsets, obtained by setting $x=-1,y=1$.

---

## 8. Weighted sum by $k$

**Formula:** $$\sum_{k=0}^n k\binom nk = n\,2^{n-1}$$

**Variables:** $n\ge1$ (for $n=0$ the sum is $0$).

**Conditions:** None beyond the definition of $\binom nk$.

**When it applies:** To compute the mean of $\mathrm{Bin}(n,\tfrac12)$ and to simplify expressions where $k$ multiplies a binomial coefficient; obtained by differentiating $(1+x)^n$ and setting $x=1$.

---

## 9. Weighted sum by $k^2$

**Formula:** $$\sum_{k=0}^n k^2\binom nk = n(n+1)\,2^{n-2}$$

**Variables:** $n\ge2$ (smaller $n$ give the same value interpreted directly).

**Conditions:** None.

**When it applies:** To compute the second moment of $\mathrm{Bin}(n,\tfrac12)$; obtained by applying $x\frac d{dx}$ twice to $(1+x)^n$ and setting $x=1$.

---

## 10. Unimodality

**Formula:** $$\binom n0\le\binom n1\le\cdots\le\binom n{\lfloor n/2\rfloor}\ge\cdots\ge\binom nn$$

**Variables:** $0\le k\le n$.

**Conditions:** None.

**When it applies:** To locate the largest binomial coefficient(s): the central one(s), at $k=\lfloor n/2\rfloor$ (and $k=\lceil n/2\rceil$ for even $n$).

---

## 11. Log-concavity

**Formula:** $$\binom nk^2 \ge \binom n{k-1}\binom n{k+1}$$

**Variables:** $1\le k\le n-1$.

**Conditions:** None.

**When it applies:** To compare neighbouring coefficients and to prove unimodality.

---

## 12. Absorption identity

**Formula:** $$k\binom nk = n\binom{n-1}{k-1}$$

**Variables:** $1\le k\le n$.

**Conditions:** None.

**When it applies:** To remove a factor $k$ multiplying a binomial coefficient, e.g. in expected-value computations.

---

## 13. Vandermonde's identity

**Formula:** $$\binom{m+n}{r} = \sum_{k=0}^r \binom mk \binom n{r-k}$$

**Variables:** $m,n,r$ nonnegative integers.

**Conditions:** Terms outside valid ranges are taken as $0$.

**When it applies:** To count selections split between two disjoint groups of sizes $m$ and $n$.

---

## 14. Hockey-stick identity

**Formula:** $$\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$$

**Variables:** $0\le r\le n$.

**Conditions:** None.

**When it applies:** To sum a diagonal of Pascal's triangle; visualised as a hockey stick.

---

## 15. Multiset coefficient

**Formula:** $$\binom{n+k-1}{k}$$

**Variables:** $n$ types; $k$ items chosen with repetition.

**Conditions:** None.

**When it applies:** To count multisets of size $k$ from $n$ types, equivalently nonnegative solutions to $x_1+\cdots+x_n=k$ (stars and bars).

---

## Related

- Topic guide: [Binomial theorem](../pages/topic-binomial-theorem.html)
- Topic: [Counting](../pages/topic-counting.html)
- Topic: [Number theory](../pages/topic-number-theory.html)
- Cheatsheet: [Binomial theorem](../pages/cheatsheet-binomial-theorem.html)
- Cheatsheet: [Modular arithmetic](../pages/cheatsheet-modular-arithmetic.html)
- Exam index: [../../exams.html]
- Calculator: [../../calculators.html]
