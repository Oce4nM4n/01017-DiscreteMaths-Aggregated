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

## Key theorems

| Theorem | Statement (with hypotheses) | When you need it |
|---|---|---|
| Weak induction principle | $[P(b)\land\forall k\ge b(P(k)\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | Standard one-variable induction. |
| Strong induction principle | $[P(b)\land\forall k\ge b((\forall b\le j\le k\,P(j))\Rightarrow P(k+1))]\Rightarrow\forall n\ge b\,P(n)$ | When step needs multiple previous cases. |
| Induction on $\mathbb N\times\mathbb N$ | Lexicographic order is well-founded; strengthen hypothesis to "all smaller pairs" | Two-variable recursions (grid paths, Ackermann). |
| Recursive definition well-definedness | Base cases cover minimal elements; each rule reduces argument | Check a recursive definition terminates. |
| Induction $\iff$ Well-ordering | The two principles are logically equivalent | Foundational justification. |
| Recurrence evaluation | Fill table from smallest indices upward | Compute $a_n$ from recurrence without guessing closed form. |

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

## Related

- Topic guide: `/topics/induction-and-recursion/`
- Guide: `/guides/generalized-induction/`
- Guide: `/guides/euclidean-algorithm/` (EEA uses recursive structure)
- Exam index: `/exams/`
- Calculator: `/calculators/`
