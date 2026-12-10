# Congruences

## Key facts

- For $m>0$, $a\equiv b\pmod m$ means $m\mid(a-b)$; the remainder classes are the same modulo $m$.
- Congruences can be added and multiplied: if $a\equiv b\pmod m$ and $c\equiv d\pmod m$, then $a+c\equiv b+d$ and $ac\equiv bd\pmod m$.
- The multiplicative inverse $a^{-1}\pmod m$ exists exactly when $\gcd(a,m)=1$. It is unique modulo $m$.
- Cancellation is valid only in the coprime case: $ac\equiv bc\pmod m$ implies $a\equiv b\pmod m$ when $\gcd(c,m)=1$.
- For $ax\equiv b\pmod m$, let $d=\gcd(a,m)$. A solution exists exactly when $d\mid b$.
- When a solution exists, divide the congruence by $d$; the reduced modulus is $m/d$, not $m$.
- The Chinese Remainder Theorem (den kinesiske restders sætning) says that congruences with pairwise coprime moduli have one unique solution modulo the product of the moduli.
- More generally, a consistent system of congruences has one solution class modulo $\operatorname{lcm}(m_1,\ldots,m_k)$.
- Fermat’s little theorem (Fermat’s lille sætning) gives $a^{p-1}\equiv1\pmod p$ for prime $p$ when $p\nmid a$; equivalently $a^p\equiv a\pmod p$ for every integer $a$.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Congruence | Kongruens | $a\equiv b\pmod m$ means $m\mid(a-b)$; $a$ and $b$ have the same remainder modulo $m$. |
| Residue class | Restklasse | $[a]_m=\{x\in\mathbb Z:x\equiv a\pmod m\}$, the set of all integers congruent to $a$ mod $m$. |
| Multiplicative inverse | Multiplikativ invers | $a^{-1}\pmod m$ exists iff $\gcd(a,m)=1$; satisfies $a\cdot a^{-1}\equiv1\pmod m$. |
| Linear congruence | Lineær kongruens | An equation $ax\equiv b\pmod m$; solvable iff $\gcd(a,m)\mid b$. |
| Chinese Remainder Theorem | Den kinesiske restders sætning | Pairwise coprime moduli give one unique solution modulo the product. |
| Fermat's little theorem | Fermats lille sætning | Prime $p$, $p\nmid a\Rightarrow a^{p-1}\equiv1\pmod p$; also $a^p\equiv a\pmod p$. |
| Euler's theorem | Eulers sætning | $\gcd(a,n)=1\Rightarrow a^{\varphi(n)}\equiv1\pmod n$. |
| Wilson's theorem | Wilsons sætning | Prime $p\Rightarrow(p-1)!\equiv-1\pmod p$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Inverse existence | $a^{-1}\pmod m$ exists iff $\gcd(a,m)=1$, unique modulo $m$. | To decide whether division by $a$ modulo $m$ is legal. |
| Linear congruence | $ax\equiv b\pmod m$ solvable iff $d=\gcd(a,m)\mid b$; then $d$ solutions mod $m$. | To solve and count solutions of a linear congruence. |
| Two-modulus CRT | $\gcd(m,n)=1\Rightarrow$ a unique solution modulo $mn$. | To combine two congruences with coprime moduli. |
| General CRT consistency | Solvable iff $a_i\equiv a_j\pmod{\gcd(m_i,m_j)}$ for all pairs; unique mod $\operatorname{lcm}$. | To handle moduli that are not pairwise coprime. |
| Fermat/Euler reduction | $\gcd(a,n)=1\Rightarrow a^b\equiv a^{\,b\bmod\varphi(n)}\pmod n$. | To reduce a large exponent before computing a power. |
| Wilson's theorem | Prime $p\Rightarrow(p-1)!\equiv-1\pmod p$. | To evaluate factorials modulo a prime. |

## Formulae & identities

### Definition and basic properties

### Congruence. For $m>0$, $a\equiv b\pmod m$ means $m\mid(a-b)$, i.e. $a$ and $b$ leave the same remainder when divided by $m$.

1. Is $17\equiv5\pmod6$? - $17-5=12$ and $6\mid12$. **Answer:** Yes.
2. Is $17\equiv5\pmod7$? - $17-5=12$ and $7\nmid12$. **Answer:** No — exam trap: check divisibility of the difference, not whether the two numbers are “similar.”

### Remainder test. $a\equiv b\pmod m\iff a\bmod m=b\bmod m$ where both sides denote least nonnegative remainders.

