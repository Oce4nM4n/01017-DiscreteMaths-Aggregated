# Counting cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Sum rule | sumprincippet | Mutually exclusive alternatives: add the counts. |
| Product rule | produktprincippet | Sequential independent choices: multiply the counts. |
| Permutation | en permutation | Ordered selection of $k$ distinct from $n$: $P(n,k)=n!/(n-k)!$. |
| Combination | en kombination | Unordered selection of $k$ from $n$: $\binom nk = n!/(k!(n-k)!)$. |
| Circular permutation | en cirkulær permutation | Arrangements on a circle: $(n-1)!$ (rotations identified). |
| Necklace/bracelet | halskede/armbånd | Circular with reflections identified: $(n-1)!/2$ for $n\ge3$. |
| Derangement | en permutation uden faste pladser | Permutation with no fixed points: $D_n = n!\sum_{k=0}^n (-1)^k/k!$. |
| Binomial coefficient | et binomialkoefficient | $\binom nk$: ways to choose $k$ from $n$. |
| Stirling numbers 2nd kind | Stirling-tal 2. type | $S(n,k)$: partitions of $n$ labelled elements into $k$ unordered nonempty blocks. |
| Bell number | Bells tal | $B_n = \sum_{k=0}^n S(n,k)$: all set partitions of $n$ elements. |
| Integer partition | en heltalspartition | Writing $n$ as sum of positive integers, order ignored. |
| Bijection principle | bijectionsprincippet | Two finite sets have same size iff there is a bijection between them. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Sum rule | Disjoint cases $\Rightarrow$ total = sum of case counts | "Either/or" with mutually exclusive options. |
| Product rule | Sequential independent choices $\Rightarrow$ total = product | Multi-step construction; split if later depends on earlier. |
| Circular arrangements | $n$ distinct objects on a circle $\Rightarrow (n-1)!$ | Fix one to break rotational symmetry. |
| Reflections identified | $n\ge3$ on necklace $\Rightarrow (n-1)!/2$ | Each arrangement and mirror image are same. |
| Derangements | $D_n = n!\sum_{k=0}^n (-1)^k/k!$ | Permutations with no fixed points (inclusion–exclusion). |
| Subsets of $n$-set | $2^n$ | Each element independently in/out. |
| Functions $A\to B$ | $\lvert B\rvert^{\lvert A\rvert}$ | Each domain element chooses any codomain element. |
| Injective functions $A\to B$ | $P(\lvert B\rvert,\lvert A\rvert)$ for $\lvert A\rvert\le\lvert B\rvert$ | Ordered choices without repetition. |
| Choose-then-arrange | $\binom nk (k-1)!$ | Choose $k$ from $n$, then seat circularly. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $n_1 n_2 \cdots n_m$ | Product rule for $m$ sequential choices. |
| $N_1 + N_2 + \cdots + N_t$ | Sum rule for $t$ mutually exclusive alternatives. |
| $P(n,k) = n!/(n-k)!$ | Ordered selections of $k$ distinct from $n$. |
| $\binom nk = n!/(k!(n-k)!)$ | Unordered selections of $k$ from $n$. |
| $(n-1)!$ | Circular permutations (rotations identified). |
| $(n-1)!/2$ for $n\ge3$ | Circular with reflections identified (necklace). |
| $2^n$ | All subsets of an $n$-element set. |
| $m^n$ | All functions from $n$-domain to $m$-codomain. |
| $P(m,n) = m!/(m-n)!$ for $m\ge n$ | Injective functions $n\to m$. |
| $\frac{n!}{m_1! m_2! \cdots m_k!}$ | Arrangements with $k$ types of indistinguishable objects. |
| $D_n = n!\sum_{k=0}^n (-1)^k/k!$ | Derangements (no fixed points). |
| $\binom{n+k-1}{k}$ | Multiset coefficient (stars and bars): $k$ items from $n$ types with repetition. |

## Identities & manipulation techniques

