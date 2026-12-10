# Induction and Recursion

## Key facts

- Mathematical induction (matematisk induktion) proves a statement $P(n)$ for every $n\ge b$ using a base case (basisst/starttilfælde) and an inductive step (induktionsskridt).
- Weak induction uses the induction hypothesis (induktionshypotese) $P(k)$ to prove $P(k+1)$.
- Strong induction (stærk induktion) may assume $P(j)$ for every $b\le j\le k$ to prove $P(k+1)$.
- The correct base case depends on the domain: use $n=0$ for a statement over $\mathbb N=\{0,1,\ldots\}$ and $n=1$ for a statement over the positive integers.
- Induction verifies a conjecture; it does not discover the formula being proved.
- A recursive definition (en rekursiv definition) needs base values and a rule that reduces each new argument to smaller arguments.
- A recurrence relation (en rekurrence) is easiest to evaluate by filling a table from smaller indices to larger ones.
- Structural induction (strukturel induktion) proves a property of a recursively defined set: prove it for the base elements, then prove that constructing a new element preserves it.
- Mathematical induction and the well-ordering property of the natural numbers are equivalent logical principles.
- A recurrence terminates when every recursive call refers to strictly smaller arguments (well-founded recursion).

## Formulae & identities

### The induction scheme

### Ordinary induction. To prove $\forall n\ge b\,P(n)$: prove the base case $P(b)$; then prove the inductive step $P(k)\Rightarrow P(k+1)$ for an arbitrary fixed $k\ge b$. The principle is

$$
\bigl[P(b)\land\forall k\ge b\,(P(k)\Rightarrow P(k+1))\bigr]\Rightarrow\forall n\ge b\,P(n).
$$

1. Prove $\sum_{k=1}^{n}k=\frac{n(n+1)}2$ for $n\ge1$ by induction? - Base $n=1$: $1=\frac{1\cdot2}{2}$ ✓. Step: add $k+1$ to both sides. **Answer:** Yes — the standard template works.
2. Start the inductive step by writing “assume $P(k+1)$”? - Wrong direction: assume $P(k)$, prove $P(k+1)$. **Answer:** No — exam trap: never assume what you are trying to prove.

### Induction hypothesis. In the step, assume $P(k)$ for one arbitrary but fixed $k\ge b$; do not assume $P(n)$ for all $n$.

1. Assume $\sum_{j=1}^{k}j=\frac{k(k+1)}2$ for one fixed $k$? - Yes: that is the ordinary induction hypothesis. **Answer:** Yes.
2. Assume $\sum_{j=1}^{n}j=\frac{n(n+1)}2$ for all $n$ at once? - That assumes the conclusion. **Answer:** No — exam trap: quantifier error; fix one arbitrary $k$.

### Base case choice. Match the base case to the domain: $n=0$ for $\mathbb N=\{0,1,\ldots\}$, $n=1$ for positive integers; sometimes several base cases are needed (e.g. recurrences with $a_{n-1},a_{n-2}$ need two base values).

1. Statement over positive integers: base case? - $n=1$. **Answer:** 1.
2. Statement over $\mathbb N=\{0,1,\ldots\}$: base case? - $n=0$ (empty sum $0$ works for $\sum_{k=1}^{0}k^2$). **Answer:** 0 — exam trap: check the domain before choosing $n=1$.

### Strong induction

### Strong induction. To prove $\forall n\ge b\,P(n)$: prove $P(b)$; then prove

$$
\bigl(\forall b\le j\le k\,P(j)\bigr)\Rightarrow P(k+1)
$$

for arbitrary $k\ge b$. The principle:

$$
\bigl[P(b)\land\forall k\ge b\,((\forall b\le j\le k\,P(j))\Rightarrow P(k+1))\bigr]\Rightarrow\forall n\ge b\,P(n).
$$