1. $23\bmod7$ vs $2\bmod7$? - $23=3\cdot7+2$, so $23\equiv2\pmod7$. **Answer:** Yes.
2. $-3\bmod5$ vs $2\bmod5$? - $-3=(-1)\cdot5+2$, so $-3\equiv2\pmod5$. **Answer:** Yes — exam trap: the remainder is always in $\{0,\dots,m-1\}$, even for negative dividends.

### Reflexivity, symmetry, transitivity. $a\equiv a\pmod m$; $a\equiv b\Rightarrow b\equiv a\pmod m$; $a\equiv b$ and $b\equiv c\Rightarrow a\equiv c\pmod m$. So congruence modulo $m$ is an equivalence relation.

1. $-5\equiv-5\pmod{12}$? - Reflexive: yes. **Answer:** Yes.
3. $7\equiv2\pmod5$ implies $2\equiv7\pmod5$? - Symmetric: yes. **Answer:** Yes — exam trap: symmetry lets you flip either side freely.

### Operations

### Addition. If $a\equiv b\pmod m$ and $c\equiv d\pmod m$, then $a+c\equiv b+d\pmod m$.

1. $7\equiv2\pmod5,\ 11\equiv1\pmod5$: $7+11$ mod $5$? - $2+1=3$, so $18\equiv3\pmod5$; check $18=3\cdot5+3$. **Answer:** 3.
2. $13\equiv1\pmod4,\ -3\equiv1\pmod4$: sum? - $1+1=2$, so $10\equiv2\pmod4$; check $10=2\cdot4+2$. **Answer:** 2 — exam trap: you may reduce each operand first.

### Multiplication. If $a\equiv b\pmod m$ and $c\equiv d\pmod m$, then $ac\equiv bd\pmod m$.

1. $7\equiv2\pmod5,\ 11\equiv1\pmod5$: $7\cdot11$ mod $5$? - $2\cdot1=2$, so $77\equiv2\pmod5$; check $77=15\cdot5+2$. **Answer:** 2.
2. $4\equiv1\pmod3,\ 6\equiv0\pmod3$: product? - $1\cdot0=0$, so $24\equiv0\pmod3$. **Answer:** 0 — exam trap: if either factor is $0\bmod m$, the product is $0\bmod m$.

### Powers. If $a\equiv b\pmod m$, then $a^k\equiv b^k\pmod m$ for every integer $k\ge0$ (proved by induction on $k$).

1. $3\equiv-2\pmod5$: $3^3$ mod $5$? - $(-2)^3=-8\equiv2\pmod5$; direct: $27\equiv2\pmod5$. **Answer:** 2.
2. $5\equiv0\pmod5$: $5^{100}\bmod5$? - $0^{100}=0$. **Answer:** 0 — exam trap: powers of a multiple of $m$ stay $0\bmod m$.

### Cancellation and inverses

### Cancellation. $ac\equiv bc\pmod m$ implies $a\equiv b\pmod m$ exactly when $\gcd(c,m)=1$; more generally it implies $a\equiv b\pmod{m/\gcd(c,m)}$.

1. $2\cdot3\equiv2\cdot6\pmod6$ ($6\equiv12\equiv0$): can we cancel $2$ to get $3\equiv6\pmod6$? - $\gcd(2,6)=2\ne1$; no cancellation; indeed $3\not\equiv6\pmod6$. **Answer:** No — exam trap: cancellation requires coprimality with the modulus.
2. $3\cdot4\equiv3\cdot2\pmod5$ ($12\equiv6\equiv1$): cancel $3$ since $\gcd(3,5)=1$: $4\equiv2\pmod5$? - Wait, $4\not\equiv2\pmod5$. Recompute: $3\cdot4=12\equiv2$, $3\cdot2=6\equiv1$; these are not congruent, so premise false. Better example: $3\cdot7\equiv3\cdot2\pmod5$ ($21\equiv6\equiv1$): cancel $3$ gives $7\equiv2\pmod5$ ✓. **Answer:** $7\equiv2\pmod5$ ✓ — exam trap: check the premise holds before cancelling.

### Multiplicative inverse. $a^{-1}\pmod m$ exists iff $\gcd(a,m)=1$; then it is unique modulo $m$ and satisfies $a\cdot a^{-1}\equiv1\pmod m$.

1. Inverse of $2\pmod9$? - $2\cdot5=10\equiv1$, so $2^{-1}\equiv5\pmod9$. **Answer:** 5.
2. Inverse of $6\pmod{15}$? - $\gcd(6,15)=3\ne1$. **Answer:** Does not exist — exam trap: not every residue has an inverse.

