# Inclusion–Exclusion cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Inclusion–exclusion | inklusion–eksklusion | Alternating sum to count union of overlapping sets. |
| Union | foreningen | $A_1\cup\cdots\cup A_n$: elements in at least one set. |
| Intersection | snitmængde | $A_i\cap A_j$: elements in both sets. |
| Complement form | komplement-form | $N_{\text{none}} = N - \lvert\bigcup A_i\rvert$: elements with none of the properties. |
| Onto function | en surjektiv funktion | Every codomain element is hit at least once. |
| Derangement | en permutation uden faste pladser | Permutation with no fixed points: $D_n = n!\sum_{k=0}^n (-1)^k/k!$. |
| Symmetric data | symmetriske data | Equal single sizes, equal pairwise intersections, etc. $\Rightarrow$ binomial coefficients. |
| Universe | universet | The ambient set $U$ of size $N$ containing all elements. |
| Surjective function | en surjektiv funktion | Every codomain element is hit at least once ("onto"). |
| Injective function | en injektiv funktion | No two domain elements map to the same codomain element ("one-to-one"). |
| Bijective function | en bijektiv funktion | Both injective and surjective; a perfect pairing. |
| Stirling number of the second kind | et Stirling-tal af anden art | $\left\{ {n \atop k} \right\}$: ways to partition an $n$-set into $k$ nonempty unlabeled blocks. |
| Surjection count via Stirling | antal surjektioner | Number of onto functions $m\to n$ is $n!\left\{ {m \atop n} \right\}$. |
| Bonferroni inequalities | Bonferroni-uligheder | Truncated inclusion–exclusion sums give upper/lower bounds on the union. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Two-set formula | $\lvert A\cup B\rvert = \lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Basic union of two overlapping sets. |
| Three-set formula | $\lvert A\cup B\cup C\rvert = \sum\lvert A\rvert - \sum\lvert A\cap B\rvert + \lvert A\cap B\cap C\rvert$ | Standard three-set union. |
| General union formula | $\lvert\bigcup_{i=1}^n A_i\rvert = \sum_{\varnothing\ne J\subseteq[n]} (-1)^{\lvert J\rvert+1} \lvert\bigcap_{j\in J} A_j\rvert$ | Any $n$ sets; signs alternate. |
| Complement / "none" | $N_{\text{none}} = N - \sum\lvert A_i\rvert + \sum\lvert A_i\cap A_j\rvert - \cdots + (-1)^n\lvert A_1\cap\cdots\cap A_n\rvert$ | Count elements with NONE of the properties. |
| Onto functions | $\sum_{j=0}^n (-1)^j \binom nj (n-j)^m$ | Surjective functions from $m$-domain to $n$-codomain. |
| Derangements | $D_n = \sum_{j=0}^n (-1)^j \binom nj (n-j)!$ | Permutations with no fixed points. |
| Element in exactly $r$ sets | Counted $\sum_{j=1}^r (-1)^{j+1}\binom rj = 1$ times | Verifies formula correctness. |
| Number of terms | $2^n-1$ nonempty intersections in formula for $n$ sets | Complexity check. |
| Element in exactly $r$ sets | An element in exactly $r$ of the sets is counted $\sum_{j=1}^r (-1)^{j+1}\binom rj = 1$ time total. | Verifies formula correctness. |
| Bonferroni upper bound | $\lvert\bigcup A_i\rvert \le \sum\lvert A_i\rvert - \sum\lvert A_i\cap A_j\rvert + \sum\lvert A_i\cap A_j\cap A_k\rvert$ (odd truncation). | Upper bound on union from partial alternating sum. |
| Bonferroni lower bound | $\lvert\bigcup A_i\rvert \ge \sum\lvert A_i\rvert - \sum\lvert A_i\cap A_j\rvert$ (even truncation). | Lower bound on union from partial alternating sum. |
| Stirling surjection relation | Number of onto functions $[m]\to[n]$ equals $n!\left\{ {m \atop n} \right\}$. | Connects surjections to set partitions. |
| Partial derangement | $D_{n,k}$ = permutations of $n$ with exactly $k$ fixed points; $\sum_k D_{n,k}=n!$. | Count permutations with prescribed fixed points. |
| Rencontres number | $D_{n,0}=D_n$ is the derangement number; rencontres numbers $D_{n,k}=\binom nk D_{n-k}$. | Generalizes derangements to $k$ fixed points. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $\lvert A\cup B\rvert = \lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Two-set union. |
| $\lvert A\cup B\cup C\rvert = \sum\lvert A\rvert - \sum\lvert A\cap B\rvert + \lvert A\cap B\cap C\rvert$ | Three-set union. |
| $\lvert\bigcup A_i\rvert = \sum_{\varnothing\ne J} (-1)^{\lvert J\rvert+1} \lvert\bigcap_{j\in J} A_j\rvert$ | General union (alternating signs). |
| $N_{\text{none}} = N - \sum\lvert A_i\rvert + \sum\lvert A_i\cap A_j\rvert - \cdots$ | Elements with NONE of the properties. |
| $\sum_{j=0}^n (-1)^j \binom nj (n-j)^m$ | Onto functions $m\to n$. |
| $D_n = \sum_{j=0}^n (-1)^j \binom nj (n-j)!$ | Derangements of $n$ elements. |
| $\sum_{j=1}^r (-1)^{j+1}\binom rj = 1$ | Check: element in $r$ sets counted once. |
| $2^n-1$ | Number of nonempty intersection terms for $n$ sets. |
| Number of onto functions $[m]\to[n]$ | $\sum_{j=0}^n (-1)^j \binom nj (n-j)^m = n!\left\{ {m \atop n} \right\}$. |
| Number of surjections via Stirling | $n!\left\{ {m \atop n} \right\}$. |
| Rencontres number $D_{n,k}$ | $\binom nk D_{n-k}$: permutations of $n$ with exactly $k$ fixed points. |
| Bonferroni odd truncation | $\sum\lvert A_i\rvert - \sum\lvert A_i\cap A_j\rvert + \sum\lvert A_i\cap A_j\cap A_k\rvert$ is an upper bound on $\lvert\bigcup A_i\rvert$. |
| Bonferroni even truncation | $\sum\lvert A_i\rvert - \sum\lvert A_i\cap A_j\rvert$ is a lower bound on $\lvert\bigcup A_i\rvert$. |
| Element counted once check | $\sum_{j=1}^r (-1)^{j+1}\binom rj = 1$. |