- **Choose model FIRST**: Identify (1) ordered vs unordered, (2) repetition allowed?, (3) distinct vs identical objects, (4) restrictions.
- **Sum vs product**: "Either A or B" (mutually exclusive) $\to$ ADD. "First A then B" (sequential) $\to$ MULTIPLY. If later choices depend on earlier, SPLIT INTO CASES.
- **Circular arrangements**: Fix ONE object $\to$ linear arrangements of remaining $n-1$: $(n-1)!$. For reflections identified (necklace): divide by 2 $\to$ $(n-1)!/2$ ($n\ge3$).
- **Choose-then-arrange two-stage**: $\binom nk \cdot (k-1)!$ for choosing $k$ from $n$ and seating circularly.
- **Together as block**: If $r$ specific people must sit together, glue into 1 block $\to$ $(n-r+1-1)! = (n-r)!$ circular arrangements of blocks, times $r!$ internal orders.
- **Derangements via inclusion–exclusion**: $D_n = n! - \binom n1(n-1)! + \binom n2(n-2)! - \cdots + (-1)^n$. Round $n!/e$ to nearest integer.
- **Multiset / stars and bars**: Number of solutions to $x_1+\cdots+x_n=k$ with $x_i\ge0$ is $\binom{n+k-1}{k}$. With $x_i\ge1$: $\binom{k-1}{n-1}$.
- **Surjections by inclusion–exclusion**: Onto functions $m\to n$: $\sum_{j=0}^n (-1)^j \binom nj (n-j)^m$.
- **Parity of subsets**: For $n\ge1$, exactly $2^{n-1}$ even-sized and $2^{n-1}$ odd-sized subsets. Proof: toggle one fixed element.
- **Calculator**: `get_r_combinations("ABCD", 2)` for $\binom42$; `get_r_permutations("ABCDE", 3)` for $P(5,3)$; `circular_permutations(5)` returns 24; `circular_permutations_with_reflections(6)` returns 60.

## Common exam traps

- Using $\binom nk$ when order matters. "President and vice-president" is permutation; "choose committee" is combination.
- Using $P(n,k)$ when order does not matter. Extra $k!$ counts each group repeatedly.
- Applying product rule when alternatives are "either/or". Mutually exclusive $\to$ sum rule.
- Forgetting later choices may depend on earlier. Split into cases instead of multiplying blindly.
- Counting only $\binom42\binom31$ for "at least two math students". Must also count the all-math case.
- Dividing by wrong symmetry factor. Divide by $k!$ for unordered group of $k$ distinct objects.
- Treating rotations as different in circular seating. Fix one object to remove rotations.
- Assuming "or" is exclusive. In counting, "or" normally includes both.
- Forgetting zero/one special case. Committee with exactly one chair needs separate counting.
- Computing $2^n-1$ when empty subset is allowed. $2^n$ includes it; subtract 1 only when empty excluded.

## Quick self-check

1. **Committee**: Choose 3 from 4 math + 3 other, at least 2 math.  
   Answer: $\binom42\binom31 + \binom43\binom30 = 6\cdot3 + 4\cdot1 = 22$.

2. **Circular**: 5 people at round table. How many seatings?  
   Answer: $(5-1)! = 24$.

3. **Necklace**: 6 distinct beads, reflections identified.  
   Answer: $(6-1)!/2 = 60$.

4. **Derangements**: $D_5 = ?$  
   Answer: $5!(1 - 1 + 1/2 - 1/6 + 1/24 - 1/120) = 120 - 120 + 60 - 20 + 5 - 1 = 44$.

5. **Calculator**: `circular_permutations(5)` returns 24; `derangements_count(5)` returns 44.

## Related

- Topic guide: `/topics/counting/`
- Guide: `/guides/circular-seating/`
- Guide: `/guides/partitions-in-combinatorics/`
- Guide: `/guides/restricted-permutations/`
- Guide: `/guides/odd-even-subsets/`
- Topic: `/topics/binomial-theorem/`
- Topic: `/topics/inclusion-exclusion/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