### Inverse via extended Euclid. From $sa+tm=1$, reduce modulo $m$: $sa\equiv1\pmod m$, so $a^{-1}\equiv s\pmod m$.

1. Inverse of $17\pmod{41}$? - Extended Euclid: $41=2\cdot17+7,\ 17=2\cdot7+3,\ 7=2\cdot3+1$. Back-substitute: $1=7-2\cdot3=7-2(17-2\cdot7)=5\cdot7-2\cdot17=5(41-2\cdot17)-2\cdot17=5\cdot41-12\cdot17$. So $-12\cdot17\equiv1\pmod{41}$, i.e. $17^{-1}\equiv-12\equiv29\pmod{41}$. **Answer:** 29.
2. Check $17\cdot29=493=12\cdot41+1$. **Answer:** 1 mod 41 ✓.

### Linear congruences

### Existence criterion. $ax\equiv b\pmod m$ has solutions iff $d=\gcd(a,m)$ divides $b$.

1. $6x\equiv3\pmod{27}$? - $d=3\mid3$: solvable. **Answer:** Solvable.
3. $6x\equiv4\pmod{27}$? - $d=3\nmid4$. **Answer:** No solutions — exam trap: the gcd condition is necessary.

### Number of solutions. When $d\mid b$, there are exactly $d$ incongruent solutions modulo $m$.

1. $6x\equiv3\pmod{27}$ has how many solutions mod $27$? - $d=3$: exactly $3$. **Answer:** 3 — exam trap: not one solution; $x\equiv5\pmod9$ expands to $5,14,23\pmod{27}$.
2. $5x\equiv1\pmod7$? - $d=1$: exactly one solution mod $7$. **Answer:** 1.

### Solving. If $d\mid b$, divide through by $d$: $(a/d)x\equiv(b/d)\pmod{m/d}$; solve using $(a/d)^{-1}$ mod $m/d$; lift back to modulo $m$ giving $d$ solutions $x_0+k(m/d)$, $k=0,\dots,d-1$.

1. $6x\equiv3\pmod{27}$: solve. - Divide by $3$: $2x\equiv1\pmod9$; $2^{-1}\equiv5\pmod9$; $x\equiv5\pmod9$; lift: $x\equiv5,14,23\pmod{27}$. **Answer:** $x\equiv5,14,23\pmod{27}$ — exam trap: the period is $m/d=9$, not $m=27$.
2. $4x\equiv6\pmod{10}$? - $d=2\mid6$: $2x\equiv3\pmod5$; $2^{-1}\equiv3\pmod5$; $x\equiv9\equiv4\pmod5$; lift: $x\equiv4,9\pmod{10}$. **Answer:** $x\equiv4,9\pmod{10}$.

### Reduced modulus. After dividing by $d=\gcd(a,m)$, the new modulus is $m/d$, not $m$.

1. $2x\equiv4\pmod6$: divide by $2$: $x\equiv2\pmod3$, not $\pmod6$. **Answer:** Period $3$ — exam trap: solutions mod $6$ are $2,5$; reporting only $x\equiv2\pmod6$ misses $5$.
2. $3x\equiv6\pmod9$: divide by $3$: $x\equiv2\pmod3$. **Answer:** $x\equiv2,5,8\pmod9$ — exam trap: three solutions mod $9$.

### CRT

### Two-modulus CRT. If $\gcd(m,n)=1$, then $x\equiv a\pmod m,\ x\equiv b\pmod n$ has a unique solution modulo $mn$.

1. $x\equiv1\pmod2,\ x\equiv2\pmod3$? - $x=5$ works: unique mod $6$: $x\equiv5\pmod6$. **Answer:** $x\equiv5\pmod6$.
2. $x\equiv1\pmod4,\ x\equiv3\pmod6$? - $\gcd(4,6)=2\ne1$; two-modulus CRT in the simple form does not apply directly. **Answer:** Need consistency check (see below).

### Direct CRT formula. For pairwise coprime moduli $m_1,\dots,m_r$, $M=\prod m_k$, $M_k=M/m_k$, and $y_k\equiv M_k^{-1}\pmod{m_k}$:

$$
x\equiv\sum_{k=1}^r a_k M_k y_k\pmod M.
$$

1. $x\equiv1\pmod2,\ x\equiv4\pmod5,\ x\equiv3\pmod7$: $M=70$; terms $35\cdot1\cdot1,\ 224,\ 150$; sum $409\equiv59\pmod{70}$. **Answer:** $x\equiv59\pmod{70}$.
2. Check $59$: $59=29\cdot2+1=11\cdot5+4=8\cdot7+3$. **Answer:** All three congruences hold ✓.