## Identities & manipulation techniques

- **Alternating sign pattern**: $+$ for odd-sized intersections (1, 3, 5...), $-$ for even-sized (2, 4, 6...). Singletons $+$, pairs $-$, triples $+$, etc.
- **Complement trick**: "None of the properties" $\to$ start with universe size $N$, then apply alternating sum with **same signs** as union formula but subtracted: $N - (\text{union formula})$.
- **Symmetric data shortcut**: If all $\lvert A_i\rvert = a$, all $\lvert A_i\cap A_j\rvert = b$, all triples $= c$, etc., then coefficients are binomial: $\binom n1 a - \binom n2 b + \binom n3 c - \cdots$.
- **Onto functions setup**: Universe = all $n^m$ functions. Bad property $A_i$ = "function misses codomain element $i$". $\lvert A_{i_1}\cap\cdots\cap A_{i_j}\rvert = (n-j)^m$. Formula: $n^m - \binom n1(n-1)^m + \binom n2(n-2)^m - \cdots$.
- **Derangements setup**: Universe = all $n!$ permutations. Bad property $A_i$ = "element $i$ is fixed". $\lvert A_{i_1}\cap\cdots\cap A_{i_j}\rvert = (n-j)!$. Formula: $n! - \binom n1(n-1)! + \binom n2(n-2)! - \cdots$.
- **Table for 3 sets**: Create Venn regions: singles (only $A$, only $B$, only $C$), pairwise only ($A\cap B$ not $C$, etc.), triple ($A\cap B\cap C$). Fill from given data.
- **Table for 4 sets**: 15 regions. Use symmetric shortcut if data symmetric; otherwise build from given intersections.
- **Re-expressing inclusion–exclusion**: Sometimes easier to compute complement: $\lvert\bigcup A_i\rvert = N - \lvert\overline{A_1}\cap\cdots\cap\overline{A_n}\rvert$.
- **Calculator**: `inclusion_exclusion_count([A, B, C])` returns union size for sequence of sets. `derangements_count(5)` returns 44.
- **Exactly $r$ properties**: To count elements having exactly $r$ of the properties, use $\sum_{j=r}^n (-1)^{j-r}\binom jr S_j$ where $S_j=\sum_{\lvert J\rvert=j}\lvert\bigcap_{j\in J}A_j\rvert$.
- **At least $r$ properties**: Count = $\sum_{j=r}^n (-1)^{j-r}\binom{j-1}{r-1} S_j$.
- **Bonferroni direction**: Odd-numbered truncations (end on $+$) give upper bounds; even-numbered truncations (end on $-$) give lower bounds on the union.
- **Derangement recurrence**: $D_n = (n-1)(D_{n-1}+D_{n-2})$, with $D_0=1, D_1=0$; useful for fast computation.
- **Subfactorial approximation**: $D_n = \operatorname{round}(n!/e)$ for $n\ge1$; probability a random permutation is a derangement $\to 1/e \approx 0.3679$.
- **Onto → Stirling**: Convert an onto-counting problem into a Stirling-number problem by dividing by $n!$ (label the codomain blocks).

