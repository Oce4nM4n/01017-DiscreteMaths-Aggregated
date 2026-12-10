# Pigeonhole Principle (Hulprincippet)

## Key facts

- The pigeonhole principle (hulprincippet) says that if $N>k$ objects are placed in $k$ boxes (hul), then some box contains at least two objects.
- The generalized pigeonhole principle (det generaliserede hulprincip) says that some box contains at least $\lceil N/k\rceil$ objects.
- To guarantee at least $r$ objects in one of $k$ boxes, the minimum is $N=k(r-1)+1$.
- The minimum is sharp: with only $k(r-1)$ objects, put $r-1$ in every box and no box has $r$.
- With unequal target counts $n_1,\ldots,n_t$, the sharp threshold is $\sum_{i=1}^t(n_i-1)+1$ to guarantee box $i$ contains at least $n_i$.
- A function whose domain has more elements than its codomain cannot be injective (en-til-en). Put each domain element in the box named by its output.
- Guaranteed repeats (gentagne værdier) are pigeonhole questions: identify the possible categories, then count how many objects are needed to force one category to repeat.
- For a pair summing to a target $T$, partition the available distinct values into complementary pairs $\{x,T-x\}$ and unpaired values.
- If there are $p$ complementary pairs and $u$ unpaired values, then $p+u$ selections can avoid a target-sum pair; one more selection guarantees a pair.
- The pair-sum form assumes selection **without replacement** from distinct available values. In particular, the midpoint $T/2$ is not a pair with itself unless two copies are available.
- The infinite pigeonhole principle: infinitely many objects into finitely many boxes means some box contains infinitely many objects.

## Formulae & identities

### Simple principle

### Simple pigeonhole. $N>k$ objects into $k$ boxes $\Rightarrow$ some box contains at least $2$ objects.

1. $11$ integers, residue classes mod $10$ as boxes? - $11>10$: two share a remainder mod $10$. **Answer:** Yes — exam trap: count objects vs boxes carefully ($11>10$).
3. $10$ objects into $10$ boxes: repeat forced? - No: one per box is possible. **Answer:** No — exam trap: need strictly $N>k$; equality allows a repeat-free placement.

### Generalized principle

### Generalized pigeonhole. $N$ objects into $k$ boxes $\Rightarrow$ some box contains at least $\lceil N/k\rceil$ objects.

1. $26$ students, $5$ grades: some grade has at least $\lceil26/5\rceil=6$ students. **Answer:** 6 — exam trap: use the ceiling, not the floor ($\lfloor26/5\rfloor=5$ would be wrong).
3. $25$ students, $5$ grades: $\lceil25/5\rceil=5$. **Answer:** 5 — and sharp: five per grade achieves it.

### Thresholds and sharpness

### Exact minimum. To force at least $r$ in one of $k$ boxes: $N_{\min}=k(r-1)+1$; sharpness: $k(r-1)$ objects with $r-1$ per box avoids it.

1. Force $6$ equal grades among $5$ grades? - $5(6-1)+1=26$. **Answer:** 26 — exam trap: show sharpness by the $25$-student counterexample (five per grade).
3. Force $3$ objects in one of $4$ boxes? - $4(2)+1=9$. **Answer:** 9 — exam trap: $8$ objects with $2$ per box avoids it, so $8$ is not enough.

### Equivalence. $\lceil N/k\rceil\ge r\iff N>k(r-1)$.

1. Smallest $N$ with $\lceil N/5\rceil\ge6$? - $N>25$, so $N=26$. **Answer:** 26 — exam trap: solve the inequality, don't just plug.
3. $\lceil 9/4\rceil\ge3$? - $\lceil2.25\rceil=3$ ✓; check $9>4(2)=8$ ✓. **Answer:** Yes.

### Unequal targets

### Unequal target counts. To guarantee box $i$ has at least $n_i$ objects for some $i$: $N_{\min}=\sum_{i=1}^{t}(n_i-1)+1$; avoid by putting $n_i-1$ in each box $i$.

1. Guarantee 3 red or 4 blue items? - $(3-1)+(4-1)+1=2+3+1=6$. **Answer:** 6 — exam trap: $5$ items (2 red, 3 blue) avoid both targets.
3. Guarantee 2 of one kind among 3 kinds with targets $(2,2,2)$? - $1+1+1+1=4$. **Answer:** 4 — the ordinary principle as a special case.

### Functions (not injective)

### Function corollary. $|X|>|Y|$ ⇒ every $f:X\to Y$ maps two distinct inputs to the same output (not injective): boxes are outputs.

