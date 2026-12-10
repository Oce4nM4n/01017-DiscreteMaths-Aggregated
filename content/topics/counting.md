# Counting (Tælling)

## Key facts

- Counting (tælling) starts by identifying the objects, whether order matters, whether repetition is allowed, and which restrictions must hold.
- The **sum rule** (sumprincippet): if a result is obtained in one of several mutually exclusive ways, add the numbers of ways.
- The **product rule** (produktprincippet): if a procedure consists of sequential choices, multiply the numbers of choices. Split into cases if a later choice depends on an earlier one.
- The bijection principle (bijectionsprincippet): two finite sets have the same size exactly when there is a one-to-one correspondence between them.
- A permutation (permutation) has ordered positions and no repeated object: $P(n,k)=n(n-1)\cdots(n-k+1)$.
- A combination (kombination) selects objects without order: $\binom nk=P(n,k)/k!$.
- Circular arrangements are counted by $(n-1)!$ when rotations are regarded as identical; reflections are still different unless the problem says otherwise. If reflections are also identified (bracelets), divide by another factor of $2$ for $n\ge3$.
- An $n$-element set has $2^n$ subsets, because each element is independently either included or excluded.
- There are $m^n$ functions from an $n$-element set to an $m$-element set, since each domain element has $m$ possible outputs.
- With $n$ distinguishable balls and $m$ distinguishable boxes and no restrictions, there are $m^n$ distributions; with one ball per box, count permutations instead.
- A derangement (derangement, en permutation uden faste pladser) has no element in its original position: $D_n=n!\sum_{k=0}^n(-1)^k/k!$.
- The complement rule: count everything and subtract the cases you do not want; often easier than summing the allowed cases directly.
- “At most one” means “zero or one”; add the two mutually exclusive counts.

## Formulae & identities

### Sum rule and product rule

### Sum rule. If a task can be completed in one of $t$ mutually exclusive ways, with $N_i$ ways for alternative $i$, the total is

$$
N_1+N_2+\cdots+N_t.
$$

1. Committees with exactly 2 math students OR exactly 3 math students: $18+4$? - $22$. **Answer:** 22 — exam trap: the two cases are disjoint, so add; never multiply disjoint alternatives.
2. Committees with 2 math students AND 1 non-math student: $\binom42\binom31$? - $6\cdot3=18$. **Answer:** 18 — sequential independent choices, so the product rule applies inside one case.

### Product rule. For $m$ sequential independent choices with $n_1,\dots,n_m$ options:

$$
n_1n_2\cdots n_m.
$$

1. A 3-course menu with 4 starters, 5 mains, 3 desserts? - $4\cdot5\cdot3=60$. **Answer:** 60.
2. Later choice depends on an earlier one: multiply blindly? - No; split into cases first. **Answer:** No — exam trap: dependence between choices breaks the naive product rule; case-split first.

### Bijection principle

### Bijection principle. Two finite sets have the same size exactly when there is a one-to-one correspondence (bijection) between them. Use it to count an awkward set by matching it to an easier one.

1. Subsets of $\{1,2,3\}$ ↔ binary strings of length 3? - Both have $2^3=8$ elements via inclusion indicators. **Answer:** Yes — exam trap: the correspondence must be one-to-one and onto.
2. Committees ↔ permutations of members? - No: several permutations give the same committee; not a bijection unless order is introduced on both sides. **Answer:** No.

### Permutations

### Permutation. An ordered selection of $k$ distinct objects from $n$:

$$
P(n,k)=n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}.
$$

1. $P(5,3)$? - $5\cdot4\cdot3=60$. **Answer:** 60 — exam trap: president/vice-president/secretary is ordered, so this is a permutation.
2. $P(5,5)=5!$? - $5\cdot4\cdot3\cdot2\cdot1=120$. **Answer:** 120 — ordering all $n$ objects is $n!$.

### Combinations

### Combination. An unordered selection of $k$ objects from $n$:

$$
\binom nk=\frac{P(n,k)}{k!}=\frac{n!}{k!(n-k)!}.
$$

1. Choose 3 of 7 students? - $\binom73=35$. **Answer:** 35 — exam trap: committee members have no roles, so order does not matter; this is a combination.
2. $\binom{10}{3}=\binom{10}{7}$? - Yes: choosing 3 to include is choosing 7 to exclude. **Answer:** Yes — symmetry identity $\binom nk=\binom n{n-k}$.

### Circular permutations

