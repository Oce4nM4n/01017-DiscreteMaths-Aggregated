# Combinatorics Formula & Procedure Catalog

**Course:** 01017 Discrete Mathematics (DTU)  
**Family:** combinatorics — counting, binomial theorem, inclusion–exclusion, pigeonhole principle  
**Source material:** `content/topics/{counting,binomial-theorem,inclusion-exclusion,pigeonhole}.md`, `content/cheatsheets/{counting,binomial-theorem,inclusion-exclusion,pigeonhole}.md`, `content/guides/{circular-seating,inclusion-exclusion-applications,partitions-in-combinatorics,restricted-permutations,odd-even-subsets}.md`, `content/exams/{e16,e19,e20,e21,e23,e24,e25,sample2011}.json`, `content/workthroughs/*.md`  
**Output file:** `docs/formula-analysis/agent5-combinatorics-formula-catalog.md`

---

## How to read this catalog

For every formula you will find:

1. **Name & mathematical statement** — the exact formula, with every symbol defined in words.
2. **Conditions / assumptions** — when the formula applies and when it does not.
3. **All case variants & permutations** — an exhaustive enumeration (e.g. for circular derangements: person on left same, both neighbors same, both neighbors same but left/right does not matter).
4. **Step-by-step derivation** — simple enough that a student can re-derive it in the exam.
5. **When to use / recognition keywords** — what wording in an exam question signals this formula.
6. **Example exam questions (IDs)** — real past-exam questions where the formula applies.
7. **Common mistakes / traps** — the errors students actually make on this exam.

The four topics are presented in this order: **Counting**, **Binomial Theorem**, **Inclusion–Exclusion**, **Pigeonhole Principle**. Cross-references between topics are noted where one formula builds on another (e.g. derangements use inclusion–exclusion; circular permutations use the counting product rule).

---

# 1. COUNTING

## 1.1 Sum rule (addition principle)

**Statement.** If a task can be completed in one of $t$ mutually exclusive ways, and way $i$ can be done in $N_i$ ways, then the total number of ways is

$$
N_1 + N_2 + \cdots + N_t.
$$

**Symbols.** $t$ = number of alternatives; $N_i$ = number of realizations of alternative $i$.

**Conditions / assumptions.** The alternatives must be **mutually exclusive** (disjoint): no outcome can be produced by two different alternatives. If they overlap, use inclusion–exclusion instead (or subtract the overlap).

**Case variants.**
- Disjoint cases: add.
- Overlapping cases: do NOT add directly; use $|A\cup B|=|A|+|B|-|A\cap B|$.
- “At most one” = “zero or one”: two disjoint cases added (zero case + exactly-one case).
- “At least one”: usually easier as total minus “none” (complement rule).

**Derivation.** Split the set of all valid outcomes into $t$ disjoint parts $S_1,\dots,S_t$ where part $i$ has $N_i$ elements. Since the parts are disjoint and cover everything, the total size is $\sum_i |S_i| = \sum_i N_i$.

**Recognition keywords.** “or”, “either … or”, “mutually exclusive”, “case 1 / case 2”, “at most one”, “zero or one”, disjoint alternatives.

**Example exam questions.** e19-q14 (committee: 2 hearts OR ... — actually product within case, sum across cases), e20-q29 (inclusion-exclusion over two subset conditions), counting topic worked example “committee with at least two math students” (exactly 2 math OR exactly 3 math).

**Common mistakes / traps.**
- Adding when cases overlap (double-counts).
- Using “or” as exclusive when the problem means inclusive-or; the sum rule needs mutual exclusivity.
- Forgetting that “at most one” means zero OR one — both cases must be added.

---

## 1.2 Product rule (multiplication principle)

**Statement.** For $m$ sequential independent choices with $n_1,n_2,\dots,n_m$ options respectively:

$$
n_1 n_2 \cdots n_m.
$$

**Symbols.** $m$ = number of steps; $n_i$ = number of options at step $i$.

**Conditions / assumptions.** Choices are sequential and the number of options at each step does **not** depend on earlier choices. If a later choice depends on an earlier one, split into cases first, then multiply within each case.

**Case variants.**
- Independent sequential choices: multiply.
- Dependent later choice: case-split, then product within each case, then sum across cases.
- “First A then B”: product.

**Derivation.** Build a tree of depth $m$. Level $i$ has $n_i$ branches per node. Total leaf paths = $\prod_{i=1}^m n_i$ by induction on depth.

**Recognition keywords.** “first … then …”, “and”, “sequential”, “step 1, step 2, …”, “menu”, “password”, “independent choices”.

**Example exam questions.** counting topic: 3-course menu ($4\cdot5\cdot3=60$); president/vice-president/secretary ($P(5,3)$); functions $\{1,2,3\}\to\{a,b\}$ ($2^3=8$).

**Common mistakes / traps.**
- Multiplying when later choices depend on earlier ones (naive product rule broken).
- Applying product rule to “either/or” alternatives — that needs the sum rule.
- Confusing $m^n$ with $n^m$: the exponent is the number of independent choosers (domain/balls), not the number of options.

---

## 1.3 Bijection principle

**Statement.** Two finite sets have the same size exactly when there is a one-to-one correspondence (bijection) between them.

**Symbols.** $|X|=|Y|$ iff $\exists$ bijection $f:X\to Y$.

**Conditions / assumptions.** The correspondence must be one-to-one (injective) and onto (surjective).

**Case variants.**
- Subsets of $\{1,2,3\}$ $\leftrightarrow$ binary strings of length 3 (both $2^3=8$ via inclusion indicators).
- Committees vs permutations: several permutations give the same committee, so NOT a bijection unless order is introduced on both sides.

**Derivation.** A bijection pairs every element of $X$ with exactly one element of $Y$ and vice versa, so counting $Y$ counts $X$.

**Recognition keywords.** “one-to-one correspondence”, “bijection”, “match”, “pair up”, “same number as”.

**Example exam questions.** counting topic worked examples (subsets vs binary strings; committees vs permutations).

**Common mistakes / traps.**
- Claiming a correspondence is bijective when it is not onto or not one-to-one.
- Forgetting that several permutations collapse to the same committee (not a bijection).

---

## 1.4 Permutations: $P(n,k) = \dfrac{n!}{(n-k)!}$

**Statement.** The number of ordered selections (arrangements) of $k$ distinct objects from $n$ distinct objects is

$$
P(n,k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}.
$$

**Symbols.** $n$ = total distinct objects; $k$ = number chosen and arranged ($0\le k\le n$).

**Conditions / assumptions.** Order matters; objects are distinct; no repetition (each object used at most once).

**Case variants.**
- $k=n$: $P(n,n)=n!$ (order all $n$ objects in a row).
- $k=1$: $P(n,1)=n$.
- President/vice-president/secretary from $n$ people: $P(n,3)=n(n-1)(n-2)$.
- Ordered selection where repetition IS allowed: $n^k$ (this is functions / $m^n$, NOT $P(n,k)$).

