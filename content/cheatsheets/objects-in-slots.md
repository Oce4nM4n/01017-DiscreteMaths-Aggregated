# Objects in Slots cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Distinguishable objects | forskelbare genstande | Objects that can be told apart (labeled, unique). |
| Indistinguishable objects | uforskelbare genstande | Identical objects; swapping two changes nothing. |
| Distinguishable slots | forskelbare pladser | Slots that can be told apart (labeled boxes, positions). |
| Indistinguishable slots | uforskelbare pladser | Identical slots; only the grouping matters, not which slot. |
| Stars and bars | stjerner og firkanter | Method for counting indistinguishable objects into distinguishable slots. |
| Stirling number of 2nd kind | Stirling-tal af 2. slags | $S(n,k)$: partitions of $n$ labeled objects into $k$ nonempty unlabeled groups. |
| Bell number | Bells tal | $B_n$: total partitions of an $n$-element set into any number of nonempty groups. |
| Integer partition | heltalspartition | Writing $n$ as a sum of positive integers, order ignored. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Labeled balls, labeled boxes | $m^n$ (with replacement), $P(m,n)=m!/(m-n)!$ (without) | Each object independently picks a slot. |
| Stirling recurrence | $S(n,k) = k\cdot S(n-1,k) + S(n-1,k-1)$ | Building up set partitions. |
| Bell number | $B_n = \sum_{k=0}^n S(n,k)$ | All set partitions of $n$ elements. |
| Stars and bars | $\binom{n+k-1}{k}$ (nonempty: $\binom{n-1}{k-1}$) | Identical objects into distinct boxes. |
| Integer partitions | $p(n)$ — no simple closed form | Identical objects into identical boxes. |
| Surjections (onto) | $\sum_{j=0}^m (-1)^j \binom mj (m-j)^n$ | Every slot must be nonempty. |

## Formula table — the 4-cell matrix

| Objects \ Slots | Distinguishable slots | Indistinguishable slots |
|---|---|---|
| **Distinguishable** | $m^n$ (with replacement)<br>$P(m,n)$ (one per slot)<br>$\frac{n!}{k_1!\cdots k_m!}$ (fixed counts)<br>$\sum(-1)^j\binom mj(m-j)^n$ (surjective) | $S(n,k)$ into exactly $k$ groups<br>$B_n = \sum_k S(n,k)$ into any number |
| **Indistinguishable** | $\binom{n+k-1}{k}$ (stars and bars)<br>$\binom{n-1}{k-1}$ (no empty slot) | $p(n)$ (integer partitions)<br>$p(n,k)$ (exactly $k$ parts) |

Where: $n$ = number of objects, $m$ = number of slots, $k$ = number of nonempty groups.

## Cell-by-cell detail

### 1. Distinguishable objects, Distinguishable slots (labeled balls → labeled boxes)

Each of $n$ objects independently chooses one of $m$ slots:
- **With replacement** (slots can hold multiple): $m^n$.
- **Without replacement** (at most one per slot, $m\ge n$): $P(m,n) = \frac{m!}{(m-n)!}$.
- **Fixed slot counts** $k_1,\dots,k_m$ ($\sum k_i = n$): multinomial $\frac{n!}{k_1!k_2!\cdots k_m!}$.
- **Surjective** (every slot nonempty): inclusion–exclusion $\sum_{j=0}^m (-1)^j \binom mj (m-j)^n$.

### 2. Distinguishable objects, Indistinguishable slots (labeled balls → unlabeled boxes)

Only the grouping matters:
- **Exactly $k$ nonempty groups**: Stirling number $S(n,k)$.
- **Any number of nonempty groups**: Bell number $B_n = \sum_{k=0}^n S(n,k)$.
- **Recurrence**: $S(n,k) = k\cdot S(n-1,k) + S(n-1,k-1)$, with $S(n,1)=S(n,n)=1$.
- Special: $S(n,2) = 2^{n-1}-1$.

### 3. Indistinguishable objects, Distinguishable slots (identical balls → labeled boxes)

Stars and bars — arrange $n$ identical stars and $k-1$ bars:
- **Slots may be empty**: $\binom{n+k-1}{k-1} = \binom{n+k-1}{n}$ solutions to $x_1+\cdots+x_k = n$, $x_i\ge0$.
- **No empty slot** ($x_i\ge1$): $\binom{n-1}{k-1}$ solutions.
- **Upper bounds**: inclusion–exclusion over slots exceeding capacity.

### 4. Indistinguishable objects, Indistinguishable slots (identical balls → unlabeled boxes)

Only the multiset of slot-occupancies matters:
- This is **integer partitions**: $p(n)$ = number of ways to write $n$ as a sum of positive integers, order ignored.
- **Exactly $k$ parts**: $p(n,k)$.
- No simple closed form; computed via recurrence or generating functions.
- **Generating function**: $\sum_{n\ge0} p(n) x^n = \prod_{i=1}^{\infty} \frac{1}{1-x^i}$.

## Common exam traps

- Confusing "distinguishable objects" with "distinguishable slots" — they are independent choices.
- Using $m^n$ when each slot must get exactly one object (that's $P(m,n)$, not $m^n$).
- Forgetting that $S(n,k)$ requires **nonempty** groups — empty groups aren't counted.
- Using stars and bars when objects are distinguishable — stars and bars is ONLY for identical objects.
- Assuming integer partitions have a closed formula — they don't; use recurrence or generating functions.
- Dividing by $k!$ when slots are distinguishable — don't; $k!$ division is only for indistinguishable groups.

## Quick self-check

1. **Labeled balls, labeled boxes**: 5 distinct books on 3 distinct shelves (any number per shelf).
   Answer: $3^5 = 243$.

2. **Stars and bars**: 10 identical candies to 4 children (each may get zero).
   Answer: $\binom{10+4-1}{4-1} = \binom{13}{3} = 286$.

3. **Set partitions**: Partition 5 distinct people into exactly 3 nonempty unlabeled groups.
   Answer: $S(5,3) = 25$.

4. **Bell number**: All ways to partition 4 distinct elements.
   Answer: $B_4 = 1+7+6+1 = 15$.

## Related

- Topic guide: `/topics/counting/`
- Topic: `/topics/binomial-theorem/`
- Topic: `/topics/inclusion-exclusion/`
- Derivation: [Stars and bars](../derivations/stars-and-bars.md)
- Derivation: [Stirling numbers](../derivations/stirling-numbers.md)
- Derivation: [Integer partitions](../derivations/integer-partitions.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
