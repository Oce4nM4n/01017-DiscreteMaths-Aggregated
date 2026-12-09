# Euclidean algorithm — guided walkthrough

## The question

Given two positive integers $a$ and $b$, how do you compute $\gcd(a,b)$, find Bézout coefficients $u,v$ with $\gcd(a,b)=u a+v b$, solve a linear Diophantine equation $a x+b y=c$, and find a modular inverse? The same division-with-remainder idea also computes polynomial greatest common divisors over $\mathbb Q$, $\mathbb F_p$, and $\mathbb Z[x]$.

## Why it comes up on the exam

The 01017 exam asks for gcds, Bézout identities, linear congruences $a x\equiv b\pmod m$, and modular inverses — all under the topic slug `number-theory` (with `congruences` for the modular-inverse side). The polynomial variant sits under `polynomials`. One algorithm, several exam questions.

## The method

**Euclid's step:** divide $a$ by $b$ to get $a=q b+r$ with $0\le r<b$. Then $\gcd(a,b)=\gcd(b,r)$ because the common divisors are unchanged. Repeat until the remainder is $0$; the last nonzero remainder is the gcd.

**Extended (Bézout):** back-substitute through the division chain to write the gcd as $u a+v b$.

**Linear congruence $a x\equiv b\pmod m$:** let $d=\gcd(a,m)$. Solutions exist iff $d\mid b$; then there are $d$ solutions modulo $m$, given by $x\equiv x_0\pmod{m/d}$.

**Modular inverse:** when $\gcd(a,m)=1$, the Bézout coefficient of $a$ (modulo $m$) is $a^{-1}\bmod m$.

## Worked solution

### Example 1 — gcd and Bézout for (252, 105)

Division chain:

| dividend | q | divisor | remainder | next pair |
|---|---|---|---|---|
| 252 | 2 | 105 | 42 | (105, 42) |
| 105 | 2 | 42 | 21 | (42, 21) |
| 42 | 2 | 21 | 0 | (21, 0) |

Last nonzero remainder: $\gcd(252,105)=21$.

Back-substitution:
$$
\begin{aligned}
42 &= 252 - 2\cdot 105\\
21 &= 105 - 2\cdot 42\\
   &= 105 - 2(252 - 2\cdot 105)\\
   &= 5\cdot 105 - 2\cdot 252.
\end{aligned}
$$

So $21 = (-2)\cdot 252 + 5\cdot 105$: Bézout coefficients $u=-2$, $v=5$.

### Example 2 — gcd and Bézout for (414, 662)

$$
\begin{aligned}
662 &= 1\cdot 414 + 248\\
414 &= 1\cdot 248 + 166\\
248 &= 1\cdot 166 + 82\\
166 &= 2\cdot 82 + 2\\
82  &= 41\cdot 2 + 0
\end{aligned}
$$

So $\gcd(414,662)=2$. Back-substituting gives $2 = 8\cdot 414 + (-5)\cdot 662$. Check: $8\cdot 414 - 5\cdot 662 = 3312-3310 = 2$. ✓

### Example 3 — solving $240x+46y=12$

$\gcd(240,46)=2$, and $2\mid 12$ so solutions exist. From the table, $2 = (-9)\cdot 240 + 47\cdot 46$ (one Bézout pair). Multiply by $12/2=6$:

$$x_0 = -54,\qquad y_0 = 282.$$

Check: $240(-54)+46(282) = -12960+12972 = 12$. ✓ All solutions: $x=-54+23t$, $y=282-120t$.

### Example 4 — modular inverse of 5 mod 21

$$
21 = 4\cdot 5 + 1,\qquad 5 = 5\cdot 1 + 0
$$

so $\gcd(5,21)=1$ and $1 = 21 - 4\cdot 5$, i.e. $(-4)\cdot 5 + 1\cdot 21 = 1$. Thus $5^{-1}\equiv -4\equiv 17\pmod{21}$. Check: $5\cdot 17 = 85 = 4\cdot 21+1 \equiv 1\pmod{21}$. ✓

### Example 5 — polynomial gcd over $\mathbb Q$

$\gcd(x^2-1,\ x^3-1)$ over $\mathbb Q[x]$:

$$
x^3-1 = (x+1)(x^2-1) + (x-1),\qquad x^2-1 = (x+1)(x-1) + 0.
$$

So the monic gcd is $x-1$. Bézout: $(-x)(x^2-1)+1\cdot(x^3-1) = x-1$. ✓

## Your turn

1. Find $\gcd(144,60)$ and Bézout coefficients $u,v$ with $144u+60v=\gcd(144,60)$.
2. Find the modular inverse of $7$ modulo $26$.
3. Solve the linear congruence $18x\equiv 12\pmod{30}$.
4. Find the monic polynomial gcd of $x^2-1$ and $x^3-1$ over $\mathbb Q$ (same as Example 5 — state it and verify one Bézout pair).

<details>
<summary>Answers</summary>

1. Chain: $144=2\cdot60+24$, $60=2\cdot24+12$, $24=2\cdot12+0$, so $\gcd=12$. Back-substitute: $12=60-2\cdot24=60-2(144-2\cdot60)=5\cdot60-2\cdot144$. So $u=-2$, $v=5$: $-2\cdot144+5\cdot60=-288+300=12$. ✓
2. $26=3\cdot7+5$, $7=1\cdot5+2$, $5=2\cdot2+1$, so $1=5-2\cdot2=5-2(7-1\cdot5)=3\cdot5-2\cdot7=3(26-3\cdot7)-2\cdot7=3\cdot26-11\cdot7$. Hence $7^{-1}\equiv -11\equiv 15\pmod{26}$. Check: $7\cdot15=105=4\cdot26+1$. ✓ Answer: **15**.
3. $d=\gcd(18,30)=6$, and $6\mid 12$, so solutions exist. Period $=30/6=5$. Reduced: $3x\equiv2\pmod5$; $3^{-1}\equiv2\pmod5$, so $x\equiv2\cdot2=4\pmod5$. Answer: $x\equiv\mathbf4\pmod{\mathbf5}$ (i.e. $4,9,14,19,24\pmod{30}$).
4. Monic gcd: **$x-1$**. Bézout pair: $(-x)(x^2-1)+1\cdot(x^3-1)=x-1$. ✓

</details>

## Formulae used

- Division with remainder: $a = q\,b + r$ with $0\le r<b$; $q,r$ unique for $b\ne0$.
- Euclidean step: $\gcd(a,b)=\gcd(b,\,a\bmod b)$ — the common-divisor set is unchanged by $(a,b)\mapsto(b,a\bmod b)$.
- GCD = last nonzero remainder of the division chain.
- Bézout identity: $\gcd(a,b)=u\,a+v\,b$; back-substitution carries $r_k=s_k a+t_k b$ through the chain.
- Linear Diophantine equation $a x+b y=c$: solvable in integers iff $d=\gcd(a,b)\mid c$; if $(x_0,y_0)$ is one solution, all solutions are $x=x_0+\frac{b}{d}t$, $y=y_0-\frac{a}{d}t$.
- Linear congruence $a x\equiv b\pmod m$: solvable iff $\gcd(a,m)\mid b$; then $d=\gcd(a,m)$ solutions mod $m$, given by $x\equiv x_0\pmod{m/d}$.
- Modular inverse: if $\gcd(a,m)=1$, the Bézout coefficient of $a$ (mod $m$) is $a^{-1}\bmod m$.
- Polynomial division over a field: $f=qg+r$ with $\deg r<\deg g$; same step $\gcd(f,g)=\gcd(g,\,f\bmod g)$ terminates as degrees strictly decrease; gcd defined up to nonzero scalar, normalize to monic for uniqueness.
- Gauss's lemma over $\mathbb Z[x]$: $\gcd_{\mathbb Z[x]}(f,g)=\gcd(c(f),c(g))\cdot h$ where $h$ is the primitive-part gcd over $\mathbb Q[x]$.

## Additional worked examples

### Example 6 — solving $252x+105y=22$ (no solution)

From Example 1, $\gcd(252,105)=21$. Since $21\nmid 22$, the equation $252x+105y=22$ has **no integer solutions**: every value of $252x+105y$ is a multiple of 21.

### Example 7 — modular inverse of $7$ mod $17$

We want $7x\equiv1\pmod{17}$, i.e. $7x+17y=1$. The division chain on $(17,7)$:

