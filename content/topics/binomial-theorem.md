# Binomial Theorem (Binomialformlen)

## Key facts

- The binomial theorem (binomialformlen) says that the coefficient of $x^{n-k}y^k$ in $(x+y)^n$ is $\binom nk$.
- Combinatorially, each term comes from choosing $k$ of the $n$ factors to contribute $y$; the other $n-k$ contribute $x$.
- For a weighted binomial $(ax^p+by^q)^n$, first determine $k$ from the requested exponents, then multiply by $a^k b^{n-k}$.
- The requested monomial must satisfy **both** exponent equations. If the two equations give different $k$, the coefficient is $0$.
- A negative summand contributes its sign: $(-c)^k=(-1)^kc^k$.
- Pascal’s identity is $\binom{n+1}{k}=\binom n{k-1}+\binom nk$.
- Symmetry gives $\binom nk=\binom n{n-k}$.
- Setting $x=y=1$ gives $\sum_{k=0}^n\binom nk=2^n$; setting $x=-1,y=1$ gives $\sum_{k=0}^n(-1)^k\binom nk=0$ for $n>0$.
- Setting $x=1,y=2$ gives $\sum_{k=0}^n2^k\binom nk=3^n$.
- Hockey-stick identity: $\displaystyle\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$.
- Vandermonde’s identity: $\displaystyle\binom{m+n}{r}=\sum_{k=0}^{r}\binom mk\binom n{r-k}$.
- Negative binomial (for formal series): $\displaystyle(1-x)^{-r}=\sum_{k\ge0}\binom{r+k-1}{k}x^k=\sum_{k\ge0}(-1)^k\binom{-r}{k}x^k$.

## Formulae & identities

### The binomial theorem and general term

### Binomial theorem. For any nonnegative integer $n$,

$$
(x+y)^n=\sum_{k=0}^{n}\binom nk x^{n-k}y^k,
$$

where $\binom nk$ is the coefficient of $x^{n-k}y^k$ and counts the choice of $k$ factors contributing $y$.

1. Expand $(x+y)^3$? - $x^3+3x^2y+3xy^2+y^3$. **Answer:** $x^3+3x^2y+3xy^2+y^3$.
2. Coefficient of $x^2y$ in $(x+y)^5$? - $\binom52=10$. **Answer:** 10 — exam trap: match $n-k=2$ so $k=3$... wait, $x^{n-k}y^k=x^2y$ means $n-k=2,k=3$, coefficient $\binom53=\binom52=10$ — either way $\binom5k$ with $k=3$ gives 10; exam trap: $\binom nk$ is symmetric so orientation mistakes often cancel numerically, but not with weighted binomials.

### General term of a weighted binomial. The term choosing $k$ factors of $ax^p$ and $n-k$ factors of $by^q$ is

$$
\binom nk(ax^p)^k(by^q)^{n-k}=\binom nk a^k b^{n-k}x^{pk}y^{q(n-k)}.
$$

1. Coefficient of $x^6$ in $(2x^2+3)^5$? - $pk=6\Rightarrow2k=6\Rightarrow k=3$; coefficient $\binom53 2^3 3^2=10\cdot8\cdot9=720$. **Answer:** 720 — exam trap: remember both $2^k$ and $3^{n-k}$.
3. Coefficient of $x^4y^8$ in $(x^2-2y^2)^6$? - $p=2,q=2$: $2k=4\Rightarrow k=2$; $2(6-k)=8\Rightarrow k=2$; consistent; coefficient $\binom62(1)^2(-2)^4=15\cdot16=240$. **Answer:** 240 — exam trap: both exponent equations must agree; negative summand contributes $(-2)^4=+16$.

### Coefficient non-existence. If the exponent equations give different $k$ (or $k\notin\{0,\dots,n\}$), the coefficient is $0$.

1. Coefficient of $x^5y$ in $(x+y)^4$? - $4-k=5$ impossible. **Answer:** 0 — exam trap: degree must equal $n$; $x^5y$ has degree $6\ne4$.
2. Coefficient of $x^7$ in $(x^2+1)^5$? - $2k=7$ has no integer solution. **Answer:** 0 — exam trap: $k$ must be an integer.