### Circular permutations (rotations identified). $(n-1)!$ ways to seat $n$ people around a round table when only relative order matters.

1. Seat 6 people around a round table? - $(6-1)!=120$. **Answer:** 120 — exam trap: fix one person to remove rotational symmetry; do not use $6!$.
2. Necklace with 6 beads where flipping is allowed? - $(6-1)!/2=60$ for $n\ge3$ (bracelet convention: reflections identified). **Answer:** 60 — exam trap: reflections identified only if the problem says necklaces/bracelets; ordinary round-table seating keeps reflections distinct.

### Multinomial

### Multinomial coefficient. Arrange $n$ objects where $m_1$ are of type 1, ..., $m_k$ of type $k$, objects of the same type indistinguishable:

$$
\frac{n!}{m_1!m_2!\cdots m_k!},\qquad m_1+\cdots+m_k=n.
$$

1. Arrange the letters of “MISSISSIPPI” ($M=1,I=4,S=4,P=2$)? - $\frac{11!}{1!4!4!2!}=34650$. **Answer:** 34,650 — exam trap: divide by factorials of the repeated-letter counts, not just once.
2. Arrange “AAA”? - $\frac{3!}{3!}=1$. **Answer:** 1 — exam trap: all identical gives one arrangement.

### Functions and injections

### All functions. $m^n$ functions from an $n$-element domain to an $m$-element codomain: each domain element independently has $m$ output choices.

1. Functions $\{1,2,3\}\to\{a,b\}$? - $2^3=8$. **Answer:** 8 — exam trap: exponent is the domain size ($3$), not the codomain size ($2$); it is $2^3$, not $3^2$.
3. Functions $\{a,b\}\to\{1,2,3,4,5\}$? - $5^2=25$. **Answer:** 25.

### Injective functions. $\dfrac{m!}{(m-n)!}=P(m,n)$ injective functions from an $n$-element set to an $m$-element set ($m\ge n$); $0$ if $m<n$ (pigeonhole).

1. Injective functions $\{1,2,3\}\to\{a,b,c,d\}$? - $4\cdot3\cdot2=24$. **Answer:** 24 — exam trap: outputs must be distinct, so not $4^3$.
2. Injective functions $\{1,\dots,5\}\to\{a,b,c\}$? - $0$ since $5>3$. **Answer:** 0 — exam trap: pigeonhole principle makes this impossible.

### Subsets and powersets

### Powerset. An $n$-element set has $2^n$ subsets (including $\varnothing$ and itself).

1. Subsets of $\{a,b,c\}$? - $2^3=8$. **Answer:** 8.
2. Nonempty subsets? - $2^3-1=7$. **Answer:** 7 — exam trap: subtract $1$ only when the empty set is excluded by the problem.

### Balls in boxes

### Distinguishable balls, distinguishable boxes, no restrictions. $m^n$ distributions: each ball chooses a box.

1. Put 4 distinct toys into 3 distinct boxes? - $3^4=81$. **Answer:** 81 — exam trap: each ball independently chooses a box; it is $3^4$, not $4^3$.
2. One ball per box with $n$ balls and $m$ boxes ($m\ge n$)? - $P(m,n)$: assign distinct boxes to distinct balls. **Answer:** $P(m,n)$ — exam trap: this is the injective-function count.

### Identical balls into distinguishable boxes. Stars and bars: $\binom{n+m-1}{m-1}$ ways to distribute $n$ identical balls into $m$ distinct boxes; $\binom{n-1}{m-1}$ if every box must be nonempty.

1. 5 identical candies into 3 distinct children? - $\binom{5+3-1}{3-1}=\binom72=21$. **Answer:** 21.
2. 5 identical candies, each child gets at least one? - $\binom{5-1}{3-1}=\binom42=6$. **Answer:** 6 — exam trap: the nonempty version removes one ball per box first.

### Derangements

### Derangement. Permutations of $n$ objects with no fixed point:

$$
D_n=n!\sum_{k=0}^{n}\frac{(-1)^k}{k!}\approx\frac{n!}{e},\qquad D_1=0,\ D_2=1,\ D_3=2,\ D_4=9.
$$

1. $D_4$? - $24(1-1+1/2-1/6+1/24)=24(9/24)=9$. **Answer:** 9 — exam trap: list them or use the recurrence $D_n=(n-1)(D_{n-1}+D_{n-2})$.
2. $D_1$? - The single permutation of one object fixes it. **Answer:** 0 — exam trap: $D_1=0$, not $1$.