### General CRT consistency. A system $x\equiv a_i\pmod{m_i}$ is solvable iff $a_i\equiv a_j\pmod{\gcd(m_i,m_j)}$ for every pair $i,j$; then the solution is unique modulo $\operatorname{lcm}(m_1,\dots,m_r)$.

1. $x\equiv1\pmod4,\ x\equiv3\pmod6$? - $\gcd(4,6)=2$; $1\equiv3\pmod2$ holds. **Answer:** Solvable; unique mod $12$: $x\equiv9\pmod{12}$ ($9\equiv1\pmod4,\ 9\equiv3\pmod6$).
2. $x\equiv1\pmod4,\ x\equiv2\pmod6$? - $1\not\equiv2\pmod2$. **Answer:** No solution — exam trap: non-coprime moduli do not automatically mean “no solution”; check consistency modulo the gcd.

### CRT period. The period of a consistent system is $\operatorname{lcm}(m_1,\dots,m_r)$, not necessarily the product.

1. $x\equiv1\pmod4,\ x\equiv3\pmod6$: period $\operatorname{lcm}(4,6)=12$, not $24$. **Answer:** 12 — exam trap: product overcounts when moduli share factors.
2. Pairwise coprime: period equals the product $m_1\cdots m_r$. **Answer:** Standard CRT case.

### Powers, Fermat, Euler

### Fermat’s little theorem. If $p$ is prime and $p\nmid a$, then $a^{p-1}\equiv1\pmod p$; equivalently $a^p\equiv a\pmod p$ for every integer $a$.

1. $3^{10}\bmod{11}$? - $11\nmid3$, so $3^{10}\equiv1\pmod{11}$. **Answer:** 1.
2. $2^7\bmod7$? - $2^7\equiv2\pmod7$ (valid even though we could use $p\nmid a$ form too). **Answer:** 2 — exam trap: $a^p\equiv a$ holds for all $a$, including multiples of $p$.

### Exponent reduction (Fermat/Euler). If $\gcd(a,n)=1$ then $a^{\varphi(n)}\equiv1\pmod n$ (Euler), so exponents may be reduced modulo $\varphi(n)$.

1. $3^{100}\bmod{11}$? - $\varphi(11)=10$, $100\equiv0\pmod{10}$, so $3^{100}\equiv1\pmod{11}$. **Answer:** 1 — exam trap: reduce the exponent modulo $\varphi(n)=10$, not modulo $11$.
2. $2^{100}\bmod7$? - $\varphi(7)=6$, $100\equiv4\pmod6$, so $2^{100}\equiv2^4=16\equiv2\pmod7$. **Answer:** 2.

### Failure without coprimality. Euler/Fermat exponent reduction needs $\gcd(a,n)=1$; otherwise the powers need not cycle with period $\varphi(n)$.

1. $3^{100}\bmod{12}$? - $\gcd(3,12)=3\ne1$; powers of $3$ mod $12$ cycle $3,9,3,9,\ldots$; even exponent gives $9$. **Answer:** 9 — exam trap: do not apply Euler’s theorem without coprimality.
2. $2^{100}\bmod6$? - $\gcd(2,6)=2\ne1$; powers $2,4,2,4,\ldots$; even exponent $\ge2$ gives $4$. **Answer:** 4 — exam trap: same issue with modulus $6$.


### More congruence facts
**Subtraction of congruences.** If $a\equiv b\pmod m$ and $c\equiv d\pmod m$, then $a-c\equiv b-d\pmod m$: congruences are closed under subtraction.

1. $17\equiv5\pmod6,\ 11\equiv5\pmod6$: $17-11$ mod $6$? - $5-5=0$, so $6\equiv0\pmod6$. **Answer:** 0.
2. Can you subtract congruences with different moduli directly? - No; reduce to a common modulus first. **Answer:** No — exam trap.

### Reducing the modulus. If $a\equiv b\pmod m$ and $d\mid m$, then $a\equiv b\pmod d$: a congruence modulo $m$ implies one modulo any divisor of $m$.

1. $23\equiv5\pmod9$: $23\bmod3$ vs $5\bmod3$? - $23\equiv2,\ 5\equiv2\pmod3$ since $3\mid9$. **Answer:** $2\equiv2\pmod3$ ✓.
2. $a\equiv b\pmod6$ implies $a\equiv b\pmod3$? - Yes: $3\mid6$. **Answer:** Yes.

