# Modular Arithmetic cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Congruence modulo $m$ | en kongruens modulo $m$ | $a \equiv b \pmod m \iff m \mid (a-b) \iff a = b + km$ for some $k \in \mathbb Z$. Read "$a$ is congruent to $b$ modulo $m$". |
| Residue class | en restklasse | $[a]_m = \{b \in \mathbb Z : b \equiv a \pmod m\}$, all integers with the same remainder as $a$ upon division by $m$. |
| $\mathbb Z/m\mathbb Z$ | restklasser modulo $m$ | The set of residue classes $\{0,1,\dots,m-1\}$, equipped with addition and multiplication modulo $m$. |
| Complete residue system | et komplet restsæt | A set containing exactly one representative from each residue class mod $m$; $\{0,1,\dots,m-1\}$ is the standard one. |
| Reduced residue system | et reduceret restsæt | One representative from each class $[a]_m$ with $\gcd(a,m)=1$; these classes are precisely the units mod $m$. |
| Unit / invertible element | en enhed | $a \in \mathbb Z/m\mathbb Z$ has a multiplicative inverse iff $\gcd(a,m)=1$. |
| Zero divisor | en nuldivisor | Nonzero $a$ with $ab\equiv0\pmod m$ for some nonzero $b$. Zero divisors exist exactly when $m$ is composite. |
| Modular inverse | en modulær invers | $a^{-1} \pmod m$: the unique $x$ with $ax \equiv 1 \pmod m$; exists iff $\gcd(a,m)=1$. |
| Division modulo $m$ | division modulo $m$ | $\frac ab \pmod m$ means $a\cdot b^{-1}\pmod m$; defined only when $\gcd(b,m)=1$. |
| Linear congruence | en lineær kongruens | An equation $ax \equiv b \pmod m$ in the unknown $x$. |
| Euler's totient | Eulers $\varphi$-funktion | $\varphi(m)$ = number of $1\le a\le m$ with $\gcd(a,m)=1$. Equals $\lvert(\mathbb Z/m\mathbb Z)^\times\rvert$. |
| Order of an element | en elements orden | Smallest $t\ge1$ with $a^t\equiv1\pmod m$; defined only when $\gcd(a,m)=1$, and $t\mid\varphi(m)$. |
| Primitive root | en primitiv rod | A class $g$ mod prime $p$ whose powers run through all nonzero classes; $\operatorname{ord}_p(g)=p-1$. |
| Pairwise coprime | parvis indbyrdes primiske | $\gcd(m_i,m_j)=1$ for every $i\ne j$. |
| Fast exponentiation | hurtig eksponentiering | Square-and-multiply: compute $a^k\bmod m$ in $O(\log k)$ multiplications by scanning the binary digits of $k$. |
| Quadratic residue | en kvadratisk rest | $a$ is a quadratic residue mod an odd prime $p$ if $x^2\equiv a\pmod p$ is solvable with $p\nmid a$. |
| Legendre symbol | Legendre-symbolet | $\left(\frac ap\right)\in\{0,1,-1\}$: $0$ if $p\mid a$, $1$ if $a$ is a non-zero square mod $p$, $-1$ otherwise. |
| Multiplicative group | den multiplikative gruppe | $(\mathbb Z/m\mathbb Z)^\times = \{[a]:\gcd(a,m)=1\}$, the units under multiplication modulo $m$. |
| Polynomial congruence | en polynomiekongruens | $P(x)\equiv0\pmod m$; modulo a prime, a degree-$d$ polynomial has at most $d$ roots (Lagrange's bound). |
| Order property | ordenens delelighed | When $\gcd(a,m)=1$: $a^k\equiv1\pmod m \iff \operatorname{ord}_m(a)\mid k$. |

## Key theorems

| Theorem | Statement (with hypotheses) | When you need it |
|---|---|---|
| Congruence is an equivalence relation | Reflexive: $a\equiv a$. Symmetric: $a\equiv b\Rightarrow b\equiv a$. Transitive: $a\equiv b,\ b\equiv c\Rightarrow a\equiv c \pmod m$. | Rearrange and chain congruences freely. |
| Compatibility with $+$ and $\cdot$ | $a\equiv b,\ c\equiv d\pmod m \Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Add and multiply both sides of congruences; always legal. |
| Compatibility with subtraction | $a\equiv b\pmod m \Rightarrow a-c\equiv b-c\pmod m$ | Subtract the same value from both sides. |
| Cancellation rule | $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$; modulus stays $m$ iff $\gcd(c,m)=1$ | Cancel a factor only when coprime to modulus. |
| Division not generally valid | $\frac ab\pmod m=a\cdot b^{-1}\pmod m$; exists iff $\gcd(b,m)=1$ | Never "divide" directly; multiply by the inverse. |
| Modular inverse exists | $a^{-1}\pmod m$ exists $\iff \gcd(a,m)=1$ | Check before dividing by $a$ modulo $m$. |
| Linear congruence solvability | $ax\equiv b\pmod m$ solvable $\iff d=\gcd(a,m)\mid b$ | Decide whether a linear congruence has solutions. |
| Linear congruence solution count | If $d\mid b$: exactly $d$ solutions modulo $m$, spaced by $m/d$ | List all solutions when asked. |
| Fermat's little theorem | $p$ prime, $p\nmid a\Rightarrow a^{p-1}\equiv1\pmod p$; always $a^p\equiv a\pmod p$ | Reduce large exponents modulo a prime. |
| Euler's totient theorem | $\gcd(a,m)=1\Rightarrow a^{\varphi(m)}\equiv1\pmod m$ | Reduce exponents modulo a composite $m$. |
| Totient formula | $\varphi(m)=m\displaystyle\prod_{p\mid m}\Bigl(1-\frac1p\Bigr)$ | Compute $\varphi(m)$ from prime factorization. |
| Wilson's theorem | $p$ prime $\Rightarrow (p-1)!\equiv-1\pmod p$ | Factorials modulo a prime; primality tests. |
| Chinese remainder theorem | Pairwise coprime moduli $\Rightarrow$ unique solution modulo $\prod m_i$ | Solve systems of congruences. |
| Order divides $\varphi(m)$ | If $\gcd(a,m)=1$, then $\operatorname{ord}_m(a)\mid\varphi(m)$ | Bound the order of a unit (Lagrange for $(\mathbb Z/m\mathbb Z)^\times$). |
| Primitive roots mod $p$ | Every prime $p$ has a primitive root of order $p-1$ | Generators of $(\mathbb Z/p\mathbb Z)^\times$. |
| Fast exponentiation | $a^k\bmod m$ via square-and-multiply in $O(\log k)$ multiplications | Compute large powers without handling $a^k$ unreduced. |
| Euler's criterion | $\left(\frac ap\right)\equiv a^{(p-1)/2}\pmod p$ for odd prime $p$, $p\nmid a$ | Decide quadratic residuosity with a single modular powering. |
| Quadratic reciprocity | For distinct odd primes $p,q$: $\left(\frac pq\right)\left(\frac qp\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}$ | Swap the numerator and denominator of a Legendre symbol, with a sign when both are $\equiv3\pmod4$. |
| Square roots of $x^2\equiv a$ | Mod odd prime $p$: $x^2\equiv a\pmod p$ has $1+\left(\frac ap\right)$ solutions | Count square roots modulo a prime. |
| Primitive root powers | $g$ primitive mod $p$: $g^i$ runs through all units iff $\gcd(i,p-1)=1$ | List generators; there are $\varphi(p-1)$ primitive roots mod $p$. |
| Lagrange root bound | A degree-$d$ polynomial mod prime $p$ has at most $d$ roots unless it is the zero polynomial | Bound the number of roots of a polynomial congruence. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $a\equiv b\pmod m \iff m\mid(a-b) \iff a=b+km$ | Convert between congruence, divisibility, and linear form. |
| $a\equiv b,\ c\equiv d\pmod m \Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Add/multiply congruences; always legal. |
| $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$ | Cancellation; modulus shrinks unless $\gcd(c,m)=1$. |
| $a^{-1}\pmod m$ exists $\iff \gcd(a,m)=1$ | Invertibility test before dividing. |
| $sa+tm=1 \Rightarrow a^{-1}\equiv s\pmod m$ | Find the inverse from the extended Euclidean algorithm. |
| $\dfrac ab \pmod m \equiv a\cdot b^{-1}\pmod m$ | Division mod $m$ means multiply by the inverse; needs $\gcd(b,m)=1$. |
| $d=\gcd(a,m),\ d\mid b \Rightarrow x\equiv (b/d)(a/d)^{-1}\pmod{m/d}$ | Solve $ax\equiv b\pmod m$; $d$ solutions modulo $m$. |
| $x\equiv a_i\pmod{m_i}$, $\gcd(m_i,m_j)=1 \Rightarrow$ unique $x\bmod \prod m_i$ | CRT: combine pairwise-coprime congruences into one. |
| $M=\prod m_i,\ M_k=M/m_k,\ x\equiv\sum_k a_k M_k(M_k^{-1}\bmod m_k)\pmod M$ | Explicit CRT construction. |
| $\varphi(m)=m\prod_{p\mid m}(1-\frac1p)$; $\varphi(p)=p-1,\ \varphi(p^k)=p^k-p^{k-1}$ | Totient from prime factors. |
| $a^{p-1}\equiv1\pmod p$ ($p$ prime, $p\nmid a$); $a^p\equiv a\pmod p$ always | Exponent reduction (Fermat). |
| $a^{\varphi(m)}\equiv1\pmod m$ ($\gcd(a,m)=1$) | Exponent reduction (Euler). |
| $(p-1)!\equiv-1\pmod p$ ($p$ prime) | Wilson's theorem. |
| $\operatorname{ord}_m(a)\mid\varphi(m)$ | Order bound for units. |
| $a^k\bmod m$ by square-and-multiply | Fast modular exponentiation, $O(\log k)$ multiplications. |
| $\left(\frac ap\right)\equiv a^{(p-1)/2}\pmod p$ | Euler's criterion for the Legendre symbol. |
| $\left(\frac pq\right)\left(\frac qp\right) = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}$ | Quadratic reciprocity for odd primes $p\ne q$. |
| $\#\{x:x^2\equiv a\pmod p\} = 1+\left(\frac ap\right)$ | Number of square roots modulo an odd prime. |
| $a^k\equiv1\pmod m \iff \operatorname{ord}_m(a)\mid k$ | Exponents giving 1 are exactly the multiples of the order. |
| $\#\{\text{primitive roots mod }p\} = \varphi(p-1)$ | Count of generators of $(\mathbb Z/p\mathbb Z)^\times$. |