**Derivation.** First choice: $n$ options. Second: $n-1$ (one used). … $k$th choice: $n-k+1$ options. Multiply: $n(n-1)\cdots(n-k+1)$.

**Recognition keywords.** “ordered”, “arrange”, “president and vice-president”, “in a row”, “sequence”, “distinct roles”, “no repetition”.

**Example exam questions.** e23-q8 (choose 3 from n, order does not matter — the NON-example, contrast with $P$), e25-q4 (permutations of ABCDE avoiding AB/BC/CD → inclusion-exclusion over permutations), counting topic worked examples ($P(5,3)=60$, $P(5,5)=120$).

**Common mistakes / traps.**
- Using $P(n,k)$ when order does not matter (extra $k!$ overcounts each group).
- Using $\binom nk$ when order matters (undercounts).
- Confusing $P(n,k)$ with $n^k$ (repetition allowed).

---

## 1.5 Permutations of $n$ distinct objects: $n!$

**Statement.** The number of ways to order $n$ distinct objects in a row is

$$
n! = n(n-1)\cdots 2\cdot 1,\qquad 0! = 1.
$$

**Symbols.** $n$ = number of distinct objects.

**Conditions / assumptions.** All $n$ objects are distinct; all are used; order matters; linear (row) arrangement.

**Case variants.**
- Order all $n$: $n!$.
- Order 0 objects: $0! = 1$ (empty arrangement — exam trap).
- Order $k$ of $n$: $P(n,k)$, not $n!$.

**Derivation.** $n$ choices for the first position, $n-1$ for the second, …, $1$ for the last. Product $=n!$.

**Recognition keywords.** “order”, “arrange”, “in a row/line”, “all $n$ objects”, “permutation of $n$”.

**Example exam questions.** counting topic: order 4 distinct books ($4!=24$); e25-q4 (permutations of ABCDE).

**Common mistakes / traps.**
- Forgetting $0!=1$.
- Using $n!$ when only $k$ of $n$ are ordered — should be $P(n,k)$.

---

## 1.6 Combinations: $\binom nk = \dfrac{n!}{k!(n-k)!}$

**Statement.** The number of unordered selections of $k$ objects from $n$ distinct objects is

$$
\binom nk = \frac{P(n,k)}{k!} = \frac{n!}{k!(n-k)!}.
$$

**Symbols.** $n$ = total distinct objects; $k$ = number chosen ($0\le k\le n$); $k!$ divides out the orderings of the chosen $k$.

**Conditions / assumptions.** Order does NOT matter; objects distinct; no repetition.

**Case variants.**
- $\binom n0 = 1$ (empty selection — exam trap).
- $\binom nn = 1$ (choose all).
- Choose $k$ to include = choose $n-k$ to exclude (symmetry, see 1.7).
- Committee with no roles: combination.
- Committee with distinct roles: permutation (roles make it ordered).

**Derivation.** $P(n,k)$ counts ordered selections. Each unordered group of $k$ is counted $k!$ times (once per ordering), so divide by $k!$.

**Recognition keywords.** “choose”, “committee”, “hand”, “subset”, “group”, “order does not matter”, “no roles”.

**Example exam questions.** e19-q14 (2 hearts and 1 club: $\binom{13}{2}\binom{13}{1}$), e23-q32 (subsets of size 20 from 80: $\binom{80}{20}$), counting topic (choose 3 of 7: $\binom73=35$).

**Common mistakes / traps.**
- Using $\binom nk$ when order matters (undercounts by $k!$).
- Forgetting $\binom n0=1$.
- Treating “committee with roles” as a combination.

---

## 1.7 Symmetry: $\binom nk = \binom n{n-k}$

**Statement.** Choosing $k$ objects to include equals choosing $n-k$ objects to exclude:

$$
\binom nk = \binom n{n-k}.
$$

**Symbols.** Valid for $0\le k\le n$; outside this range $\binom nk=0$ by convention.

**Conditions / assumptions.** $0\le k\le n$.

**Case variants.** Compute the smaller of $k$ and $n-k$ for numerical ease (e.g. $\binom{10}{7}=\binom{10}{3}$).

**Derivation.** $\binom nk=\frac{n!}{k!(n-k)!}$ is symmetric in $k$ and $n-k$ because the denominator $k!(n-k)!$ is unchanged under swapping.

**Recognition keywords.** “choose to include vs exclude”, “symmetry”, “smaller of $k,n-k$”.

**Example exam questions.** binomial-theorem topic (symmetry examples), counting topic ($\binom{10}{3}=\binom{10}{7}$).

**Common mistakes / traps.**
- Applying symmetry outside $0\le k\le n$ without stating the zero convention.

---

## 1.8 Pascal's identity: $\binom{n+1}{k} = \binom n{k-1} + \binom nk$

**Statement.**

$$
\binom{n+1}{k} = \binom n{k-1} + \binom nk,\qquad 1\le k\le n.
$$

**Equivalent form:** $\binom nk = \binom{n-1}{k-1} + \binom{n-1}{k}$.

**Conditions / assumptions.** $1\le k\le n-1$ for the second form; boundary cases ($\binom n0=\binom nn=1$) excluded.

**Case variants.** Split an $n$-set according to whether a fixed element is included.

**Derivation.** To choose $k$ from $n+1$ elements, consider element $x$. Either $x$ is chosen (then choose $k-1$ from remaining $n$: $\binom n{k-1}$) or not (choose $k$ from remaining $n$: $\binom nk$). Sum by the sum rule.

**Recognition keywords.** “Pascal’s triangle”, “split on fixed element”, “include or exclude a fixed element”, “recursive computation”.

**Example exam questions.** e23-q8 (recursive $f(n)=\binom n3$ via Pascal), binomial-theorem topic worked examples.

**Common mistakes / traps.**
- Applying Pascal's rule at $k=0$ or $k=n$ where $\binom{n-1}{-1}$ is undefined.
- Confusing row $n$ with row $n+1$.

---

## 1.9 Absorption identity: $k\binom nk = n\binom{n-1}{k-1}$

**Statement.**

$$
k\binom nk = n\binom{n-1}{k-1}.
$$

**Conditions / assumptions.** $1\le k\le n$.

**Case variants.** Committee-with-chair: choose $k$ committee members from $n$ and a chair ($k\binom nk$), or choose chair first ($n$) then $k-1$ others ($\binom{n-1}{k-1}$).

**Derivation.** Algebra: $k\cdot\frac{n!}{k!(n-k)!} = \frac{n!}{(k-1)!(n-k)!} = n\cdot\frac{(n-1)!}{(k-1)!((n-1)-(k-1))!} = n\binom{n-1}{k-1}$.

**Recognition keywords.** “committee with a chair”, “$k$ times binomial”, “choose chair first”, “absorption”.

**Example exam questions.** counting topic (committee of 3 from 5 with a chair: $3\binom53=30$); binomial-theorem topic ($k\binom nk$ examples).

**Common mistakes / traps.**
- Forgetting the factor $k$ counts chair choices within the committee; $n$ counts chair choices first.

---

## 1.10 Circular permutations: $(n-1)!$