1. $f:\{1,\dots,6\}\to\{1,\dots,5\}$ injective? - No: $6>5$, two inputs share an output. **Answer:** No — exam trap: this proves not-injective; it says nothing about surjectivity.
3. $f:\{1,\dots,5\}\to\{1,\dots,6\}$ injective possible? - Yes possible (not forced either way). **Answer:** Possible — exam trap: the corollary only forces non-injectivity when the domain is larger.

### Guaranteed repeats

### Repeats via categories. Identify categories (boxes), count the maximum safe selection (at most the threshold per category), add one.

1. Socks in 4 colours: how many to guarantee a matching pair? - $4+1=5$ (one of each colour safe, fifth matches). **Answer:** 5 — exam trap: categories are colours, not individual socks.
3. Birthdays among 367 people: shared birthday? - $367>366$ possible birthdays (including Feb 29): yes, a shared birthday. **Answer:** Yes — exam trap: use 366 boxes, not 365.

### Pair sums

### Pair-sum threshold. With $p$ complementary pairs $\{x,T-x\}$ and $u$ unpaired values (selection without replacement): $p+u+1$ selections guarantee a pair summing to $T$.

1. $\{1,\dots,9\}$, target $10$: $p=4,u=1$: threshold $6$. **Answer:** 6 — exam trap: $5$ can avoid it ($1,2,3,4,5$), so $5$ is only a lower bound.
3. Target $10$ from $\{1,\dots,10\}$? - Pairs $\{1,9\},\dots,\{4,6\}$, unpaired $\{5,10\}$ ($10$ pairs with $0$, not available): $p=4,u=2$, threshold $7$. **Answer:** 7 — exam trap: recount unpaired values for the actual available set.
3. Midpoint trap: target $10$ from $\{1,\dots,9\}$: is $\{5,5\}$ a pair? - Only one $5$ available, no replacement: no. **Answer:** No — exam trap: $T/2$ pairs with itself only if two copies exist.

### Infinite principle

### Infinite pigeonhole. Infinitely many objects into finitely many boxes ⇒ some box contains infinitely many objects.

1. Infinitely many integers, parity classes (even/odd): one class infinite? - Yes. **Answer:** Yes — exam trap: “infinitely many” is stronger than “at least two.”
3. Infinite subset of $\mathbb N$ has an infinite subset all of the same parity. - Yes: apply infinite pigeonhole to parity classes. **Answer:** Yes — a first Ramsey-flavoured consequence.


### More pigeonhole applications
**Pigeonhole on subsets.** Any set of $n+1$ integers from $\{1,\dots,2n\}$ contains two where one divides the other: write each as $2^k\cdot m$ with $m$ odd; $n$ odd parts, $n+1$ numbers share an odd part.

1. From $\{1,\dots,10\}$ ($n=5$), any 6 numbers contain a divisor pair? - Yes: 5 odd parts, 6 numbers. **Answer:** Yes — exam trap: classic application.
2. Does it guarantee consecutive numbers? - No: the guarantee is divisibility, not consecutiveness. **Answer:** No.

### Ramsey-flavoured: six people. Among 6 people, there are either 3 mutual acquaintances or 3 mutual strangers: pick one person; among the other 5, 3 are in the same relation (acquaintance/stranger) to them.

1. Among 6 people, 3 mutual acquaintances or 3 mutual strangers? - Yes: Ramsey number $R(3,3)=6$. **Answer:** Yes — exam trap: this is $R(3,3)\le6$.
2. Does it guarantee 4 mutual acquaintances? - No: $R(4,4)$ is larger. **Answer:** No.

### Infinite pigeonhole on colourings. If $\mathbb N$ is partitioned into finitely many colour classes, at least one class is infinite.

1. $\mathbb N$ coloured with 3 colours: some colour used infinitely often? - Yes. **Answer:** Yes.
2. Does every colour have to be infinite? - No: only at least one. **Answer:** No.

### Guaranteed duplicates in a sequence. $n+1$ objects drawn from $n$ types guarantee a repeated type.

1. Draw 11 socks from 10 colours: a matching colour pair guaranteed? - Yes: $11>10$. **Answer:** Yes.
2. 10 socks from 10 colours guarantee a pair? - No: one of each is possible. **Answer:** No — equality is not enough.

### Subset-sum pigeonhole. Any $n$ integers have a nonempty subset whose sum is divisible by $n$: consider prefix sums $s_1,\dots,s_n$; either one is $0\bmod n$ or two agree mod $n$, giving a consecutive-block sum $0\bmod n$.

