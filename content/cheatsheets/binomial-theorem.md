# Binomial Theorem cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Binomial theorem | binomialformlen | $(x+y)^n = \sum_{k=0}^n \binom nk x^{n-k}y^k$. |
| Binomial coefficient | et binomialkoefficient | $\binom nk = n!/(k!(n-k)!)$; coefficient of $x^{n-k}y^k$. |
| General term | den generelle term | $\binom nk x^{n-k}y^k$ in $(x+y)^n$; or $\binom nk a^k b^{n-k}$ in $(a+b)^n$. |
| Pascal's triangle | Pascals trekant | Array where each entry is sum of two above: $\binom{n+1}{k}=\binom n{k-1}+\binom nk$. |
| Vandermonde's identity | Vandermondes identitet | $\binom{m+n}{r} = \sum_{k=0}^r \binom mk \binom n{r-k}$. |
| Hockey-stick identity | hockey-stick identitet | $\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$. |
| Multiset coefficient | multikoefficient | $\binom{n+k-1}{k}$: combinations with repetition (stars and bars). |
| Weighted binomial | vægtet binomial | $(ax^p + by^q)^n$: general term $\binom nk a^k b^{n-k} x^{pk} y^{q(n-k)}$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Binomial theorem | $(x+y)^n = \sum_{k=0}^n \binom nk x^{n-k}y^k$ | Expand or find coefficient of specific monomial. |
| General term in weighted binomial | $(ax^p+by^q)^n$: term $k$ is $\binom nk a^k b^{n-k} x^{pk} y^{q(n-k)}$ | Match exponents to find $k$; both equations must agree. |
| Pascal's identity | $\binom{n+1}{k} = \binom n{k-1} + \binom nk$ | Recursive computation; build Pascal's triangle. |
| Symmetry | $\binom nk = \binom n{n-k}$ | Flip $k$ to match orientation of general term. |
| Sum of coefficients | $\sum_{k=0}^n \binom nk = 2^n$ | Set $x=y=1$; counts all subsets. |
| Alternating sum | $\sum_{k=0}^n (-1)^k \binom nk = 0$ for $n>0$ | Set $x=-1,y=1$; useful for parity arguments. |
| Weighted sum $2^k$ | $\sum_{k=0}^n 2^k \binom nk = 3^n$ | Set $x=1,y=2$; weights by $2^k$. |
| Vandermonde convolution | $\binom{m+n}{r} = \sum_{k=0}^r \binom mk \binom n{r-k}$ | Split selection between two disjoint groups. |
| Hockey-stick | $\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$ | Sum of diagonal in Pascal's triangle. |
| $k\binom nk = n\binom{n-1}{k-1}$ | Absorption identity | Manipulate binomial coefficient in counting/probability. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $(x+y)^n = \sum_{k=0}^n \binom nk x^{n-k}y^k$ | Expand binomial or identify general term. |
| $\binom nk = \frac{n!}{k!(n-k)!}$ | Compute binomial coefficient numerically. |
| $\binom nk = \binom n{n-k}$ | Replace $k$ by $n-k$ to match term orientation. |
| $\binom{n+1}{k} = \binom n{k-1} + \binom nk$ | Pascal's identity; recursive build. |
| $\sum_{k=0}^n \binom nk = 2^n$ | Sum of all coefficients; all subsets. |
| $\sum_{k=0}^n (-1)^k \binom nk = 0\ (n>0)$ | Alternating sum of coefficients. |
| $\sum_{k=0}^n 2^k \binom nk = 3^n$ | Weighted sum with $2^k$. |
| $k\binom nk = n\binom{n-1}{k-1}$ | Absorption; simplify $k\binom nk$. |
| $\binom{m+n}{r} = \sum_{k=0}^r \binom mk \binom n{r-k}$ | Vandermonde: split selection between two groups. |
| $\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$ | Hockey-stick; sum diagonal of Pascal. |
| $\binom{n+k-1}{k}$ | Multiset coefficient: $k$ items from $n$ types with repetition. |

## Identities & manipulation techniques

