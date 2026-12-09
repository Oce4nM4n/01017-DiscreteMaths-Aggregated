# Pigeonhole Principle cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Pigeonhole principle | hulprincippet / skuffeprincippet / Duehnsprincippet | $N>k$ objects in $k$ boxes $\Rightarrow$ some box has $\ge2$ objects. |
| Generalized pigeonhole | det generaliserede hulprincip | $N$ objects in $k$ boxes $\Rightarrow$ some box has $\ge\lceil N/k\rceil$ objects. |
| Minimum to force $r$ in one box | minimum for at tvinge $r$ i én boks | $N_{\min} = k(r-1)+1$. |
| Unequal targets | ulighe mål | Different boxes need different counts: $N_{\min} = \sum_{i=1}^t (n_i-1)+1$. |
| Function corollary | funktions-følge | $\lvert X\rvert > \lvert Y\rvert \Rightarrow$ every $f:X\to Y$ is not injective. |
| Pair-sum pigeonhole | par-sum hulprincippe | Partition values into complementary pairs $\{x,T-x\}$ and unpaired values. |
| Without replacement | uden tilbagelægning | Selection removes chosen element; standard for pigeonhole. |
| Midpoint value | midtpunkt-værdi | $T/2$; unpaired unless two copies available. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Simple pigeonhole | $N>k \Rightarrow$ some box has $\ge2$ objects | Basic collision guarantee. |
| Generalized pigeonhole | Some box has $\ge\lceil N/k\rceil$ objects | "At least $r$ in one category" questions. |
| Minimum for $r$ in one of $k$ boxes | $N_{\min} = k(r-1)+1$ | Sharp threshold; $k(r-1)$ can avoid $r$. |
| Unequal targets $n_1,\dots,n_t$ | $N_{\min} = \sum(n_i-1)+1$ | Different required counts per box. |
| Function non-injectivity | $\lvert X\rvert>\lvert Y\rvert \Rightarrow f:X\to Y$ not injective | Prove two inputs share an output. |
| Pair-sum guarantee | $p$ complementary pairs, $u$ unpaired $\Rightarrow$ $p+u+1$ selections forces target-sum pair | Guarantee two numbers sum to $T$. |
| Equivalence | $\lceil N/k\rceil\ge r \iff N > k(r-1)$ | Convert between ceiling and strict inequality. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $N>k \Rightarrow$ some box has $\ge2$ | Simple principle. |
| $\text{some box has } \ge \lceil N/k\rceil$ | Generalized principle. |
| $N_{\min} = k(r-1)+1$ | Minimum objects to force $r$ in one of $k$ boxes. |
| $N_{\min} = \sum_{i=1}^t (n_i-1)+1$ | Unequal target counts per box. |
| $\lvert X\rvert>\lvert Y\rvert \Rightarrow$ not injective | Function corollary. |
| $p+u+1$ | Guarantee pair summing to $T$ ($p$ pairs, $u$ unpaired). |
| $\lceil N/k\rceil\ge r \iff N > k(r-1)$ | Convert generalized bound to minimum. |

## Identities & manipulation techniques

- **Simple principle recipe**: Identify objects (pigeons) and categories (holes). If $\#\text{objects} > \#\text{holes}$, collision guaranteed.
- **Generalized recipe**: To guarantee at least $r$ in one of $k$ boxes, need $N > k(r-1)$ i.e. $N = k(r-1)+1$. Sharpness: put $r-1$ in each box ($k(r-1)$ total) — no box has $r$.
- **Unequal targets**: For targets $n_1,\dots,n_t$, safe max without hitting target is $\sum(n_i-1)$. One more forces some box $i$ to reach $n_i$.
- **Function corollary**: $\lvert X\rvert > \lvert Y\rvert \Rightarrow$ no injection $X\to Y$. Pigeons = domain elements; holes = codomain elements; $f(x)$ is the hole for pigeon $x$.
- **Pair-sum method**:
  1. List available distinct values.
  2. Form complementary pairs $\{x, T-x\}$ with $x < T-x$.
  3. Identify unpaired values (e.g., midpoint $T/2$ if no duplicate available).
  4. Let $p = \#$ pairs, $u = \#$ unpaired.
  5. Safe selection without target-sum pair: pick at most 1 from each pair + all unpaired = $p+u$.
  6. $p+u+1$ selections forces a complementary pair $\to$ sum $T$.