1. Any 5 integers have a nonempty subset summing to a multiple of 5? - Yes: prefix sums argument. **Answer:** Yes.
2. Does the subset have to be consecutive in the original order? - The proof gives a consecutive block of prefix sums, i.e. a subset of the form $\{a_{i+1},\dots,a_j\}$. **Answer:** It gives a consecutive block.

### Pigeonhole and functions to a smaller codomain. $|X|>|Y|$ forces $f:X\to Y$ non-injective (already main section; distinct entry: the box is the output value).

1. Already main section. **Answer:** Non-injective.
2. It says nothing about surjectivity. **Answer:** Undecided.

### Birthday paradox scale. With 367 people, a shared birthday is guaranteed (366 boxes incl. Feb 29); with 23 people, a shared birthday is likely (>50%) but not guaranteed.

1. 367 people guarantee a shared birthday? - Yes: $367>366$. **Answer:** Yes — guaranteed.
2. 23 people guarantee a shared birthday? - No: likely but not certain. **Answer:** No — probabilistic, not guaranteed.

### Pair-sum sharpness. The threshold $p+u+1$ for a pair summing to $T$ is sharp: choose one from each complementary pair plus all unpaired values ($p+u$ selections) with no pair.

1. Sharpness example for target 10 from $\{1,\dots,9\}$: choose $\{1,2,3,4,5\}$ (5 selections) with no pair summing to 10. **Answer:** 5 selections avoid it; 6 guarantees.
2. Is $p+u$ selections ever enough to guarantee? - No: $p+u$ can avoid; need $p+u+1$. **Answer:** $p+u+1$.


### Divisor pairs in $\{1,\dots,2n\}$. Any $n+1$ integers from $\{1,\dots,2n\}$ contain two where one divides the other: write $x=2^k m$ with $m$ odd; there are only $n$ odd parts, so two numbers share one.

1. From $\{1,\dots,10\}$ ($n=5$), any 6 numbers contain a divisor pair? - Yes: 5 odd parts, 6 numbers. **Answer:** Yes — exam trap: classic sharp application.
2. Does it guarantee consecutive numbers? - No: the guarantee is divisibility, not consecutiveness. **Answer:** No.

### Ramsey $R(3,3)\le6$. Among 6 people, either 3 mutual acquaintances or 3 mutual strangers: fix one person; among the other 5, at least 3 stand in the same relation (acquaintance or stranger) to them.

1. Among 6 people, must there be 3 mutual acquaintances or 3 mutual strangers? - Yes: $R(3,3)=6$. **Answer:** Yes — exam trap: this is the Ramsey bound.
2. Must there be 4 mutual acquaintances? - No: $R(4,4)$ is larger. **Answer:** No.

### Infinite pigeonhole on colourings. If $\mathbb N$ is split into finitely many colour classes, at least one class is infinite.

1. $\mathbb N$ coloured with 4 colours: some colour used infinitely often? - Yes: finitely many classes over an infinite set. **Answer:** Yes.
2. Must every colour be infinite? - No: at least one is; others may be finite. **Answer:** No — exam trap: only one class is guaranteed infinite.

### Guaranteed repeats from more objects than types. $n+1$ objects drawn from $n$ types force a repeated type.

1. Draw 11 socks from 10 colours: a repeated colour guaranteed? - Yes: $11>10$. **Answer:** Yes.
2. Draw exactly 10 socks from 10 colours: a repeat guaranteed? - No: one of each colour is possible. **Answer:** No — equality is not enough.

### Subset sum divisible by $n$. Any $n$ integers have a nonempty subset summing to $0\bmod n$: consider prefix sums $s_1,\dots,s_n$; either one is $0\bmod n$ or two agree, giving a block summing to $0\bmod n$.

1. Any 5 integers have a nonempty subset summing to a multiple of 5? - Yes: prefix-sum argument. **Answer:** Yes.
2. Is the subset forced to be consecutive in original order? - It is a block $\{a_{i+1},\dots,a_j\}$ of consecutive terms. **Answer:** It gives a consecutive block.

### Birthdays: guaranteed vs likely. With 367 people a shared birthday is guaranteed ($367>366$ including Feb 29); with 23 people a shared birthday is likely ($>50\%$) but not guaranteed.

1. 367 people guarantee a shared birthday? - Yes: more people than days. **Answer:** Yes — guaranteed.
2. 23 people guarantee a shared birthday? - No: likely but not certain. **Answer:** No — probabilistic, not guaranteed.

