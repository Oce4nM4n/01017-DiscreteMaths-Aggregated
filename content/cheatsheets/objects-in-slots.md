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
| Weak composition | svag komposition | A solution to $x_1+\cdots+x_k = n$ with $x_i\ge0$; counted by stars and bars: $\binom{n+k-1}{k-1}$. |
| Strong composition | stærk komposition | A composition with $x_i\ge1$; counted by $\binom{n-1}{k-1}$ after substituting $y_i=x_i-1$. |
| Multichoose | multivalg | Notation $\left(\!\binom{n}{k}\!\right) = \binom{n+k-1}{k}$: $k$ choices from $n$ types with repetition, order irrelevant. |
| Surjective count | surjektiv tælling | Onto functions from $n$ labeled elements to $m$ labeled slots: $m!\,S(n,m) = \sum_j(-1)^j\binom mj(m-j)^n$. |
| Inclusion–exclusion | inklusions-eksklusionsprincippet | $|A_1\cup\cdots\cup A_m| = \sum|A_i| - \sum|A_i\cap A_j| + \cdots$; count the complement for "none" properties. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Labeled balls, labeled boxes | $m^n$ (with replacement), $P(m,n)=m!/(m-n)!$ (without) | Each object independently picks a slot. |
| Stirling recurrence | $S(n,k) = k\cdot S(n-1,k) + S(n-1,k-1)$ | Building up set partitions. |
| Bell number | $B_n = \sum_{k=0}^n S(n,k)$ | All set partitions of $n$ elements. |
| Stars and bars | $\binom{n+k-1}{k}$ (nonempty: $\binom{n-1}{k-1}$) | Identical objects into distinct boxes. |
| Integer partitions | $p(n)$ — no simple closed form | Identical objects into identical boxes. |
| Surjections (onto) | $\sum_{j=0}^m (-1)^j \binom mj (m-j)^n$ | Every slot must be nonempty. |
| Weak compositions | $\#\{(x_i\ge0):\sum_{i=1}^k x_i = n\} = \binom{n+k-1}{k-1}$ | Identical items into distinct boxes, empty boxes allowed. |
| Strong compositions | $\#\{(x_i\ge1):\sum_{i=1}^k x_i = n\} = \binom{n-1}{k-1}$ | Every box nonempty; place one item in each box first. |
| Surjections via Stirling | Onto functions $n\to m$: $m!\,S(n,m)$ | Partition the domain into $m$ nonempty blocks, then assign blocks to slots. |
| Stirling explicit formula | $S(n,k) = \frac{1}{k!}\sum_{j=0}^{k}(-1)^{k-j}\binom kj j^n$ | Compute Stirling numbers by inclusion–exclusion. |
| Balls with capacity | Identical items into distinct boxes with capacity $c_i$: inclusion–exclusion over boxes exceeding $c_i$ | Upper bounds on slot sizes. |

## Formula table — the 4-cell matrix