## Identities & manipulation techniques

- **Never divide directly.** $\frac ab \pmod m$ is shorthand for $a\cdot b^{-1}\pmod m$, and $b^{-1}$ exists iff $\gcd(b,m)=1$. If $\gcd(b,m)>1$, the fraction is undefined modulo $m$.
- **Cancellation shrinks the modulus.** From $ac\equiv bc\pmod m$, with $d=\gcd(c,m)$, conclude $a\equiv b\pmod{m/d}$. You keep modulus $m$ only when $\gcd(c,m)=1$.
- **Solving $ax\equiv b\pmod m$ recipe:**
  1. Compute $d=\gcd(a,m)$.
  2. If $d\nmid b$: no solution.
  3. Divide by $d$: $(a/d)x\equiv b/d\pmod{m/d}$.
  4. Invert $a/d$ modulo $m/d$ (exists since $\gcd(a/d,m/d)=1$).
  5. $x\equiv (b/d)(a/d)^{-1}\pmod{m/d}$.
  6. All $d$ solutions mod $m$: $x=x_0+(m/d)k,\ k\in\mathbb Z$.
- **Reducing exponents.** $a^k\equiv a^{k\bmod(p-1)}\pmod p$ if $p\nmid a$; $a^k\equiv a^{k\bmod\varphi(m)}\pmod m$ if $\gcd(a,m)=1$. Always reduce the base modulo $m$ first.
- **CRT consistency for non-coprime moduli.** $x\equiv a\pmod m,\ x\equiv b\pmod n$ is consistent iff $a\equiv b\pmod{\gcd(m,n)}$; the period is $\operatorname{lcm}(m,n)$, not $mn$.
- **Splitting and merging.** If $\gcd(m,n)=1$, then $x\equiv a\pmod{mn} \iff x\equiv a\pmod m \land x\equiv a\pmod n$.
- **Zero divisors when composite.** If $m=rs$ with $1<r,s<m$, then $rs\equiv0\pmod m$ although $r\not\equiv0$ and $s\not\equiv0$: a product can vanish without either factor vanishing.
- **Field when prime.** $m=p$ prime $\Rightarrow$ every nonzero class is a unit, so $\mathbb Z/p\mathbb Z$ is a field; then $c\not\equiv0\pmod p$ can always be cancelled from $ac\equiv bc\pmod p$.
- **Square-and-multiply.** Write $k$ in binary; starting from result 1, scan the bits: square each step, and multiply by $a$ on every 1-bit, reducing modulo $m$ after each operation.
- **Prime vs composite impact.** Prime modulus $\Rightarrow$ field, all nonzero elements invertible, primitive roots exist. Composite modulus $\Rightarrow$ zero divisors, not all elements invertible, order still divides $\varphi(m)$ for units.
- **Calculator:** `solve_linear_congruence(6, 3, 27)` returns `(5, 9)` ($x\equiv5\pmod9$). `mod_pow(7, 1000, 11)` returns 1. `crt([1, 4, 3], [2, 5, 7])` returns `(59, 70)`.
- **Quadratic residuosity by Euler criterion**: Is $3$ a square mod $7$? $3^{(7-1)/2} = 3^3 = 27 \equiv 6 \equiv -1\pmod7$ → not a residue; the squares mod 7 are $1,2,4$, confirming 3 is absent.
- **Legendre symbol via reciprocity**: $\left(\frac{3}{11}\right)$: both $3\equiv11\equiv3\pmod4$, so the sign is $-1$: $\left(\frac{3}{11}\right) = -\left(\frac{11}{3}\right) = -\left(\frac{2}{3}\right) = -(-1) = 1$ → residue, and indeed $5^2 = 25 \equiv 3\pmod{11}$.
- **Square roots mod a prime**: $x^2\equiv4\pmod7$ has exactly two roots, $x\equiv2$ and $x\equiv5\pmod7$.
- **Composite modulus anomaly**: $x^2\equiv1\pmod8$ has four roots $1,3,5,7$ — more than the degree 2 allows over a field, because 8 is composite.
- **Primitive root mod 7**: Powers of 3 are $3,2,6,4,5,1$ — all nonzero classes — so 3 is primitive mod 7; there are $\varphi(6)=2$ primitive roots (3 and 5).