1. Prove every integer $n>1$ has a prime factor by strong induction? - If $n$ prime done; else $n=ab$ with $1<a,b<n$, apply hypothesis to $a$. **Answer:** Yes — strong induction is natural here since the step reaches back to a smaller factor, not just $n-1$.
2. Is strong induction stronger than ordinary induction? - No: the two are equivalent (each can simulate the other), though strong induction is more convenient for some proofs. **Answer:** Equivalent — exam trap: “stronger” does not mean “more powerful” in a logical sense.

### When strong induction helps. Recurrences like $a_n$ depending on several earlier terms, and proofs where the step case splits $n$ into parts both smaller than $n$ but not equal to $n-1$.

1. Fibonacci $F_n=F_{n-1}+F_{n-2}$: induction on a property needs which base values? - $F_0$ and $F_1$, two base cases. **Answer:** Two — exam trap: one base case is insufficient because the step uses $n-1$ and $n-2$.
3. Postage stamps: every $n\ge8$ cents is $3x+5y$? - Base cases $8,9,10$; step: add a $3$-cent stamp to the representation of $n-3$. **Answer:** Yes — needs three consecutive base cases — exam trap: step reaches back $3$, so one base case is not enough.

### Recursive definitions and recurrence relations

### Recursive definition. A recursively defined object needs base values (initiales) and a rule expressing each new value in terms of strictly smaller arguments:

$$
a_0=c,\qquad a_n=F(a_0,\dots,a_{n-1})\quad(n\ge1).
$$

Well-definedness follows when every recursive call refers to strictly smaller indices.

1. $a_0=2,\ a_n=2a_{n-1}+1$: well-defined? - Each $a_n$ uses only $a_{n-1}$, a smaller index. **Answer:** Yes.
2. $b_n=b_{n+1}+1$: well-defined? - No: the rule refers to a larger index, so no unique value is determined. **Answer:** No — exam trap: recursive rules must reduce, not increase, the argument.

### Fibonacci. $F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2}$ for $n\ge2$.

1. $F_5$? - $F_2=1,F_3=2,F_4=3,F_5=5$. **Answer:** 5.
2. Compute $F_6$ from $F_5$ only? - Impossible: need $F_4$ too. **Answer:** No — exam trap: two previous terms are required.

### Tower of Hanoi recurrence. $T(0)=0,\ T(n)=2T(n-1)+1$, giving $T(n)=2^n-1$.

1. $T(3)$? - $2^3-1=7$; check by recurrence: $T(1)=1,T(2)=3,T(3)=7$. **Answer:** 7.
2. $T(0)$? - $2^0-1=0$. **Answer:** 0 — exam trap: $n=0$ moves is consistent.

### Evaluating recurrences. Fill a table from smaller indices to larger ones; never jump straight to a large index in one line.

1. $a_0=2,\ a_1=3,\ a_n=a_{n-1}+n$ (even $n$), $a_n=a_{n-1}+2a_{n-2}$ (odd $n$): $a_5$? - Table: $a_2=5,a_3=11,a_4=15,a_5=37$. **Answer:** 37 — exam trap: distractor $43$ comes from $a_5=a_4+2a_2$ instead of $a_4+2a_3$.
2. Compute $a_4$ before $a_3$ in an odd-branch recurrence? - Invalid: $a_3$ is needed first. **Answer:** No — exam trap: order matters.

### Summation identities

### Sum of first $n$ integers. $\displaystyle\sum_{k=1}^{n}k=\frac{n(n+1)}2$.

1. $\sum_{k=1}^{100}k$? - $\frac{100\cdot101}{2}=5050$. **Answer:** 5050 — exam trap: Gauss pairing; do not add term by term in an exam.
2. $\sum_{k=1}^{0}k$? - Empty sum $0$; formula gives $0$. **Answer:** 0 — exam trap: empty sums are $0$.

### Sum of squares. $\displaystyle\sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}6$.

1. $\sum_{k=1}^{4}k^2$? - $\frac{4\cdot5\cdot9}{6}=30$; direct: $1+4+9+16=30$. **Answer:** 30.
2. $\sum_{k=1}^{1}k^2$? - Formula: $\frac{1\cdot2\cdot3}{6}=1$. **Answer:** 1 — exam trap: check small $n$.