### Sign of a negative summand. $(-c)^k=(-1)^kc^k$; the sign depends on the parity of $k$.

1. $(-3)^4$? - $(-1)^4 3^4=81$. **Answer:** 81.
2. $(-3)^5$? - $-243$. **Answer:** $-243$ — exam trap: odd powers of a negative base stay negative; a common error is dropping the sign.

### Pascal, symmetry, and adjacent coefficients

### Pascal’s identity. $\displaystyle\binom{n+1}{k}=\binom n{k-1}+\binom nk$ for $0\le k\le n$; it builds Pascal’s triangle row by row.

1. $\binom52=\binom41+\binom42$? - $10=4+6$ ✓. **Answer:** Yes — exam trap: Pascal’s identity relates row $n$ to row $n+1$, not two entries in the same row.
2. $\binom{10}{3}=\binom92+\binom93$? - $120=36+84=120$ ✓. **Answer:** 120.

### Symmetry. $\displaystyle\binom nk=\binom n{n-k}$.

1. $\binom{10}{7}$? - $\binom{10}{3}=120$. **Answer:** 120 — exam trap: choose the smaller of $k,n-k$ for computation.
2. $\binom nk=\binom n{n-k}$ always? - Yes for $0\le k\le n$; outside that range coefficients are $0$ by convention. **Answer:** Yes — exam trap: state the convention $\binom nk=0$ for $k<0$ or $k>n$ when needed.

### Adjacent-coefficient identity. $\displaystyle k\binom nk=n\binom{n-1}{k-1}$.

1. $3\binom{10}{3}$? - $3\cdot120=360$; RHS $10\binom92=10\cdot36=360$. **Answer:** 360 — exam trap: useful for sums of $k\binom nk$.
2. Interpret combinatorially: choose a committee of $k$ from $n$ and a chair, versus choose the chair first then $k-1$ others? - Both count the same configuration; hence the identity. **Answer:** Yes — exam trap: the factor $k$ counts chair choices within the committee; the factor $n$ counts chair choices first.

### Sum identities

### Row sum. $\displaystyle\sum_{k=0}^{n}\binom nk=2^n$ (set $x=y=1$ in the binomial theorem).

1. $\sum_{k=0}^{6}\binom6k$? - $2^6=64$. **Answer:** 64 — exam trap: counts all subsets of a 6-element set.
2. $\sum_{k=0}^{n}\binom nk$ depends on $n$? - Yes: $2^n$. **Answer:** Yes.

### Alternating sum. $\displaystyle\sum_{k=0}^{n}(-1)^k\binom nk=0$ for $n>0$ (set $x=-1,y=1$).

1. $\binom40-\binom41+\binom42-\binom43+\binom44$? - $1-4+6-4+1=0$. **Answer:** 0 — exam trap: valid for $n>0$; at $n=0$ the sum is $1$.
2. $\sum_{k=0}^{0}(-1)^k\binom0k$? - $1\ne0$. **Answer:** 1 — exam trap: the alternating sum is $0$ only for $n>0$.

### Weighted sum. $\displaystyle\sum_{k=0}^{n}2^k\binom nk=3^n$ (set $x=1,y=2$); more generally $\sum_k a^k\binom nk=(1+a)^n$.

1. $\sum_{k=0}^{4}2^k\binom4k$? - $3^4=81$. **Answer:** 81 — exam trap: the weighted sum is $(1+2)^n=3^n$, not $2^n$.
3. $\sum_{k=0}^{3}(-2)^k\binom3k$? - $(1-2)^3=-1$. **Answer:** $-1$ — exam trap: negative $a$ works too: $(1+a)^n$.

### $k$-weighted sum. $\displaystyle\sum_{k=0}^{n}k\binom nk=n2^{n-1}$ (from $k\binom nk=n\binom{n-1}{k-1}$ and the row sum).

