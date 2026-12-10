# Inclusion–Exclusion (Inklusion–Eksklusion)

## Key facts

- Inclusion–exclusion (inklusion–eksklusion) removes the overcount caused by adding overlapping sets.
- For two sets, subtract the overlap once: $|A\cup B|=|A|+|B|-|A\cap B|$.
- For three sets, add the triple intersection once: $|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|$.
- The signs alternate: add single intersections, subtract pairwise intersections, add triple intersections, and so on.
- The general union formula has $2^n-1$ nonempty intersection terms for $n$ sets.
- An element lying in exactly $r$ sets is counted $\sum_{j=1}^r(-1)^{j+1}\binom rj=1$ times by the formula.
- For “none of the properties,” use the complementary form: start with the size $N$ of the whole universe and apply the alternating sum.
- The number of onto functions (surjective functions) from an $m$-element set to an $n$-element set is $\sum_{j=0}^n(-1)^j\binom nj(n-j)^m$.
- Inclusion–exclusion also gives the derangement formula $D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!$.
- Symmetric data produce binomial coefficients: with $n$ equal sets, equal pair intersections, and so on, the coefficients are $\binom n1,\binom n2,\ldots$.

## Formulae & identities

### Two-set and three-set formulas

### Two sets. $|A\cup B|=|A|+|B|-|A\cap B|$: add the two sizes and subtract the overlap once.

1. $|A|=10,\ |B|=8,\ |A\cap B|=3$: $|A\cup B|$? - $10+8-3=15$. **Answer:** 15 — exam trap: forget the subtraction and you get $18$, double-counting the 3 shared elements.
3. $|A|=6,\ |B|=6,\ A\subseteq B$: $|A\cup B|$? - $|B|=6$; formula gives $6+6-6=6$. **Answer:** 6 — exam trap: when one set contains the other, the union is the larger set.

### Three sets. $|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|$.

1. $|A|=|B|=|C|=10$, each pair intersection $4$, triple intersection $2$? - $30-12+2=20$. **Answer:** 20 — exam trap: the triple intersection must be added back after being subtracted three times and added three times... net: singles +3, pairs -3, triples +1 → +1 total ✓.
2. Same data but forget the triple term? - $30-12=18$, wrong; correct is $20$. **Answer:** 18 is wrong — exam trap: omitting the last term undercounts elements in all three sets.

### The general formula

### General inclusion–exclusion. For $n$ sets $A_1,\dots,A_n$:

$$
\left|\bigcup_{i=1}^{n}A_i\right|
=\sum_{\varnothing\ne J\subseteq\{1,\dots,n\}}(-1)^{|J|+1}
\left|\bigcap_{j\in J}A_j\right|.
$$

Signs alternate: singles added, pairs subtracted, triples added, etc.; the term for intersection of $j$ sets has sign $(-1)^{j+1}$.

1. Four sets, symmetric data as in the worked example: $\binom41(200)-\binom42(50)+\binom43(25)-\binom44(5)$? - $800-300+100-5=595$. **Answer:** 595 — exam trap: coefficients $4,6,4,1$ are binomial coefficients $\binom4j$.
3. Sign of the term intersecting all $n$ sets? - $(-1)^{n+1}$: added if $n$ odd, subtracted if $n$ even. **Answer:** $(-1)^{n+1}$ — exam trap: the highest-order term flips sign with $n$.

### Number of terms. The general formula has $2^n-1$ nonempty intersection terms.

1. Five sets: how many terms? - $2^5-1=31$. **Answer:** 31 — exam trap: not 5; every nonempty subcollection contributes one term.
2. Three sets: $2^3-1=7$ terms: 3 singles, 3 pairs, 1 triple. **Answer:** 7 — exam trap: count terms by subset size: $\binom31+\binom32+\binom33=7$.

### None of the properties

### Complement form. The number of elements satisfying none of $n$ properties is

$$
N-\sum|A_i|+\sum|A_i\cap A_j|-\cdots+(-1)^n|A_1\cap\cdots\cap A_n|,
$$

starting from the universe size $N$ and applying the same alternating sum (equivalently $N-|A_1\cup\cdots\cup A_n|$).

1. From 100 students, $|A\cup B|=60$ where $A$ = takes math, $B$ = takes physics: take neither? - $100-60=40$. **Answer:** 40 — exam trap: “none” is computed from the whole universe, not from just one set.
2. Three properties, $N=50$, union size $35$: none? - $50-35=15$. **Answer:** 15 — exam trap: once the union is known, complement is immediate; the full alternating sum is only needed when the union itself must be built.

