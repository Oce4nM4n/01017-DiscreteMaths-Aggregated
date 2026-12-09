# Congruences cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Congruence modulo $m$ | en kongruens | $a \equiv b \pmod m \iff m \mid (a-b)$. |
| Residue class | en restklasse | $[a]_m = \{b \in \mathbb Z: b \equiv a \pmod m\}$. |
| Complete residue system | et komplet restsytem | A set containing exactly one representative from each class modulo $m$. |
| Modular inverse | en modulær invers | $a^{-1} \pmod m$: unique $x$ with $ax \equiv 1 \pmod m$; exists iff $\gcd(a,m)=1$. |
| Linear congruence | en lineær kongruens | $ax \equiv b \pmod m$. |
| Chinese Remainder Theorem (CRT) | den kinesiske restsætning | Pairwise coprime moduli $\Rightarrow$ unique solution mod product. |
| Pairwise coprime | parvis indbyrdes primiske | $\gcd(m_i, m_j)=1$ for all $i\ne j$. |
| Euler's totient | Eulers $\varphi$-funktion | $\varphi(m)$ = number of $1\le a\le m$ with $\gcd(a,m)=1$. |
| Fermat's little theorem | Fermats lille sætning | Prime $p$, $p\nmid a \Rightarrow a^{p-1} \equiv 1 \pmod p$; also $a^p \equiv a \pmod p$ for all $a$. |
| Euler's theorem | Eulers sætning | $\gcd(a,m)=1 \Rightarrow a^{\varphi(m)} \equiv 1 \pmod m$. |

## Key theorems

| Theorem | Statement (with hypotheses) | When you need it |
|---|---|---|
| Congruence equivalence | $a\equiv b\pmod m \iff m\mid(a-b) \iff a\bmod m = b\bmod m$ | Convert between notations. |
| Add/multiply congruences | $a\equiv b,\ c\equiv d\pmod m \Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Simplify expressions with unknowns. |
| Cancellation rule | $ac\equiv bc\pmod m,\ \gcd(c,m)=1 \Rightarrow a\equiv b\pmod m$ | Cancel factor ONLY when coprime to modulus. |
| Modular inverse exists | $a^{-1}\pmod m$ exists $\iff \gcd(a,m)=1$ | Check before dividing by $a$ modulo $m$. |
| Linear congruence solvability | $ax\equiv b\pmod m$ solvable $\iff d=\gcd(a,m)\mid b$ | Decide if solution exists. |
| Linear congruence solution | $d\mid b \Rightarrow x \equiv (b/d)(a/d)^{-1} \pmod{m/d}$ | Find solution; period is $m/d$, not $m$. |
| CRT (pairwise coprime) | $x\equiv a_i\pmod{m_i}$, $\gcd(m_i,m_j)=1$ $\Rightarrow$ unique sol mod $\prod m_i$ | Solve system with coprime moduli. |
| General CRT | Consistent system $\Rightarrow$ unique sol mod $\operatorname{lcm}(m_1,\dots,m_k)$ | Handle non-coprime moduli. |
| Fermat's little theorem | Prime $p$, $p\nmid a \Rightarrow a^{p-1}\equiv1\pmod p$; $a^p\equiv a\pmod p$ always | Reduce large exponents modulo prime. |
| Euler's theorem | $\gcd(a,m)=1 \Rightarrow a^{\varphi(m)}\equiv1\pmod m$ | Reduce exponents modulo composite $m$. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $a\equiv b\pmod m \iff m\mid(a-b)$ | Convert to divisibility. |
| $a\equiv b\pmod m \iff a\bmod m = b\bmod m$ | Check by comparing remainders. |
| $a\equiv b,\ c\equiv d\pmod m \Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Algebraic manipulation. |
| $ac\equiv bc\pmod m,\ \gcd(c,m)=1 \Rightarrow a\equiv b\pmod m$ | Cancel $c$ (coprime case only). |
| $a^{-1}\pmod m$ exists $\iff \gcd(a,m)=1$ | Check invertibility. |
| $sa+tm=1 \Rightarrow a^{-1}\equiv s\pmod m$ | Find inverse from EEA. |
| $d=\gcd(a,m),\ ax\equiv b\pmod m$ solvable $\iff d\mid b$ | Existence condition. |
| $d\mid b \Rightarrow x\equiv (b/d)(a/d)^{-1}\pmod{m/d}$ | Solution with correct period $m/d$. |
| $x\equiv a\pmod m,\ x\equiv b\pmod n,\ \gcd(m,n)=1$ | CRT: period $mn$. |
| $x=\sum a_k M_k y_k \pmod M$, $M=\prod m_k$, $M_k=M/m_k$, $M_k y_k\equiv1\pmod{m_k}$ | Explicit CRT computation. |
| $M=\operatorname{lcm}(m_1,\dots,m_r)$ | Period when moduli not coprime. |
| $a^{p-1}\equiv1\pmod p$ ($p$ prime, $p\nmid a$) | Exponent reduction (Fermat). |