1. $\sum_{k=0}^{5}k\binom5k$? - $5\cdot2^4=80$. **Answer:** 80 — exam trap: do not forget the factor $n$.
2. $\sum_{k=0}^{4}k(k-1)\binom4k$? - $4\cdot3\cdot2^{2}=48$ (differentiate twice / apply the identity twice). **Answer:** 48.

### Vandermonde and hockey stick

### Vandermonde’s identity. $\displaystyle\binom{m+n}{r}=\sum_{k=0}^{r}\binom mk\binom n{r-k}$: choosing $r$ from $m+n$ split into two groups of sizes $m$ and $n$.

1. $\binom{10}{4}$ via $m=n=5$? - $\sum_{k=0}^{4}\binom5k\binom5{4-k}=\binom50\binom54+\binom51\binom53+\binom52\binom52+\binom53\binom51+\binom54\binom50=5+50+100+50+5=210=\binom{10}{4}$. **Answer:** 210 — exam trap: sum over all valid $k$; terms where $r-k>n$ or $k>m$ are zero by convention.
2. Interpret: committees of 4 from 5 women and 5 men, summed over how many women? - $k$ women and $4-k$ men; total over all splits. **Answer:** $\binom{10}{4}=210$ — exam trap: the sum accounts for every possible gender split.

### Hockey-stick identity. $\displaystyle\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$.

1. $\binom22+\binom32+\binom42+\binom52$? - $\binom63=20$; direct $1+3+6+10=20$. **Answer:** 20 — exam trap: the lower index is fixed ($2$), the upper runs; result is $\binom{n+1}{r+1}$.
3. $\binom11+\binom21+\binom31+\binom41$? - $\binom52=10$; direct $1+2+3+4=10$. **Answer:** 10 — exam trap: works for $r=1$ too (triangular numbers).

### Negative binomial and coefficient extraction

### Negative binomial. For formal power series, $\displaystyle(1-x)^{-r}=\sum_{k\ge0}\binom{r+k-1}{k}x^k=\sum_{k\ge0}(-1)^k\binom{-r}{k}x^k$.

1. Coefficient of $x^3$ in $(1-x)^{-4}$? - $\binom{4+3-1}{3}=\binom63=20$. **Answer:** 20 — exam trap: negative binomial coefficients are all positive here.
2. Coefficient of $x^2$ in $(1-x)^{-1}$? - $\binom{1+2-1}{2}=\binom22=1$; indeed $1+x+x^2+\ldots$. **Answer:** 1 — exam trap: $(1-x)^{-1}$ is the geometric series.

### Coefficient extraction. Write $[x^m]f(x)$ for the coefficient of $x^m$ in $f$; the binomial theorem gives $[x^{n-k}y^k](x+y)^n=\binom nk$.

1. $[x^3](1+x)^7$? - $\binom73=35$. **Answer:** 35.
2. $[x^5](1+x)^3$? - $0$ since $5>3$ (polynomial of degree $3$). **Answer:** 0 — exam trap: coefficients beyond the degree are zero.


### More binomial identities
**Sum of $k(k-1)\binom nk$.** $\displaystyle\sum_{k=0}^{n}k(k-1)\binom nk=n(n-1)2^{n-2}$ for $n\ge2$ (differentiate the binomial theorem twice).

1. $\sum_{k=0}^{4}k(k-1)\binom4k$? - $4\cdot3\cdot2^{2}=48$. **Answer:** 48.
2. Valid for $n=1$? - The sum is $0$ and the formula $n(n-1)2^{n-2}$ involves $2^{-1}$; state it for $n\ge2$. **Answer:** State for $n\ge2$ — exam trap.

### Sum of $\binom nk/(k+1)$. $\displaystyle\sum_{k=0}^{n}\frac{1}{k+1}\binom nk=\frac{2^{n+1}-1}{n+1}$ (integrate $(1+x)^n$ from 0 to 1).

1. $n=1$: $\binom10/1+\binom11/2=1+1/2=3/2$; formula $(2^2-1)/2=3/2$. **Answer:** 3/2.
2. Relates to $\int_0^1(1+x)^n\,dx$? - Yes: $\int_0^1(1+x)^n\,dx=\frac{2^{n+1}-1}{n+1}$. **Answer:** Yes.