### Onto functions

### Onto functions. The number of surjections from an $m$-element domain onto an $n$-element codomain is

$$
\sum_{j=0}^{n}(-1)^j\binom nj(n-j)^m=n!\,S(m,n).
$$

Start from all $n^m$ functions, subtract those missing at least one codomain value (choose the $j$ missing values, map into the remaining $n-j$).

1. Onto functions from a 5-element set to a 3-element set? - $3^5-\binom31 2^5+\binom32 1^5-\binom33 0^5=243-96+3-0=150$. **Answer:** 150 — exam trap: the last term is $0^5=0$ and may be omitted when $m>0$.
3. Onto functions from a 2-element set to a 3-element set? - Impossible ($2<3$); formula gives $3^2-\binom31 2^2+\binom32 1^2-\binom33 0^2=9-12+3-0=0$. **Answer:** 0 — exam trap: surjection needs domain at least as large as codomain.

### Derangements

### Derangements. Permutations of $n$ objects with no fixed point:

$$
D_n=\sum_{j=0}^{n}(-1)^j\binom nj(n-j)!
=n!\sum_{j=0}^{n}\frac{(-1)^j}{j!}\approx\frac{n!}{e}.
$$

1. $D_4$? - $4!-\binom41 3!+\binom42 2!-\binom43 1!+\binom44 0!=24-24+12-4+1=9$. **Answer:** 9 — exam trap: the alternating signs; do not just take $4!-\binom41 3!$.
3. $D_3$? - $6-3\cdot2+3\cdot1-1=6-6+3-1=2$. **Answer:** 2 — exam trap: $D_3=2$, the derangements of $(1,2,3)$ are $(2,3,1),(3,1,2)$.

### Symmetric data

### Symmetric intersections. If all $j$-fold intersections have the same size $s_j$, the formula becomes

$$
\sum_{j=1}^{n}(-1)^{j+1}\binom nj s_j.
$$

1. Four sets of size 200, all pairs 50, all triples 25, quadruple 5? - $\binom41 200-\binom42 50+\binom43 25-\binom44 5=595$ (worked example above). **Answer:** 595 — exam trap: $\binom4j$ counts which $j$ sets are intersected; do not replace it by $4^j$.
2. Six sets, each size 100, all pairs 20? Union using only singles and pairs? - $\binom61 100-\binom62 20=600-300=300$ — but this ignores triples and higher, so it is only valid if higher intersections are empty. **Answer:** Not valid in general — exam trap: truncating the alternating sum early is wrong unless you know higher intersections vanish.

### Counting an element exactly once

### Consistency check. An element in exactly $r$ of the sets is counted

$$
\sum_{j=1}^{r}(-1)^{j+1}\binom rj=1
$$

times, so the formula counts every union element exactly once.

1. Element in exactly 3 sets: counted $\binom31-\binom32+\binom33=3-3+1=1$ time. **Answer:** 1 — exam trap: singles add 3, pairs subtract 3, triple adds 1 → net 1.
2. Element in exactly 1 set: counted $\binom11=1$ time. **Answer:** 1 — trivial but the base of the check.


### More inclusion-exclusion applications
**Exactly one property.** The number of elements in exactly one of $n$ sets is
$\displaystyle\sum_i|A_i|-2\sum_{i<j}|A_i\cap A_j|+3\sum_{i<j<k}|A_i\cap A_j\cap A_k|-\cdots$ (coefficients alternate with magnitude $j$ for $j$-fold terms).

1. Three sets sizes 10, pairwise intersections 2, triple 1: exactly one? - $30-2\cdot(3\cdot2)+3\cdot1=30-12+3=21$. **Answer:** 21.
2. For two sets, exactly one $=|A\triangle B|=|A|+|B|-2|A\cap B|$. **Answer:** Symmetric difference.

### Elements in at least two sets. $|A\cup B\cup C|$ minus those in exactly one set; equivalently count elements in $\ge2$ sets via pairwise intersections minus higher corrections.