## Identities & manipulation techniques

- **All equivalent forms of congruence**: $a\equiv b\pmod m \iff m\mid(a-b) \iff a-b=km \iff a\bmod m = b\bmod m \iff a$ and $b$ have same remainder class.
- **Cancelling rules**: $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$. Full cancellation ($a\equiv b\pmod m$) ONLY when $\gcd(c,m)=1$. If $\gcd(c,m)=d>1$, you can only cancel to modulus $m/d$.
- **Solving $ax\equiv b\pmod m$ recipe**:
  1. Compute $d=\gcd(a,m)$.
  2. If $d\nmid b$: no solution.
  3. Divide everything by $d$: $(a/d)x \equiv b/d \pmod{m/d}$.
  4. Find inverse of $a/d$ modulo $m/d$ (exists since $\gcd(a/d,m/d)=1$).
  5. $x \equiv (b/d)\cdot(a/d)^{-1} \pmod{m/d}$.
  6. Solution set: $x = x_0 + (m/d)\cdot k,\ k\in\mathbb Z$.
- **Working with fractions modulo $m$**: $\frac{a}{b} \equiv a \cdot b^{-1} \pmod m$, valid only when $\gcd(b,m)=1$. Multiply by inverse, don't "divide".
- **Splitting/merging congruences**: $x\equiv a\pmod{mn}$ with $\gcd(m,n)=1 \iff x\equiv a\pmod m \land x\equiv a\pmod n$. Conversely, CRT merges pairwise coprime congruences.
- **Proving $a^n-b^n$ divisible**: Factor $a^n-b^n = (a-b)(a^{n-1}+a^{n-2}b+\cdots+b^{n-1}) \Rightarrow a-b \mid a^n-b^n$. For $a^n+b^n$ with odd $n$: $a+b \mid a^n+b^n$.
- **Reducing exponents with Fermat/Euler**: $a^k \equiv a^{k \bmod (p-1)} \pmod p$ (if $p\nmid a$). For composite $m$: $a^k \equiv a^{k \bmod \varphi(m)} \pmod m$ (if $\gcd(a,m)=1$).
- **Modular inverse via EEA**: Run extended Euclid on $(a,m)$; the $s$ coefficient with $sa+tm=1$ gives $a^{-1}\equiv s\pmod m$.
- **Consistency of non-coprime CRT**: $x\equiv a\pmod m,\ x\equiv b\pmod n$ consistent $\iff a\equiv b\pmod{\gcd(m,n)}$.
- **Computing $\gcd$**: $\gcd(a,b)=\gcd(b,a\bmod b)$ — repeat until zero.
- **Calculator**: `solve_linear_congruence(6, 3, 27)` returns `(5, 9)` meaning $x\equiv5\pmod9$. `congruences_system_solver([[1,2],[4,5],[3,7]])` returns `(59, 70)`.

## Manipulating $\frac{a}{b}$ and $ab \equiv cd$ modulo $m$

This is the single most-misused manipulation in the course. Every rewrite below is
listed with the condition under which it is legal, because the illegality is what
the exam tests.

### The fraction identity