## Common exam traps

- Treating $a\equiv b\pmod m$ as ordinary numerical equality. It means $m\mid(a-b)$; you may add or subtract multiples of $m$ freely.
- "Dividing" both sides by $c$ without checking $\gcd(c,m)=1$. The correct cancellation keeps modulus $m/\gcd(c,m)$.
- Claiming every nonzero residue has an inverse. False for composite $m$; you need $\gcd(a,m)=1$.
- Dividing $ax\equiv b\pmod m$ by a non-invertible $a$. First compute $d=\gcd(a,m)$ and check $d\mid b$.
- Keeping modulus $m$ after dividing by $d$. The new modulus is $m/d$, and there are $d$ distinct solutions modulo $m$.
- Reporting only the least nonnegative solution when all solutions are wanted. Give $x\equiv x_0\pmod{m/d}$ (equivalently $d$ classes mod $m$).
- Using the product $mn$ as the CRT period when moduli are not coprime. Use $\operatorname{lcm}(m,n)$ and check consistency modulo $\gcd(m,n)$.
- Applying $a^{p-1}\equiv1\pmod p$ when $p\mid a$. Then $a^{p-1}\equiv0\pmod p$; the always-valid version is $a^p\equiv a\pmod p$.
- Confusing $1/b$ mod $m$ (the modular inverse, found by extended Euclid) with the real number $1/b$.
- Assuming zero divisors exist modulo a prime. They do not: $\mathbb Z/p\mathbb Z$ is a field; zero divisors exist exactly for composite $m$.
- Euler's criterion needs an odd prime modulus with $p\nmid a$; if $p\mid a$ the symbol is $0$, not $\pm1$.
- Quadratic reciprocity carries the sign $(-1)^{\frac{p-1}{2}\frac{q-1}{2}}$; dropping it when both primes are $\equiv3\pmod4$ flips the answer.
- Mod an odd prime, $x^2\equiv a\pmod p$ has 0, 1, or 2 roots — never more.
- A composite modulus can give more roots than the degree suggests, and zero divisors break field intuition ($3\cdot4\equiv0\pmod{12}$).
- $\left(\frac ap\right) = -1$ means "no square root exists", not "the root is negative".

