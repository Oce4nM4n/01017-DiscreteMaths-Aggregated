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
| Injection | en injektion | A function where distinct inputs give distinct outputs. |
| Surjection | en surjektion | Every output is hit by at least one input. |
| Bijection | en bijektion | Both injective and surjective; a perfect pairing. |
| Worst case | værste tilfælde | Maximum number of selections possible without triggering the desired property. |
| Sharpness / tightness | skarphed | Showing $N_{\min}-1$ objects can avoid the property, proving the bound cannot be lowered. |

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
| Pigeonhole for functions | $\lvert X\rvert>\lvert Y\rvert \Rightarrow$ no injection $X\to Y$ | Equivalent form of simple principle. |
| Contrapositive of injection | $\lvert X\rvert\le\lvert Y\rvert$ allows an injection; not guaranteed but possible. | Boundary for injectivity. |
| Iterated pigeonhole | Apply principle inside a box that already has $\ge\lceil N/k\rceil$ objects. | Multi-level guarantees. |
| Average argument | Average per box $=N/k$; some box has $\ge$ average, some has $\le$ average. | Lower/upper bound on box loads. |
| Dirichlet's approximation | For real $\alpha$ and $Q\ge1$, exists $q\le Q$ with $\|q\alpha\|<1/(Q+1)$. | Classic pigeonhole application to approximation. |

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
| Average load per box | $N/k$; some box has $\ge N/k$, some has $\le N/k$. | Bounds on individual box occupancy. |
| Injection boundary | $\lvert X\rvert\le\lvert Y\rvert$ permits injection; $\lvert X\rvert>\lvert Y\rvert$ forbids it. | Non-injectivity criterion. |
| Worst case without $r$ in a box | $k(r-1)$ objects can avoid $r$ in any of $k$ boxes. | Demonstrates sharpness of $k(r-1)+1$. |
| Dirichlet approximation | $\exists q\le Q:\ \|q\alpha\|<1/(Q+1)$. | Pigeonhole applied to fractional parts. |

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
- **Average split**: Some box has at least the average $\lceil N/k\rceil$ and some box has at most $\lfloor N/k\rfloor$. Gives both lower and upper guarantees.
- **Contrapositive for injectivity**: If you can construct an injection $X\to Y$, then $\lvert X\rvert\le\lvert Y\rvert$ must hold; contrapositive gives the pigeonhole non-injectivity result.
- **Iterated application**: If $N$ objects in $k$ boxes, some box has $\ge\lceil N/k\rceil$; treat that box's contents as a new set of objects and apply again.
- **Worst-case construction**: To prove $N_{\min}$ is minimal, explicitly place $N_{\min}-1$ objects with at most $r-1$ per box (e.g., exactly $r-1$ in each of $k$ boxes = $k(r-1)$).
- **Fractional-part pigeonhole**: The $Q+1$ values $\{0\},\{\alpha\},\{2\alpha\},\dots,\{Q\alpha\}$ in $[0,1)$; two fall in same subinterval of width $1/(Q+1)$, yielding Dirichlet's approximation.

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
- Forgetting to demonstrate sharpness: show $N_{\min}-1$ objects can avoid the property to prove minimality.
- Overlooking unpaired values in pair-sum problems (e.g., midpoint $T/2$).
- Counting both members of a complementary pair in the safe worst case — safe selection takes at most one from each pair.
- Treating every pigeonhole problem as $N>k$ without first identifying what the boxes are.
- Confusing "not injective" with "not surjective" for the function corollary.
- Applying pair-sum formula when replacement is allowed or the same value chosen twice.
- Saying a pair is guaranteed when no complementary pair exists in the available set.
- Using $\lfloor N/k\rfloor$ instead of $\lceil N/k\rceil$ for the generalized guarantee.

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

6. **Socks**: 10 red, 10 blue, 10 green socks in a drawer. Minimum to guarantee a matching pair?  
   Answer: 3 colors = 3 boxes; draw 4 socks $\Rightarrow$ two same color. $k+1=4$.

7. **Hairs**: London has ~9M people; max ~150k hairs on a head. Guaranteed two people with same hair count?  
   Answer: More people than possible hair counts (0..150k = 150001 values) $\Rightarrow$ yes, by pigeonhole.

8. **Remainders mod 7**: 8 integers given. Guarantee?  
   Answer: 8 integers, 7 residue classes mod 7 $\Rightarrow$ two congruent mod 7.

9. **True/False**: With 5 boxes and 5 objects, pigeonhole guarantees a box has 2 objects.  
   Answer: False. Need $N>k$; with $5=5$ you can place one per box.

10. **Worst case**: 3 boxes, want 4 in one box. Max objects without 4 in any box?  
    Answer: $3\cdot(4-1)=9$ (3 per box); so $N_{\min}=10$.

## Related

- Topic guide: `/topics/pigeonhole/`
- Guide: `/guides/inclusion-exclusion-applications/` (derangements use inclusion–exclusion)
- Guide: `/guides/partitions-in-combinatorics/` (pigeonhole on equivalence classes)
- Guide: `/guides/restricted-permutations/` (inclusion–exclusion over forbidden blocks)
- Topic: `/topics/counting/` (fundamental counting)
- Exam index: `/exams/`
- Calculator: `/calculators/`