### Alternating weighted sum. $\displaystyle\sum_{k=0}^{n}(-1)^k k\binom nk=0$ for $n\ge2$.

1. $n=2$: $0\cdot1-1\cdot2+2\cdot1=0$. **Answer:** 0.
2. For $n=1$: $0-1=-1\ne0$. **Answer:** $-1$ — exam trap: needs $n\ge2$.

### Coefficient of $x^m$ in $(1+x+x^2)^n$. Not a single binomial; sum over valid $k$ of multinomial-style terms $\frac{n!}{a!b!c!}$ with $a+b+c=n,\ b+2c=m$.

1. Coefficient of $x^2$ in $(1+x+x^2)^2$? - $(1+x+x^2)^2=1+2x+3x^2+2x^3+x^4$, coeff of $x^2$ is 3. **Answer:** 3.
2. Coefficient of $x^0$ is always 1. **Answer:** 1 — exam trap: the constant term is 1.

### General term in $(x^p+y^q)^n$. The term is $\binom nk x^{p(n-k)}y^{qk}$ (choosing $k$ factors contributing $y^q$).

1. Coefficient of $x^4y^2$ in $(x^2+y)^6$? - $p(n-k)=4,n-k=2,k=4$ for $x$... let's match: $(x^2)^k$? Write general term $\binom6k(x^2)^{6-k}y^k$: need $2(6-k)=4\Rightarrow k=4$ and $y^k=y^2\Rightarrow k=2$; inconsistent $\Rightarrow$ coefficient 0. **Answer:** 0 — exam trap: both exponents must agree.
2. Coefficient of $x^6$ in $(x^2+1)^4$? - $2k=6\Rightarrow k=3$: $\binom43=4$. **Answer:** 4.

### Sum of squares of binomial coefficients. $\displaystyle\sum_{k=0}^{n}\binom nk^2=\binom{2n}{n}$ (Vandermonde with $m=n=r=n$).

1. $\sum_{k=0}^{2}\binom2k^2=1+4+1=6$; $\binom42=6$. **Answer:** 6.
2. Combinatorial meaning: choose $n$ from $2n$ split into two groups of $n$. **Answer:** $\binom{2n}{n}$.

### $\sum (-1)^k\binom nk^2$. Equals $0$ for odd $n$, and $(-1)^{n/2}\binom{n}{n/2}$ for even $n$.

1. $n=2$: $1-4+1=-2$; formula $(-1)^1\binom21=-2$. **Answer:** -2.
2. $n=3$: $1-9+9-1=0$ (odd $n$). **Answer:** 0 — exam trap: odd $n$ gives 0.


### Symmetry of binomial coefficients. $\binom nk=\binom n{n-k}$ for $0\le k\le n$: choosing $k$ items to include equals choosing $n-k$ to exclude; $n$ is the total count and $k$ the number chosen.

1. $\binom{10}{3}$ versus $\binom{10}{7}$? - $\binom{10}{3}=120=\binom{10}{7}$ by symmetry. **Answer:** Both equal 120.
2. Does symmetry apply when $k>n$? - It is only stated for $0\le k\le n$; outside that range the coefficient is zero/undefined. **Answer:** No — exam trap: the stated range matters.

### Pascal's rule. $\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}$ for $1\le k\le n-1$: split an $n$-set according to whether a fixed element is included.

1. $\binom52$ vs $\binom41+\binom42$? - $10=4+6$ ✓. **Answer:** Yes, $10=10$.
2. Does Pascal's rule hold at $k=0$? - $\binom n0=1$ but $\binom{n-1}{-1}$ is undefined; the rule needs $1\le k\le n-1$. **Answer:** No — exam trap: boundary cases are excluded.

### Row-sum identity. $\displaystyle\sum_{k=0}^{n}\binom nk=2^n$: the total number of subsets of an $n$-element set equals the sum over all subset sizes.