### Sharpness of the pair-sum threshold. For target $T$ from $\{1,\dots,m\}$, the threshold $p+u+1$ is sharp: selecting one from each complementary pair plus all unpaired values ($p+u$ numbers) avoids any pair summing to $T$.

1. Target 10 from $\{1,\dots,9\}$: choose 5 numbers with no pair summing to 10? - $\{1,2,3,4,5\}$ works (no two sum to 10). **Answer:** 5 selections avoid it.
2. Is $p+u$ selections ever enough to force a pair? - No: $p+u$ can avoid; need $p+u+1$. **Answer:** Need $p+u+1$ — exam trap: off by one.


### Pigeonhole on functions to a smaller codomain. $\lvert X\rvert>\lvert Y\rvert$ forces any $f:X\to Y$ non-injective: more inputs than outputs means two inputs share an output value; $\lvert X\rvert$ inputs, $\lvert Y\rvert$ outputs.

1. $f:\{1,\dots,8\}\to\{1,\dots,5\}$ injective? - No: $8>5$ forces a collision. **Answer:** No — exam trap: direct pigeonhole.
2. Does $|X|>|Y|$ say anything about surjectivity? - No: it forces non-injectivity, not surjectivity. **Answer:** No.

## Formulas

| Formula | When to use |
|---|---|
| $N>k\implies$ some box has at least $2$ objects | Simple principle for a guaranteed repeat. |
| $\lceil N/k\rceil$ | Generalized: some box has at least this many objects. |
| $N_{\min}=k(r-1)+1$ | Minimum objects to force $r$ in one of $k$ boxes. |
| Sharpness: $k(r-1)$ objects with $r-1$ per box avoids the property | Show a claimed minimum is not lowerable. |
| $N_{\min}=\sum_{i=1}^t(n_i-1)+1$ | Unequal targets $n_i$ per box. |
| $\lceil N/k\rceil\ge r\iff N>k(r-1)$ | Convert generalized bound to an exact minimum question. |
| $\lvert X\rvert>\lvert Y\rvert\Rightarrow f:X\to Y$ not injective | Function corollary: boxes are outputs. |
| $p+u+1$ | Pair-sum guarantee with $p$ complementary pairs and $u$ unpaired values (without replacement). |
| Infinite objects into finitely many boxes ⇒ some box infinite | Infinite pigeonhole principle. |

## Worked example

**Example 1 — a pair with a prescribed sum.** Numbers are selected without replacement from

$$
S=\{1,2,3,4,5,6,7,8,9\}.
$$

What is the smallest number of selections that guarantees two selected numbers sum to $10$?

**Solution.**

First pair each number with its complement relative to $10$:

$$
\{1,9\},\quad\{2,8\},\quad\{3,7\},\quad\{4,6\}.
$$

The value $5$ is unpaired because a second $5$ is not available. There are therefore

$$
p=4\quad\text{complementary pairs},\qquad u=1\quad\text{unpaired value}.
$$

It is possible to choose $5$ numbers without obtaining a pair summing to $10$, for example

$$
1,2,3,4,5.
$$

Thus $5$ selections are not enough. On the other hand, after $6$ distinct numbers are chosen, the five “boxes” consisting of the four complementary pairs and the singleton $\{5\}$ contain more objects than boxes. The singleton cannot contain two selected numbers, so one complementary pair must contain both of its members. That pair sums to $10$.

Therefore the minimum is

$$
\boxed{p+u+1=4+1+1=6}.
$$

Fast elimination:

- $5$ is only a safe lower bound, not a guarantee.
- $9$ comes from applying $N>k$ to nine values and five boxes, but the five boxes are not equally sized and singleton $5$ changes the threshold.
- $10$ would count the midpoint twice.

**Example 2 — guaranteed equal grades.** A class has students receiving one of five possible grades. What is the smallest class size that guarantees at least six students with the same grade?

**Solution.**

There are $k=5$ grade categories, and we want $r=6$ students in one category. The minimum is

$$
k(r-1)+1=5\cdot5+1=\boxed{26}.
$$

This is sharp: with $25$ students, put five students in each grade category. No grade then occurs six times, so $26$ cannot be reduced.

As a quick consistency check,

$$
\left\lceil\frac{26}{5}\right\rceil=6.
$$

**Example 3 — remainders.** Eleven integers are given. Which conclusion is guaranteed?