$\dfrac{a}{b} \pmod m$ means $a\cdot b^{-1}\pmod m$, and the inverse $b^{-1}$
exists **iff** $\gcd(b,m)=1$. Under that condition

$$\frac{a}{b}\equiv\frac{c}{d}\pmod m \iff ad\equiv bc\pmod m .$$

So: cross-multiply, and you no longer have a division at all. This is the way to
remove fractions when the denominators are not coprime to $m$ but the cross
multiplied form still makes sense.

### The two directions of cross-multiplication

- **Forward (always legal):** if $b^{-1}$ and $d^{-1}$ both exist, then
  $\frac ab\equiv\frac cd \iff a d^{-1}\equiv c b^{-1} \iff ad\equiv bc$.
- **Backward (needs care):** from $ad\equiv bc$ you may conclude
  $\frac ab\equiv\frac cd$ only when $\gcd(bd,m)=1$. If $\gcd(b,m)>1$ the
  fraction $\frac ab$ is not even defined modulo $m$, even though $ad\equiv bc$
  may still hold as a statement about integers.

### Cancelling a factor from $ab\equiv cd \pmod m$

This is the "different ways to manipulate $ab|cd \bmod m$" list. Given
$ab\equiv cd\pmod m$:

1. **Cancel $a$ from the left against $c$ on the right** (i.e. $ab\equiv cb$):
   you may cancel $a$ only to the modulus $m/\gcd(a,m)$, unless
   $\gcd(a,m)=1$ in which case the modulus stays $m$.
2. **Cancel $b$ against $d$:** same rule with $\gcd(b,m)$ in place of
   $\gcd(a,m)$.
3. **Cancel a common factor of $a$ and $c$:** if $a=a'g$ and $c=c'g$ then
   $a'b\equiv c'd \pmod{m/g}$ — the modulus shrinks by $g$.
4. **Do not cancel across a non-unit.** If $\gcd(a,m)=d>1$, the correct
   statement is $a/b\equiv c/d$ is *not* licensed; instead solve the linear
   congruence $ax\equiv c\pmod m$, whose solution set has $\gcd(a,m)$ elements
   modulo $m$ when it exists at all.
5. **Multiply both sides by a unit to normalise:** for any $u$ with
   $\gcd(u,m)=1$, $uab\equiv ucd\pmod m$, and $u^{-1}$ can be used to undo it.

### Cancelling rules cheat table

| Statement | Legal when | Result |
|---|---|---|
| $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod m$ | $\gcd(c,m)=1$ | modulus unchanged |
| $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$ | always | modulus shrinks |
| $ab\equiv cb\pmod m \Rightarrow a\equiv b\pmod m$ | $\gcd(b,m)=1$ | modulus unchanged |
| $\frac ab\equiv\frac cd\pmod m \Rightarrow ad\equiv bc\pmod m$ | $\gcd(bd,m)=1$ | fractions become integers |
| $ad\equiv bc\pmod m \Rightarrow \frac ab\equiv\frac cd\pmod m$ | $\gcd(bd,m)=1$ | fractions come back |
| $a\equiv b\pmod m \Rightarrow ka\equiv kb\pmod m$ | always | both sides scaled |
| $a\equiv b\pmod m \Rightarrow a\equiv b\pmod d$ | $d\mid m$ | weaker modulus |

### Working with $\frac{1}{b}$: the inverse, not the reciprocal

$1/b$ in $\mathbb Z/m\mathbb Z$ is the **multiplicative inverse** $b^{-1}$
(extended Euclid gives it), not the real number $1/b$. Examples:

- $2^{-1}\pmod 7 = 4$ (since $2\cdot4=8\equiv1$), so $\frac12\equiv4\pmod7$.
- $3^{-1}\pmod{11}=4$ (since $3\cdot4=12\equiv1$).
- There is **no** $2^{-1}\pmod 6$, because $\gcd(2,6)=2\ne1$: $\frac12$ is
  simply not a residue class modulo $6$.
- $7^{-1}\pmod{13}=2$ (since $7\cdot2=14\equiv1$).

### Reducing before you compute

