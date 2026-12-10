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
| Congruent modulo $m$ | kongruent modulo $m$ | $a\equiv b\pmod m \iff m\mid(a-b)$. |
| Residue class | restklasse | $[a]_m = \{b: b\equiv a\pmod m\}$; the set of all integers congruent to $a$ mod $m$. |
| Reduced residue system | nedsat restsystem | A set of representatives, one from each invertible class mod $m$; size $\varphi(m)$. |
| Euler's phi function | Eulers phi-funktion | $\varphi(m)$: count of integers in $\{1,\dots,m\}$ coprime to $m$. |
| Multiplicative function | multiplikativ funktion | $f(ab)=f(a)f(b)$ whenever $\gcd(a,b)=1$; $\varphi$ and $\gcd$-related functions are multiplicative. |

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
| Euler's theorem | $\gcd(a,m)=1 \Rightarrow a^{\varphi(m)}\equiv1\pmod m$. | Reduce large powers modulo $m$. |
| Fermat's little theorem | $p$ prime, $p\nmid a \Rightarrow a^{p-1}\equiv1\pmod m$; $a^p\equiv a\pmod p$ for all $a$. | Special case of Euler's theorem for prime modulus. |
| Linear congruence | $ax\equiv b\pmod m$ solvable iff $\gcd(a,m)\mid b$; then $\gcd(a,m)$ solutions mod $m$. | Solve modular linear equations. |
| Chinese remainder theorem | Pairwise coprime moduli $m_1,\dots,m_k$: system $x\equiv a_i\pmod{m_i}$ has unique solution mod $\prod m_i$. | Combine congruences into one modulus. |
| $a^{\varphi(m)}\equiv1$ | Euler's theorem for coprime base and modulus. | Modular exponent reduction. |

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
| $a\equiv b\pmod m \iff m\mid(a-b)$ | Definition of congruence. |
| $[a]_m = \{b: b\equiv a\pmod m\}$ | Residue class modulo $m$. |
| $a^{\varphi(m)}\equiv1\pmod m$ if $\gcd(a,m)=1$ | Euler's theorem. |
| $a^{p-1}\equiv1\pmod p$ if $p$ prime, $p\nmid a$ | Fermat's little theorem. |
| $ax\equiv b\pmod m$ solvable iff $\gcd(a,m)\mid b$ | Linear congruence solvability. |
| CRT unique mod $\prod m_i$ | Chinese remainder theorem for pairwise coprime moduli. |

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
- **Congruence arithmetic**: If $a\equiv b$ and $c\equiv d\pmod m$, then $a+c\equiv b+d$, $a-c\equiv b-d$, $ac\equiv bd\pmod m$.
- **Cancellation mod $m$**: $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$. Cancel $c$ only if $\gcd(c,m)=1$ to keep modulus $m$.
- **Modular inverse**: $a^{-1}\pmod m$ exists iff $\gcd(a,m)=1$; find via EEA giving $sa+tm=1$, then $s\equiv a^{-1}$.
- **Euler/Fermat reduction**: To compute $a^N\pmod m$ with $\gcd(a,m)=1$, reduce exponent $N\bmod\varphi(m)$ (or $N\bmod(p-1)$ for prime $p$).
- **CRT construction**: For moduli $m_1,m_2$ coprime, $M=m_1m_2$, $M_i=M/m_i$, $y_i=M_i^{-1}\bmod m_i$, solution $x=\sum a_iM_i y_i\bmod M$.
- **Multiplicativity of $\varphi$**: $\varphi(mn)=\varphi(m)\varphi(n)$ when $\gcd(m,n)=1$; $\varphi(p^k)=p^k-p^{k-1}$ for prime power.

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
- Cancelling a factor in a congruence without adjusting the modulus: $ca\equiv cb\pmod m\Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$.
- Assuming modular inverse always exists. $a^{-1}\bmod m$ exists iff $\gcd(a,m)=1$.
- Applying Fermat's little theorem when modulus is not prime — use Euler's theorem with $\varphi(m)$ instead.
- Forgetting the solvability condition $\gcd(a,m)\mid b$ for $ax\equiv b\pmod m$.
- Using CRT when moduli are not pairwise coprime — then solution may not exist or not be unique mod product.
- Reducing exponent mod $\varphi(m)$ when $\gcd(a,m)\ne1$ — Euler/Fermat require coprimality.
- Confusing $\varphi(m)$ (count coprime to $m$) with $m-1$ (only equal when $m$ prime).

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

6. **Solve** $7x\equiv3\pmod{10}$.  
   Answer: $\gcd(7,10)=1\mid3$, solvable. $7^{-1}\bmod{10}=3$ (since $7\cdot3=21\equiv1$). $x\equiv3\cdot3=9\pmod{10}$.

7. **Euler**: Compute $3^{100}\pmod7$. $\gcd(3,7)=1$, $\varphi(7)=6$. $100\bmod6=4$, so $3^{100}\equiv3^4=81\equiv4\pmod7$.

8. **CRT**: Solve $x\equiv2\pmod3$, $x\equiv3\pmod5$.  
   Answer: $M=15$, $M_1=5,y_1=5^{-1}\bmod3=2$, $M_2=3,y_2=3^{-1}\bmod5=2$. $x=2\cdot5\cdot2+3\cdot3\cdot2=20+18=38\equiv8\pmod{15}$.

9. **Linear congruence**: $6x\equiv4\pmod{10}$ solvable? How many solutions?  
   Answer: $\gcd(6,10)=2\mid4$, yes; 2 solutions mod 10 ($x\equiv4,9\pmod{10}$).

10. **Phi**: Compute $\varphi(12)$.  
    Answer: $12=2^2\cdot3$, $\varphi(12)=\varphi(4)\varphi(3)=2\cdot2=4$ (or $\{1,5,7,11\}$).

## Related

- Topic guide: `/topics/number-theory/`
- Guide: `/guides/euclidean-algorithm/`
- Topic: `/topics/congruences/` (modular arithmetic uses these tools)
- Exam index: `/exams/`
- Calculator: `/calculators/`