### Wilson's theorem. For prime $p$, $(p-1)!\equiv-1\pmod p$: the product of all nonzero residues is $-1$.

1. $(5-1)!\bmod5$? - $4!=24\equiv4\equiv-1\pmod5$. **Answer:** 4 (i.e. -1 mod 5).
2. Does Wilson's theorem hold for composite $m$? - Generally no; e.g. $(4-1)!=6\equiv2\not\equiv-1\pmod4$. **Answer:** No — exam trap: primality is essential.

### Multiplying a congruence by a constant. $a\equiv b\pmod m\Rightarrow ka\equiv kb\pmod m$ for any integer $k$: scale both sides.

1. $3\equiv1\pmod2$, multiply by $5$: $15\equiv5\pmod2$? - $15\equiv1,\ 5\equiv1\pmod2$. **Answer:** Yes ✓.
2. Does $ka\equiv kb\pmod m$ let you cancel $k$? - Only if $\gcd(k,m)=1$; otherwise no. **Answer:** No — exam trap.

### Powers repeat with bounded period. If $\gcd(a,m)=1$, then $a^k\bmod m$ is periodic and $a^{\varphi(m)}\equiv1\pmod m$ (Euler), so $a^{k+\varphi(m)}\equiv a^k\pmod m$.

1. $2^{k+6}\bmod7$ vs $2^k\bmod7$? - $\varphi(7)=6$, so they are equal. **Answer:** Equal.
2. Can you reduce exponents modulo $\varphi(m)$ when $\gcd(a,m)\ne1$? - No; Euler's theorem needs coprimality. **Answer:** No — exam trap.
## Fractions and cross-multiplication modulo m

### Fraction identity

$\frac{a}{b} \pmod m$ means $a\cdot b^{-1}\pmod m$, and the inverse $b^{-1}$
exists exactly when $\gcd(b,m)=1$. Under that condition,

$$\frac{a}{b}\equiv\frac{c}{d}\pmod m \iff ad\equiv bc\pmod m .$$

so cross-multiplication removes fractions entirely whenever the denominators are
invertible modulo $m$.

### Cross-multiplication: the two directions

- **Forward (always legal):** if $b^{-1}$ and $d^{-1}$ both exist, then
  $\frac ab\equiv\frac cd \iff ad\equiv bc\pmod m$.
- **Backward (needs care):** from $ad\equiv bc\pmod m$ you may conclude
  $\frac ab\equiv\frac cd\pmod m$ only when $\gcd(bd,m)=1$. If $\gcd(b,m)>1$,
  the fraction $\frac ab$ is not defined modulo $m$, even though
  $ad\equiv bc\pmod m$ may still hold as a statement about integers.

### Cancellation

From $ac\equiv bc\pmod m$ you may cancel $c$ only down to modulus
$m/\gcd(c,m)$; full cancellation to $a\equiv b\pmod m$ is legal exactly when
$\gcd(c,m)=1$. The same rule applies when cancelling $b$ from
$ab\equiv cb\pmod m$.

### Exam traps

- Dividing by $b$ without first checking $\gcd(b,m)=1$.
- Concluding $\frac ab\equiv\frac cd$ from $ad\equiv bc$ without the coprimality
  check.
- Keeping the modulus $m$ after cancelling when $\gcd>1$ (it must shrink to
  $m/\gcd$).
- Treating the real number $1/b$ as the modular inverse $b^{-1}$.


### Addition, subtraction, multiplication

Congruences are preserved under $+,-,\times$: reduce each operand modulo $m$ first.

1. $17\equiv5\pmod6,\ 11\equiv5\pmod6$: $17-11$ mod 6? - $5-5=0$, so $6\equiv0\pmod6$. **Answer:** 0.
2. Can you subtract congruences with different moduli directly? - No; reduce to a common modulus first. **Answer:** No — exam trap.

### Cancellation and inverse

$ac\equiv bc\pmod m\Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$; full cancellation to modulus $m$ needs $\gcd(c,m)=1$.

1. $2\cdot3\equiv2\cdot6\pmod6$: cancel 2? - $\gcd(2,6)=2\ne1$; no, and indeed $3\not\equiv6\pmod6$. **Answer:** No — exam trap.
2. $3\cdot7\equiv3\cdot2\pmod5$: cancel 3 since $\gcd(3,5)=1$, giving $7\equiv2\pmod5$. **Answer:** $7\equiv2\pmod5$ ✓.

### Inverse via extended Euclid

From $sa+tm=1$, reduce modulo $m$: $sa\equiv1\pmod m$, so $a^{-1}\equiv s\pmod m$.