For any $a,b,m$: reduce $a$ and $b$ modulo $m$ first, then invert. Large numbers
never need to be handled unreduced.

### Self-check

1. $\frac23 \equiv ? \pmod 7$ — invert $3\mapsto5$, so $2\cdot5=10\equiv3$.
2. Is $\frac{3}{6}$ defined modulo $9$? No: $\gcd(6,9)=3\ne1$.
3. From $4x\equiv 12\pmod 20$, what does $x\equiv ? \pmod{5}$ follow, and
   what does $x\equiv ? \pmod{20}$ require? $\gcd(4,20)=4$, so divide by $4$:
   $x\equiv3\pmod5$, and the full solution set modulo $20$ is
   $x\equiv3,8,13,18\pmod{20}$.
4. From $6x\equiv10\pmod{14}$: $\gcd(6,14)=2\mid10$, so solutions exist; divide
   by $2$: $3x\equiv5\pmod7$, invert $3\mapsto5$: $x\equiv25\equiv4\pmod7$,
   lifted to $x\equiv4,11\pmod{14}$.

**Exam traps:**
- Writing "divide both sides by $b$" without checking $\gcd(b,m)=1$.
- Concluding $\frac ab\equiv\frac cd$ from $ad\equiv bc$ without the coprimality
  check.
- Cancelling and keeping the original modulus when $\gcd>1$ (the modulus must
  shrink to $m/\gcd$).
- Treating the real number $1/b$ as the modular inverse.

## Common exam traps

- Treating $a\equiv b\pmod m$ as numerical equality. It means $m\mid(a-b)$.
- Cancelling factor modulo $m$ without checking coprimality. E.g., $2\cdot3\equiv2\cdot6\pmod6$ but $3\not\equiv6\pmod6$.
- Claiming inverse exists for every $a$. Need $\gcd(a,m)=1$.
- Dividing $ax\equiv b\pmod m$ by non-invertible coefficient. First use $d=\gcd(a,m)$ and check $d\mid b$.
- Keeping modulus $m$ after dividing by $d$. New modulus is $m/d$.
- Reporting only least nonnegative solution when question asks for all solutions. Give $x=x_0 + M\mathbb Z$.
- Using product of moduli as CRT period when moduli not pairwise coprime. Use $\operatorname{lcm}$.
- Assuming inconsistent CRT system has no answer because moduli not coprime. Non-coprime moduli can be consistent; compare residues mod $\gcd$.
- Applying $a^{p-1}\equiv1\pmod p$ when $p\mid a$. Then $a^{p-1}\equiv0\pmod p$; always-valid version: $a^p\equiv a\pmod p$.

## Quick self-check

1. **Solve** $6x\equiv3\pmod{27}$.  
   Answer: $d=\gcd(6,27)=3$, $3\mid3$ so solutions exist. $2x\equiv1\pmod9$, $2^{-1}\equiv5\pmod9$, $x\equiv5\pmod9$. Period is $9$.

2. **Find** $5^{-1}\pmod{21}$.  
   Answer: $\gcd(5,21)=1$. EEA: $21=4\cdot5+1 \Rightarrow 1=21-4\cdot5$, so $5^{-1}\equiv-4\equiv17\pmod{21}$.

3. **CRT**: Solve $x\equiv1\pmod2,\ x\equiv4\pmod5,\ x\equiv3\pmod7$.  
   Answer: Moduli pairwise coprime, $M=70$. $x\equiv59\pmod{70}$.

4. **Reduce exponent**: $7^{1000}\pmod{11}$.  
   Answer: $11$ prime, $\gcd(7,11)=1$, $7^{10}\equiv1\pmod{11}$. $1000\bmod10=0$, so $7^{1000}\equiv1\pmod{11}$.

5. **Calculator**: `solve_linear_congruence(18, 12, 30)` returns `(4, 5)` meaning $x\equiv4\pmod5$.  
   Answer: Matches guide example 3.

## Related

- Topic guide: `/topics/congruences/`
- Guide: `/guides/euclidean-algorithm/`
- Topic: `/topics/number-theory/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
