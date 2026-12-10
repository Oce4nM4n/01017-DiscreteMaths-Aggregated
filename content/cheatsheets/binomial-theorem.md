# Binomial Theorem cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Binomial theorem | binomialformlen | $(x+y)^n = \sum_{k=0}^n \binom nk x^{n-k}y^k$; equivalently $(a+b)^n = \sum_{k=0}^n \binom nk a^k b^{n-k}$ with $k$ counting the $b$-factors. |
| Binomial coefficient | et binomialkoefficient | $\binom nk = n!/(k!(n-k)!)$; coefficient of $x^{n-k}y^k$ in $(x+y)^n$. |
| Boundary values | grænseværdier | $\binom n0=\binom nn=1$ and $\binom n1=\binom n{n-1}=n$. |
| Unimodality | unimodalitet | $\binom nk$ increases up to $k=\lfloor n/2\rfloor$ and then decreases; the maximum is at the middle. |
| Log-concavity | log-konkavitet | $\binom nk^2 \ge \binom n{k-1}\binom n{k+1}$; the sequence is log-concave, hence unimodal. |
| General term | den generelle term | $\binom nk x^{n-k}y^k$ in $(x+y)^n$; or $\binom nk a^k b^{n-k}$ in $(a+b)^n$. |
| Pascal's triangle | Pascals trekant | Array where each entry is sum of two above: $\binom{n+1}{k}=\binom n{k-1}+\binom nk$. |
| Vandermonde's identity | Vandermondes identitet | $\binom{m+n}{r} = \sum_{k=0}^r \binom mk \binom n{r-k}$. |
| Hockey-stick identity | hockey-stick identitet | $\sum_{k=r}^n \binom kr = \binom{n+1}{r+1}$. |
| Multiset coefficient | multikoefficient | $\binom{n+k-1}{k}$: combinations with repetition (stars and bars). |
| Weighted binomial | vægtet binomial | $(ax^p + by^q)^n$: general term $\binom nk a^k b^{n-k} x^{pk} y^{q(n-k)}$. |
| Coefficient extractor | koeffektudtrækker | $[x^k]F(x)$ denotes the coefficient of $x^k$ in $F(x)$; e.g. $[x^k](1+x)^n = \binom nk$. |
| Upper negation | øvre negation | $\binom{-n}{k} = (-1)^k\binom{n+k-1}{k}$; computes binomial coefficients with negative upper index via the multiset coefficient. |
| Generalized binomial coefficient | generaliseret binomialkoefficient | $\binom{\alpha}{k} = \frac{\alpha(\alpha-1)\cdots(\alpha-k+1)}{k!}$ for any real/complex $\alpha$ and integer $k\ge0$. |
| Binomial series | binomialrækken | $(1+x)^\alpha = \sum_{k=0}^\infty \binom{\alpha}{k}x^k$, convergent for $|x|<1$; infinite, unlike the finite binomial theorem. |
| Central binomial coefficient | central binomialkoefficient | $\binom{2n}{n}$, the largest coefficient in row $2n$ of Pascal's triangle. |
| Catalan number | Catalans tal | $C_n = \frac{1}{n+1}\binom{2n}{n}$; counts e.g. correctly bracketed expressions with $n$ pairs of parentheses. |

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
| Weighted sum $\sum k\binom nk$ | $\sum_{k=0}^n k\binom nk = n2^{n-1}$ | Expected value of binomial distribution. |
| Weighted sum $\sum k^2\binom nk$ | $\sum_{k=0}^n k^2\binom nk = n(n+1)2^{n-2}$ | Second moment of binomial distribution. |
| Boundary values | $\binom n0=\binom nn=1$; $\binom n1=\binom n{n-1}=n$ | Immediate from the factorial definition or symmetry. |
| Unimodality | $\binom nk$ rises to $k=\lfloor n/2\rfloor$ then falls | Maximum coefficient is the central one(s). |
| Log-concavity | $\binom nk^2 \ge \binom n{k-1}\binom n{k+1}$ | Implies unimodality; used to compare neighbouring coefficients. |
| Binomial sum with $x$ | $\sum_{k=0}^n \binom nk x^k = (1+x)^n$ | Generating function for binomial coefficients. |
| Upper negation | $\binom{-n}{k} = (-1)^k\binom{n+k-1}{k}$ | Compute coefficients with negative upper index. |
| Sum of squared coefficients | $\sum_{k=0}^n \binom nk^2 = \binom{2n}{n}$ | Special case of Vandermonde; lattice paths from $(0,0)$ to $(n,n)$. |
| Ratio of consecutive coefficients | $\dfrac{\binom nk}{\binom n{k-1}} = \dfrac{n-k+1}{k}$ | Locate the largest coefficient; coefficients rise while $k\le(n+1)/2$. |
| Binomial series | $(1+x)^\alpha = \sum_{k=0}^\infty \binom{\alpha}{k}x^k,\ |x|<1$ | Expand powers with non-integer exponent. |
| Finite difference vanishing | $\sum_{k=0}^n (-1)^k\binom nk\,k^j = 0$ for $0\le j<n$ | The $j$-th finite difference of a degree-$<n$ polynomial vanishes. |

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
| $\sum_{k=0}^n k\binom nk = n2^{n-1}$ | Weighted sum; expected value of binomial distribution. |
| $\sum_{k=0}^n k^2\binom nk = n(n+1)2^{n-2}$ | Weighted sum; second moment of binomial distribution. |
| $\binom n0=\binom nn=1,\ \binom n1=\binom n{n-1}=n$ | Boundary values of binomial coefficients. |
| $\binom nk$ increases to $\lfloor n/2\rfloor$ then decreases | Unimodality; max at the central coefficient(s). |
| $\binom nk^2 \ge \binom n{k-1}\binom n{k+1}$ | Log-concavity; implies unimodality. |
| $\sum_{k=0}^n \binom nk x^k = (1+x)^n$ | Generating function for binomial coefficients. |
| $[x^k](1+x)^n = \binom nk$ | Coefficient of $x^k$ in $(1+x)^n$; read off directly without expanding. |
| $\binom{-n}{k} = (-1)^k\binom{n+k-1}{k}$ | Upper negation: negative upper index via the multiset coefficient. |
| $\binom{\alpha}{k} = \dfrac{\alpha(\alpha-1)\cdots(\alpha-k+1)}{k!}$ | Generalized binomial coefficient for non-integer $\alpha$. |
| $\sum_{k=0}^n \binom nk^2 = \binom{2n}{n}$ | Sum of squares of a row of Pascal's triangle. |
| $\dfrac{\binom nk}{\binom n{k-1}} = \dfrac{n-k+1}{k}$ | Ratio test for locating the maximum coefficient in a row. |
| $C_n = \dfrac{1}{n+1}\binom{2n}{n}$ | Catalan numbers. |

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
- **Weighted sums by differentiation**: Start from $\sum_{k=0}^n \binom nk x^k = (1+x)^n$. Differentiate once and set $x=1$: $\sum k\binom nk = n\,2^{n-1}$. Apply $x\frac d{dx}$ twice: $\sum k^2\binom nk = n(n+1)\,2^{n-2}$. These are the mean and second moment of $\mathrm{Bin}(n,\tfrac12)$.
- **Counting subsets by size**: $\binom nk$ counts the $k$-element subsets of an $n$-element set, so $\sum_{k=0}^n \binom nk = 2^n$ counts all subsets and a row of Pascal's triangle gives the subset-size distribution.
- **Binomial distribution**: If $X\sim\mathrm{Bin}(n,p)$, then $P(X=k)=\binom nk p^k(1-p)^{n-k}$, $\mathbb E[X]=np$, $\mathrm{Var}(X)=np(1-p)$.
- **Coefficient extraction**: Write the general term of $(ax^p+by^q)^n$ in full as $\binom nk a^k b^{n-k}x^{pk}y^{q(n-k)}$, match both exponents to solve for $k$, then read off $\binom nk a^k b^{n-k}$ including signs. $\binom nk$ alone is NOT the coefficient unless $a=b=1$.
- **Calculator**: `coefficient_of_monomial((2*x**3 - y**4)**10, {"x": 15, "y": 20})` returns -8064 (matches guide example).
- **Coefficient extraction**: Write $[x^k]F(x)$ and read off directly; never expand the whole power. Example: $[x^4](1+x)^{12} = \binom{12}{4} = 495$.
- **Ratio test for the maximum term**: Compare consecutive coefficients: $\binom nk/\binom n{k-1} \ge 1 \iff k\le(n+1)/2$. Example row $n=10$: the ratio is $\ge1$ up to $k=5$, so the maximum is $\binom{10}{5} = 252$.
- **Upper negation**: To evaluate $\binom{-n}{k}$, use $\binom{-n}{k} = (-1)^k\binom{n+k-1}{k}$. Example: $\binom{-4}{3} = (-1)^3\binom{6}{3} = -20$. The factorial definition does not apply to negative upper index.
- **Binomial series for fractional powers**: For $|x|<1$, $(1+x)^{1/2} = 1 + \frac12x - \frac18x^2 + \frac1{16}x^3 - \cdots$. Check convergence before using the infinite series.
- **Finite differences**: $\sum_{k=0}^n (-1)^k\binom nk\,p(k) = 0$ for any polynomial $p$ of degree $<n$. Example: $\sum_{k=0}^3 (-1)^k\binom 3k k^2 = 0-3+12-9 = 0$ since $\deg(k^2)=2<3$.
- **Lattice paths**: Monotone lattice paths from $(0,0)$ to $(a,b)$ using right/up steps number $\binom{a+b}{a}$. Example: $(0,0)\to(3,4)$ gives $\binom73 = 35$.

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
- Reporting $\sum k\binom nk = n\,2^{n-1}$ as $n\,2^n$ or forgetting the factor $2^{n-1}$; always check by differentiating $(1+x)^n$.
- Using the wrong weighted-sum formula: $\sum k\binom nk$ is $n\,2^{n-1}$, while $\sum k^2\binom nk$ is $n(n+1)\,2^{n-2}$ — they differ.
- Assuming coefficients strictly increase with $k$: they rise to the middle then fall (unimodality), so $\binom nk$ is not largest at $k=n$.
- Applying the finite binomial theorem to $(1+x)^\alpha$ with non-integer $\alpha$: that requires the infinite binomial series and the condition $|x|<1$.
- Using $\binom nk = n!/(k!(n-k)!)$ when $k<0$ or $k>n$: by convention $\binom nk = 0$ there; state the convention if you use it.
- Missing the sign $(-1)^k$ in upper negation or in $(x-y)^n$: e.g. $(x-y)^3 = x^3-3x^2y+3xy^2-y^3$.
- Reporting $\binom nk$ as the coefficient of a weighted term $(ax^p+by^q)^n$: the coefficient also contains $a^kb^{n-k}$ and any signs.
- Thinking $\sum_{k=0}^n \binom nk^2 = \left(\sum_{k=0}^n\binom nk\right)^2$: it equals $\binom{2n}{n}$, not $4^n$.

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