- **General term extraction**: For $(ax^p + by^q)^n$, term $k$ is $\binom nk a^k b^{n-k} x^{pk} y^{q(n-k)}$. Write it FULLY before solving.
- **Match BOTH exponents**: Solve $pk = \text{target}_x$ and $q(n-k) = \text{target}_y$ for $k$. Both must give same integer $k$ in $0..n$. If inconsistent $\to$ coefficient is $0$.
- **Constants matter**: Don't forget $a^k$ and $b^{n-k}$ (including signs like $(-1)^{n-k}$). $\binom nk$ alone is NOT the coefficient unless $a=b=1$.
- **Symmetry flip**: If your general term uses $x^k y^{n-k}$ but binomial theorem writes $x^{n-k}y^k$, use $\binom nk = \binom n{n-k}$ to match.
- **Vandermonde in both conventions**: $\binom{m+n}{r} = \sum_k \binom mk \binom n{r-k}$. Index shift: $\sum_k \binom m{r-k} \binom nk$ is the same sum.
- **Multiset / stars and bars**: Number of nonnegative integer solutions to $x_1+\cdots+x_n=k$ is $\binom{n+k-1}{k}$. With $x_i\ge1$: substitute $y_i=x_i-1 \to \binom{k-1}{n-1}$.
- **Weighted sums**: $\sum \binom nk = 2^n$; $\sum (-1)^k\binom nk = 0$; $\sum 2^k\binom nk = 3^n$. Recognize the pattern: $\sum \binom nk x^k = (1+x)^n$.
- **Hockey-stick**: $\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$. Visual: diagonal in Pascal's triangle sums to entry below.
- **Absorption**: $k\binom nk = n\binom{n-1}{k-1}$. Useful when $k$ multiplies binomial coefficient.
- **Calculator**: `coefficient_of_monomial((2*x**3 - y**4)**10, {"x": 15, "y": 20})` returns -8064 (matches guide example).

## Common exam traps

- Using $k$ for $x$-factors in one place and $y$-factors in another. Write general term COMPLETELY before solving.
- Matching only ONE exponent. Both equations must give same $k$.
- Forgetting constants $a^k$, $b^{n-k}$, and signs. $\binom nk$ alone is not the coefficient.
- Reporting the term instead of the coefficient. The term still contains $x^{...}y^{...}$.
- Missing negative sign when exponent of negative term is odd.
- Choosing $k=n-5$ after already defining $k$ as number of $ax^p$ factors.
- Treating monomial with right total degree but wrong individual exponents as present.
- Confusing $\binom nk$ with $n^k$. First counts selections without order; second counts arbitrary functions.
- Using $\sum \binom nk = 2^n$ when summand has extra factor $2^k$; that sum is $3^n$, not $2^n$.
- Applying $\binom nk = 0$ without stating convention for $k<0$ or $k>n$.

## Quick self-check

1. **Coefficient** of $x^{15}y^{20}$ in $(2x^3 - y^4)^{10}$.  
   Answer: Term $k$: $\binom{10}{k}2^k(-1)^{10-k}x^{3k}y^{4(10-k)}$. $3k=15\Rightarrow k=5$; $4(10-5)=20\Rightarrow k=5$. Coeff: $\binom{10}{5}2^5(-1)^5 = 252\cdot32\cdot(-1) = -8064$.

2. **Sum** $\sum_{k=0}^5 \binom 5k 3^k$.  
   Answer: $(1+3)^5 = 4^5 = 1024$.

3. **Vandermonde**: $\binom{7}{3}$ as sum over split 4+3.  
   Answer: $\binom{4}{0}\binom{3}{3}+\binom{4}{1}\binom{3}{2}+\binom{4}{2}\binom{3}{1}+\binom{4}{3}\binom{3}{0} = 1+12+18+4=35$.

4. **Hockey-stick**: $\binom{5}{2}+\binom{6}{2}+\binom{7}{2}$.  
   Answer: $\binom{8}{3} = 56$.

5. **Calculator**: Run `coefficient_of_monomial((2*x**3 - y**4)**10, {"x":15,"y":20})`.  
   Answer: Returns -8064.

## Related

- Topic guide: `/topics/binomial-theorem/`
- Topic: `/topics/counting/`
- Guide: `/guides/odd-even-subsets/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