1. Inverse of $2\pmod9$? - $2\cdot5=10\equiv1$, so $2^{-1}\equiv5\pmod9$. **Answer:** 5.
2. Inverse of $6\pmod{15}$? - $\gcd(6,15)=3\ne1$: no inverse exists. **Answer:** Does not exist — exam trap.

### Powers and exponent period

$a\equiv b\pmod m\Rightarrow a^k\equiv b^k\pmod m$; if $\gcd(a,m)=1$ then $a^{k+\varphi(m)}\equiv a^k\pmod m$.

1. $3\equiv-2\pmod5$: $3^3$ mod 5? - $(-2)^3=-8\equiv2\pmod5$. **Answer:** 2.
2. Reduce exponents modulo $\varphi(m)$ when $\gcd(a,m)\ne1$? - No; Euler's theorem needs coprimality. **Answer:** No — exam trap.

### Fractions modulo m

$\frac ab\pmod m$ means $a\cdot b^{-1}\pmod m$, defined iff $\gcd(b,m)=1$; cross-multiplication gives $\frac ab\equiv\frac cd\pmod m\iff ad\equiv bc\pmod m$ when denominators are invertible.

1. $\frac{3}{2}\pmod5$? - $2^{-1}\equiv3\pmod5$, so $3\cdot3=9\equiv4\pmod5$. **Answer:** 4.
2. Cross-multiply $\frac ab\equiv\frac cd$ when $\gcd(bd,m)>1$? - Not valid: the fractions may be undefined modulo $m$. **Answer:** No — exam trap.

## Formulas

| Formula | When to use |
|---|---|
| $a\equiv b\pmod m\iff m\mid(a-b)$ | Convert between congruence and divisibility notation. |
| $a\equiv b\pmod m\iff a\bmod m=b\bmod m$ | Check congruence by comparing least nonnegative remainders. |
| $a\equiv b,\ c\equiv d\pmod m\Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Simplify an expression containing unknowns. |
| $a\equiv b\pmod m\Rightarrow a^k\equiv b^k\pmod m$ | Replace a base by a congruent one inside a power. |
| $ac\equiv bc\pmod m,\ \gcd(c,m)=1\Rightarrow a\equiv b\pmod m$ | Cancel $c$ only in the coprime case. |
| $ac\equiv bc\pmod m\Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$ | General cancellation: reduce the modulus by the gcd. |
| $a^{-1}\pmod m$ exists $\iff\gcd(a,m)=1$ | Decide whether an inverse can be used. |
| $sa+tm=1\Rightarrow a^{-1}\equiv s\pmod m$ | Find an inverse from the extended Euclidean algorithm. |
| $d=\gcd(a,m),\quad ax\equiv b\pmod m$ solvable $\iff d\mid b$ | Decide whether a linear congruence has a solution. |
| $d\mid b\Rightarrow x\equiv(b/d)(a/d)^{-1}\pmod{m/d}$ | Solve a linear congruence and obtain the correct solution period. |
| Exactly $d=\gcd(a,m)$ solutions mod $m$ when $d\mid b$ | Count the incongruent solutions of a linear congruence. |
| $x\equiv a\pmod m,\ x\equiv b\pmod n,\ \gcd(m,n)=1$ | Use CRT; unique solution modulo $mn$. |
| $x\equiv\sum_{k=1}^r a_kM_ky_k\pmod M$, $M=\prod m_k$ | Compute a CRT solution directly (constructive form). |
| $M_k=M/m_k,\quad M_ky_k\equiv1\pmod{m_k}$ | Ingredients of the direct CRT formula. |
| $M=\operatorname{lcm}(m_1,\dots,m_r)$ | Period of a consistent system when moduli are not pairwise coprime. |
| $a_i\equiv a_j\pmod{\gcd(m_i,m_j)}$ for all pairs | Consistency criterion for a general CRT system. |
| $p$ prime, $p\nmid a\Rightarrow a^{p-1}\equiv1\pmod p$ | Fermat’s little theorem: reduce powers modulo a prime. |
| $a^p\equiv a\pmod p$ for every integer $a$ | Fermat’s little theorem, always-valid form. |
| $\gcd(a,n)=1\Rightarrow a^{\varphi(n)}\equiv1\pmod n$ | Euler’s theorem: reduce powers modulo $n$. |
| $a^b\equiv a^{\,b\bmod\varphi(n)}\pmod n$ when $\gcd(a,n)=1$ | Reduce a large exponent before computing a power. |

## Worked example

**Example 1 — linear congruence.** Solve

$$
6x\equiv3\pmod{27}.
$$

