# Induction and Recursion cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Mathematical induction | matematisk induktion | Proof method: base case + inductive step $\Rightarrow$ all $n\ge b$. |
| Base case | basistilfælde / starttilfælde | Verify $P(b)$ for the smallest $n$ in the domain. |
| Inductive step | induktionsskridt | Prove $P(k) \Rightarrow P(k+1)$ (weak) or $(\forall j\le k\,P(j)) \Rightarrow P(k+1)$ (strong). |
| Induction hypothesis | induktionshypotese | The assumption $P(k)$ (weak) or $\forall j\le k\,P(j)$ (strong) used in the step. |
| Strong induction | stærk induktion | May assume $P(j)$ for all $b\le j\le k$ to prove $P(k+1)$. |
| Well-ordering principle | velordningsprincippet | Every nonempty $\subseteq\mathbb N$ has a least element; equivalent to induction. |
| Recursive definition | en rekursiv definition | Base values + rule reducing each new argument to smaller arguments. |
| Recurrence relation | en rekurrence | Equation defining sequence in terms of previous terms. |
| Structural induction | strukturel induktion | Prove property for base elements, then show constructors preserve it. |
| Lexicographic order | leksikografisk orden | $(a,b)<(c,d)$ iff $a<c$ or ($a=c$ and $b<d$); well-founded on $\mathbb N^2$. |
| Generalized induction | generaliseret induktion | Induction on a well-founded order (not just $\mathbb N$). |
| Well-founded relation | velgrundet relation | A relation with no infinite descending chains; every nonempty subset has a minimal element. |
| Recursive step | rekursivt skridt | The rule that defines $f(n)$ in terms of values at smaller arguments. |
| Closed form | lukket form | An expression for $a_n$ not involving earlier terms (e.g., $a_n=2^n-1$). |
| Homogeneous linear recurrence | homogen lineær rekurrence | $a_n = c_1 a_{n-1}+\cdots+c_k a_{n-k}$ with constant coefficients. |
| Characteristic polynomial | karakteristisk polynomium | $r^k - c_1 r^{k-1}-\cdots-c_k$; roots give closed-form solutions. |

## Key theorems