**Statement.** The number of ways to seat $n$ distinct people around a round table where rotations are identical but reflections (clockwise vs counterclockwise) are distinct is

$$
(n-1)!.
$$

**Symbols.** $n$ = number of distinct people/objects.

**Conditions / assumptions.** Objects distinct; rotations identified; reflections NOT identified (unless necklace/bracelet).

**Case variants.**
- Ordinary round table: $(n-1)!$ (reflections distinct).
- Fix one person to break rotational symmetry; arrange remaining $n-1$ linearly: $(n-1)!$.
- Equivalently: $n!$ linear arrangements divided by $n$ rotations $= (n-1)!$.

**Derivation.** $n!$ linear orderings; each circular seating corresponds to $n$ rotations; $n!/n=(n-1)!$. Or fix one person's seat, arrange the other $n-1$ relative to them: $(n-1)!$.

**Recognition keywords.** “round table”, “circular”, “rotations identical”, “relative order”, “fix one person”.

**Example exam questions.** e24-q17 (20 people around a round table: $19!/2$ — reflections identified), e23-q35/q36 (6 people around round table, rotations count as different: $6!$), circular-seating guide.

**Common mistakes / traps.**
- Answering $n!$ instead of $(n-1)!$ (forgetting to divide by rotations).
- Confusing reflections with rotations (reflections distinct unless “necklace/bracelet”).

---

## 1.11 Circular permutations with reflection (bracelet/necklace): $(n-1)!/2$

**Statement.** When reflections are also identified (necklace/bracelet), for $n\ge3$:

$$
\frac{(n-1)!}{2}.
$$

**Symbols.** $n\ge3$.

**Conditions / assumptions.** Rotations AND reflections identified; $n\ge3$ (for $n\le2$ mirror is the same arrangement).

**Case variants.** Necklace/bracelet: divide $(n-1)!$ by 2 because each arrangement and its mirror image were counted separately.

**Derivation.** $(n-1)!$ counts each bracelet twice (once for each orientation); divide by 2.

**Recognition keywords.** “necklace”, “bracelet”, “flipping allowed”, “reflections identified”, “turning over”.

**Example exam questions.** counting topic (necklace with 6 beads: 60), circular-seating guide (6 beads necklace: 60; repeated beads example → answer 2, NOT 3).

**Common mistakes / traps.**
- Using $(n-1)!/2$ when beads are NOT distinct (repeated colors require enumeration, e.g. 2 red + 2 blue bracelets = 2, not 3).
- Applying for $n<3$ without care.

---

## 1.12 Multinomial coefficient: $\dfrac{n!}{m_1!m_2!\cdots m_k!}$

**Statement.** The number of arrangements of $n$ objects where $m_1$ are of type 1, …, $m_k$ of type $k$, objects of the same type indistinguishable, with $m_1+\cdots+m_k=n$:

$$
\frac{n!}{m_1!m_2!\cdots m_k!}.
$$

**Symbols.** $n$ = total objects; $m_i$ = count of type $i$ (indistinguishable within type).

**Conditions / assumptions.** Objects of the same type are indistinguishable; all $n$ objects placed in a row.

**Case variants.**
- “MISSISSIPPI” ($M=1,I=4,S=4,P=2$): $\frac{11!}{1!4!4!2!}=34650$.
- “AAA”: $\frac{3!}{3!}=1$.
- Multinomial expansion: coefficient of $x_1^{m_1}\cdots x_k^{m_k}$ in $(x_1+\cdots+x_k)^n$.

**Derivation.** $n!$ orderings if all distinct; divide by $m_i!$ for each type because permuting identical objects within a type gives the same arrangement.

**Recognition keywords.** “arrange letters of”, “repeated”, “indistinguishable”, “multiset permutation”, “word with repeated letters”.

**Example exam questions.** counting topic (MISSISSIPPI, AAA), binomial-theorem topic (coefficient of $x^2$ in $(1+x+x^2)^n$ via multinomial-style terms).

**Common mistakes / traps.**
- Dividing by factorials only once instead of per repeated type.
- Using $3^5$ for identical balls (that treats them as distinct).

---

## 1.13 All functions: $m^n$

**Statement.** The number of functions from an $n$-element domain to an $m$-element codomain is

$$
m^n.
$$

**Symbols.** $n = |\text{domain}|$; $m = |\text{codomain}|$.

**Conditions / assumptions.** Each domain element independently chooses any of $m$ outputs; repetition of outputs allowed.

**Case variants.** Also: distributions of $n$ distinguishable balls into $m$ distinguishable boxes (each ball chooses a box) $= m^n$.
- Functions $\{1,2,3\}\to\{a,b\}$: $2^3=8$.
- Functions $\{a,b\}\to\{1,2,3,4,5\}$: $5^2=25$.

**Derivation.** Each of the $n$ domain elements has $m$ independent choices: $m\cdot m\cdots m = m^n$.

**Recognition keywords.** “functions”, “each input chooses”, “distinguishable balls into distinguishable boxes”, “each ball chooses a box”.

**Example exam questions.** counting topic (functions examples), pigeonhole topic (function corollary).

**Common mistakes / traps.**
- Confusing $m^n$ with $n^m$: exponent = domain size (choosers), not codomain size.

---

## 1.14 Injective functions: $P(m,n) = \dfrac{m!}{(m-n)!}$

**Statement.** The number of injective (one-to-one) functions from an $n$-element set to an $m$-element set ($m\ge n$) is

$$
P(m,n) = \frac{m!}{(m-n)!}.
$$

If $m<n$, the count is $0$ (pigeonhole).

**Symbols.** $n=|\text{domain}|$; $m=|\text{codomain}|$, $m\ge n$.

**Conditions / assumptions.** Outputs must be distinct; $m\ge n$ required (else 0).

**Case variants.** One ball per box with $n$ balls into $m$ boxes ($m\ge n$): $P(m,n)$.

**Derivation.** First domain element: $m$ output choices. Second: $m-1$ (must differ). … $n$th: $m-n+1$. Product $= m(m-1)\cdots(m-n+1)=P(m,n)$.

**Recognition keywords.** “injective”, “one-to-one”, “distinct outputs”, “one ball per box”, “no two share”.

**Example exam questions.** counting topic (injective functions examples), pigeonhole topic (function non-injectivity corollary).

**Common mistakes / traps.**
- Saying $m^n$ for injective (that allows repeated outputs).
- Forgetting $0$ when $n>m$.

---

## 1.15 Subsets / powerset: $2^n$

**Statement.** An $n$-element set has $2^n$ subsets (including $\varnothing$ and itself).

**Nonempty subsets:** $2^n-1$ (subtract 1 only when empty set excluded).

**Symbols.** $n$ = number of elements.

**Conditions / assumptions.** Each element independently included or excluded.

**Case variants.**
- All subsets: $2^n$.
- Nonempty subsets: $2^n-1$.
- Subsets containing a fixed element: $2^{n-1}$.
- Subsets of size exactly $k$: $\binom nk$.
- Binary strings of length $n$: $2^n$; with exactly $k$ ones: $\binom nk$.
- Parity: exactly $2^{n-1}$ even-sized and $2^{n-1}$ odd-sized subsets ($n\ge1$).