1. Three sets each size 5, pairwise 1, triple 0: elements in $\ge2$ sets? - Pairwise intersections contribute $3\cdot1=3$ elements each counted... use $\sum|A_i\cap A_j|-2|A_1\cap A_2\cap A_3|=3-0=3$ (each element in exactly 2 sets counted once, in 3 counted $\binom32-2=1$). **Answer:** 3.
2. At least two for two sets $=|A\cap B|$. **Answer:** Just the intersection.

### Surjections with forbidden values. Functions from $m$ to $n$ missing a specified set $F$ of codomain values: $(n-|F|)^m$.

1. Functions from 4 to 3 missing value $c$? - $2^4=16$. **Answer:** 16.
2. Missing two specified values? - $1^4=1$ (the constant function). **Answer:** 1.

### Derangement recurrence. $D_n=(n-1)(D_{n-1}+D_{n-2})$, $D_1=0,\ D_2=1$.

1. $D_5$? - $4(D_4+D_3)=4(9+2)=44$. **Answer:** 44.
2. $D_2$? - The swap $(2,1)$: 1. **Answer:** 1.

### Round-robin / pairing count. Number of ways to pair up $2n$ distinct objects: $(2n-1)!!=(2n)!/(2^n n!)$.

1. Pair up 4 people? - $3!!=3$: $(AB)(CD),(AC)(BD),(AD)(BC)$. **Answer:** 3.
2. Pair up 2 people? - $1!!=1$. **Answer:** 1.

### Multinomial symmetric sum. Already in counting; included here for IE coefficient symmetry: equal $j$-fold intersections give $\binom nj s_j$.

### Inclusion-exclusion for counting derangements with forbidden positions. Already derangements.

### Number of terms with sign $+$. For $n$ sets, terms with odd $j$ are added: $\sum_{j\text{ odd}}\binom nj=2^{n-1}$.

1. 4 sets: how many added terms? - $\binom41+\binom43=4+4=8=2^3$. **Answer:** 8.
2. Added terms for $n=3$: $\binom31+\binom33=3+1=4$. **Answer:** 4.

### Probability of the union. $P(\bigcup A_i)=\sum P(A_i)-\sum P(A_i\cap A_j)+\cdots$ (same alternating structure).

1. Two events $P(A)=0.4,P(B)=0.5,P(A\cap B)=0.2$: $P(A\cup B)$? - $0.4+0.5-0.2=0.7$. **Answer:** 0.7.
2. $P(\text{none})=1-P(A\cup B)$. **Answer:** Complement rule.

### Symmetric case shorthand. If all $j$-fold intersections have size $s_j$, union $=\sum_{j=1}^n(-1)^{j+1}\binom nj s_j$.

1. Already in the main section; kept as a distinct worked entry.
2. Symmetry reduces computation to knowing only the $s_j$'s. **Answer:** $\binom nj s_j$ coefficients.


### Onto functions from $n$ to $k$. The number of surjections $[\![n]\!]\to[\![k]\!]$ is $\displaystyle\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$: exclude functions missing at least one codomain value.

1. Surjections from 4 elements onto 2? - $2^4-2=14$. **Answer:** 14.
2. Surjections from 2 onto 4? - 0: impossible since domain smaller than codomain. **Answer:** 0 — exam trap: need $n\ge k$.

### Functions missing a specified set of values. Functions $[\![m]\!]\to[\![n]\!]$ avoiding a fixed set $F$ of codomain values: $(n-|F|)^m$.

1. Functions from 4 to 3 avoiding value $c$? - $2^4=16$. **Answer:** 16.
2. Avoiding all 3 values? - $0^4=0$ (no function to an empty allowed set). **Answer:** 0 — exam trap: empty codomain.

### Elements in exactly two of three sets. For $|A|=|B|=|C|=5$, pairwise intersections 1, triple 0: elements in exactly two sets $=\sum_{\text{pairs}}|A_i\cap A_j|-3|A_1\cap A_2\cap A_3$ adjusted; here each pairwise-only element counted once.

1. Three sets size 5, pairwise intersection 1, triple empty: elements in exactly two sets? - $3\cdot1-0=3$ (each lies in exactly one pairwise intersection). **Answer:** 3.
2. If triple intersection were 1, exactly-two count? - $3\cdot1-3\cdot1=0$ (the triple element is in all three pairwise, subtracted off). **Answer:** 0 — exam trap: triple elements must be removed.

### Exactly one of $n$ properties. Coefficients alternate with magnitude $j$ for $j$-fold intersections: $\sum_i|A_i|-2\sum_{i<j}|A_i\cap A_j|+3\sum_{i<j<k}|A_i\cap A_j\cap A_k|-\cdots$.