- **Midpoint handling**: $T/2$ pairs with itself only if two copies exist. If selection without replacement, $T/2$ is unpaired ($u$ increases by 1).
- **Second-level / iterated pigeonhole**: Apply principle recursively. E.g., if $N$ objects in $k$ boxes, some box has $\ge\lceil N/k\rceil$; apply again inside that box.
- **Sharpness proof**: Always exhibit a construction achieving $N_{\min}-1$ without the desired property to prove minimality.
- **Calculator**: `minimum_selections_for_sum(list(range(1,10)), target_sum=10)` returns 6 (from guide example). `pigeonhole_minimum_draws(pigeons, holes)` computes $N_{\min}$ for simple case.

## Common exam traps

- Using $N\ge k$ instead of $N>k$ for simple principle. Equal numbers can be one per box.
- Applying generalized bound as $\lfloor N/k\rfloor$ instead of $\lceil N/k\rceil$.
- Using $k(r-1)+1$ when question only asks for two equal objects. Then $r=2$, giving $k+1$.
- Claiming a larger number is minimum without showing $N_{\min}-1$ can avoid the event. Sharpness example required.
- Dividing objects by categories without ceiling.
- Forgetting function corollary proves **not injective**, not "not surjective".
- Treating every pigeonhole problem as $N>k$. First identify what the boxes are.
- In pair-sum problem, overlooking unpaired values (e.g., midpoint $T/2$).
- Counting both members of complementary pair in safe worst case. Safe selection takes at most one from each pair.
- Applying pair-sum formula when replacement allowed or same value chosen twice. State assumptions.
- Saying pair guaranteed when no complementary pair exists in available set.
- Counting grades/categories incorrectly (e.g., 6 boxes when only 5 grade values).
- Confusing "at least $r$" with "exactly $r$". Pigeonhole guarantees lower bound, not exact multiplicity.

## Quick self-check

1. **Pair-sum**: Select from $\{1,\dots,9\}$ without replacement. Minimum to guarantee sum $10$?  
   Answer: Pairs $\{1,9\},\{2,8\},\{3,7\},\{4,6\}$ ($p=4$), unpaired $5$ ($u=1$). $p+u+1=6$.

2. **Grades**: 5 possible grades, want 6 students with same grade. Minimum class size?  
   Answer: $k=5$, $r=6 \Rightarrow 5(6-1)+1 = 26$. Sharp: 25 students can be 5 per grade.

3. **Remainders**: 11 integers given. Guaranteed conclusion?  
   Answer: 11 integers, 10 residue classes mod 10 $\Rightarrow$ two have same remainder mod 10.

4. **True/False**: Pigeonhole proves at least $r$ in one box, so exactly $r$ in one box.  
   Answer: False. Guarantees $\ge r$, not exactly $r$.

5. **Calculator**: `minimum_selections_for_sum(list(range(1,10)), 10)` returns 6.

## Related

- Topic guide: `/topics/pigeonhole/`
- Guide: `/guides/inclusion-exclusion-applications/` (derangements use inclusion–exclusion)
- Guide: `/guides/partitions-in-combinatorics/` (pigeonhole on equivalence classes)
- Guide: `/guides/restricted-permutations/` (inclusion–exclusion over forbidden blocks)
- Topic: `/topics/counting/` (fundamental counting)
- Exam index: `/exams/`
- Calculator: `/calculators/`