1. Two of them are equal.
2. Two have the same remainder modulo $10$.
3. Their sum is divisible by $11$.
4. Two sum to $21$.

**Solution.**

There are $11$ integers (objects) and only $10$ residue classes modulo $10$ (the boxes $0,1,\ldots,9$). Since $11>10$, two integers land in the same class. They are congruent modulo $10$, so **option 2** is guaranteed.

The other options are not forced: $\{0,1,\ldots,9,11\}$ has distinct values, sum $65\not\equiv0\pmod{11}$, and no pair sums to $21$.

## Calculator

```python
from discrete_tools import (
    minimum_selections_for_sum,
    subset_count_size,
    subset_parity_counts_1_to_n,
)

numbers = list(range(1, 10))
answer = minimum_selections_for_sum(numbers, target_sum=10)
print(answer)  # 6

# General repeated-grade threshold: k categories, r equal grades.
k = 5
r = 6
print(k * (r - 1) + 1)  # 26

# How many 2-subsets does an 11-element set have?
print(subset_count_size(11, 2))  # 55

# Of the 2^6 subsets of {1,...,6}, exactly half have odd sum.
print(subset_parity_counts_1_to_n(6)["odd_odd"])  # 32
```

## Common exam traps

- Using $N\ge k$ instead of $N>k$ for the simple principle. Equal numbers can be distributed one per box.
- Applying the generalized bound as $\lfloor N/k\rfloor$ instead of $\lceil N/k\rceil$.
- Using $k(r-1)+1$ when the question only asks for two equal objects. Then $r=2$, giving $k+1$.
- Claiming a larger number is the minimum without showing that the smaller number can avoid the desired event. Minimality needs a sharpness example.
- Dividing the number of objects by the number of categories without taking the ceiling.
- Forgetting that the function corollary proves **not injective**, not “not surjective.”
- Treating every pigeonhole problem as $N>k$. First identify what the boxes are.
- In a pair-sum problem, overlooking unpaired values such as the midpoint $T/2$.
- Counting both members of a complementary pair in the safe worst case. A safe choice contains at most one member from each pair.
- Applying the pair-sum formula when replacement is allowed or when the same value can be chosen twice. State the selection assumptions.
- Saying a pair is guaranteed when no complementary pair exists in the available set.
- Counting grades or categories incorrectly, for example using six boxes when only five grade values are possible.
- Confusing “at least $r$” with “exactly $r$.” Pigeonhole guarantees a lower bound, not an exact multiplicity.

## Worked examples

**Example 4 — socks.** A drawer has socks of 4 colours. How many socks must be drawn (without looking) to guarantee a matching pair?

**Statement.** Guarantee two socks of the same colour.

**Method.** Boxes = colours; worst case one of each colour: $4$ safe; the 5th matches one.

**Steps.**

1. With $4$ socks, one of each colour is possible — no pair.
2. With $5$ socks and $4$ colours, some colour repeats ($5>4$).
3. Answer $5=4+1$.

**Answer.** $5$ — exam trap: $4$ is the largest *unsafe* number; the guarantee needs one more.

**Example 5 — birthdays.** 367 people: guaranteed shared birthday?

**Statement.** Boxes = possible birthdays (366 including Feb 29); objects = people.

**Method.** $367>366$ ⇒ two share a birthday.

**Steps.**

1. $366$ possible birthdays.
2. $367>366$: pigeonhole applies.
3. Answer: yes.

**Answer.** Yes — exam trap: use 366 boxes (leap years), not 365.

**Example 6 — function non-injectivity.** $f:\{1,\dots,8\}\to\{1,\dots,5\}$. Must two inputs share an output?

**Statement.** Boxes = 5 outputs; objects = 8 inputs.

**Method.** $8>5$ ⇒ not injective.

**Steps.**

1. Each input $x$ goes into box $f(x)$.
2. $8$ objects, $5$ boxes ⇒ some box has $\lceil8/5\rceil=2$ inputs.
3. Those two inputs have the same output.

**Answer.** Yes — exam trap: this proves non-injectivity; surjectivity is undecided.

**Example 7 — unequal targets.** Guarantee at least 3 red balls or at least 4 blue balls drawn from a large supply.

**Statement.** Boxes = colours with targets $(3,4)$.

**Method.** $(3-1)+(4-1)+1=6$; sharpness: 2 red + 3 blue = 5 avoids both.

**Steps.**

1. Safe maximum avoiding both: $2$ red and $3$ blue = $5$.
2. The 6th ball makes one colour reach its target.
3. Answer: 6.

