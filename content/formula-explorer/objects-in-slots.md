# Formula explorer: Objects in Slots

This page collects the four-cell matrix of distributing objects into slots: distinguishable/indistinguishable objects into distinguishable/indistinguishable slots.

---

## 1. Distinguishable objects, Distinguishable slots — with replacement

**Formula:** $$m^n$$

**Variables:** $n$ objects, $m$ slots.

**Conditions:** Each object independently chooses any slot; slots may hold multiple objects.

**When it applies:** To count functions from $n$ objects to $m$ slots; sequences of length $n$ over alphabet of size $m$.

---

## 2. Distinguishable objects, Distinguishable slots — one per slot

**Formula:** $$P(m,n) = \frac{m!}{(m-n)!}\quad(m\ge n)$$

**Variables:** $n$ objects, $m$ slots.

**Conditions:** $m\ge n$; each slot gets at most one object; order matters.

**When it applies:** To count injective functions; ordered selection without replacement.

---

## 3. Distinguishable objects, Distinguishable slots — fixed counts

**Formula:** $$\frac{n!}{k_1!k_2!\cdots k_m!}\quad\text{where }\sum k_i=n$$

**Variables:** $n$ objects; $k_i$ = number of objects in slot $i$.

**Conditions:** $\sum_{i=1}^m k_i = n$.

**When it applies:** Multinomial coefficient — distributing distinct objects into distinct boxes with prescribed counts.

---

## 4. Distinguishable objects, Distinguishable slots — surjective

**Formula:** $$\sum_{j=0}^m (-1)^j \binom mj (m-j)^n$$

**Variables:** $n$ objects, $m$ slots.

**Conditions:** Every slot must be nonempty.

**When it applies:** To count onto functions; inclusion–exclusion over empty slots.

---

## 5. Distinguishable objects, Indistinguishable slots — exactly $k$ groups

**Formula:** $$S(n,k)$$

**Variables:** $n$ objects, $k$ nonempty unlabeled groups.

**Conditions:** $S(n,k)$ = Stirling number of the second kind.

**When it applies:** To partition distinct objects into exactly $k$ nonempty unlabeled groups.

**Recurrence:** $S(n,k) = k\cdot S(n-1,k) + S(n-1,k-1)$.

---

## 6. Distinguishable objects, Indistinguishable slots — any number of groups

**Formula:** $$B_n = \sum_{k=0}^n S(n,k)$$

**Variables:** $n$ objects.

**Conditions:** $B_n$ = Bell number.

**When it applies:** To count all set partitions of $n$ distinct elements into any number of nonempty unlabeled groups.

---

## 7. Indistinguishable objects, Distinguishable slots — may be empty

**Formula:** $$\binom{n+k-1}{k-1} = \binom{n+k-1}{n}$$

**Variables:** $n$ identical objects, $k$ distinct slots.

**Conditions:** $x_1+\cdots+x_k = n$, $x_i\ge0$.

**When it applies:** Stars and bars — counting nonnegative integer solutions; combinations with repetition.

---

## 8. Indistinguishable objects, Distinguishable slots — no empty slot

**Formula:** $$\binom{n-1}{k-1}$$

**Variables:** $n$ identical objects, $k$ distinct slots.

**Conditions:** $x_1+\cdots+x_k = n$, $x_i\ge1$.

**When it applies:** Stars and bars with positivity constraint; compositions of $n$ into $k$ parts.

---

## 9. Indistinguishable objects, Indistinguishable slots

**Formula:** $$p(n)$$

**Variables:** $n$ identical objects.

**Conditions:** $p(n)$ = number of integer partitions of $n$ (order ignored).

**When it applies:** To write $n$ as sum of positive integers where order doesn't matter. No simple closed form; use recurrence or generating function $\prod_{i\ge1}(1-x^i)^{-1}$.

---

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Objects in slots](../cheatsheets/objects-in-slots.md)
- Derivation: [Stars and bars](../derivations/stars-and-bars.md)
- Derivation: [Stirling numbers](../derivations/stirling-numbers.md)
- Derivation: [Integer partitions](../derivations/integer-partitions.md)