1. $\sum_{k=0}^{4}\binom4k$? - $1+4+6+4+1=16=2^4$. **Answer:** 16.
2. Row sum for $n=0$: $\sum_{k=0}^{0}\binom0k=\binom00$? - $1=2^0=1$. **Answer:** 1 — exam trap: $2^0=1$, not 0.

## Formulas

| Formula | When to use |
|---|---|
| $(x+y)^n=\displaystyle\sum_{k=0}^n\binom nk x^{n-k}y^k$ | Expand a binomial power or identify its general term. |
| $\binom nk=\dfrac{n!}{k!(n-k)!}$ | Compute a binomial coefficient numerically. |
| $\binom nk=\binom n{n-k}$ | Replace $k$ by $n-k$; choose the smaller side for computation. |
| $\binom{n+1}{k}=\binom n{k-1}+\binom nk$ | Pascal’s triangle; relate adjacent rows. |
| $k\binom nk=n\binom{n-1}{k-1}$ | Move a factor $k$ out of a binomial coefficient (committee-with-chair argument). |
| $\displaystyle\sum_{k=0}^n\binom nk=2^n$ | Row sum; count all subsets; set $x=y=1$. |
| $\displaystyle\sum_{k=0}^n(-1)^k\binom nk=0\ (n>0)$ | Alternating sum; set $x=-1,y=1$. |
| $\displaystyle\sum_{k=0}^n a^k\binom nk=(1+a)^n$ | Weighted binomial sum; includes $3^n$ for $a=2$. |
| $\displaystyle\sum_{k=0}^n k\binom nk=n2^{n-1}$ | $k$-weighted row sum. |
| $\displaystyle\binom{m+n}{r}=\sum_{k=0}^{r}\binom mk\binom n{r-k}$ | Vandermonde: selections split between two disjoint groups. |
| $\displaystyle\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$ | Hockey-stick: fixed lower index, running upper index. |
| $(1-x)^{-r}=\displaystyle\sum_{k\ge0}\binom{r+k-1}{k}x^k$ | Negative binomial series; coefficient extraction. |
| $[x^m]f(x)$ | Coefficient of $x^m$ in $f$; $[x^{n-k}y^k](x+y)^n=\binom nk$. |
| $\binom nk=0$ for $k<0$ or $k>n$ | Convention used in Vandermonde/hockey-stick edge terms. |

## Worked example

**Problem.** Find the coefficient of $x^{15}y^{20}$ in

$$
(2x^3-y^4)^{10}.
$$

**Solution.**

Choose $k$ of the ten factors to contribute $2x^3$; the other $10-k$ factors contribute $-y^4$. The general term is

$$
\binom{10}{k}(2x^3)^k(-y^4)^{10-k}
=\binom{10}{k}2^k(-1)^{10-k}x^{3k}y^{4(10-k)}.
$$

Match both exponents:

$$
3k=15\quad\Longrightarrow\quad k=5,
$$

and

$$
4(10-k)=20\quad\Longrightarrow\quad k=5.
$$

The two equations agree, so the term exists. Its coefficient is

$$
\binom{10}{5}2^5(-1)^5
=252\cdot32\cdot(-1)
=\boxed{-8064}.
$$

Fast elimination:

- $252$ omits both the factor $2^5$ and the negative sign.
- $+8064$ has the correct magnitude but the wrong sign.
- $-\binom{10}{5}$ has the correct sign but omits $2^5$.
- $0$ would be correct only if the two exponent equations were inconsistent.

**Quick consistency check.** For the selected value $k=5$, the total degree is

$$
3k+4(10-k)=40-k=35=15+20.
$$

This does not replace matching both exponents, but it catches many setup errors quickly.

## Calculator

```python
from sympy import symbols
from discrete_tools import coefficient_of_monomial

x, y = symbols("x y")
expression = (2 * x**3 - y**4) ** 10

coefficient = coefficient_of_monomial(
    expression, {"x": 15, "y": 20}
)
print(coefficient)  # -8064
```

## Common exam traps