$$17=2\cdot7+3,\qquad 7=2\cdot3+1,\qquad 3=3\cdot1+0$$

so $\gcd(17,7)=1$. Back-substitute: $1=7-2\cdot3=7-2(17-2\cdot7)=5\cdot7-2\cdot17$. Reducing mod 17: $5\cdot7\equiv1\pmod{17}$, so $7^{-1}\equiv5\pmod{17}$. Check: $7\cdot5=35=2\cdot17+1$. ✓

### Example 8 — exam-style MCQ: monic gcd over $\mathbb Q$

**Question.** Let $f(x)=x^2-1$ and $g(x)=x^3-1$ over $\mathbb Q[x]$. Which is the monic gcd of $f$ and $g$?

- (A) $x-1$
- (B) $2x-2$
- (C) $x+1$
- (D) $x^2-1$

**Solution.** $f(x)=(x-1)(x+1)$ and $g(x)=(x-1)(x^2+x+1)$. The only common factor is $x-1$. Over $\mathbb Q[x]$ the gcd is unique only up to a nonzero scalar, so both (A) and (B) divide both polynomials — but only (A) is monic (leading coefficient 1), which is the canonical form. (C) does not divide $g$; (D) does not divide $g$.

**Answer: (A).**

## Common traps

- **Stopping too early.** The algorithm ends when the remainder is $0$; the gcd is the *previous* (last nonzero) remainder, not the zero.
- **Sign slips in back-substitution.** Carry the parentheses carefully; verify $u a+v b=\gcd$ at the end — the demo's check line does this for you.
- **Congruence existence condition.** $a x\equiv b\pmod m$ has solutions only if $\gcd(a,m)\mid b$; otherwise none.
- **Inverse needs coprimality.** $a^{-1}\bmod m$ exists only when $\gcd(a,m)=1$.
- **Polynomial gcds are only up to a scalar.** Over a field, normalize to monic for a unique answer; over $\mathbb Z[x]$ use Gauss's lemma (content × primitive part).

## Exam traps

- **The $(a,b)\mapsto(b,a\bmod b)$ step preserves the *entire set* of common divisors** — not just their count, not just "a divisor." That's why the last nonzero remainder is *the* gcd, not merely *a* common divisor.
- **Bézout coefficients are not unique** — adding $(b/d)t$ to $u$ and subtracting $(a/d)t$ from $v$ (with $d=\gcd(a,b)$) gives another valid pair. Don't assume the algorithm's output is the only one.
- **$ax+by=c$ solvability is $\gcd(a,b)\mid c$** — check divisibility before hunting for a solution.
- **Modular inverse exists iff $\gcd(a,m)=1$** — the Bézout coefficient of $a$ in $u a+v m=1$ is $a^{-1}\bmod m$.
- **Polynomial gcd over a field is only up to scalar** — always normalize to monic for the canonical answer; over $\mathbb Z[x]$ the plain algorithm can fail entirely (needs Gauss's lemma).

## Related

- Topic guide: [Number Theory](../topics/number-theory.md)
- Cheatsheet: [Number Theory](../cheatsheets/number-theory.md)
- Topic guide: [Congruences](../topics/congruences.md) — modular inverse connects here
- Workthrough: [01017 E23 Exam, question 25 — derangements](../workthroughs/e23-q25.md) (uses similar counting-with-symmetry ideas)
- Other guides: [inclusion-exclusion-applications](./inclusion-exclusion-applications.md) (Bézout → linear congruences), [circular-seating](./circular-seating.md) (symmetry/divide-out pattern)

## Calculator

```python
from discrete_tools import extended_euclidean_table, solve_linear_congruence, mod_inverse

# Example 1: extended Euclidean table for (252, 105) -> gcd 21, Bézout 21 = (-2)·252 + (5)·105
extended_euclidean_table(252, 105)

# Example 3: solve 18x ≡ 12 (mod 30) -> residue 4 mod 5
print(solve_linear_congruence(18, 12, 30))   # -> (4, 5)

# Example 7: modular inverse of 7 mod 17 -> 5 (since 7*5 = 35 ≡ 1 mod 17)
print(mod_inverse(7, 17))                    # -> 5
```