**Answer.** $6$ — exam trap: the sharpness example with 5 balls is required to prove minimality.

**Example 8 — infinite pigeonhole.** An infinite set of integers: infinitely many even or infinitely many odd?

**Statement.** Boxes = parity classes; objects = infinitely many integers.

**Method.** Infinite pigeonhole: one class is infinite.

**Steps.**

1. Two boxes, infinitely many objects.
3. At least one box contains infinitely many objects — indeed here exactly one of the two classes must be infinite (both could be, e.g. all of $\mathbb N$).

**Answer.** At least one parity class is infinite — exam trap: “infinitely many”, not merely “at least two”; this is a first Ramsey-flavoured consequence.

## Related

- Cheatsheet: `../cheatsheets/pigeonhole.md`
- Exams: `../exams/e21.md`, `../exams/e24.md`
- Guides: `../guides/pigeonhole-applications.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Pigeonhole principle | duveprincip | $N$ objects into $k$ boxes with $N>k$ forces some box to hold at least $\lceil N/k\rceil$ objects. |
| Generalized pigeonhole | generaliseret duveprincip | $N$ objects into $k$ boxes force some box to hold at least $\lceil N/k\rceil$ objects; equivalently $N>k(r-1)$ forces at least $r$ in some box. |
| Box / category | kasse / kategori | The container into which objects are placed; choosing the right boxes is the whole art of the principle. |
| Sharpness | skarphed | A bound is sharp if an example with one fewer object avoids the property, proving the threshold cannot be lowered. |
| Infinite pigeonhole | uendelig duveprincip | Infinitely many objects into finitely many boxes force at least one box to be infinite. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Simple pigeonhole | $N>k$ objects into $k$ boxes $\Rightarrow$ some box holds $\ge2$ objects. | Proving a repeat or collision must exist. |
| Generalized pigeonhole | $N$ objects into $k$ boxes $\Rightarrow$ some box holds $\ge\lceil N/k\rceil$ objects. | When you need a specific minimum load $r$: use $N>k(r-1)$. |
| Function corollary | $|X|>|Y|\Rightarrow f:X\to Y$ is not injective. | Proving two inputs share an output / duplicate outputs. |
| Infinite pigeonhole | Infinitely many objects into finitely many boxes $\Rightarrow$ some box infinite. | Infinite combinatorics and colourings of $\mathbb N$. |
| Subset sum mod $n$ | Any $n$ integers have a nonempty subset summing to $0\bmod n$. | Divisibility / subset-sum pigeonhole via prefix sums. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Choose boxes by residue/classes. | Among 5 integers, two have a difference divisible by 4: 4 residue classes mod 4, 5 numbers $\Rightarrow$ two share a class. |
| Pair-sum box construction. | From $\{1,\dots,10\}$ how many numbers to force a pair summing to 11? Pairs $\{1,10\},\dots,\{5,6\}$: 5 boxes, so $6$ numbers force a pair. |
| Divisor via odd part. | Any $n+1$ numbers from $\{1,\dots,2n\}$ contain a divisor pair: write $x=2^k m$, $m$ odd; only $n$ odd parts $m$. |
| Ramsey $R(3,3)\le6$. | Among 6 people, either 3 mutual acquaintances or 3 mutual strangers: fix person $P$; among 5 others, at least 3 stand in the same relation to $P$. |
| Birthday guarantee. | 367 people guarantee a shared birthday (366 boxes incl. Feb 29); 23 make it likely but not guaranteed. |

## Quick self-check

**Q1.** Draw 5 socks from a drawer with 3 colours; what does pigeonhole guarantee?

**Answer.** At least $\lceil 5/3\rceil=2$ socks of the same colour.

**Q2.** How many integers from $\{1,\dots,20\}$ guarantee two whose difference is divisible by 7?

**Answer.** 7 residue classes mod 7; 8 integers force two in the same class $\Rightarrow$ answer 8.

**Q3.** Show any function from a 6-element set to a 4-element set is non-injective.

**Answer.** $6>4$ inputs than outputs, so by the function corollary two inputs share an output.

**Q4.** Boxes = parity classes; infinitely many integers distributed. What follows?

**Answer.** At least one parity class (even or odd) is infinite (infinite pigeonhole).

**Q5.** Minimum balls to draw from red/blue to guarantee 4 of one colour?

**Answer.** Worst case 3 red + 3 blue = 6 without 4 of either; the 7th forces 4 of one colour: answer 7.
