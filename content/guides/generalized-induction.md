# Generalized induction — guided walkthrough

## The question

How do you prove a claim about a recursively defined quantity on pairs $(m,n)\in\mathbb N\times\mathbb N$ (or $\mathbb Z^+\times\mathbb Z^+$), where the recursive step refers to several "smaller" pairs? Ordinary induction on one variable isn't enough — you need induction on a well-founded order, here the lexicographic order.

## Why it comes up on the exam

The 01017 exam includes induction questions where the claim is naturally indexed by two variables (grid paths, two-variable recursions, Ackermann-style functions, termination of algorithms on pairs). These live under the topic slug `induction-and-recursion`. The method: strengthen the induction hypothesis to "all smaller pairs," then do the case split that mirrors the recursive definition.

## The method

1. **Choose the well-founded order.** For $\mathbb N\times\mathbb N$ use lexicographic order: $(a,b)<(c,d)$ iff $a<c$, or $a=c$ and $b<d$. Every non-empty set of pairs has a least element, so induction is valid.
2. **State the strengthened hypothesis.** Assume the claim holds for *all* pairs lexicographically smaller than $(m,n)$ — not just the immediate predecessor.
3. **Prove the base cases.** The minimal pairs (e.g. $(0,n)$ for all $n$, and $(m,0)$ for all $m$) need direct verification.
4. **Inductive step.** For $(m,n)$, write the recursive definition and apply the hypothesis to each recursive call, each of which is on a lexicographically smaller pair. The case split mirrors the recursive definition (even/odd, $m=0$ vs $m>0$, etc.).
5. **Conclude.** Since every pair is reached by finitely many smaller steps, the claim holds everywhere.

## Worked solution

### Example 1 — grid-path recursion

Define $f(m,n)$ by $f(0,n)=1$, $f(m,0)=1$, and $f(m,n)=f(m-1,n)+f(m,n-1)$ for $m,n\ge1$. Claim: $f(m,n)=\binom{m+n}{m}$.

**Base cases.** $(0,n)$: $f(0,n)=1=\binom{n}{0}$ ✓. $(m,0)$: $f(m,0)=1=\binom{m}{0}$ ✓. These are the lexicographically minimal pairs with $m=0$ or $n=0$.

**Inductive step.** Assume the formula for all pairs lexicographically smaller than $(m,n)$ with $m,n\ge1$. Both $(m-1,n)$ and $(m,n-1)$ are smaller than $(m,n)$ (first coordinate drops, or first coordinate equal and second drops), so:

$$
\begin{aligned}
f(m,n)
&= f(m-1,n)+f(m,n-1)\\
&= \binom{(m-1)+n}{m-1}+\binom{m+(n-1)}{m}\\
&= \binom{m+n-1}{m-1}+\binom{m+n-1}{m}\\
&= \binom{m+n}{m}
\end{aligned}
$$

by Pascal's rule. ✓ Claim proved for all $m,n$.

Check $f(2,2)=\binom42=6$: $f(1,1)=f(0,1)+f(1,0)=1+1=2$, $f(2,1)=f(1,1)+f(2,0)=2+1=3$, $f(1,2)=f(0,2)+f(1,1)=1+2=3$, so $f(2,2)=f(1,2)+f(2,1)=3+3=6$. ✓

### Example 2 — lexicographic order itself

List all pairs $(m,n)$ with $0\le m,n\le2$ in lexicographic order and mark those smaller than $(2,1)$.

Lex order compares the first coordinate first:
$$(0,0)<(0,1)<(0,2)<(1,0)<(1,1)<(1,2)<(2,0)<(2,1)<(2,2).$$

Pairs smaller than $(2,1)$: $(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0)$ — seven pairs. The key point: all pairs with first coordinate $0$ or $1$ come before any pair with first coordinate $2$, and among first coordinate $2$, only $(2,0)$ precedes $(2,1)$.

This is exactly why the inductive step for $f(2,1)$ may use $f(1,2)$ (first coordinate $1<2$) — the hypothesis covers *all* smaller pairs, not just those with both coordinates smaller.

### Example 3 — a two-variable recursion with parity split

Define $g(m,n)$ by $g(0,0)=0$, and for $(m,n)\ne(0,0)$:
$$g(m,n)=\begin{cases}
g(m-1,n)+1,&m>0,\\
g(0,n-1)+1,&m=0,\ n>0.
\end{cases}$$
Claim: $g(m,n)=m+n$ (this is just the recursion distance to $(0,0)$).

**Base case.** $(0,0)$: $g(0,0)=0=0+0$ ✓.

**Inductive step.** Assume true for all pairs lexicographically smaller than $(m,n)$.
- Case $m>0$: then $(m-1,n)$ is smaller, so $g(m,n)=g(m-1,n)+1=((m-1)+n)+1=m+n$ ✓.
- Case $m=0,n>0$: then $(0,n-1)$ is smaller (same first coordinate, smaller second), so $g(m,n)=g(0,n-1)+1=(0+(n-1))+1=n=m+n$ ✓.

Claim proved.

## Your turn

1. Using the lexicographic order on $\{(m,n):0\le m,n\le2\}$, list the pairs smaller than $(1,2)$.
2. Define $h(m,n)$ by $h(0,n)=n+1$, $h(m,0)=1$, and $h(m,n)=h(m-1,n)+h(m,n-1)$ for $m,n\ge1$. Guess and verify $h(2,2)$ by computing the recursion tree (no closed form required — just the value).
3. In the proof of Example 1, which pairs does the inductive step for $f(2,1)$ legitimately appeal to?

<details>
<summary>Answers</summary>