- Using $k$ for the number of $x$-factors in one place and the number of $y$-factors in another. Write the general term completely before solving.
- Matching only one exponent. Both exponent equations must give the same $k$.
- Forgetting the constants $2^k$ and $(-1)^{10-k}$; $\binom nk$ alone is not generally the coefficient.
- Reporting the term instead of the coefficient. The term still contains $x^{15}y^{20}$.
- Missing a negative sign because the exponent of $-y^4$ is odd.
- Choosing $k=10-5$ after already defining $k$ as the number of $2x^3$ factors.
- Treating a monomial with the right total degree but the wrong individual exponents as present.
- Confusing $\binom nk$ with $n^k$. The first counts selections without order; the second counts arbitrary functions.
- Using $\binom nk=0$ without stating the convention when $k<0$ or $k>n$.
- Applying $\sum_k\binom nk=2^n$ when the summand has an extra factor such as $2^k$; that weighted sum is $3^n$, not $2^n$.

## Worked examples

**Example 2 — coefficient in a weighted binomial.** Find the coefficient of $x^6$ in $(2x^2+3)^5$.

**Statement.** Extract one coefficient from a weighted binomial power.

**Method.** General term: $\binom5k(2x^2)^k3^{5-k}=\binom5k2^k3^{5-k}x^{2k}$. Match $2k=6$.

**Steps.**

1. $2k=6\Rightarrow k=3$.
2. Coefficient: $\binom53 2^3 3^2=10\cdot8\cdot9=720$.

**Answer.** $720$ — exam trap: do not forget $3^{5-k}$; $\binom53 2^3=80$ alone is wrong.

**Example 3 — Vandermonde identity.** Compute $\binom{10}{4}$ by splitting into two groups of 5.

**Statement.** Verify Vandermonde’s identity for $m=n=5,r=4$.

**Method.** $\sum_{k=0}^{4}\binom5k\binom5{4-k}$ and compare with $\binom{10}{4}=210$.

**Steps.**

1. Terms: $k=0:\ 1\cdot5=5$; $k=1:\ 5\cdot10=50$; $k=2:\ 10\cdot10=100$; $k=3:\ 10\cdot5=50$; $k=4:\ 5\cdot1=5$.
2. Sum: $5+50+100+50+5=210$. ✓ Matches $\binom{10}{4}=\frac{10\cdot9\cdot8\cdot7}{4\cdot3\cdot2\cdot1}=210$.

**Answer.** $210$ — exam trap: sum over all $k$; omitted terms are the most common mistake.

**Example 4 — hockey stick.** Compute $\sum_{i=2}^{6}\binom i2$.

**Statement.** Sum binomial coefficients with fixed lower index $2$.

**Method.** Hockey stick: $\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$ with $r=2,n=6$: $\binom73=35$.

**Steps.**

1. Direct: $\binom22+\binom32+\binom42+\binom52+\binom62=1+3+6+10+15=35$.
2. Formula: $\binom{6+1}{2+1}=\binom73=35$. ✓

**Answer.** $35$ — exam trap: result is $\binom{n+1}{r+1}$, not $\binom{n}{r+1}$.

**Example 5 — alternating sum edge case.** Evaluate $\sum_{k=0}^{3}(-1)^k\binom3k$ and $\sum_{k=0}^{0}(-1)^k\binom0k$.

**Statement.** Check the $n>0$ condition for the alternating sum identity.

**Method.** Compute directly; recall $\sum_{k=0}^{n}(-1)^k\binom nk=0$ for $n>0$.

**Steps.**

1. $n=3$: $1-3+3-1=0$ ✓.
2. $n=0$: $\binom00=1\ne0$; the identity does not apply at $n=0$.

**Answer.** $0$ and $1$ — exam trap: the alternating sum is $0$ only for $n>0$; at $n=0$ it is $1$.

**Example 6 — coefficient non-existence.** Coefficient of $x^7$ in $(x^2+1)^5$?

**Statement.** Decide whether the requested monomial occurs.

**Method.** General term $\binom5k(x^2)^k=\binom5k x^{2k}$; need $2k=7$.

**Steps.**

1. $2k=7$ has no integer solution. **Answer:** 0.
2. Also total degree of every term is even; $7$ is odd. **Answer:** 0 — exam trap: parity of exponents can rule out a coefficient immediately.