### Complement and “at most one”

### Complement rule. Count total selections and subtract forbidden ones; often simpler than adding allowed cases.

1. Committees of 3 from 7 with at least one math student (4 math, 3 other)? - Total $\binom73=35$ minus all-other $\binom33=1$ → $34$. **Answer:** 34 — exam trap: “at least one” is naturally handled by complement.
3. “At most one” math student: zero math or exactly one math? - $\binom33+\binom41\binom32=1+12=13$. **Answer:** 13 — exam trap: “at most one” = “zero or one”, two mutually exclusive cases added by the sum rule.


### More counting techniques
**Combinations with repetition.** $\displaystyle\binom{n+k-1}{k}$ ways to choose $k$ items from $n$ types with unlimited repetition (order irrelevant).

1. Choose 5 candies from 3 types with repetition? - $\binom{5+3-1}{5}=\binom75=21$. **Answer:** 21.
2. Is order relevant here? - No: combinations with repetition ignore order. **Answer:** No.

### Binary strings. There are $2^n$ binary strings of length $n$: each position is independently 0 or 1.

1. Binary strings of length 4? - $2^4=16$. **Answer:** 16.
2. Binary strings of length $n$ with exactly $k$ ones? - $\binom nk$ (choose the positions of the ones). **Answer:** $\binom nk$.

### Committee with distinct roles. Choose a president and a secretary from $n$ people: $n(n-1)$ (ordered, distinct people).

1. President and secretary from 6 people? - $6\cdot5=30$. **Answer:** 30.
2. Can the same person be both president and secretary? - No: distinct roles, distinct people. **Answer:** No — exam trap.

### Fixed-size subsets. $\binom nk$ subsets of size exactly $k$ from an $n$-element set.

1. 3-subsets of a 7-element set? - $\binom73=35$. **Answer:** 35.
2. 0-subsets? - $\binom n0=1$ (the empty set). **Answer:** 1 — exam trap: $\binom n0=1$.

### Committee with a chair. Choose a committee of $k$ from $n$ and a chair: $k\binom nk=n\binom{n-1}{k-1}$.

1. Committee of 3 from 5 with a chair? - $3\binom53=3\cdot10=30$. **Answer:** 30.
2. Equals choosing the chair first then $k-1$ others? - Yes: $n\binom{n-1}{k-1}$. **Answer:** Yes — committee-with-chair identity.

### Functions with a prescribed value. Fix $f(1)=a$ for $f:\{1,\dots,n\}\to\{1,\dots,m\}$: the remaining $n-1$ inputs are free, giving $m^{n-1}$ functions.

1. Functions $\{1,2,3\}\to\{a,b\}$ with $f(1)=a$? - $f(2),f(3)$ free: $2^2=4$. **Answer:** 4.
2. Is it $m^n$ still? - No: fixing one input removes a factor of $m$. **Answer:** No — exam trap.

### Subsets containing a given element. Subsets of an $n$-element set containing a fixed element: $2^{n-1}$ (the element is included, the other $n-1$ are free).

1. Subsets of $\{1,2,3,4\}$ containing 1? - $2^3=8$. **Answer:** 8.
2. Does this include the empty set? - No: the fixed element is always included. **Answer:** No.

### Round table with two people together. Seat $n$ people around a round table with two specified people adjacent: treat them as a block, giving $2(n-2)!$ (for $n\ge2$).

1. 5 people at a round table, A and B together? - $2(5-2)!=2\cdot6=12$. **Answer:** 12.
2. For $n=2$: $2(0)!=2$? - Around a 2-person table the two are always adjacent; count conventions vary. **Answer:** Convention-dependent — exam trap.

### Surjections with image of size exactly $k$. Choose the $k$ image values then count surjections onto them: $\binom{m}{k}\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$.

1. Functions $\{1,2,3\}\to\{a,b,c,d\}$ with image of size exactly 2? - $\binom42\cdot(2^3-2)=6\cdot6=36$. **Answer:** 36.
2. Image size exactly $m$ means onto: $\binom mm\cdot(\text{surjections})=$ surjections. **Answer:** Consistent with onto count.

### Permutations of $n$ distinct objects. $n!$ ways to order $n$ distinct objects in a row.

1. Order 4 distinct books? - $4!=24$. **Answer:** 24.
2. Order 0 books? - $0!=1$ (empty arrangement). **Answer:** 1 — exam trap: $0!=1$.