### Geometric sum. $\displaystyle\sum_{k=0}^{n}r^k=\frac{r^{n+1}-1}{r-1}$ for $r\ne1$; if $r=1$, the sum is $n+1$.

1. $\sum_{k=0}^{4}2^k$? - $\frac{2^5-1}{2-1}=31$; direct $1+2+4+8+16=31$. **Answer:** 31.
2. $\sum_{k=0}^{4}1^k$? - $r=1$: sum is $5=n+1=5$; formula has $0/0$. **Answer:** 5 — exam trap: handle $r=1$ separately.

### Divisibility and inequality proofs by induction

### Divisibility step. To prove $m\mid f(n)$ for all $n$, write $f(k+1)-f(k)$ (or express $f(k+1)$ using $f(k)$) and show the increment is divisible by $m$ using the hypothesis.

1. Prove $3\mid(4^n-1)$ for $n\ge0$? - $4^{k+1}-1=4\cdot4^k-1=4(4^k-1)+3$; divisible by $3$. **Answer:** Yes — exam trap: rewrite as $4(4^k-1)+3$ to expose divisibility.
2. Prove $6\mid(n^3-n)$ for $n\ge0$? - $(k+1)^3-(k+1)=(k^3-k)+3k(k+1)$; $k(k+1)$ even, so increment divisible by $6$. **Answer:** Yes — exam trap: $3k(k+1)$ is divisible by $6$ since one factor is even.

### Inequality step. To prove an inequality $f(n)<g(n)$, use $P(k)$ to bound $f(k+1)$ and compare.

1. Prove $2^n>n$ for $n\ge0$? - Base $2^0=1>0$; step $2^{k+1}=2\cdot2^k>2k\ge k+1$ for $k\ge1$ (check $k=0$ separately). **Answer:** Yes — exam trap: the step inequality $2k\ge k+1$ needs $k\ge1$.
3. Prove $n!>2^n$ for $n\ge4$? - Base $4!=24>16$; step $(k+1)!=(k+1)k!>(k+1)2^k>2\cdot2^k=2^{k+1}$ for $k\ge4$. **Answer:** Yes — exam trap: start base at $n=4$; false for $n=1,2,3$.

### Structural induction

### Structural induction on recursively defined sets. Prove the property for base elements; prove that if it holds for the components used to build a new element, it holds for the new element.

1. Prove every string over $\{a,b\}$ has even length iff it is built by rule “append two letters” from the empty string? - Base: empty string length $0$ even. Step: appending two letters preserves evenness. **Answer:** Yes — structural induction on the construction rules.
2. Skip the construction step and check only base elements? - Invalid: the property must be shown preserved by every constructor. **Answer:** No — exam trap: this is the structural-induction analogue of forgetting the inductive step.

### Well-ordering

### Well-ordering equivalence. Every nonempty set of natural numbers has a least element; this is equivalent to mathematical induction. Proofs by minimal counterexample use well-ordering.

1. Prove every $n>1$ has a prime divisor by minimal counterexample? - Let $n$ be smallest counterexample; if composite, a smaller factor has a prime divisor dividing $n$ — contradiction. **Answer:** Yes — well-ordering in action.
2. Induction and well-ordering are different principles? - No: they are equivalent over the natural numbers. **Answer:** No — exam trap: either one can be taken as an axiom and the other derived.


### More induction and recursion facts
**Sum of the first $n$ odd numbers.** $\displaystyle\sum_{k=1}^{n}(2k-1)=n^2$: the sum of the first $n$ odd positive integers is a perfect square.

1. $1+3+5+7$? - $4^2=16$; direct $1+3+5+7=16$. **Answer:** 16.
2. $\sum_{k=1}^{0}(2k-1)$? - Empty sum $0=0^2$. **Answer:** 0 — exam trap: empty sum is $0$.

### Bernoulli's inequality. $(1+x)^n\ge1+nx$ for $x\ge-1$ and $n\ge0$ (proved by induction).

1. $(1+0.1)^3\ge1+3(0.1)$? - $1.331\ge1.3$ ✓. **Answer:** Yes.
2. Is it valid for $x=-2$? - No: need $x\ge-1$. **Answer:** No — exam trap: the condition $x\ge-1$ is required.