**Derivation.** Each of $n$ elements has 2 choices (in/out): $2^n$.

**Recognition keywords.** “subsets”, “powerset”, “binary string”, “each element in or out”, “at most one”.

**Example exam questions.** e23-q33 (subsets with no element >60: $2^{60}$), e23-q34 (even-sized subsets of 80: $2^{79}$), e25-q14 (even-sized subsets of 99: $2^{98}$), odd-even-subsets guide.

**Common mistakes / traps.**
- Computing $2^n-1$ when empty subset is allowed ($2^n$ includes it).
- $n=0$ edge case: half-parity fails; empty set has 1 (even-sized) subset.

---

## 1.16 Complement rule: total − forbidden

**Statement.** Count everything and subtract the cases you do not want:

$$
\text{allowed} = \text{total} - \text{forbidden}.
$$

**Conditions / assumptions.** “Forbidden” cases are easier to count than allowed ones; often used for “at least one”.

**Case variants.**
- “At least one” = total − “none”.
- Committees with at least one math student: total $\binom73$ minus all-other $\binom33$.
- Bitstrings of length 4 with at least one 1: $2^4-1=15$.

**Derivation.** Partition all outcomes into allowed and forbidden; $|allowed| = |all| - |forbidden|$.

**Recognition keywords.** “at least one”, “at most one”, “none”, “complement”, “total minus”.

**Example exam questions.** counting topic (at least one math student: 34; at most one math student: 13), inclusion-exclusion guide (bitstrings at least one 1: 15).

**Common mistakes / traps.**
- “At most one” = zero OR one (add both), not just exactly one.
- “At least one” handled by total minus none, not by adding cases directly.

---

## 1.17 Balls in boxes: distinguishable balls, distinguishable boxes, no restrictions: $m^n$

**Statement.** $n$ distinguishable balls into $m$ distinguishable boxes, no restrictions: $m^n$ (each ball independently chooses a box).

**One ball per box ($m\ge n$):** $P(m,n)$.

**Symbols.** $n$ = balls; $m$ = boxes.

**Conditions / assumptions.** Distinguishable balls and boxes.

**Case variants.**
- No restrictions: $m^n$.
- One ball per box: $P(m,n)$ (injective-function count).
- Possible iff $n\le m$ (else pigeonhole forces a box with two balls).

**Derivation.** Each ball chooses one of $m$ boxes independently: $m^n$.

**Recognition keywords.** “balls into boxes”, “distinguishable”, “one per box”, “distribute”.

**Example exam questions.** counting topic (4 distinct toys into 3 distinct boxes: $3^4=81$).

**Common mistakes / traps.**
- $3^4$ vs $4^3$: exponent = number of balls (choosers).
- Treating identical balls as distinguishable.

---

## 1.18 Identical balls into distinguishable boxes: stars and bars

**Statement.** Number of ways to distribute $n$ identical balls into $m$ distinct boxes:

- Empty boxes allowed: $\binom{n+m-1}{m-1} = \binom{n+m-1}{n}$.
- Every box nonempty: $\binom{n-1}{m-1}$.

Equivalently: nonnegative solutions to $x_1+\cdots+x_m=n$ is $\binom{n+m-1}{m-1}$; positive solutions ($x_i\ge1$) is $\binom{n-1}{m-1}$.

**Symbols.** $n$ = identical balls; $m$ = distinct boxes.

**Conditions / assumptions.** Balls identical, boxes distinct.

**Case variants.**
- 5 identical candies into 3 children: $\binom{5+3-1}{3-1}=\binom72=21$.
- 5 candies, each child gets at least one: $\binom{5-1}{3-1}=\binom42=6$.

**Derivation.** Stars-and-bars: arrange $n$ stars and $m-1$ bars in a row: $\binom{n+m-1}{m-1}$ positions for the bars. Nonempty: put one ball in each box first ($m$ balls used), then distribute remaining $n-m$ freely: $\binom{(n-m)+m-1}{m-1}=\binom{n-1}{m-1}$.

**Recognition keywords.** “identical balls”, “distinct boxes”, “stars and bars”, “nonnegative solutions”, “positive solutions”, “each box nonempty”.

**Example exam questions.** counting topic (stars and bars examples: 21 and 6).