### One ball per box. Place $n$ distinct balls into $m$ distinct boxes, at most one per box ($m\ge n$): $P(m,n)=\frac{m!}{(m-n)!}$.

1. 3 distinct balls into 5 distinct boxes, one per box? - $P(5,3)=5\cdot4\cdot3=60$. **Answer:** 60 — exam trap: this is the injective-function count.
2. Possible if $n>m$? - No: pigeonhole forces a box with two balls. **Answer:** No.

## Formulas

| Formula | When to use |
|---|---|
| $N_1+N_2+\cdots+N_t$ | Sum rule for mutually exclusive alternatives (sumprincippet). |
| $n_1n_2\cdots n_m$ | Product rule for sequential independent choices (produktprincippet). |
| $P(n,k)=\dfrac{n!}{(n-k)!}$ | Ordered selection of $k$ distinct objects from $n$ (permutation). |
| $\binom nk=\dfrac{n!}{k!(n-k)!}$ | Unordered selection of $k$ objects from $n$ (combination). |
| $\binom nk=\binom n{n-k}$ | Symmetry: choosing to include equals choosing to exclude. |
| $(n-1)!$ | Circular arrangements; rotations identical, reflections distinct. |
| $(n-1)!/2\ (n\ge3)$ | Necklace/bracelet arrangements; reflections also identified. |
| $2^n$ | All subsets of an $n$-element set (including empty). |
| $2^n-1$ | All nonempty subsets; subtract only when empty set is excluded. |
| $m^n$ | Functions from an $n$-element domain to an $m$-element codomain; also distributions of $n$ distinct balls into $m$ distinct boxes. |
| $\dfrac{m!}{(m-n)!}=P(m,n)\ (m\ge n)$ | Injective functions from an $n$-element set into an $m$-element set. |
| $\dfrac{n!}{m_1!\cdots m_k!}$ | Multinomial arrangements with repeated indistinguishable objects. |
| $\binom{n+m-1}{m-1}$ | Identical balls into distinct boxes, empty boxes allowed (stars and bars). |
| $\binom{n-1}{m-1}$ | Identical balls into distinct boxes, every box nonempty. |
| $D_n=n!\sum_{k=0}^{n}\frac{(-1)^k}{k!}$ | Derangements: permutations with no fixed point. |
| $D_n=(n-1)(D_{n-1}+D_{n-2})$ | Derangement recurrence; $D_1=0,\ D_2=1$. |
| Total $-$ forbidden | Complement rule: count everything and subtract unwanted cases. |
| “at most one” = “zero or one” | Add the two mutually exclusive counts (zero case plus one case). |

## Worked example

**Problem.** A committee of three students is chosen from four mathematics students and three non-mathematics students. The committee must contain at least two mathematics students. How many committees are possible?

1. $18$
2. $22$
3. $12$
4. $35$

**Solution.**

First split according to whether exactly two or exactly three mathematics students are selected.

- Two mathematics students and one non-mathematics student:
  $$
  \binom42\binom31=6\cdot3=18.
  $$
- Three mathematics students and no non-mathematics students:
  $$
  \binom43\binom30=4\cdot1=4.
  $$

The two cases are disjoint, so the sum rule gives

$$
18+4=\boxed{22}.
$$

Fast elimination:

- Option 1 counts only the composition with exactly two mathematics students; it misses committees containing three.
- Option 3 counts committees with exactly one mathematics student, which the condition excludes.
- Option 4, $\binom73=35$, counts every committee and ignores the “at least two mathematics students” condition.

Therefore the correct choice is **option 2**.

**Permutation check.** If the three committee positions were labelled, the answer would instead be

$$
\binom42\binom31\,3!+\binom43\binom30\,3!
=18\cdot6+4\cdot6
=132.
$$

The word “committee” means that order does not matter, so divide the ordered count by $3!$.

## Calculator

```python
from discrete_tools import get_r_combinations, get_r_permutations

math_students = "ABCD"
other_students = "EFG"

case_2_math = len(get_r_combinations(math_students, 2)) * len(
    get_r_combinations(other_students, 1)
)
case_3_math = len(get_r_combinations(math_students, 3)) * len(
    get_r_combinations(other_students, 0)
)
print(case_2_math + case_3_math)  # 22

print(len(get_r_permutations("ABCDE", 3)))  # 60 = P(5,3)
```

## Common exam traps