1. Lex order: compare first coordinate. Pairs with first coordinate $0$ come first: $(0,0),(0,1),(0,2)$. Then first coordinate $1$, second less than $2$: $(1,0),(1,1)$. So smaller than $(1,2)$: $\{(0,0),(0,1),(0,2),(1,0),(1,1)\}$ — five pairs.
2. $h(1,1)=h(0,1)+h(1,0)=(1+1)+1=3$; $h(2,1)=h(1,1)+h(2,0)=3+1=4$; $h(1,2)=h(0,2)+h(1,1)=(2+1)+3=6$; $h(2,2)=h(1,2)+h(2,1)=6+4=\mathbf{10}$.
3. The step for $f(2,1)$ uses $f(1,1)$ and $f(2,0)$. Both are lexicographically smaller than $(2,1)$: $f(1,1)$ has first coordinate $1<2$; $f(2,0)$ has first coordinate equal ($2$) and second coordinate $0<1$. So the strengthened hypothesis ("all smaller pairs") covers both.

</details>

## Formulae used

- Lexicographic order on $\mathbb N\times\mathbb N$: $(a,b)<(c,d)$ iff $a<c$, or $a=c$ and $b<d$; it is well-founded (every descending chain is finite), so induction on it is legitimate.
- Strengthened hypothesis: assume the claim for *all* pairs lexicographically smaller than $(m,n)$.
- Base cases: both "edges" $(0,n)$ for all $n$ and $(m,0)$ for all $m$ must be checked directly.
- Inductive step: apply the hypothesis to every recursive call; each call is on a lexicographically smaller pair; the case split mirrors the recursive definition.
- Pascal's rule: $\binom{m+n-1}{m-1}+\binom{m+n-1}{m}=\binom{m+n}{m}$.

## Additional worked examples

### Example 4 — lexicographic vs componentwise order

Define $p(m,n)$ by $p(0,n)=1$, $p(m,0)=1$, and $p(m,n)=p(m-2,n)+p(m,n-3)$ for $m,n$ large enough (treat out-of-range calls as 0). **Claim:** ordinary induction on $m$ alone fails: the call $p(m,n-3)$ has the same first coordinate $m$, so it is *not* covered by "assume true for $m-1$." Lexicographic order covers it: $(m,n-3)<(m,n)$ since first coordinates are equal and $n-3<n$. So prove base cases on the edges and induct on the lexicographic order instead.

### Example 5 — exam-style MCQ: which pairs are smaller

**Question.** In the lexicographic order on $\mathbb N\times\mathbb N$, which of these pairs is smaller than $(3,2)$?

- (A) $(4,0)$
- (B) $(3,5)$
- (C) $(2,100)$
- (D) $(3,2)$

**Solution.** Lex order compares the first coordinate first: $(a,b)<(3,2)$ iff $a<3$, or $a=3$ and $b<2$.
- (A) $(4,0)$: $4>3$, so larger. ✗
- (B) $(3,5)$: first coordinate equal, but $5>2$, so larger. ✗
- (C) $(2,100)$: $2<3$, so smaller regardless of the second coordinate. ✓
- (D) equal to $(3,2)$, not smaller. ✗

**Answer: (C).** This is precisely why the strengthened hypothesis "all smaller pairs" lets Example 1's step for $f(2,1)$ appeal to $f(1,2)$ — first coordinate $1<2$ wins even though the second coordinate is bigger.

## Exam traps

- **Inducting on only one variable.** Assuming the claim for $(m-1,n)$ is not enough if the recursion also calls $f(m,n-1)$; you need the hypothesis for *all* lexicographically smaller pairs.
- **Picking the wrong order.** Lexicographic order works because the first coordinate decreases in the $f(m-1,n)$ call; match the order to how your recursion shrinks.
- **Missing base cases.** On $\mathbb N\times\mathbb N$ there are two edges ($m=0$ for all $n$, and $n=0$ for all $m$); both must be checked directly.
- **Assuming well-foundedness without comment.** State that lexicographic order is well-founded — that's what legitimizes the induction.

## Related

- Topic guide: [Induction and recursion](../topics/induction-and-recursion.md)
- Cheatsheet: [Induction and recursion](../cheatsheets/induction-and-recursion.md)
- Other guides: [inclusion-exclusion-applications](./inclusion-exclusion-applications.md) (another strengthened-hypothesis style argument), [partitions-in-combinatorics](./partitions-in-combinatorics.md) (recursions with smaller subproblems)

## Calculator

- **Inducting on only one variable.** Assuming the claim for $(m-1,n)$ is not enough if the recursion also calls $f(m,n-1)$; you need the hypothesis for *all* lexicographically smaller pairs.
- **Picking the wrong order.** Lexicographic order works because the first coordinate decreases in the $f(m-1,n)$ call; if your recursion decreases the second coordinate first, choose the order that matches (or use product order / a suitable measure).
- **Missing base cases.** On $\mathbb N\times\mathbb N$ there are two "edges" ($m=0$ for all $n$, and $n=0$ for all $m$); both must be checked directly.
- **Assuming well-foundedness without comment.** State that you're using lexicographic order, which is well-founded (every descending chain is finite) — that's what makes the induction legitimate.

## Calculator

```python
from discrete_tools import binomial_coefficient, induction_base_and_step

# Example 1 closed form: f(m,n) = C(m+n, m); check f(2,2) = C(4,2) = 6.
print(binomial_coefficient(4, 2))   # -> 6

# Spot-check the closed form along the diagonal m=n=k: C(2k, k).
info = induction_base_and_step(lambda k: binomial_coefficient(2 * k, k), n_max=4)
print(info["values"])   # -> [1, 2, 6, 20, 70]
```