### Sum of cubes. $\displaystyle\sum_{k=1}^{n}k^3=\bigl(\tfrac{n(n+1)}2\bigr)^2$: the sum of the first $n$ cubes is the square of the sum of the first $n$ integers.

1. $\sum_{k=1}^{3}k^3$? - $1+8+27=36$; formula $(6)^2=36$. **Answer:** 36.
2. For $n=1$: $\sum k^3=1$; formula $(1)^2=1$. **Answer:** 1 — exam trap: check small $n$.

### Well-founded recursion terminates. A recursive definition terminates when every recursive call is on a strictly smaller argument (according to some well-founded measure).

1. $a_0=1,\ a_n=a_{n-1}+2$ terminates? - Yes: each call uses $n-1$, smaller. **Answer:** Yes.
2. $b_n=b_{n+1}+1$ terminates? - No: the argument grows, so no base is reached. **Answer:** No — exam trap: arguments must decrease.

### Structural induction on binary trees. Prove a property for the empty tree and show that if it holds for the left and right subtrees it holds for the whole tree.

1. Number of nodes in a tree built from a leaf by adding two children? - Proved by structural induction on constructors. **Answer:** Induction on constructors works.
2. Skip the inductive step and check only leaves? - Invalid: every constructor must preserve the property. **Answer:** No — exam trap.

### Sum of an arithmetic progression. $\displaystyle\sum_{k=0}^{n-1}(a+kd)=\frac n2(2a+(n-1)d)$: $n$ terms, average of first and last times $n$.

1. $2+5+8$ ($a=2,d=3,n=3$)? - $\frac32(4+2\cdot3)=\frac32\cdot10=15$. **Answer:** 15.
2. Is the formula valid for $n=0$? - Yes: empty sum $0$, formula gives $0$. **Answer:** 0 — exam trap: empty sum is $0$.

### Strong induction: every integer $>1$ is a product of primes. If $n$ is prime done; otherwise $n=ab$ with $1<a,b<n$, apply the hypothesis to $a$ and $b$.

1. $12$ as a product of primes? - $12=2\cdot2\cdot3$. **Answer:** $2\cdot2\cdot3$.
2. Is $1$ a product of primes? - Empty product convention: $1$. **Answer:** 1 (empty product) — exam trap: base convention.

### Recurrence solved by iteration. $a_n=a_{n-1}+c,\ a_0=A$ gives $a_n=A+cn$: unroll the recurrence.

1. $a_0=3,\ a_n=a_{n-1}+4$: $a_5$? - $3+5\cdot4=23$. **Answer:** 23.
2. Does unrolling require storing all previous values? - No for this linear case; just accumulate. **Answer:** No.

### Strong induction needs enough consecutive base cases when the step reaches back. If the step uses $n-d$, you need $d$ consecutive base cases.

1. Step reaches back $2$ (Fibonacci): how many base cases? - Two ($F_0,F_1$). **Answer:** 2.
2. One base case suffices if the step reaches back $1$? - Yes: ordinary induction. **Answer:** Yes.

## Formulas

