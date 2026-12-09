# Number Theory cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Divides / divisor | deler | $a \mid b \iff \exists q\in\mathbb Z: b=aq$. |
| Prime | et primtal | Integer $>1$ whose only positive divisors are $1$ and itself. |
| Composite | et sammensat tal | Integer $>1$ that is not prime. |
| Prime factorization | primfaktorisering | Unique (up to order) product of prime powers $n = p_1^{e_1}\cdots p_k^{e_k}$ for $n>1$. |
| Greatest common divisor | største fælles divisor | $\gcd(a,b)$: largest $d>0$ with $d\mid a$ and $d\mid b$. $\gcd(0,0)$ undefined. |
| Least common multiple | mindste fælles multiple | $\operatorname{lcm}(a,b)$: smallest positive multiple of both $a,b$. |
| Bézout coefficients | Bézout-koefficienter | Integers $s,t$ with $\gcd(a,b)=sa+tb$. |
| Extended Euclidean algorithm | den udvidede Euclid-algoritme | Computes $\gcd(a,b)$ and Bézout coefficients $s,t$ simultaneously. |
| Division algorithm | divisionsalgoritmen | $a = bq + r$ with $0 \le r < \lvert b\rvert$ for $b\ne 0$. Unique $q,r$. |
| Euclid's lemma | Euclids lemma | If prime $p \mid ab$, then $p\mid a$ or $p\mid b$. |
| Well-ordering principle | velordningsprincippet | Every nonempty subset of $\mathbb N$ has a least element. Equivalent to induction. |

## Key theorems

| Theorem | Statement (with hypotheses) | When you need it |
|---|---|---|
| Fundamental Theorem of Arithmetic | Every $n>1$ has unique prime factorization $n=\prod p_i^{e_i}$ | Factor integers; compare exponents. |
| Euclid's lemma | Prime $p \mid ab \Rightarrow p\mid a \lor p\mid b$ | Split prime divisibility across product. |
| Bézout's identity | $\exists s,t\in\mathbb Z:\ \gcd(a,b)=sa+tb$ | Prove $\gcd$ as linear combination; find modular inverses. |
| Extended Euclid invariant | $r_i = s_i a + t_i b$ at every row of EEA table | Track coefficients while computing $\gcd$. |
| $\gcd \cdot \operatorname{lcm}$ | $\gcd(a,b) \cdot \operatorname{lcm}(a,b) = \lvert ab\rvert$ | Compute one from the other. |
| $\gcd$ reduction | $\gcd(a,b) = \gcd(b, a \bmod b)$ | Core step of Euclidean algorithm. |
| $\gcd$ power rule | $\gcd(a^k,b^k) = \gcd(a,b)^k$ | Simplify powers in gcd problems. |
| Coprime sum/product | $\gcd(a,b)=1 \Rightarrow \gcd(a+b,ab)=1$ | Quick coprimality deduction. |
| Divisibility of $a^n \pm b^n$ | $a-b \mid a^n-b^n$; $a+b \mid a^n+b^n$ for odd $n$ | Factor and prove divisibility. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $a = bq + r,\ 0 \le r < \lvert b\rvert$ | Division with remainder. |
| $a \mid b \iff \exists q\in\mathbb Z:\ b=aq$ | Divisibility definition. |
| $n = \prod p_i^{e_i}$ | Unique prime factorization ($n>1$). |
| $p \mid ab \Rightarrow p\mid a \lor p\mid b$ (prime $p$) | Euclid's lemma. |
| $r_0=a,\ r_1=b,\ r_i = r_{i-2} \bmod r_{i-1}$ | Euclid's algorithm for $\gcd$. |
| $r_{i-2} = q_i r_{i-1} + r_i$ | Record division line in EEA table. |
| $r_i = s_i a + t_i b$ | Bézout invariant in EEA table. |
| $\gcd(a,b) = sa + tb$ | Write gcd as linear combination. |
| $\operatorname{lcm}(a,b) = \lvert ab\rvert / \gcd(a,b)$ | Compute lcm from gcd. |
| $d = \gcd(a,b) \Rightarrow d^2 \mid ab$ | Necessary condition for candidate gcd. |
| $ab \mid cd \land p\text{ prime}\mid a \Rightarrow p\mid c \lor p\mid d$ | Reason about divisibility of products. |

## Identities & manipulation techniques