- Using $\binom nk$ when order matters. “President and vice-president” is a permutation; “choose a committee” is a combination.
- Using $P(n,k)$ when order does not matter. The extra $k!$ counts each chosen group repeatedly.
- Applying the product rule when the alternatives are “either/or”; mutually exclusive alternatives require the sum rule.
- Forgetting that the number of choices in a later step may depend on an earlier choice. Split into cases instead of multiplying.
- Counting only $\binom42\binom31$ for “at least two mathematics students.” The all-mathematics case must also be counted.
- Dividing by the wrong symmetry factor. Divide by $k!$ for an unordered group of $k$ distinct selected objects, not by every factorial in the problem.
- Treating rotations as different in a circular seating problem. Fix one object to remove rotations.
- Assuming “or” is exclusive. In counting, “or” normally includes objects satisfying both conditions; “mutually exclusive” is what the sum rule needs.
- Forgetting the zero or one special case. For example, “at most one” means zero or one, and both cases must be added.
- Computing $2^n-1$ when the empty subset is allowed. $2^n$ includes it; subtract $1$ only when the problem excludes the empty choice.
- Confusing $m^n$ with $n^m$: the exponent is the number of independent choosers (usually the domain/balls), not the number of options.
- Treating $\binom nk$ as nonzero when $k>n$; by convention $\binom nk=0$ outside $0\le k\le n$.
- Confusing distinguishable and identical balls: distinct balls into distinct boxes give $m^n$, while identical balls use stars and bars, $\binom{n+m-1}{m-1}$.
- Forgetting $0!=1$: the empty product and the single empty arrangement both count as $1$.
- Applying stars and bars $\binom{n+m-1}{m-1}$ when boxes must be nonempty; then use $\binom{n-1}{m-1}$ after placing one ball per box.

## Worked examples

**Example 2 — circular seating.** Six people are to be seated around a round table; rotations count as the same seating. How many seatings?

**Statement.** Count circular arrangements of 6 distinct people.

**Method.** Fix one person's seat to kill rotational symmetry; arrange the other 5 relative to them: $(6-1)!$.

**Steps.**

1. Linear arrangements would be $6!=720$.
2. Each circular seating corresponds to $6$ rotations, so divide: $720/6=120=(6-1)!$.
3. Reflections (clockwise vs counterclockwise) remain distinct unless the problem says “necklace”.

**Answer.** $120$ — exam trap: do not answer $6!$; rotations identified means $(n-1)!$.

**Example 3 — derangements.** Four students each left a notebook; they redistribute them randomly so nobody gets their own notebook. How many ways?

**Statement.** Count derangements $D_4$.

**Method.** Use $D_n=n!\sum_{k=0}^{n}(-1)^k/k!$ or the recurrence $D_n=(n-1)(D_{n-1}+D_{n-2})$ with $D_1=0,D_2=1$.

**Steps.**

1. $D_3=2(D_2+D_1)=2(1+0)=2$.
2. $D_4=3(D_3+D_2)=3(2+1)=9$.
3. Direct check via formula: $24(1-1+1/2-1/6+1/24)=24(9/24)=9$. ✓

**Answer.** $9$ — exam trap: $D_1=0$ (the only one-object permutation fixes its object), and the count is not $(n-1)!$.

**Example 4 — stars and bars.** Five identical candies are distributed among three distinct children; a child may receive zero. How many distributions?

**Statement.** Count solutions to $x_1+x_2+x_3=5$ in nonnegative integers.

**Method.** Stars and bars: $\binom{n+m-1}{m-1}$ with $n=5$ balls, $m=3$ boxes.

**Steps.**

1. $\binom{5+3-1}{3-1}=\binom72=21$.
2. Check by listing the partitions of 5 into 3 parts: $(5,0,0)$ 3 ways, $(4,1,0)$ 6 ways, $(3,2,0)$ 6 ways, $(3,1,1)$ 3 ways, $(2,2,1)$ 3 ways; total $3+6+6+3+3=21$. ✓

**Answer.** $21$ — exam trap: identical balls, distinct boxes; do not use $3^5$ (that treats candies as distinct).

**Example 5 — at most one.** A committee of 3 is chosen from 4 math and 3 other students, with at most one math student. How many committees?

**Statement.** Count committees with zero math students or exactly one math student.

**Method.** Two mutually exclusive cases, added by the sum rule.

**Steps.**

1. Zero math students: choose all 3 from the 3 others: $\binom33=1$.
2. Exactly one math student: $\binom41\binom32=4\cdot3=12$.
3. Sum: $1+12=13$.