| Objects \ Slots | Distinguishable slots | Indistinguishable slots |
|---|---|---|
| **Distinguishable** | $m^n$ (with replacement)<br>$P(m,n)$ (one per slot)<br>$\frac{n!}{k_1!\cdots k_m!}$ (fixed counts)<br>$\sum(-1)^j\binom mj(m-j)^n$ (surjective) | $S(n,k)$ into exactly $k$ groups<br>$B_n = \sum_k S(n,k)$ into any number |
| **Indistinguishable** | $\binom{n+k-1}{k}$ (stars and bars)<br>$\binom{n-1}{k-1}$ (no empty slot) | $p(n)$ (integer partitions)<br>$p(n,k)$ (exactly $k$ parts) |
| **Notation** | $\left(\!\binom nk\!\right) = \binom{n+k-1}{k}$: multichoose | Multichoose: $k$ items from $n$ types with repetition, order irrelevant. |
| **Weak composition** | $\binom{n+k-1}{k-1}$ | Solutions to $x_1+\cdots+x_k=n$ with $x_i\ge0$ (empty slots allowed). |
| **Strong composition** | $\binom{n-1}{k-1}$ | Solutions with $x_i\ge1$; give one item to each slot first. |
| **Surjections** | $m!\,S(n,m) = \sum_j(-1)^j\binom mj(m-j)^n$ | Onto functions from $n$ labeled elements to $m$ labeled slots. |
| **Stirling explicit** | $S(n,k) = \frac1{k!}\sum_{j=0}^k (-1)^{k-j}\binom kj j^n$ | Stirling numbers of the second kind by inclusion–exclusion. |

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
- **Stars and bars with upper bounds**: $x_1+x_2+x_3=7$ with $0\le x_i\le3$. Total $\binom{9}{2} = 36$. Subtract cases $x_i\ge4$: put $y_i=x_i-4$, giving $y_1+x_2+x_3=3$, i.e. $\binom52 = 10$ per variable, 30 total; two variables $\ge4$ is impossible ($8>7$). Answer: $36-30 = 6$.
- **Multichoose example**: Choose 5 donuts from 3 flavors, repetition allowed: $\left(\!\binom{3}{5}\!\right) = \binom{7}{5} = 21$.
- **Surjection example**: Onto functions from 5 elements to 3 slots: $3^5 - \binom31 2^5 + \binom32 1^5 = 243-96+3 = 150$ (equals $3!S(5,3) = 6\cdot25$).
- **Stirling table**: $S(5,3) = 3S(4,3)+S(4,2) = 3\cdot6+7 = 25$; then $S(6,3) = 3S(5,3)+S(5,2) = 3\cdot25+15 = 90$.
- **Complementary counting**: "At least one empty box" = total arrangements − arrangements with all boxes nonempty.

## Common exam traps

- Confusing "distinguishable objects" with "distinguishable slots" — they are independent choices.
- Using $m^n$ when each slot must get exactly one object (that's $P(m,n)$, not $m^n$).
- Forgetting that $S(n,k)$ requires **nonempty** groups — empty groups aren't counted.
- Using stars and bars when objects are distinguishable — stars and bars is ONLY for identical objects.
- Assuming integer partitions have a closed formula — they don't; use recurrence or generating functions.
- Dividing by $k!$ when slots are distinguishable — don't; $k!$ division is only for indistinguishable groups.
- Stars and bars is only for identical objects into distinct boxes — never for distinct objects.
- Weak vs strong is off by one: weak allows zeros ($\binom{n+k-1}{k-1}$), strong requires $\ge1$ ($\binom{n-1}{k-1}$).
- Forgetting the $m!$ when assigning unlabeled blocks to labeled slots in surjections.
- Divide by $k!$ for unlabeled groups only; never divide when the slots are distinct.
- Integer partitions $p(n)$ have no closed form — use a recurrence or generating function, not a formula.

## Quick self-check

1. **Labeled balls, labeled boxes**: 5 distinct books on 3 distinct shelves (any number per shelf).
   Answer: $3^5 = 243$.

2. **Stars and bars**: 10 identical candies to 4 children (each may get zero).
   Answer: $\binom{10+4-1}{4-1} = \binom{13}{3} = 286$.

3. **Set partitions**: Partition 5 distinct people into exactly 3 nonempty unlabeled groups.
   Answer: $S(5,3) = 25$.

4. **Bell number**: All ways to partition 4 distinct elements.
   Answer: $B_4 = 1+7+6+1 = 15$.

5. **Stars and bars with a cap**: $x_1+x_2+x_3=7$, $0\le x_i\le3$.  
   Answer: 6 (total $\binom92=36$, minus $3\cdot\binom52=30$ bad cases).

6. **Multichoose**: 7 identical balls into 4 distinct boxes.  
   Answer: $\left(\!\binom{4}{7}\!\right) = \binom{10}{3} = 120$.

7. **Strong composition**: 10 identical candies, 4 children, each gets at least one.  
   Answer: $\binom{10-1}{4-1} = \binom93 = 84$.

8. **Onto functions**: 5 elements onto 3 slots.  
   Answer: $3^5-3\cdot2^5+3 = 150$.

9. **Stirling number**: $S(6,3)$.  
   Answer: 90.

## Related

- Topic guide: `/topics/counting/`
- Topic: `/topics/binomial-theorem/`
- Topic: `/topics/inclusion-exclusion/`
- Derivation: [Stars and bars](../derivations/stars-and-bars.md)
- Derivation: [Stirling numbers](../derivations/stirling-numbers.md)
- Derivation: [Integer partitions](../derivations/integer-partitions.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