| Formula | When to use |
|---|---|
| $[P(b)\land\forall k\ge b\,(P(k)\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | Apply ordinary induction (matematisk induktion). |
| $[P(b)\land\forall k\ge b\,((\forall b\le j\le k\,P(j))\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | Apply strong induction (stærk induktion). |
| $P(k)\Rightarrow P(k+1)$ | State the inductive step; assume $P(k)$ for one arbitrary fixed $k$. |
| $a_0=c,\quad a_n=F(a_0,\dots,a_{n-1})$ for $n\ge1$ | Write a recursive definition and check it reduces to smaller indices. |
| $F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2}$ | Recognize or compute Fibonacci numbers; two base values needed. |
| $T(0)=0,\quad T(n)=2T(n-1)+1$ | Tower of Hanoi recurrence; solution $T(n)=2^n-1$. |
| $\displaystyle\sum_{k=1}^{n}k=\frac{n(n+1)}2$ | Prove a summation identity by induction. |
| $\displaystyle\sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}6$ | Prove a square-sum identity by induction. |
| $\displaystyle\sum_{k=0}^{n}r^k=\frac{r^{n+1}-1}{r-1}\ (r\ne1)$ | Prove or use a geometric-sum formula; separate case $r=1$. |
| $f(k+1)-f(k)$ divisible by $m$ using $P(k)$ | Prove divisibility $m\mid f(n)$ by induction. |
| $(k+1)!=(k+1)k!$ and $(k+1)2^k>2^{k+1}$ for $k$ large | Prove factorial/exponential inequalities by induction. |
| Structural induction: base constructors + preservation step | Prove properties of recursively defined sets/strings/trees. |
| Minimal counterexample / least element | Well-ordering form of induction; equivalent to mathematical induction. |

## Worked example

**Example 1 — evaluate a recurrence.** Let

$$
a_0=2,\qquad a_1=3,
$$

and, for $n\ge2$,

$$
a_n=
\begin{cases}
a_{n-1}+n, & n\text{ even},\\
a_{n-1}+2a_{n-2}, & n\text{ odd}.
\end{cases}
$$

The options for $a_5$ are $15,\ 25,\ 37,\ 43$.

**Solution.**

Fill a table; never try to compute $a_5$ in one line from the recurrence.

$$
\begin{array}{c|c|l}
n & a_n & \text{calculation}\\ \hline
0 & 2 & \text{given}\\
1 & 3 & \text{given}\\
2 & 5 & a_1+2=3+2\\
3 & 11 & a_2+2a_1=5+2\cdot3\\
4 & 15 & a_3+4=11+4\\
5 & 37 & a_4+2a_3=15+2\cdot11
\end{array}
$$

Thus $a_5=37$, so the correct choice is **$37$**. The likely distractor $43$ comes from using $a_5=a_4+2a_2=15+10$ instead of the required $a_5=a_4+2a_3$.

**Example 2 — induction proof.** Prove for every $n\ge0$ that

$$
\sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}6.
$$

**Proof.**

**Base case ($n=0$).** The left side is the empty sum $0$, and

$$
\frac{0(0+1)(2\cdot0+1)}6=0.
$$

Thus $P(0)$ is true.

**Inductive step.** Assume for an arbitrary $k\ge0$ that

$$
\sum_{j=1}^{k}j^2=\frac{k(k+1)(2k+1)}6.
$$

This is the induction hypothesis. Then

$$
\begin{aligned}
\sum_{j=1}^{k+1}j^2
&=\left(\sum_{j=1}^{k}j^2\right)+(k+1)^2\\
&=\frac{k(k+1)(2k+1)}6+(k+1)^2\\
&=\frac{(k+1)\bigl(k(2k+1)+6(k+1)\bigr)}6\\
&=\frac{(k+1)(2k^2+7k+6)}6\\
&=\frac{(k+1)(k+2)(2k+3)}6.
\end{aligned}
$$

The final expression is exactly the claimed formula with $n=k+1$. Therefore $P(k+1)$ follows from $P(k)$, and by mathematical induction the identity holds for every $n\ge0$.

## Calculator

```python
from discrete_tools import recursive_piecewise_value

a5 = recursive_piecewise_value(
    n=5,
    initial_values={0: 2, 1: 3},
    even_rule=lambda n, a: a(n - 1) + n,
    odd_rule=lambda n, a: a(n - 1) + 2 * a(n - 2),
)

print(a5)  # 37
```

## Common exam traps

- Using base case $n=1$ for a statement that includes $n=0$. The domain must be checked.
- Proving $P(k)$ again in the inductive step instead of proving $P(k+1)$.
- Assuming the claim for every $n$ in the induction hypothesis. Ordinary induction assumes only one arbitrary $k$; strong induction assumes all earlier cases.
- Forgetting to use the induction hypothesis in the inductive step.
- Writing a circular argument such as “assume $P(k+1)$, and therefore $P(k+1)$.”
- Treating evidence from the first few values as a proof. A pattern suggests a conjecture but does not prove it.
- Computing a recurrence out of order. Every recursive call must refer to already computed smaller indices.
- Omitting a base case or giving a recursive rule that can refer to an index at least as large as the current one; then the definition need not terminate.
- Using the wrong recurrence for the odd/even branch. Write the branches down before computing.
- In structural induction, proving only the base elements and forgetting the construction step.
- Induction and well-ordering are unrelated principles. They are equivalent over $\mathbb N$.

## Worked examples

**Example 3 — strong induction: postage stamps.** Prove that every integer $n\ge8$ can be written as $n=3x+5y$ with $x,y\ge0$ integers.

**Statement.** Every amount of at least 8 cents is payable with 3-cent and 5-cent stamps.

**Method.** Strong induction: base cases $8,9,10$; step: add a 3-cent stamp to the representation of $n-3$ (which is $\ge8$ when $n\ge11$).

**Steps.**

1. Base cases: $8=3+5,\ 9=3\cdot3,\ 10=2\cdot5$.
2. Inductive step: assume every $j$ with $8\le j\le k$ is representable ($k\ge10$). For $n=k+1\ge11$, $n-3\ge8$ and $n-3\le k$, so by hypothesis $n-3=3x+5y$; then $n=3(x+1)+5y$.
3. Strong induction concludes all $n\ge8$.

**Answer.** Every $n\ge8$ is representable — exam trap: three consecutive base cases are needed because the step reaches back $3$.

**Example 4 — divisibility by induction.** Prove $3\mid(4^n-1)$ for every $n\ge0$.

**Statement.** $4^n-1$ is divisible by $3$ for all $n\ge0$.

**Method.** Base $n=0$: $4^0-1=0$, divisible by $3$. Step: rewrite $4^{k+1}-1$ using $4^k-1$.

**Steps.**

1. Base: $3\mid0$ ✓.
2. Hypothesis: $3\mid(4^k-1)$, so $4^k-1=3t$.
3. Step:
   $$
   4^{k+1}-1=4\cdot4^k-1=4(4^k-1)+3=4\cdot3t+3=3(4t+1).
   $$
   So $3\mid(4^{k+1}-1)$.

**Answer.** $3\mid(4^n-1)$ for all $n\ge0$ — exam trap: split $4^{k+1}-1$ as $4(4^k-1)+3$ to expose the hypothesis.

**Example 5 — inequality by induction.** Prove $2^n>n$ for every $n\ge0$.

**Statement.** Powers of $2$ strictly exceed their exponent.

**Method.** Base $n=0$; step $2^{k+1}=2\cdot2^k>2k$ and $2k\ge k+1$ for $k\ge1$; handle $k=0$ separately ($2^1=2>1$).

**Steps.**

1. Base: $2^0=1>0$ ✓.
2. Hypothesis $2^k>k$.
3. Step for $k\ge1$: $2^{k+1}=2\cdot2^k>2k\ge k+1$. For $k=0$: $2^1=2>1$ directly.

**Answer.** $2^n>n$ for all $n\ge0$ — exam trap: the step $2k\ge k+1$ fails at $k=0$, so check it separately or start the step at $k\ge1$ with an extra base check.

**Example 6 — structural induction on strings.** Every string built by the rules “$\epsilon$ is a string; if $s$ is a string then $sa$ and $sb$ are strings” has well-defined length $|s|\in\mathbb N$.

**Statement.** The length function is well-defined on all strings generated by these constructors.

**Method.** Base: $|\epsilon|=0$. Step: if $|s|$ is defined, then $|sa|=|sb|=|s|+1$ is defined.

**Steps.**

1. Base element $\epsilon$: length $0$ ✓.
2. Constructor step: appending one letter adds exactly $1$ to the length; since $|s|$ is defined by hypothesis, $|sa|,|sb|$ are defined.
3. Structural induction: length is defined for every generated string.

**Answer.** Well-defined — exam trap: every constructor must be covered in the step; omitting one constructor leaves the proof incomplete.

## Related

- Cheatsheet: `../cheatsheets/induction-and-recursion.md`
- Exams: `../exams/e21.md`, `../exams/e22.md`, `../exams/e24.md`
- Guides: `../guides/strong-induction.md`, `../guides/recurrences.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Induction | induktion | A proof method: prove base case $P(b)$ and step $P(k)\Rightarrow P(k+1)$ to conclude $\forall n\ge b\,P(n)$. |
| Induction hypothesis | induktionsantagelsen | The assumption $P(k)$ (ordinary) or $P(b),\dots,P(k)$ (strong) used in the inductive step. |
| Strong induction | stærk induktion | Assume all earlier cases $P(b),\dots,P(k)$ to prove $P(k+1)$; useful when a step reaches back several indices. |
| Recurrence relation | rekursionsrelation | An equation defining $a_n$ from earlier terms, e.g. $a_n=2a_{n-1}+1$ with base $a_0=0$. |
| Base case | basistilfælde | The starting value(s) verified directly; must match the domain of the claim. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Ordinary induction | If $P(b)$ holds and $P(k)\Rightarrow P(k+1)$ for all $k\ge b$, then $\forall n\ge b\,P(n)$. | Standard claims indexed by natural numbers. |
| Strong induction | If $P(b)$ holds and $[P(b)\land\cdots\land P(k)]\Rightarrow P(k+1)$, then $\forall n\ge b\,P(n)$. | Recurrences depending on several earlier terms. |
| Well-ordering | Every nonempty subset of $\mathbb N$ has a least element. | Equivalent to induction; powers minimal-counterexample proofs. |
| Sum of first $n$ integers | $\sum_{k=1}^{n}k=\frac{n(n+1)}2$. | Classic induction base example; arithmetic series. |
| Geometric sum | $\sum_{k=0}^{n}r^k=\frac{r^{n+1}-1}{r-1}$ ($r\ne1$). | Induction proof of closed forms for sums. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Telescoping the inductive step: write $f(k+1)-f(k)$. | Prove $3\mid(2^{2k}-1)$: base $2^0-1=0$; step $2^{2(k+1)}-1=4\cdot2^{2k}-1=4(2^{2k}-1)+3$, divisible by 3. |
| Unrolling a linear recurrence. | $a_n=a_{n-1}+c,\ a_0=A$ unrolls to $a_n=A+cn$. |
| Strong induction base cases. | If a step uses $a_{n-2}$, verify two consecutive bases $a_0,a_1$ before the step. |
| Sum of cubes. | $\sum_{k=1}^{n}k^3=\left(\frac{n(n+1)}2\right)^2$; for $n=3$: $1+8+27=36=6^2$. |
| Bernoulli’s inequality. | $(1+x)^n\ge1+nx$ for $x\ge-1$; induction step multiplies by $(1+x)$. |

## Quick self-check

**Q1.** What must be verified before the inductive step in ordinary induction?

**Answer.** The base case $P(b)$ for the starting value $b$ of the domain.

**Q2.** Prove by induction $\sum_{k=1}^{n}k=\frac{n(n+1)}2$ for $n\ge1$.

**Answer.** Base $n=1$: $1=\frac{1\cdot2}{2}=1$. Step: assume for $k$, then $\sum_{i=1}^{k+1}i=\frac{k(k+1)}2+(k+1)=\frac{(k+1)(k+2)}2$. ✓

**Q3.** Solve $T(0)=0,\ T(n)=2T(n-1)+1$.

**Answer.** $T(n)=2^n-1$ (Tower of Hanoi; unroll: $T(n)=2^nT(0)+(2^n-1)=2^n-1$).

**Q4.** In strong induction, how many earlier cases may be assumed?

**Answer.** All earlier cases $P(b),\dots,P(k)$ (not just $P(k)$).

**Q5.** Prove $2^n>n$ for all $n\ge0$ by induction.

**Answer.** Base $n=0$: $1>0$. Step: $2^{k+1}=2\cdot2^k>2k\ge k+1$ for $k\ge1$; check $k=0\to1$ separately ($2>1$). ✓