The options are:

1. No solution.
2. $x\equiv5\pmod9$.
3. $x\equiv5\pmod{27}$.
4. Every integer $x$ is a solution.

**Solution.**

1. Compute $d=\gcd(6,27)=3$. Since $3\mid3$, solutions exist.
2. Divide $a,b,m$ by $d$:
   $$
   2x\equiv1\pmod9.
   $$
3. Since $2\cdot5=10\equiv1\pmod9$, the inverse of $2$ modulo $9$ is $5$. Therefore
   $$
   x\equiv5\cdot1\equiv5\pmod9.
   $$
4. Verify:
   $$
   6\cdot5=30=27+3,
   $$
   so $6\cdot5\equiv3\pmod{27}$.

The solution period is $9$, because the reduced modulus is $27/3=9$. Hence option 3 is too restrictive: $x=5+9=14$ is also a solution. The correct choice is **option 2**.

**Example 2 — Chinese Remainder Theorem.** Solve

$$
x\equiv1\pmod2,\qquad
x\equiv4\pmod5,\qquad
x\equiv3\pmod7.
$$

The moduli $2,5,7$ are pairwise coprime, so CRT gives one solution modulo

$$
M=2\cdot5\cdot7=70.
$$

For each congruence calculate $M_k=M/m_k$ and its inverse $y_k$ modulo $m_k$:

| $k$ | $a_k$ | $m_k$ | $M_k$ | $y_k$ with $M_ky_k\equiv1\pmod{m_k}$ | $a_kM_ky_k$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 35 | 1 | 35 |
| 2 | 4 | 5 | 14 | 4 | 224 |
| 3 | 3 | 7 | 10 | 5 | 150 |

Thus

$$
x\equiv35+224+150=409\equiv59\pmod{70}.
$$

Check all three congruences:

$$
59=29\cdot2+1,\qquad
59=11\cdot5+4,\qquad
59=8\cdot7+3.
$$

Therefore the complete solution is $x=59+70k$, $k\in\mathbb Z$.

## Calculator

```python
from discrete_tools import congruences_system_solver, solve_linear_congruence

print(solve_linear_congruence(6, 3, 27))
# (5, 9): x ≡ 5 (mod 9)

print(congruences_system_solver([[1, 2], [4, 5], [3, 7]]))
# (59, 70): x ≡ 59 (mod 70)
```

## Common exam traps

- Treating $a\equiv b\pmod m$ as numerical equality. Congruence means the difference is divisible by $m$.
- Cancelling a factor modulo $m$ without checking coprimality. For example, $2\cdot3\equiv2\cdot6\pmod6$, but $3\not\equiv6\pmod6$.
- Claiming an inverse exists for every $a$. The necessary and sufficient condition is $\gcd(a,m)=1$.
- Dividing $ax\equiv b\pmod m$ by a non-invertible coefficient. First use $d=\gcd(a,m)$ and check $d\mid b$.
- Keeping modulus $m$ after dividing a congruence by $d$. The new modulus is $m/d$.
- Reporting only the least nonnegative solution when the question asks for all solutions. Give $x=x_0+M\mathbb Z$ or all $d$ classes.
- Using the product of moduli as the CRT period when the moduli are not pairwise coprime. Use the least common multiple.
- Assuming an inconsistent CRT system has no answer because the moduli are not coprime. Non-coprime moduli can still be consistent; compare the residues modulo the common gcd.
- Applying $a^{p-1}\equiv1\pmod p$ when $p\mid a$. In that case $a^{p-1}\equiv0\pmod p$; the always-valid version is $a^p\equiv a\pmod p$.
- Reducing exponents modulo $n$ instead of modulo $\varphi(n)$. The reduction works modulo $\varphi(n)$ and only when $\gcd(a,n)=1$.
- $a\equiv b\pmod m$ is not numerical equality; it means $m\mid(a-b)$.
- Cancelling a factor needs $\gcd(c,m)=1$; otherwise the modulus shrinks to $m/\gcd(c,m)$.
- After dividing $ax\equiv b\pmod m$ by $d$, the new modulus is $m/d$, not $m$.
- Report all $d$ incongruent solutions, not just the least nonnegative one.
- Euler/Fermat exponent reduction needs $\gcd(a,n)=1$.
- Wilson's theorem needs a prime modulus; it fails for composite moduli.
- The modular inverse $b^{-1}$ is not the real number $1/b$.

## Quick self-check