## Quick self-check

1. **Solve** $14x\equiv6\pmod{30}$.  
   Answer: $d=\gcd(14,30)=2$, and $2\mid6$ so solutions exist. Divide: $7x\equiv3\pmod{15}$. $7^{-1}\equiv13\pmod{15}$ ($7\cdot13=91\equiv1$), so $x\equiv39\equiv9\pmod{15}$. The two solutions mod 30 are $x\equiv9,24\pmod{30}$.

2. **Find** $9^{-1}\pmod{26}$.  
   Answer: $\gcd(9,26)=1$. EEA: $26=2\cdot9+8$, $9=1\cdot8+1\Rightarrow1=9-8=9-(26-2\cdot9)=3\cdot9-26$, so $9^{-1}\equiv3\pmod{26}$.

3. **CRT**: Solve $x\equiv2\pmod3,\ x\equiv3\pmod5,\ x\equiv2\pmod7$.  
   Answer: Pairwise coprime, $M=105$. $x\equiv23\pmod{105}$.

4. **Reduce exponent**: $3^{1000}\pmod7$.  
   Answer: $7$ prime, $3^6\equiv1\pmod7$, and $1000\bmod6=4$, so $3^{1000}\equiv3^4=81\equiv4\pmod7$.

5. **Zero divisor**: Exhibit a nonzero zero divisor mod 12.  
   Answer: $3\cdot4=12\equiv0\pmod{12}$ with $3\not\equiv0$ and $4\not\equiv0$, so 3 (and 4) are zero divisors mod 12.