## Common exam traps

- Forgetting triple intersection in three-set formula. Subtracting all pairs over-subtracts triple; must ADD it back once.
- Wrong sign for highest-order intersection. For $n$ sets, final sign is $(-1)^{n+1}$.
- Confusing "exactly one property" with "at least one property". Inclusion–exclusion counts union (at least one).
- Counting "none" by inclusion–exclusion without first taking complement from universe.
- Treating pair/triple/quadruple intersections as disjoint. They overlap; alternating signs fix this.
- Using $n^j$ instead of $\binom nj$ in symmetric calculation.
- In onto formula, using $n^m$ instead of $(n-j)^m$ after excluding $j$ codomain values.
- Forgetting empty intersection term $0^m=0$ when $m>0$.
- Reporting functions missing at least one value when question asks for onto functions.
- Assuming two sets with known intersections determine all higher intersections. They don't.
- Counting terms instead of elements: formula has $2^n-1$ terms, but each term has a cardinality.
- Confusing "at least one property" with "exactly one property": inclusion–exclusion union counts at least one.
- Using Bonferroni truncation as an exact equality — it is only a bound, not exact.
- Forgetting to multiply by $n!$ when converting Stirling $\left\{ {m \atop n} \right\}$ to number of onto functions.
- Treating $D_n = \operatorname{round}(n!/e)$ as exact for small $n$ — check exact sum when $n$ is small.
- Applying derangement formula when question allows some fixed points (use rencontres $D_{n,k}$ instead).
- Mixing up onto vs injective: onto means every codomain value hit; injective means no collisions.
- Assuming symmetric data shortcut applies when intersections are not all equal.

## Quick self-check

1. **Union of 3 sets**: $\lvert A\rvert=10,\lvert B\rvert=12,\lvert C\rvert=8$, pairs $4,3,2$, triple $1$. Find $\lvert A\cup B\cup C\rvert$.  
   Answer: $10+12+8-4-3-2+1 = 22$.

2. **Onto functions**: $5\to3$.  
   Answer: $3^5 - \binom31 2^5 + \binom32 1^5 = 243 - 96 + 3 = 150$.

3. **Derangements**: $D_5$.  
   Answer: $5! - \binom51 4! + \binom52 3! - \binom53 2! + \binom54 1! - \binom55 0! = 44$.

4. **Four symmetric sets**: Each $200$, pairs $50$, triples $25$, quadruple $5$. Union?  
   Answer: $4\cdot200 - 6\cdot50 + 4\cdot25 - 1\cdot5 = 800-300+100-5 = 595$.

5. **Calculator**: `inclusion_exclusion_count([{1,2,3},{3,4},{4,5}])` returns 5. `derangements_count(5)` returns 44.

6. **Onto functions**: $m=4$ domain to $n=2$ codomain.  
   Answer: $2^4 - \binom21 1^4 = 16-2 = 14$. (Also $2!\left\{ {4 \atop 2} \right\}=2\cdot7=14$.)

7. **Rencontres**: Permutations of 4 with exactly 1 fixed point: $D_{4,1}$.  
   Answer: $\binom41 D_3 = 4\cdot2 = 8$ (since $D_3=2$).

8. **Derangement via recurrence**: Compute $D_4$ from $D_3=2,D_2=1$.  
   Answer: $D_4 = 3(D_3+D_2) = 3(2+1)=9$.

9. **Bonferroni**: For 3 sets, is $\lvert A\rvert+\lvert B\rvert+\lvert C\rvert-\sum\text{pairs}$ an upper or lower bound on union?  
   Answer: Lower bound (even-numbered truncation ends on $-$).

10. **Exactly one property**: 3 sets, $S_1=30,S_2=10,S_3=2$. Count in exactly 1 set?  
    Answer: $\sum_{j=1}^3 (-1)^{j-1}\binom j1 S_j = S_1-2S_2+3S_3 = 30-20+6=16$.

## Related

- Topic guide: `/topics/inclusion-exclusion/`
- Guide: `/guides/inclusion-exclusion-applications/`
- Topic: `/topics/counting/`
- Topic: `/topics/binomial-theorem/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