- **Euclid's algorithm recipe**: While $b \ne 0$: $(a,b) \leftarrow (b, a \bmod b)$. Last nonzero $b$ is $\gcd$.
- **Extended Euclid table**: Columns $r_i = q_i r_{i+1} + r_{i+2}$, $s_i$, $t_i$. Start $(s_0,t_0)=(1,0)$, $(s_1,t_1)=(0,1)$. Update $s_{i+2}=s_i-q_{i+1}s_{i+1}$, $t_{i+2}=t_i-q_{i+1}t_{i+1}$. Last nonzero $r_i$ is $\gcd$; its $s_i,t_i$ are Bézout coefficients.
- **Modular inverse from EEA**: If $\gcd(a,m)=1$, EEA gives $sa+tm=1 \Rightarrow s \equiv a^{-1} \pmod m$. Reduce $s$ modulo $m$ to $0 \le s < m$.
- **Candidate gcd test**: For $ab = N$, if $d=\gcd(a,b)$ then $d^2 \mid N$. Compare prime exponents: each exponent in $d^2$ is $\le$ exponent in $N$.
- **$\gcd\cdot\operatorname{lcm}=ab$**: Use to compute one from the other. $\operatorname{lcm}(12,18)=216/6=36$.
- **$\gcd(a,b)=1 \Rightarrow \gcd(a+b,ab)=1$**: Proof: any common prime divisor of $a+b$ and $ab$ would divide $a$ or $b$ (by Euclid's lemma on $ab$), and then also the other, contradicting $\gcd=1$.
- **$a^n - b^n$ factorization**: $(a-b)(a^{n-1}+a^{n-2}b+\cdots+b^{n-1})$. Hence $a-b \mid a^n-b^n$.
- **$a^n + b^n$ for odd $n$**: $(a+b)(a^{n-1}-a^{n-2}b+\cdots+b^{n-1})$. Hence $a+b \mid a^n+b^n$ when $n$ odd.
- **$\gcd(a^k,b^k) = \gcd(a,b)^k$**: Prime exponents multiply by $k$.
- **Prime factorization comparison**: To test if $d$ can be $\gcd(a,b)$ given $ab=N$, check $d^2 \mid N$ (i.e., $2\cdot\text{exponent in } d \le \text{exponent in } N$).
- **Calculator**: `extended_euclidean_table(662, 414)` prints full table with gcd=2, Bézout: -5*662 + 8*414. `lcm(24, 36)` returns 72.

## Common exam traps

- Confusing divisor with multiple. In $3\mid 12$, $3$ is divisor, $12$ is multiple.
- Using $a\mid b$ when only remainder computed. $17=3\cdot5+2$ shows $5\nmid 17$.
- Testing primality up to $n-1$. For composite $n$, test prime divisors up to $\sqrt n$ only.
- Assuming prime factor order matters. $12=2^2\cdot3=3\cdot2^2$ is same factorization.
- Applying Euclid's lemma to composite factor. $6\mid ab$ does NOT imply $6\mid a$ or $6\mid b$.
- Stopping Euclid at zero remainder and reporting zero as gcd. Gcd is the **last nonzero** remainder.
- Confusing $\gcd(a,b)$ with Bézout coefficient. Coefficients are $s,t$ in $sa+tb=\gcd(a,b)$.
- Dividing by gcd without checking divisibility. $\operatorname{lcm}(12,18)=36$ because $12\cdot18=216$, $216/6=36$.
- Assuming $\gcd(a,b)\mid\gcd(c,d)$ follows from $ab\mid cd$. Counterexample: $6\cdot1\mid2\cdot3$, but $\gcd(6,1)=6\nmid1=\gcd(2,3)$.
- Checking only $d\mid ab$ for candidate gcd. Stronger necessary test: $d^2 \mid ab$; compare prime exponents.

## Quick self-check

1. **Compute** $\gcd(662, 414)$ and Bézout coefficients.  
   Answer: $\gcd=2$; $2 = (-5)\cdot662 + 8\cdot414$.

2. **Given** $ab=5292=2^2\cdot3^3\cdot7^2$, which cannot be $\gcd(a,b)$? Options: $1, 3, 36, 42$.  
   Answer: $36$ (since $36^2=2^4\cdot3^4 \nmid 5292$).

3. **Find** $\operatorname{lcm}(24, 36)$ using $\gcd\cdot\operatorname{lcm}=ab$.  
   Answer: $\gcd=12$, $24\cdot36=864$, $\operatorname{lcm}=864/12=72$.

4. **True/False**: $\gcd(a,b)=1 \Rightarrow \gcd(a+b,ab)=1$.  
   Answer: True. Any common prime divisor would divide $a$ or $b$, then both.

5. **Calculator**: Run `extended_euclidean_table(252, 105)`.  
   Answer: Prints gcd=21, Bézout: $21 = (-2)\cdot252 + 5\cdot105$.

## Related

- Topic guide: `/topics/number-theory/`
- Guide: `/guides/euclidean-algorithm/`
- Topic: `/topics/congruences/` (modular arithmetic uses these tools)
- Exam index: `/exams/`
- Calculator: `/calculators/`