6. **Weighted sum**: Compute $\sum_{k=0}^4 k\binom 4k$.  
   Answer: $n\,2^{n-1} = 4\cdot2^3 = 32$. Check: $0+4+12+12+4 = 32$.

7. **Weighted sum $k^2$**: Compute $\sum_{k=0}^3 k^2\binom 3k$.  
   Answer: $n(n+1)\,2^{n-2} = 3\cdot4\cdot2 = 24$. Check: $0+3+12+9 = 24$.

8. **Binomial distribution**: $X\sim\mathrm{Bin}(4,\tfrac12)$. Find $P(X=2)$ and $\mathbb E[X]$.  
   Answer: $P(X=2)=\binom42(\tfrac12)^4=6/16=3/8$; $\mathbb E[X]=np=2$.

9. **Coefficient extraction**: $[x^4](1+x)^{12}$.  
   Answer: $\binom{12}{4} = 495$.

10. **Upper negation**: $\binom{-4}{3}$.  
    Answer: $(-1)^3\binom{6}{3} = -20$.

11. **Sum of squares**: $\sum_{k=0}^6 \binom 6k^2$.  
    Answer: $\binom{12}{6} = 924$.

12. **Maximum coefficient**: Where is the largest coefficient in row $n=10$?  
    Answer: At $k=5$ since $(n+1)/2 = 5.5$; value $\binom{10}{5} = 252$.

13. **Binomial series**: First three terms of $(1+x)^{1/2}$.  
    Answer: $1 + \frac12x - \frac18x^2 + \cdots$ (valid for $|x|<1$).

14. **Lattice paths**: Monotone paths from $(0,0)$ to $(3,4)$.  
    Answer: $\binom{3+4}{3} = \binom73 = 35$.

## Related

- Topic guide: `/topics/binomial-theorem/`
- Topic: `/topics/counting/`
- Topic: `/topics/number-theory/`
- Guide: `/guides/odd-even-subsets/`
- Cheatsheet: `/cheatsheets/modular-arithmetic/`
- Cheatsheet: `/cheatsheets/congruences/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