1. Sets sizes 10 each (3 sets), pairwise 2, triple 1: exactly one? - $30-2(6)+3(1)=21$. **Answer:** 21.
2. For two sets, exactly one equals $|A|+|B|-2|A\cap B|=|A\triangle B|$. **Answer:** Symmetric difference size.

### Derangement recurrence. $D_n=(n-1)(D_{n-1}+D_{n-2})$, $D_1=0,\ D_2=1$: place element $n$ in position $i$ ($n-1$ choices), then split on whether $i$ maps to $n$.

1. $D_4$? - $3(D_3+D_2)=3(2+1)=9$. **Answer:** 9.
2. $D_1$? - The single element must stay fixed, so no derangement. **Answer:** 0 — exam trap: $D_1=0$.

### Pairing up $2n$ objects. Number of ways to partition $2n$ distinct objects into $n$ unordered pairs: $(2n-1)!!=\frac{(2n)!}{2^n n!}$.

1. Pair up 6 people? - $5!!=5\cdot3\cdot1=15$. **Answer:** 15.
2. Pair up 2 objects? - $1!!=1$ (the single pair). **Answer:** 1 — exam trap: smallest case is one.

### Probability of a union. $P(A\cup B\cup C)=P(A)+P(B)+P(C)-P(A\cap B)-P(A\cap C)-P(B\cap C)+P(A\cap B\cap C)$.

1. $P(A)=0.4,P(B)=0.5,P(C)=0.6$, all pairwise 0.2, triple 0.1: union? - $1.5-0.6+0.1=1.0$. **Answer:** 1.0.
2. $P(\text{none of }A,B,C)=1-P(A\cup B\cup C)$. **Answer:** Complement rule applies.

### Symmetric IE shorthand. If every $j$-fold intersection has size $s_j$, then $|\cup A_i|=\sum_{j=1}^{n}(-1)^{j+1}\binom nj s_j$.

1. Four sets, each size 7, all pairwise 2, all triple 1, quadruple 0: union? - $4(7)-6(2)+4(1)-0=28-12+4=20$. **Answer:** 20.
2. Symmetry means we only need the $s_j$'s, not each intersection individually. **Answer:** True — fewer data needed.

### At least two of three sets. Count via pairwise intersections minus overcount of the triple: elements in $\ge2$ sets $=\sum_{\text{pairs}}|A_i\cap A_j|-2|A_1\cap A_2\cap A_3$ (each exactly-two element once, each triple element $\binom32-2=1$ time).

1. Sets pairwise 1, triple 0: at least-two count? - $3\cdot1-0=3$. **Answer:** 3.
2. At least two for just two sets $A,B$ equals $|A\cap B|$. **Answer:** Just $|A\cap B|$.

## Formulas

| Formula | When to use |
|---|---|
| $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Count a union of two sets (foreningen). |
| $\lvert A\cup B\cup C\rvert=\sum\lvert A\rvert-\sum\lvert A\cap B\rvert+\lvert A\cap B\cap C\rvert$ | Count a union of three sets. |
| $\left|\bigcup_{i=1}^n A_i\right|=\sum_{\varnothing\ne J}(-1)^{\lvert J\rvert+1}\left|\bigcap_{j\in J}A_j\right|$ | General inclusion–exclusion for $n$ sets. |
| $N-\sum\lvert A_i\rvert+\sum\lvert A_i\cap A_j\rvert-\cdots+(-1)^n\lvert A_1\cap\cdots\cap A_n\rvert$ | Count elements satisfying none of $n$ properties. |
| $\sum_{j=0}^n(-1)^j\binom nj(n-j)^m$ | Count onto functions from $m$ elements onto $n$ elements. |
| $D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!$ | Count derangements (permutations without fixed points). |
| $\sum_{j=1}^{r}(-1)^{j+1}\binom rj=1$ | Check that an element in exactly $r$ sets is counted once. |
| $2^n-1$ | Number of nonempty intersection terms for $n$ sets. |
| $\sum_{j=1}^{n}(-1)^{j+1}\binom nj s_j$ | Symmetric case: all $j$-fold intersections have size $s_j$. |
| $n!\,S(m,n)$ | Onto-function count via Stirling numbers of the second kind. |

## Worked example