1. $17\equiv5\pmod6$? - $17-5=12$ and $6\mid12$. **Answer:** Yes.
2. Inverse of $2\pmod9$? - $2\cdot5=10\equiv1\pmod9$. **Answer:** 5.
3. $6x\equiv3\pmod{27}$ solvable? - $d=3\mid3$: yes, with 3 solutions modulo 27. **Answer:** Yes, 3 solutions.
4. $x\equiv1\pmod2,\ x\equiv2\pmod3$? - $x=5$ works: $x\equiv5\pmod6$. **Answer:** $x\equiv5\pmod6$.
5. $3^{100}\bmod{11}$? - $\varphi(11)=10$ and $100\equiv0\pmod{10}$, so $3^{100}\equiv1\pmod{11}$. **Answer:** 1.

## Worked examples

**Example 3 — inverse via extended Euclid.** Find $17^{-1}\pmod{41}$.

**Statement.** Compute the multiplicative inverse modulo $41$.

**Method.** Run the extended Euclidean algorithm on $(41,17)$ to get $sa+tm=1$, then read off $a^{-1}\equiv s\pmod m$.

**Steps.**

1. Euclidean divisions: $41=2\cdot17+7,\quad 17=2\cdot7+3,\quad 7=2\cdot3+1$.
2. Back-substitute:
   $$
   \begin{aligned}
   1&=7-2\cdot3\\
   &=7-2(17-2\cdot7)=5\cdot7-2\cdot17\\
   &=5(41-2\cdot17)-2\cdot17=5\cdot41-12\cdot17.
   \end{aligned}
   $$
3. Reduce modulo $41$: $-12\cdot17\equiv1\pmod{41}$, so $17^{-1}\equiv-12\equiv29\pmod{41}$.
4. Check: $17\cdot29=493=12\cdot41+1\equiv1\pmod{41}$. ✓

**Answer.** $17^{-1}\equiv29\pmod{41}$ — exam trap: reduce the Bézout coefficient modulo $m$ to get the least positive inverse.

**Example 4 — linear congruence with three solutions.** Solve $4x\equiv6\pmod{10}$.

**Statement.** Find all solutions modulo $10$.

**Method.** Check $\gcd(4,10)=2\mid6$; divide through by $2$; solve mod $5$; lift to mod $10$.

**Steps.**

1. $d=2\mid6$, so solutions exist: exactly $2$ modulo $10$.
2. Divide: $2x\equiv3\pmod5$.
3. $2^{-1}\equiv3\pmod5$ (since $2\cdot3=6\equiv1$), so $x\equiv3\cdot3=9\equiv4\pmod5$.
4. Lift: $x\equiv4\pmod5$ gives $x\equiv4,9\pmod{10}$. Check: $4\cdot4=16\equiv6$; $4\cdot9=36\equiv6\pmod{10}$. ✓

**Answer.** $x\equiv4,9\pmod{10}$ — exam trap: there are $d=2$ solutions, not one.

**Example 5 — CRT with non-coprime moduli.** Solve $x\equiv1\pmod4,\ x\equiv3\pmod6$.

**Statement.** Decide consistency and find the solution class.

**Method.** Check $a_1\equiv a_2\pmod{\gcd(4,6)}$; if consistent, combine and give the period $\operatorname{lcm}(4,6)=12$.

**Steps.**

1. $\gcd(4,6)=2$; $1\equiv3\pmod2$ holds ($1-3=-2$ divisible by $2$), so the system is consistent.
2. Candidates $\equiv3\pmod6$: $3,9,15,\ldots$; $9\equiv1\pmod4$. So $x\equiv9\pmod{12}$.
3. Check: $9=2\cdot4+1,\quad 9=1\cdot6+3$. ✓

**Answer.** $x\equiv9\pmod{12}$ — exam trap: the period is $12$, not $24$; non-coprime moduli can still be consistent.

**Example 6 — Fermat exponent reduction.** Compute $7^{100}\bmod{11}$.

**Statement.** Reduce a large power modulo a prime.

**Method.** Since $11$ is prime and $11\nmid7$, $7^{10}\equiv1\pmod{11}$; reduce the exponent $100$ modulo $10$.

**Steps.**

1. $100=10\cdot10$, so $100\equiv0\pmod{10}$.
2. $7^{100}=(7^{10})^{10}\equiv1^{10}=1\pmod{11}$.

**Answer.** $7^{100}\equiv1\pmod{11}$ — exam trap: reduce the exponent modulo $p-1=\varphi(p)$, not modulo $p$.

## Related

- Cheatsheet: `../cheatsheets/congruences.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e24.md`
- Guides: `../guides/modular-arithmetic.md`, `../guides/primality-testing.md`