## Related

- Cheatsheet: `../cheatsheets/binomial-theorem.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e25.md`
- Guides: `../guides/pascal-triangle.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Binomial theorem | binomialsætning | $(x+y)^n=\sum_{k=0}^{n}\binom nk x^{n-k}y^k$ for nonnegative integer $n$. |
| Binomial coefficient | binomialkoefficient | $\binom nk=\frac{n!}{k!(n-k)!}$, the number of $k$-subsets of an $n$-set; $0$ if $k<0$ or $k>n$. |
| General term | generelt led | In $(ax^p+by^q)^n$, the term choosing $k$ factors of the second summand is $\binom nk a^{n-k}b^k x^{p(n-k)}y^{qk}$. |
| Pascal’s identity | Pascals identitet | $\binom{n+1}{k}=\binom n{k-1}+\binom nk$; builds Pascal’s triangle row by row. |
| Symmetry | symmetri | $\binom nk=\binom n{n-k}$; choosing $k$ to include equals choosing $n-k$ to exclude. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Binomial theorem | $(x+y)^n=\sum_{k=0}^{n}\binom nk x^{n-k}y^k$. | Expanding a binomial power or reading off a single coefficient. |
| Pascal’s identity | $\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}$. | Relating coefficients across adjacent rows; proving recurrence-based results. |
| Vandermonde’s identity | $\binom{m+n}{r}=\sum_k\binom mk\binom n{r-k}$. | Counting selections from two combined groups; equals $\sum\binom nk^2=\binom{2n}{n}$ when $m=n=r=n$. |
| Row sum | $\sum_{k=0}^{n}\binom nk=2^n$. | Total number of subsets of an $n$-element set. |
| Alternating sum | $\sum_{k=0}^{n}(-1)^k\binom nk=0$ for $n>0$; equals $1$ at $n=0$. | Proving a signed binomial sum vanishes; checking edge case $n=0$. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Weighted general term: track constants $a^{n-k}b^k$. | Coefficient of $x^5y^3$ in $(2x+3y)^8$: take $k=3$ ($y$-factors): $\binom83 2^5 3^3=56\cdot32\cdot27=48384$. |
| Match both exponents. | In $(x^2+y^3)^{10}$, term $x^4y^9$ needs $2(10-k)=4$ and $3k=9$; both give $k=8$, coefficient $\binom{10}{8}=45$. |
| Hockey stick: $\sum_{i=r}^{n}\binom ir=\binom{n+1}{r+1}$. | $\binom22+\binom32+\binom42+\binom52=1+3+6+10=20=\binom63$. |
| Alternating sum edge case. | $\sum_{k=0}^{0}(-1)^k\binom0k=1$, not $0$; the $0$ result needs $n>0$. |
| Non-existent coefficient via parity. | Coefficient of $x^7$ in $(x^2+1)^5$: all exponents even, so coefficient is $0$. |

## Quick self-check

**Q1.** What is the coefficient of $x^3$ in $(1+x)^7$?

**Answer.** $\binom73=35$.

**Q2.** Use symmetry to find $\binom{12}{9}$ without recomputing.

**Answer.** $\binom{12}{9}=\binom{12}{3}=220$.

**Q3.** Evaluate $\sum_{k=0}^{5}(-1)^k\binom5k$.

**Answer.** $0$ (alternating sum, $n=5>0$).

**Q4.** Coefficient of $x^6$ in $(2x^2+3)^5$?

**Answer.** General term $\binom5k(2x^2)^k3^{5-k}=\binom5k2^k3^{5-k}x^{2k}$; need $2k=6\Rightarrow k=3$: $\binom53 2^3 3^2=10\cdot8\cdot9=720$.

**Q5.** Prove $\sum_{k=0}^{n}k\binom nk=n2^{n-1}$ using differentiation of the binomial theorem.

**Answer.** Differentiate $(1+x)^n=\sum\binom nk x^k$: $n(1+x)^{n-1}=\sum k\binom nk x^{k-1}$; set $x=1$: $n2^{n-1}=\sum k\binom nk$.