**Example 1 — four sets with symmetric intersections.** Four sets each contain $200$ elements. Every pair has $50$ elements in common, every triple has $25$ elements in common, and all four together have $5$ elements in common. How many elements are in the union?

**Solution.**

Apply the general formula:

$$
\begin{aligned}
\left|A_1\cup A_2\cup A_3\cup A_4\right|
={}&\binom41(200)-\binom42(50)+\binom43(25)-\binom44(5)\\
={}&4(200)-6(50)+4(25)-1(5)\\
={}&800-300+100-5\\
={}&\boxed{595}.
\end{aligned}
$$

The coefficients $4,6,4,1$ count the pairs, triples, and quadruple of sets. Fast errors to eliminate:

- $4(200)=800$ counts every element in a three-way or four-way overlap more than once.
- Omitting the triple term gives $495$, which undercounts the $5$ elements in all four sets.
- Adding the four-way term instead of subtracting it gives $605$.

**Example 2 — onto functions.** How many onto functions are there from a five-element set to a three-element set?

Start with all $3^5$ functions. Subtract those that miss at least one codomain element. There are $\binom31=3$ ways to choose the missing value, and $2^5$ functions into the remaining two values. Functions missing two specified values have already been subtracted twice, so add them back:

$$
3^5-\binom31 2^5+\binom32 1^5
=243-3(32)+3(1)
=\boxed{150}.
$$

The term for all three values being missing is $0^5=0$ and need not be written.

## Calculator

```python
from discrete_tools import inclusion_exclusion_count

a = {1, 2, 3}
b = {3, 4}
c = {4, 5}

by_formula = len(a) + len(b) + len(c) - len(a & b) - len(a & c) - len(b & c)
by_calculator = inclusion_exclusion_count([a, b, c])

print(by_formula)     # 5
print(by_calculator)  # 5
```

## Common exam traps

- Forgetting that the overlap must be subtracted once for two sets, then added once for the triple intersection.
- Using the wrong sign for the highest-order intersection. For $n$ sets, the final sign is $(-1)^{n+1}$.
- Confusing “exactly one property” with “at least one property.” Inclusion–exclusion counts the union, where several properties may hold.
- Counting “none of the properties” by inclusion–exclusion without first taking the complement from the whole universe.
- Treating pair, triple, and quadruple intersections as disjoint. They can overlap, which is why the alternating signs are necessary.
- Using $n^j$ instead of $\binom nj$ in a symmetric inclusion–exclusion calculation.
- In the onto-function formula, using $n^m$ instead of $(n-j)^m$ after excluding $j$ codomain values.
- Forgetting that the empty intersection term is $0^m=0$ when $m>0$.
- Reporting the number of functions missing at least one value when the question asks for onto functions.
- Assuming two sets with known intersection sizes determine every higher intersection; they do not.
- Counting terms instead of elements: the formula for $n$ sets has $2^n-1$ terms, but each term has a cardinality.

## Worked examples

**Example 3 — “none” via complement.** Of 100 students, 40 take math, 30 take physics, and 15 take both. How many take neither?

**Statement.** Count students in neither set: $N-|A\cup B|$.

**Method.** Compute the union with the two-set formula, then subtract from the universe.

**Steps.**

1. $|A\cup B|=40+30-15=55$.
2. Neither: $100-55=45$.

**Answer.** $45$ — exam trap: “neither” is $100$ minus the union; do not compute $100-40-30=30$, which mishandles the overlap.

**Example 4 — derangements of 5.** How many permutations of 5 elements fix nothing?

**Statement.** Compute $D_5$.

**Method.** $D_n=\sum_{j=0}^{5}(-1)^j\binom nj(5-j)!$.

**Steps.**

1. $5!=120$.
2. $-\binom51 4!=-5\cdot24=-120$.
3. $+\binom52 3!=10\cdot6=60$.
4. $-\binom53 2!=-10\cdot2=-20$.
5. $+\binom54 1!=5$.
6. $-\binom55 0!=-1$.
7. Total: $120-120+60-20+5-1=44$.

**Answer.** $44$ — exam trap: the terms do not all cancel; carry every term through $j=n$.

**Example 5 — functions missing values vs onto.** Functions from a 4-element set to a 2-element set: how many are onto? How many miss at least one value?

**Statement.** Compare onto count with its complement.

**Method.** Onto: $2^4-\binom21 1^4+\binom22 0^4=16-2+0=14$. Missing at least one: $16-14=2$ (the two constant functions).