**Common mistakes / traps.**
- Using $m^n$ for identical balls (wrong — that's distinguishable).
- Forgetting the nonempty version removes one ball per box first.

---

## 1.19 Derangements: $D_n = n!\sum_{k=0}^{n}\dfrac{(-1)^k}{k!}$

**Statement.** Permutations of $n$ objects with no fixed point (no element in its original position):

$$
D_n = n!\sum_{k=0}^{n}\frac{(-1)^k}{k!} = \sum_{j=0}^{n}(-1)^j\binom nj(n-j)! \approx \frac{n!}{e}.
$$

**Recurrence:** $D_n = (n-1)(D_{n-1}+D_{n-2})$, with $D_1=0$, $D_2=1$ (and $D_0=1$).

**Symbols.** $n$ = number of objects.

**Conditions / assumptions.** Permutation; no fixed points.

**Case variants (derangement case enumeration):**
- $D_1 = 0$ (single object must stay fixed — exam trap).
- $D_2 = 1$ (the swap).
- $D_3 = 2$ (cycles $(2,3,1)$ and $(3,1,2)$).
- $D_4 = 9$.
- $D_5 = 44$.
- $D_6 = 265$.
- Round $n!/e$ to nearest integer for large $n$.
- Rencontres: permutations of $n$ with exactly $r$ fixed points $= \binom nr D_{n-r}$.
- Derangements of 1..7 ending with 1,2,3 in some order: $3!(4!-3!)=108$ (e24-q21).
- Circular derangements (person on left same / both neighbors same / both neighbors same but left/right doesn't matter): these are restricted-permutation / ménage-problem variants; NOT covered by plain $D_n$ — use inclusion–exclusion over forbidden adjacency events (restricted-permutations guide).

**Derivation (IE).** Start with $n!$ permutations. Bad property $A_i$ = element $i$ fixed. $|A_{i_1}\cap\cdots\cap A_{i_j}|=(n-j)!$ (fix $j$ elements, permute rest). By IE:

$$
D_n = n! - \binom n1(n-1)! + \binom n2(n-2)! - \cdots + (-1)^n\binom nn 0!.
$$

Divide by $n!$: $\sum_{j=0}^n(-1)^j\binom nj\frac{(n-j)!}{n!} = \sum_{j=0}^n\frac{(-1)^j}{j!}$.

**Recognition keywords.** “derangement”, “no fixed point”, “nobody gets their own”, “permutation without fixed points”, “rencontres”.

**Example exam questions.** e23-q25 ($D_6=265$), e24-q21 (derangements ending 1,2,3: 108), inclusion-exclusion guide (derangements of 5: 44; derangements of 6 via recurrence: 265).

**Common mistakes / traps.**
- $D_1=0$ not 1.
- Dropping the final $(-1)^n\binom nn 0!$ term.
- Confusing derangement with $(n-1)!$ (circular).
- Forgetting alternating signs.

---

## 1.20 “At most one” = zero or one

**Statement.** “At most one” means zero or one; add the two mutually exclusive counts:

$$
N(\text{at most one}) = N(\text{zero}) + N(\text{exactly one}).
$$

**Conditions / assumptions.** Zero-case and exactly-one-case are disjoint; add by sum rule.

**Case variants.** Committee of 3 from 4 math + 3 other, at most one math: $\binom33 + \binom41\binom32 = 1+12=13$.

**Derivation.** Split into mutually exclusive cases “zero math” and “exactly one math”; apply sum rule.

**Recognition keywords.** “at most one”, “zero or one”, “no more than one”.

**Example exam questions.** counting topic (at most one math student: 13).

**Common mistakes / traps.**
- “At most one” is NOT just “exactly one”; must add the zero case.

---

## 1.21 Committee with a chair: $k\binom nk = n\binom{n-1}{k-1}$

**Statement.** Choose a committee of $k$ from $n$ and a chair: $k\binom nk = n\binom{n-1}{k-1}$.

**Derivation.** Choose committee then chair: $\binom nk$ committees $\times k$ chair choices. Or choose chair first ($n$) then $k-1$ others ($\binom{n-1}{k-1}$). Same count → identity.

**Recognition keywords.** “committee with a chair”, “chair”, “leader”, “captain”.

**Example exam questions.** counting topic (committee of 3 from 5 with chair: 30).

---

## 1.22 Functions with a prescribed value: $m^{n-1}$

**Statement.** Fix $f(1)=a$ for $f:\{1,\dots,n\}\to\{1,\dots,m\}$: remaining $n-1$ inputs free → $m^{n-1}$ functions.

**Derivation.** One input fixed removes one factor of $m$: $m^{n-1}$.

**Recognition keywords.** “prescribed value”, “fixed output”, “$f(1)=a$”.

**Example exam questions.** counting topic (functions with $f(1)=a$: 4).

---

## 1.23 Subsets containing a given element: $2^{n-1}$

**Statement.** Subsets of an $n$-element set containing a fixed element: $2^{n-1}$.

**Derivation.** Fixed element included; other $n-1$ free: $2^{n-1}$.

**Recognition keywords.** “subsets containing”, “fixed element”.

**Example exam questions.** counting topic (subsets of {1,2,3,4} containing 1: 8).

---

## 1.24 Round table with two people together: $2(n-2)!$

**Statement.** Seat $n$ people around a round table with two specified people adjacent: treat as a block → $2(n-2)!$ ($n\ge2$).

**Derivation.** Glue pair as one block: $n-1$ entities around table → $(n-2)!$ circular arrangements; block has 2 internal orders. Total $2(n-2)!$.

**Recognition keywords.** “together”, “adjacent”, “block”, “glue”.

**Example exam questions.** counting topic (5 people, A and B together: 12).

---

## 1.25 Surjections with image of size exactly $k$

**Statement.** Choose the $k$ image values then count surjections onto them:

$$
\binom mk \sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n.
$$

**Derivation.** Choose $k$ codomain values ($\binom mk$), count onto functions onto those $k$ (IE surjection formula).

**Recognition keywords.** “image of size exactly $k$”, “onto $k$ values”.

**Example exam questions.** counting topic (image size exactly 2 from {1,2,3}→{a,b,c,d}: 36).

---

# 2. BINOMIAL THEOREM

## 2.1 Binomial theorem: $(x+y)^n = \displaystyle\sum_{k=0}^{n}\binom nk x^{n-k}y^k$

**Statement.** For any nonnegative integer $n$,

$$
(x+y)^n = \sum_{k=0}^{n}\binom nk x^{n-k}y^k.
$$

**Symbols.** $\binom nk$ = coefficient of $x^{n-k}y^k$; counts choice of $k$ of the $n$ factors contributing $y$.

**Conditions / assumptions.** $n$ nonnegative integer; $x,y$ commute.

**Case variants.**
- Expand $(x+y)^3 = x^3+3x^2y+3xy^2+y^3$.
- Coefficient of $x^2y$ in $(x+y)^5$: match $n-k=2,k=3$ → $\binom53=10$ (or $\binom52=10$ by symmetry).

**Derivation.** Each term comes from choosing $k$ of the $n$ factors to contribute $y$ (and $n-k$ to contribute $x$); there are $\binom nk$ such choices.

**Recognition keywords.** “binomial theorem”, “expand”, “coefficient of”, “$(x+y)^n$”.

**Example exam questions.** e25-q1 (coefficient of $x^{15}y^{20}$), binomial-theorem topic worked examples.

**Common mistakes / traps.**
- Using $k$ for $x$-factors in one place and $y$-factors in another — write the general term fully before solving.
- $\binom nk$ symmetric so orientation mistakes often cancel numerically, but NOT with weighted binomials.

---

## 2.2 General term of a weighted binomial: $\binom nk(ax^p)^k(by^q)^{n-k}$

**Statement.** For $(ax^p+by^q)^n$, the term choosing $k$ factors of $ax^p$ and $n-k$ factors of $by^q$ is

$$
\binom nk a^k b^{n-k} x^{pk} y^{q(n-k)}.
$$

**Symbols.** $a,b$ = coefficients; $p,q$ = variable exponents; $k$ = number of $ax^p$ factors.

**Conditions / assumptions.** Both exponent equations $pk=\text{target}_x$ and $q(n-k)=\text{target}_y$ must give the SAME integer $k\in[0,n]$. If inconsistent → coefficient is 0.

**Case variants.**
- Coefficient of $x^6$ in $(2x^2+3)^5$: $2k=6→k=3$; coeff $\binom53 2^3 3^2=720$.
- Coefficient of $x^4y^8$ in $(x^2-2y^2)^6$: $2k=4→k=2$; $2(6-k)=8→k=2$; consistent; coeff $\binom62(1)^2(-2)^4=240$.
- Coefficient of $x^{15}y^{20}$ in $(2x^3-y^4)^{10}$: $3k=15→k=5$; $4(10-k)=20→k=5$; coeff $\binom{10}{5}2^5(-1)^5=-8064$.
- Coefficient of $x^5y$ in $(x+y)^4$: $4-k=5$ impossible → 0.
- Coefficient of $x^7$ in $(x^2+1)^5$: $2k=7$ no integer → 0.

**Derivation.** General term: choose $k$ factors contributing $ax^p$ (giving $a^k x^{pk}$) and $n-k$ contributing $by^q$ (giving $b^{n-k}y^{q(n-k)}$); coefficient $\binom nk$.

**Recognition keywords.** “coefficient of”, “weighted binomial”, “$(ax^p+by^q)^n$”, “extract coefficient”, “general term”.

**Example exam questions.** e25-q1, e24-q11 ($(2x^2-3y^3)^8$, coeff of $x^8y^{12}$ and $x^6y^9$ → 90720), e23-q24 (coeff of $x^7y^2$ in $(2x+3y)^9$), binomial-theorem topic worked examples.

**Common mistakes / traps.**
- Forgetting constants $a^k$ and $b^{n-k}$ (including signs).
- Matching only ONE exponent — both must agree.
- Missing negative sign when exponent of negative term is odd.
- Choosing $k=n-5$ after already defining $k$ as number of $ax^p$ factors.
- Reporting the term instead of the coefficient.

---

## 2.3 Coefficient non-existence

**Statement.** If the exponent equations give different $k$ (or $k\notin\{0,\dots,n\}$), the coefficient is 0.

**Recognition keywords.** “coefficient of” with impossible exponents, wrong parity, degree mismatch.

**Example exam questions.** binomial-theorem topic ($x^5y$ in $(x+y)^4$ → 0; $x^7$ in $(x^2+1)^5$ → 0).

---

## 2.4 Pascal's identity (binomial context)

See counting section 1.8. Same formula: $\binom{n+1}{k}=\binom n{k-1}+\binom nk$.

**Example exam questions.** e23-q8 (recursive $\binom n3$ via Pascal), binomial-theorem topic.

---

## 2.5 Symmetry: $\binom nk=\binom n{n-k}$

See counting section 1.7.

**Example exam questions.** binomial-theorem topic ($\binom{10}{7}=\binom{10}{3}$).

---

## 2.6 Absorption: $k\binom nk=n\binom{n-1}{k-1}$

See counting section 1.9.

---

## 2.7 Row sum: $\displaystyle\sum_{k=0}^{n}\binom nk=2^n$

**Statement.** Set $x=y=1$ in the binomial theorem.

**Conditions / assumptions.** Counts all subsets of an $n$-element set.

**Case variants.** $\sum_{k=0}^{6}\binom6k=2^6=64$; $n=0$: $\binom00=1=2^0$.

**Example exam questions.** binomial-theorem topic, counting topic (powerset).

**Common mistakes / traps.**
- Applying $\sum\binom nk=2^n$ when summand has extra factor $2^k$ — that sum is $3^n$, not $2^n$.

---

## 2.8 Alternating sum: $\displaystyle\sum_{k=0}^{n}(-1)^k\binom nk=0$ for $n>0$

**Statement.** Set $x=-1,y=1$ in the binomial theorem.

**Conditions / assumptions.** $n>0$; at $n=0$ the sum is $1$ (exam trap).

**Case variants.** $\binom40-\binom41+\binom42-\binom43+\binom44=0$.

**Example exam questions.** binomial-theorem topic, odd-even-subsets guide.

**Common mistakes / traps.**
- Alternating sum is 0 only for $n>0$; at $n=0$ it is 1.

---

## 2.9 Weighted sum: $\displaystyle\sum_{k=0}^{n}a^k\binom nk=(1+a)^n$

**Statement.** Includes $a=2$: $\sum 2^k\binom nk=3^n$; $a=-2$: $\sum(-2)^k\binom nk=(1-2)^n$.

**Example exam questions.** binomial-theorem topic ($\sum 2^k\binom4k=3^4=81$; $\sum(-2)^k\binom3k=-1$).

**Common mistakes / traps.**
- Weighted sum with $2^k$ is $3^n$, not $2^n$.

---

## 2.10 $k$-weighted sum: $\displaystyle\sum_{k=0}^{n}k\binom nk=n2^{n-1}$

**Statement.** From $k\binom nk=n\binom{n-1}{k-1}$ and row sum.

**Case variants.** $\sum k(k-1)\binom nk=n(n-1)2^{n-2}$ ($n\ge2$).

**Example exam questions.** e23-q27 ($n2^{n-1}=\sum_{k=1}^n\binom nk k$), binomial-theorem topic.

---

## 2.11 Sum of squares: $\displaystyle\sum_{k=0}^{n}\binom nk^2=\binom{2n}{n}$

**Statement.** Vandermonde with $m=n=r=n$.

**Example exam questions.** binomial-theorem topic ($\sum_{k=0}^2\binom2k^2=6=\binom42$).

---

## 2.12 Alternating sum of squares: $\sum(-1)^k\binom nk^2$

**Statement.** Equals 0 for odd $n$; $(-1)^{n/2}\binom n{n/2}$ for even $n$.

**Example exam questions.** binomial-theorem topic ($n=2$: $-2$; $n=3$: 0).

---

## 2.13 Vandermonde's identity: $\displaystyle\binom{m+n}{r}=\sum_{k=0}^{r}\binom mk\binom n{r-k}$

**Statement.** Choosing $r$ from $m+n$ split into two groups of sizes $m$ and $n$.

**Conditions / assumptions.** Sum over all valid $k$; terms with $k>m$ or $r-k>n$ are 0 by convention.

**Case variants.** Committees of 4 from 5 women and 5 men, summed over gender splits → $\binom{10}{4}=210$.
- $\binom{10}{4}$ via $m=n=5$: $\sum_{k=0}^4\binom5k\binom5{4-k}=210$.
- $\binom73$ via split 4+3: $\binom40\binom33+\binom41\binom32+\binom42\binom31+\binom43\binom30=35$.

**Derivation.** Choose $k$ from group of $m$ and $r-k$ from group of $n$; sum over $k$ by sum rule.

**Recognition keywords.** “Vandermonde”, “split between two groups”, “committees from men and women”, “convolution”.

**Example exam questions.** e24-q20 ($\binom{n+m}{m+2}=\sum_{k=2}^n\binom nk\binom m{m+2-k}$), binomial-theorem topic worked examples.

**Common mistakes / traps.**
- Omitting terms (sum over ALL valid $k$).
- Using $4^j$ instead of $\binom4j$ in symmetric calculations.

---

## 2.14 Hockey-stick identity: $\displaystyle\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$

**Statement.** Fixed lower index $r$, running upper index $i$.

**Conditions / assumptions.** Lower index fixed.

**Case variants.** $\binom22+\binom32+\binom42+\binom52=\binom63=20$; $\binom11+\binom21+\binom31+\binom41=\binom52=10$.

**Example exam questions.** binomial-theorem topic worked examples, cheatsheet self-check.

**Common mistakes / traps.**
- Result is $\binom{n+1}{r+1}$, not $\binom{n}{r+1}$.

---

## 2.15 Negative binomial: $(1-x)^{-r}=\displaystyle\sum_{k\ge0}\binom{r+k-1}{k}x^k$

**Statement.** For formal power series; coefficient of $x^k$ is $\binom{r+k-1}{k}$ (all positive here).

**Example exam questions.** binomial-theorem topic (coeff of $x^3$ in $(1-x)^{-4}$: $\binom63=20$).

---

## 2.16 Coefficient extraction: $[x^m]f(x)$

**Statement.** Coefficient of $x^m$ in $f$; $[x^{n-k}y^k](x+y)^n=\binom nk$.

**Example exam questions.** binomial-theorem topic ($[x^3](1+x)^7=\binom73=35$; $[x^5](1+x)^3=0$).

---

## 2.17 Multinomial-style coefficient: coefficient of $x^m$ in $(1+x+x^2)^n$

**Statement.** Not a single binomial; sum over valid $a,b,c$ with $a+b+c=n,\ b+2c=m$ of $\frac{n!}{a!b!c!}$.

**Example exam questions.** binomial-theorem topic (coeff of $x^2$ in $(1+x+x^2)^2$: 3).

---

# 3. INCLUSION–EXCLUSION

## 3.1 Two-set formula: $|A\cup B|=|A|+|B|-|A\cap B|$

**Statement.** Add the two sizes and subtract the overlap once.

**Conditions / assumptions.** Two overlapping sets.

**Case variants.** $|A|=10,|B|=8,|A\cap B|=3$ → $|A\cup B|=15$. $A\subseteq B$ → union $=|B|$.

**Example exam questions.** e19-q15 (multiples of 6 or 9 in 1..180: $30+20-10=40$), inclusion-exclusion guide.

**Common mistakes / traps.**
- Forgetting subtraction → double-counts the overlap.

---

## 3.2 Three-set formula: $|A\cup B\cup C|=\sum|A|-\sum|A\cap B|+|A\cap B\cap C|$

**Statement.** Add singles, subtract pairs, add triple.

**Conditions / assumptions.** Three sets.

**Case variants.** $|A|=|B|=|C|=10$, pairs 4, triple 2 → $30-12+2=20$.

**Derivation.** Singles count triple-intersection elements 3 times; pairs subtract them 3 times; net 0 so far; add triple once → net 1.

**Example exam questions.** inclusion-exclusion guide (Example 1: 22).

**Common mistakes / traps.**
- Forgetting triple intersection (over-subtracts elements in all three).

---

## 3.3 General formula: $\left|\bigcup_{i=1}^{n}A_i\right|=\sum_{\varnothing\ne J\subseteq[n]}(-1)^{|J|+1}\left|\bigcap_{j\in J}A_j\right|$

**Statement.** Signs alternate: singles added, pairs subtracted, triples added, etc.

**Conditions / assumptions.** $n$ sets.

**Case variants.** Four sets symmetric: $\binom41(200)-\binom42(50)+\binom43(25)-\binom44(5)=595$.

**Derivation.** An element in exactly $r$ sets is counted $\sum_{j=1}^r(-1)^{j+1}\binom rj=1$ time.

**Recognition keywords.** “union of n sets”, “inclusion-exclusion”, “overlapping sets”, “at least one property”.

**Example exam questions.** e24-q6 (four sets union: 595), inclusion-exclusion topic.

**Common mistakes / traps.**
- Wrong sign for highest-order term: $(-1)^{n+1}$.
- Using $n^j$ instead of $\binom nj$ in symmetric case.
- Treating intersections as disjoint.

---

## 3.4 Number of terms: $2^n-1$

**Statement.** General formula has $2^n-1$ nonempty intersection terms.

**Case variants.** 5 sets → 31 terms; 3 sets → 7 terms (3 singles, 3 pairs, 1 triple).

**Example exam questions.** inclusion-exclusion topic.

---

## 3.5 Complement / “none of the properties”

**Statement.** Number satisfying none of $n$ properties:

$$
N-\sum|A_i|+\sum|A_i\cap A_j|-\cdots+(-1)^n|A_1\cap\cdots\cap A_n|.
$$

**Conditions / assumptions.** Start from universe size $N$; equivalently $N-|\cup A_i|$.

**Case variants.** 100 students, $|A\cup B|=60$ → neither $=40$. Three properties $N=50$, union 35 → none $=15$.

**Example exam questions.** inclusion-exclusion guide (Example 3: neither math nor physics: 45).

**Common mistakes / traps.**
- Counting “none” without complementing from the universe.

---

## 3.6 Onto (surjective) functions: $\displaystyle\sum_{j=0}^{n}(-1)^j\binom nj(n-j)^m$

**Statement.** Surjections from $m$-element domain onto $n$-element codomain $= n!\,S(m,n)$.

**Conditions / assumptions.** $m\ge n$ (else 0).

**Case variants.** Onto from 5 to 3: $3^5-\binom31 2^5+\binom32 1^5-\binom33 0^5=150$. Onto from 4 to 2: $2^4-2=14$. Onto from 2 to 3: 0.

**Derivation.** Start with all $n^m$ functions; subtract those missing at least one codomain value (choose $j$ missing, map into remaining $n-j$).

**Recognition keywords.** “onto”, “surjective”, “every codomain element hit”, “functions missing values”.

**Example exam questions.** inclusion-exclusion guide (onto 5→3: 150; onto 4→2: 14).

**Common mistakes / traps.**
- Using $n^m$ instead of $(n-j)^m$ after excluding $j$ values.
- Forgetting $0^m=0$ when $m>0$.
- Reporting functions missing at least one value when asked for onto.

---

## 3.7 Derangements (via IE)

See counting section 1.19. $D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!$.

**Example exam questions.** e23-q25 ($D_6=265$), e24-q21, inclusion-exclusion guide.

---

## 3.8 Exactly one property

**Statement.** Coefficients alternate with magnitude $j$ for $j$-fold terms:

$$
\sum_i|A_i|-2\sum_{i<j}|A_i\cap A_j|+3\sum_{i<j<k}|A_i\cap A_j\cap A_k|-\cdots
$$

**Case variants.** Two sets: exactly one $=|A\triangle B|=|A|+|B|-2|A\cap B|$.

**Example exam questions.** inclusion-exclusion topic.

---

## 3.9 At least two / exactly two of three sets

**Statement.** Exactly two: $\sum_{\text{pairs}}|A_i\cap A_j|-3|A_1\cap A_2\cap A_3$. At least two: $\sum_{\text{pairs}}|A_i\cap A_j|-2|A_1\cap A_2\cap A_3$.

**Example exam questions.** inclusion-exclusion topic.

---

## 3.10 Functions missing a specified set of values: $(n-|F|)^m$

**Statement.** Functions $[m]\to[n]$ avoiding fixed set $F$ of codomain values: $(n-|F|)^m$.

**Example exam questions.** inclusion-exclusion topic.

---

## 3.11 Probability of a union: $P(\cup A_i)=\sum P(A_i)-\sum P(A_i\cap A_j)+\cdots$

**Statement.** Same alternating structure.

**Example exam questions.** inclusion-exclusion topic.

---

# 4. PIGEONHOLE PRINCIPLE

## 4.1 Simple principle: $N>k\Rightarrow$ some box has $\ge2$ objects

**Statement.** $N$ objects into $k$ boxes, $N>k$ → some box contains at least 2 objects.

**Conditions / assumptions.** Strict inequality $N>k$. Equality ($N=k$) allows one per box (no repeat forced).

**Case variants.** 11 integers mod 10 → two share remainder. 10 objects into 10 boxes → no repeat forced.

**Derivation.** If every box had at most 1, total $\le k < N$, contradiction.

**Recognition keywords.** “pigeonhole”, “guarantee”, “repeat”, “collision”, “more objects than boxes”.

**Example exam questions.** e23-q28 (pair sum 16: 5), pigeonhole topic (remainders: 11 integers mod 10).

**Common mistakes / traps.**
- Using $N\ge k$ instead of $N>k$.

---

## 4.2 Generalized principle: some box has $\ge\lceil N/k\rceil$ objects

**Statement.** $N$ objects into $k$ boxes → some box has at least $\lceil N/k\rceil$.

**Conditions / assumptions.** Use ceiling, not floor.

**Case variants.** 26 students, 5 grades → some grade $\ge\lceil26/5\rceil=6$. 25 students, 5 grades → 5 (sharp).

**Equivalence.** $\lceil N/k\rceil\ge r \iff N>k(r-1)$.

**Example exam questions.** pigeonhole topic (grades examples).

**Common mistakes / traps.**
- Using $\lfloor N/k\rfloor$ instead of $\lceil N/k\rceil$.

---

## 4.3 Exact minimum to force $r$ in one box: $N_{\min}=k(r-1)+1$

**Statement.** Minimum objects to force at least $r$ in one of $k$ boxes: $k(r-1)+1$. Sharp: $k(r-1)$ objects with $r-1$ per box avoids it.

**Case variants.** Force 6 equal grades among 5: $5(5)+1=26$ (sharp via 25 = 5 per grade). Force 3 in one of 4 boxes: $4(2)+1=9$.

**Derivation.** Worst case avoiding $r$: put $r-1$ in each of $k$ boxes = $k(r-1)$; one more forces $r$.

**Recognition keywords.** “force $r$”, “minimum to guarantee”, “at least $r$ in one category”.

**Example exam questions.** pigeonhole topic (grade examples).

**Common mistakes / traps.**
- Claiming minimum without sharpness example ($N_{\min}-1$ avoiding the property).

---

## 4.4 Unequal targets: $N_{\min}=\sum_{i=1}^{t}(n_i-1)+1$

**Statement.** To guarantee box $i$ has at least $n_i$ for some $i$: $\sum(n_i-1)+1$. Avoid by putting $n_i-1$ in each box $i$.

**Case variants.** Guarantee 3 red or 4 blue: $(2)+(3)+1=6$ (sharp: 2 red + 3 blue = 5 avoids both).

**Example exam questions.** pigeonhole topic (unequal targets example).

---

## 4.5 Function corollary: $|X|>|Y|\Rightarrow f:X\to Y$ not injective

**Statement.** More inputs than outputs → two inputs share output (not injective).

**Conditions / assumptions.** Proves non-injectivity only; says nothing about surjectivity.

**Case variants.** $f:\{1,..,6\}\to\{1,..,5\}$ not injective. $f:\{1,..,5\}\to\{1,..,6\}$ may be injective.

**Example exam questions.** pigeonhole topic (function examples).

**Common mistakes / traps.**
- Thinking it proves “not surjective” — it does not.

---

## 4.6 Pair-sum guarantee: $p+u+1$

**Statement.** With $p$ complementary pairs $\{x,T-x\}$ and $u$ unpaired values (selection without replacement), $p+u+1$ selections guarantee a pair summing to $T$.

**Conditions / assumptions.** Selection without replacement from distinct values. Midpoint $T/2$ unpaired unless two copies available.

**Case variants.** $\{1,..,9\}$, target 10: pairs $\{1,9\},{2,8},{3,7},{4,6}$ ($p=4$), unpaired $\{5\}$ ($u=1$) → threshold 6 (sharp via $\{1,2,3,4,5\}$).
- $\{1,..,10\}$, target 10: $p=4,u=2$ ($\{5\},\{10\}$) → threshold 7.
- Midpoint trap: $\{5,5\}$ not a pair with one 5.

**Derivation.** Safe choice: at most one from each pair + all unpaired = $p+u$ avoids target-sum; one more forces a complementary pair.

**Recognition keywords.** “pair sums to”, “complementary pairs”, “without replacement”, “midpoint”.

**Example exam questions.** e23-q28 (pair sum 16: 5), pigeonhole topic (pair-sum examples).

**Common mistakes / traps.**
- Overlooking unpaired midpoint $T/2$.
- Counting both members of a pair in safe worst case (safe takes at most one per pair).
- Off-by-one: $p+u$ avoids, need $p+u+1$.

---

## 4.7 Infinite pigeonhole: infinitely many objects into finitely many boxes → some box infinite

**Statement.** Infinitely many objects into finitely many boxes ⇒ some box contains infinitely many objects.

**Case variants.** Infinitely many integers, parity → one parity class infinite. $\mathbb N$ coloured with 3 colours → some colour infinite (not necessarily all).

**Example exam questions.** pigeonhole topic (infinite examples).

**Common mistakes / traps.**
- “Infinitely many” is stronger than “at least two”; only at least one class is guaranteed infinite.

---

## 4.8 Pigeonhole on subsets: divisor pairs in $\{1,..,2n\}$

**Statement.** Any $n+1$ integers from $\{1,..,2n\}$ contain two where one divides the other: write $x=2^k m$ with $m$ odd; $n$ odd parts, $n+1$ numbers share one.

**Example exam questions.** pigeonhole topic.

---

## 4.9 Subset sum divisible by $n$

**Statement.** Any $n$ integers have a nonempty subset summing to $0\bmod n$: prefix sums $s_1,..,s_n$; either one is $0\bmod n$ or two agree mod $n$, giving a consecutive-block sum $0\bmod n$.

**Example exam questions.** pigeonhole topic.

---

## 4.10 Ramsey-flavoured: $R(3,3)\le6$

**Statement.** Among 6 people, either 3 mutual acquaintances or 3 mutual strangers.

**Example exam questions.** pigeonhole topic.

---

## Summary cross-reference table

| Topic | Key formula(s) | Primary exam IDs |
|---|---|---|
| Counting | $P(n,k),\binom nk,(n-1)!,m^n,D_n,2^n,\binom{n+m-1}{m-1}$ | e19-q14, e19-q15, e20-q28, e20-q29, e23-q8, e23-q32..q36, e24-q13, e24-q17, e24-q19, e24-q21, e24-q26, e25-q14, e25-q17 |
| Binomial theorem | $(x+y)^n$, general term, Pascal, symmetry, row sum, alternating, Vandermonde, hockey-stick | e23-q8, e23-q24, e23-q27, e24-q11, e24-q20, e25-q1, e25-q20 |
| Inclusion-exclusion | $|A\cup B|$, 3-set, general $n$-set, onto, derangements, complement | e19-q15, e23-q21..q25, e24-q6 |
| Pigeonhole | $N>k$, $\lceil N/k\rceil$, $k(r-1)+1$, pair-sum $p+u+1$, function non-injective | e23-q28, e24-q10 |

---

**End of catalog.** This document is intended for exam preparation: each formula can be re-derived from its stated derivation, and every variant listed is one that has appeared or could appear on the 01017 exam.