6. **Inverse existence**: Does $7^{-1}\pmod{24}$ exist?  
   Answer: $\gcd(7,24)=1$, yes. $7\cdot7=49\equiv1\pmod{24}$, so $7^{-1}\equiv7\pmod{24}$.

7. **FLT**: Compute $3^{100}\pmod7$.  
   Answer: $3^6\equiv1\pmod7$, so $3^{100}=3^{6\cdot16+4}\equiv3^4=81\equiv4\pmod7$.

8. **Euler**: $\varphi(12)=?$  
   Answer: $12(1-1/2)(1-1/3)=12\cdot\frac12\cdot\frac23=4$.

9. **Calculator**: `mod_pow(3, 1000, 7)` returns 4; `crt([2, 3, 2], [3, 5, 7])` returns `(23, 105)`.

10. **Quadratic residue**: Is $3$ a square mod $7$?  
    Answer: $3^3\equiv-1\pmod7$ → no; the squares mod 7 are $1,2,4$.

11. **Legendre symbol**: $\left(\frac{5}{11}\right)$?  
    Answer: $5^5\equiv1\pmod{11}$ → residue; indeed $4^2=16\equiv5\pmod{11}$.

12. **Square roots**: Solve $x^2\equiv2\pmod7$.  
    Answer: $x\equiv3,4\pmod7$ ($3^2=2$, $4^2=2$).

13. **Composite anomaly**: Roots of $x^2\equiv1\pmod8$.  
    Answer: $1,3,5,7$ — four roots because 8 is composite.

14. **Primitive roots mod 7**: How many, and which?  
    Answer: $\varphi(6)=2$; they are 3 and 5.

## Related

- Topic guide: `/topics/congruences/`
- Topic: `/topics/number-theory/`
- Cheatsheet: `/cheatsheets/congruences/`
- Cheatsheet: `/cheatsheets/binomial-theorem/`
- Formula explorer: [Modular arithmetic](../formula-explorer/modular-arithmetic.md)
- Guide: `/guides/euclidean-algorithm/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