**Steps.**

1. Onto: $14$ — every nonconstant function onto a 2-element set is surjective.
2. Not onto: the two constant functions $x\mapsto a$ and $x\mapsto b$.

**Answer.** $14$ onto, $2$ not onto — exam trap: the complement of “onto” is “misses at least one value”, here just the constants.

**Example 6 — “at least one” via complement.** Bitstrings of length 4: how many contain at least one 1?

**Statement.** Use the complement: total minus all-zero string.

**Method.** $2^4-1$.

**Steps.**

1. Total bitstrings: $16$.
2. Strings with no 1: exactly one (0000).
3. At least one 1: $16-1=15$.

**Answer.** $15$ — exam trap: “at least one” is almost always easiest as total minus “none”.

## Related

- Cheatsheet: `../cheatsheets/inclusion-exclusion.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e24.md`
- Guides: `../guides/onto-functions.md`, `../guides/derangements.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Inclusion–exclusion | inklusion-eksklusion | Counting a union by alternating sums of intersection sizes: $|\cup A_i|=\sum|A_i|-\sum|A_i\cap A_j|+\sum|A_i\cap A_j\cap A_k|-\cdots$. |
| Intersection | skæring | Elements common to all involved sets; $A\cap B=\{x:x\in A\text{ and }x\in B\}$. |
| Union | forening | Elements in at least one of the sets; $A\cup B=\{x:x\in A\text{ or }x\in B\}$. |
| Surjection / onto | surjektion / påtilfældig | A function where every codomain value is hit: $\forall y\in\exists x:f(x)=y$. |
| Derangement | derangement | A permutation with no fixed points; counted by $D_n=n!\sum_{k=0}^{n}\frac{(-1)^k}{k!}$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Two-set rule | $|A\cup B|=|A|+|B|-|A\cap B|$. | Basic union counting; corrects double-counting of the overlap. |
| Three-set rule | $|A\cup B\cup C|=\sum|A|-\sum|A_i\cap A_j|+|A\cap B\cap C|$. | Three overlapping categories; the triple intersection is added back. |
| General IE | $|\cup_{i=1}^n A_i|=\sum_{\emptyset\ne S\subseteq[n]}(-1)^{|S|+1}|\cap_{i\in S}A_i|$. | Any number of sets; $2^n-1$ terms. |
| Complement / none | $N(\text{none})=\sum_{S\subseteq[n]}(-1)^{|S|}|\cap_{i\in S}A_i|$. | Counting elements satisfying none of several properties. |
| Surjections | $k!\,S(n,k)=\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$ from an $n$-set onto a $k$-set. | Onto functions; the $j$ term excludes $j$ codomain values. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Onto functions via IE. | Surjections from 4 elements onto 3: $\sum_{j=0}^{3}(-1)^j\binom3j(3-j)^4=3^4-3\cdot2^4+3\cdot1^4=81-48+3=36$. |
| Derangements via complement. | $D_4=4!-\binom41 3!+\binom42 2!-\binom43 1!+\binom44 0!=24-24+12-4+1=9$. |
| At least one via total minus none. | Bitstrings length 4 with at least one 1: $2^4-1=15$. |
| Exactly one of three sets. | $\sum|A_i|-2\sum|A_i\cap A_j|+3|A_1\cap A_2\cap A_3|$. |
| Number of IE terms. | For $n$ sets there are $2^n-1$ nonempty intersection terms; $n=4$ gives 15 terms. |

## Quick self-check

**Q1.** For $|A|=8$, $|B|=6$, $|A\cap B|=3$, find $|A\cup B|$.

**Answer.** $8+6-3=11$.

**Q2.** How many functions from a 5-element set onto a 2-element set?

**Answer.** $2^5-2=30$ (total minus the two constant functions).

**Q3.** How many derangements of 5 objects?

**Answer.** $D_5=44$ (via $D_5=4(D_4+D_3)=4(9+2)=44$).

**Q4.** For three sets with $|A|=|B|=|C|=10$, each pairwise intersection 4, triple intersection 2, find $|A\cup B\cup C|$.

**Answer.** $30-3\cdot4+2=30-12+2=20$.

**Q5.** How many bitstrings of length 5 contain at least one 0 and at least one 1?

**Answer.** Total $2^5=32$, minus all-0 and all-1: $32-2=30$.