| Theorem | Statement (with hypotheses) | When you need it |
|---|---|---|
| Weak induction principle | $[P(b)\land\forall k\ge b(P(k)\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | Standard one-variable induction. |
| Strong induction principle | $[P(b)\land\forall k\ge b((\forall b\le j\le k\,P(j))\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | When step needs multiple previous cases. |
| Induction on $\mathbb N\times\mathbb N$ | Lexicographic order is well-founded; strengthen hypothesis to "all smaller pairs" | Two-variable recursions (grid paths, Ackermann). |
| Recursive definition well-definedness | Base cases cover minimal elements; each rule reduces argument | Check a recursive definition terminates. |
| Induction $\iff$ Well-ordering | The two principles are logically equivalent | Foundational justification. |
| Recurrence evaluation | Fill table from smallest indices upward | Compute $a_n$ from recurrence without guessing closed form. |
| Summation by induction | To prove $\sum_{i=1}^n f(i)=g(n)$, verify base and show $g(k+1)-g(k)=f(k+1)$. | Standard summation induction template. |
| Divisibility induction | To prove $d\mid f(n)$ for all $n$, show base and $f(k+1)-f(k)$ divisible by $d$ given $d\mid f(k)$. | Prove divisibility statements by induction. |
| Inequality induction | To prove $f(n)<g(n)$, verify base and use $P(k)$ to bound $f(k+1)$. | Prove inequalities holding for all large $n$. |
| Strong induction for recurrences | To prove closed form of $a_n=F(a_0,\dots,a_{n-1})$, assume formula holds for all indices $<n$. | Solve linear recurrences by induction. |
| Well-founded induction | If $\prec$ is well-founded and $(\forall y\prec x\,P(y))\Rightarrow P(x)$ for all $x$, then $\forall x\,P(x)$. | Induction beyond $\mathbb N$ (trees, DAGs, lexicographic orders). |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $P(b) \land \forall k\ge b\,(P(k)\Rightarrow P(k+1)) \Rightarrow \forall n\ge b\,P(n)$ | Weak induction schema. |
| $P(b) \land \forall k\ge b\,((\forall b\le j\le k\,P(j))\Rightarrow P(k+1)) \Rightarrow \forall n\ge b\,P(n)$ | Strong induction schema. |
| $P(k) \Rightarrow P(k+1)$ | Inductive step; assume $P(k)$ for arbitrary fixed $k$. |
| $a_0=c,\ a_n=F(a_0,\dots,a_{n-1})\ (n\ge1)$ | Recursive definition; must reduce to smaller indices. |
| $F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2}$ | Fibonacci recurrence. |
| $\sum_{k=1}^n k = n(n+1)/2$ | Summation identity to prove by induction. |
| $\sum_{k=1}^n k^2 = n(n+1)(2n+1)/6$ | Square sum identity. |
| $\sum_{k=0}^n r^k = (r^{n+1}-1)/(r-1)$ for $r\ne1$ | Geometric sum formula. |
| $T(0)=0,\ T(n)=2T(n-1)+1$ | Tower of Hanoi; closed form $T(n)=2^n-1$. |
| Lexicographic: $(a,b)<(c,d) \iff a<c \lor (a=c\land b<d)$ | Well-founded order for 2D induction. |
| $\sum_{k=1}^n k^3 = \bigl(n(n+1)/2\bigr)^2$ | Cube sum identity. |
| $\sum_{k=0}^n r^k = (r^{n+1}-1)/(r-1)$ for $r\ne1$ | Geometric sum formula. |
| $T(0)=0,\ T(n)=2T(n-1)+1$ | Tower of Hanoi; closed form $T(n)=2^n-1$. |
| Characteristic root formula | $a_n = \sum_i c_i r_i^n$ where $r_i$ are distinct roots of characteristic polynomial. | Closed form for homogeneous linear recurrence. |
| Summation difference template | $g(k+1)-g(k)=f(k+1)$ verifies $\sum_{i=1}^n f(i)=g(n)$. | Check summation induction step. |

## Identities & manipulation techniques

- **Weak induction recipe**:
  1. State $P(n)$ clearly.
  2. Base case: Verify $P(b)$ (often $n=0$ or $n=1$; check domain).
  3. Inductive step: "Assume $P(k)$ for arbitrary $k\ge b$." Then prove $P(k+1)$ using $P(k)$.
  4. Conclude $\forall n\ge b\,P(n)$.
- **Strong induction recipe**: Same, but hypothesis is "Assume $P(j)$ for ALL $b\le j\le k$." Use when $P(k+1)$ depends on multiple earlier cases (e.g., $F_n = F_{n-1}+F_{n-2}$).
- **Generalized induction on $\mathbb N^2$**:
  1. Use lexicographic order: $(a,b)<(c,d)$ iff $a<c$ or ($a=c$ and $b<d$).
  2. Base cases: ALL pairs with first coordinate $0$ (i.e., $(0,n)$) AND all with second $0$ ($m,0$).
  3. Strengthen hypothesis: "Assume $P(x,y)$ for ALL $(x,y)$ lexicographically smaller than $(m,n)$."
  4. Inductive step mirrors recursive definition: $f(m,n)$ calls $f(m-1,n)$ and $f(m,n-1)$ — both are smaller.
- **Recursive definition anatomy**: Must have (a) base values for minimal elements, (b) recursive rules that strictly reduce some well-founded measure. Check: every call reaches a base case.
- **Recurrence evaluation**: NEVER compute $a_n$ in one line from recurrence. Fill table from $a_0,a_1,\dots$ upward. Write the parity/condition branches explicitly before computing.
- **Structural induction**: (1) Prove property for base elements of the recursively defined set. (2) For each constructor, assume property holds for components, prove it holds for constructed element.
- **Induction with parameter**: Sometimes prove $\forall n\ge b\, \forall k\, Q(n,k)$ by fixing $k$ and doing induction on $n$, or vice versa.
- **Common sums**: $\sum k = n(n+1)/2$; $\sum k^2 = n(n+1)(2n+1)/6$; $\sum k^3 = (n(n+1)/2)^2$; $\sum r^k = (r^{n+1}-1)/(r-1)$.
- **Calculator**: `recursive_piecewise_value(n=5, initial_values={0:2,1:3}, even_rule=lambda n,a: a(n-1)+n, odd_rule=lambda n,a: a(n-1)+2*a(n-2))` returns 37. `induction_base_and_step(lambda k: binomial_coefficient(2*k,k), n_max=4)` checks closed form.
- **Summation induction shortcut**: To prove $\sum_{i=1}^n f(i)=g(n)$, it suffices to check $g(1)=f(1)$ and $g(k+1)-g(k)=f(k+1)$ — no full $P(k)$ expansion needed.
- **Divisibility induction shortcut**: To show $d\mid f(n)$, prove base and that $f(k+1)-f(k)$ is divisible by $d$ assuming $d\mid f(k)$ (then $f(k+1)=f(k)+(f(k+1)-f(k))$ divisible).
- **Characteristic polynomial method**: For $a_n=c_1a_{n-1}+\cdots+c_ka_{n-k}$, solve $r^k-c_1r^{k-1}-\cdots-c_k=0$; if roots $r_i$ distinct, $a_n=\sum_i C_i r_i^n$, constants from initial conditions.
- **Strong induction for Fibonacci-type**: Hypothesize formula for all indices $<n$, then use two previous values $a_{n-1},a_{n-2}$ to prove for $n$.
- **Well-founded measure**: To prove a recursive algorithm terminates, find a measure (e.g., argument value, sum of arguments) that strictly decreases on each recursive call and is bounded below.
- **Induction with two base cases**: For recurrences depending on $a_{n-1}$ and $a_{n-2}$, verify $P(0)$ and $P(1)$ before the inductive step.

## Common exam traps

- Using base case $n=1$ for statement that includes $n=0$. Check domain!
- Proving $P(k)$ again in inductive step instead of proving $P(k+1)$.
- Assuming claim for all $n$ in hypothesis. Weak induction assumes one arbitrary $k$; strong assumes all earlier.
- Forgetting to USE the induction hypothesis in the inductive step.
- Circular argument: "assume $P(k+1)$, therefore $P(k+1)$."
- Treating first few values as proof. Pattern suggests conjecture; does not prove it.
- Computing recurrence out of order. Every recursive call must refer to already computed smaller indices.
- Omitting base case or giving rule that can refer to index $\ge$ current; definition may not terminate.
- Using wrong branch for odd/even. Write branches down before computing.
- In structural induction, proving only base elements and forgetting construction step.
- Using the wrong recurrence branch for odd/even $n$; write branches explicitly before computing.
- Claiming a closed form from characteristic roots without checking repeated roots (need $n\cdot r^n$ terms).
- Forgetting both base cases $P(0)$ and $P(1)$ when the recurrence uses $a_{n-1}$ and $a_{n-2}$.
- Applying simple induction when the step needs $P(k-1)$ too — use strong induction.
- Treating the inductive hypothesis as proven for all $k$ at once rather than an arbitrary fixed $k$.
- In well-founded induction, failing to show the relation is actually well-founded (no infinite descent).
- Mixing up $P(k)\Rightarrow P(k+1)$ with proving $P(k+1)$ directly without using $P(k)$.

## Quick self-check

1. **Prove** $\sum_{k=1}^n k^2 = n(n+1)(2n+1)/6$ by induction.  
   Answer: Base $n=0$: both sides $0$. Step: assume for $k$, add $(k+1)^2$, simplify to formula with $k+1$.

2. **Evaluate** $a_0=2,a_1=3$, $a_n = a_{n-1}+n$ ($n$ even), $a_n = a_{n-1}+2a_{n-2}$ ($n$ odd). Find $a_5$.  
   Answer: Table: $a_2=5$, $a_3=11$, $a_4=15$, $a_5=37$.

3. **Lexicographic order**: List pairs $(m,n)$ with $0\le m,n\le 2$ smaller than $(2,1)$.  
   Answer: $(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0)$ — 7 pairs.

4. **True/False**: Strong induction assumes $P(k)$ for a single $k$.  
   Answer: False. Strong induction assumes $P(j)$ for ALL $j\le k$.

5. **Calculator**: Run `recursive_piecewise_value(5, {0:2,1:3}, even_rule, odd_rule)` from guide.  
   Answer: Returns 37.

6. **Cube sum**: Prove/verify $\sum_{k=1}^n k^3 = (n(n+1)/2)^2$ at $n=3$.  
   Answer: LHS $1+8+27=36$; RHS $(3\cdot4/2)^2=6^2=36$. Matches.

7. **Divisibility induction**: Prove $3\mid(2^{2n}-1)$ base $n=0$.  
   Answer: $2^0-1=0$, divisible by 3. Base holds.

8. **Characteristic root**: Recurrence $a_n=3a_{n-1}-2a_{n-2}$, $a_0=1,a_1=3$. Closed form?  
   Answer: Characteristic $r^2-3r+2=(r-1)(r-2)$ roots 1,2. $a_n=A\cdot1^n+B\cdot2^n$. $A+B=1,A+2B=3\Rightarrow B=2,A=-1$. $a_n=2\cdot2^n-1=2^{n+1}-1$.

9. **Strong induction need**: Recurrence $a_n=a_{n-1}+a_{n-2}$ needs which prior cases in step?  
   Answer: Both $a_{n-1}$ and $a_{n-2}$, so strong induction (or two base cases) is appropriate.

10. **Well-founded measure**: Recursive function on pairs $(m,n)$ calls $(m-1,n)$ and $(m,n-1)$. Measure?  
    Answer: $m+n$ strictly decreases on each call and is bounded below by 0, so well-founded.

## Related

- Topic guide: `/topics/induction-and-recursion/`
- Guide: `/guides/generalized-induction/`
- Guide: `/guides/euclidean-algorithm/` (EEA uses recursive structure)
- Exam index: `/exams/`
- Calculator: `/calculators/`