**Answer.** $13$ — exam trap: “at most one” is not just “exactly one”; add the zero case.

**Example 6 — complement: at least one.** A committee of 3 from 4 math and 3 other students, with at least one math student. How many?

**Statement.** Count committees containing at least one math student.

**Method.** Total committees minus committees with no math student.

**Steps.**

1. Total: $\binom73=35$.
2. No math student: all 3 from the 3 others: $\binom33=1$.
3. Complement: $35-1=34$.

**Answer.** $34$ — exam trap: “at least one” is handled by total minus “none”, not by adding one-math cases directly.

## Related

- Cheatsheet: `../cheatsheets/counting.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e24.md`
- Guides: `../guides/partitions-in-combinatorics.md`, `../guides/odd-even-subsets.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Counting | tælling | The enumeration of finite sets; $|S|$ denotes the number of elements in a finite set $S$. |
| Sum rule | sumreglen | If disjoint sets $A_1,\dots,A_t$ have sizes $N_1,\dots,N_t$, then $|A_1\cup\cdots\cup A_t|=N_1+\cdots+N_t$. |
| Product rule | produktreglen | For independent choices with $n_1,\dots,n_m$ options, total outcomes $=n_1\cdots n_m$; equivalently $|A_1\times\cdots\times A_m|=\prod_i|A_i|$. |
| Combination | kombination | An unordered choice of $k$ objects from $n$: $\binom nk=\frac{n!}{k!(n-k)!}$, defined as $0$ when $k<0$ or $k>n$. |
| Permutation | permutation | An ordered arrangement of objects; $n!$ orders $n$ distinct objects, and $P(n,k)=\frac{n!}{(n-k)!}$ orders $k$ of $n$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Sum rule | $|A\cup B|=|A|+|B|$ for disjoint finite sets $A,B$. | Counting a total by splitting into mutually exclusive cases. |
| Product rule | $|A\times B|=|A|\cdot|B|$ for finite sets $A,B$. | Counting outcomes of sequential independent choices. |
| Inclusion-exclusion (two sets) | $|A\cup B|=|A|+|B|-|A\cap B|$. | Counting a union when the sets overlap. |
| Stars and bars | $\binom{n+m-1}{m-1}$ nonnegative solutions to $x_1+\cdots+x_m=n$. | Distributing $n$ identical items into $m$ distinct bins. |
| Binomial theorem | $(x+y)^n=\sum_{k=0}^{n}\binom nk x^{n-k}y^k$. | Expanding powers and reading off coefficients. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Complement: count “at least one” as total minus none. | Committees of 3 from 7 students with at least one math student (4 math, 3 other): $\binom73-\binom33=35-1=34$. |
| Committee with a chair: $k\binom nk=n\binom{n-1}{k-1}$. | Choose 3 from 8 and a chair: $3\binom83=3\cdot56=168$, or $8\binom72=8\cdot21=168$. |
| Round table adjacency block: treat adjacent pair as one block. | Seat 6 people at a round table with two specified adjacent: $2(6-2)!=2\cdot24=48$. |
| Surjections via inclusion-exclusion: $\sum_{j=0}^{m}(-1)^j\binom mj(m-j)^n$. | Onto functions from 4 elements to 3: $3^4-\binom31 2^4+\binom32 1^4=81-48+3=36$. |
| Absorption: $\binom nk=\frac nk\binom{n-1}{k-1}$ for $k\ge1$. | $\binom{10}{3}=\frac{10}{3}\binom92=\frac{10}{3}\cdot36=120$. |

## Quick self-check

**Q1.** How many functions are there from a 3-element set to a 5-element set?

**Answer.** Each of 3 inputs has 5 choices: $5^3=125$.

**Q2.** How many 4-person committees from 10 people include a specific person?

**Answer.** Fix that person, choose 3 of the remaining 9: $\binom93=84$.

**Q3.** How many derangements of 4 objects are there?

**Answer.** $D_4=9$ (shown in Example 3 above).

**Q4.** How many ways to distribute 7 identical candies among 4 distinct children if each child gets at least one?

**Answer.** Place one candy per child first, then distribute 3 identical among 4: $\binom{3+4-1}{4-1}=\binom63=20$.

**Q5.** Expand $(x+y)^4$ and give the coefficient of $x^2y^2$.

**Answer.** $(x+y)^4=x^4+4x^3y+6x^2y^2+4xy^3+y^4$; the coefficient is $\binom42=6$.
