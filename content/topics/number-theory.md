# Number Theory

## Key facts

- $a\mid b$ means that $a$ is a divisor (en deler) of $b$: there is an integer $q$ with $b=aq$.
- Division with remainder gives unique integers $q,r$ with $a=bq+r$ and $0\le r<|b|$ for $b\ne0$.
- A prime (et primtal) is an integer greater than $1$ whose only positive divisors are $1$ and itself; every other integer greater than $1$ is composite.
- The Fundamental Theorem of Arithmetic (den fundamentale sætning) says that every integer greater than $1$ has a unique prime factorization (primfaktorisering), apart from order.
- If a composite number $n$ has no prime factor at most $\sqrt n$, then it is prime. This is the fast primality-test cutoff.
- Euclid’s lemma: if prime $p\mid ab$, then $p\mid a$ or $p\mid b$.
- $\gcd(a,b)$ is the greatest positive common divisor (største fælles divisor). The Euclidean algorithm replaces $(a,b)$ by $(b,a\bmod b)$ without changing the gcd.
- Bézout’s identity (Bézout-identiteten) says $\gcd(a,b)=sa+tb$ for some integers $s,t$.
- The extended Euclidean algorithm (den udvidet Euclid-algoritme) computes those Bézout coefficients while finding the gcd.
- The least common multiple (det mindste fælles multiple) satisfies $\operatorname{lcm}(a,b)\operatorname{gcd}(a,b)=|ab|$.
- Euler’s totient $\varphi(n)$ counts integers in $\{1,\dots,n\}$ coprime to $n$; $\varphi(p^k)=p^k-p^{k-1}$ and $\varphi$ is multiplicative on coprime arguments.
- Fermat’s little theorem: if $p$ is prime and $p\nmid a$, then $a^{p-1}\equiv1\pmod p$.
- Euler’s theorem: if $\gcd(a,n)=1$, then $a^{\varphi(n)}\equiv1\pmod n$.
- A perfect number equals the sum of its proper positive divisors; equivalently $\sigma(n)=2n$.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Divisibility | Delelighed | $a\mid b$ means $b=aq$ for some integer $q$; $a$ is the divisor and $b$ the multiple. |
| Prime | Primtal | An integer $>1$ whose only positive divisors are 1 and itself. |
| Composite | Sammensat tal | An integer $>1$ that is not prime. |
| GCD | Største fælles divisor | The greatest positive integer dividing both $a$ and $b$; $\gcd(0,0)$ is undefined. |
| LCM | Mindste fælles multiple | The smallest positive common multiple; $\gcd(a,b)\operatorname{lcm}(a,b)=\lvert ab\rvert$. |
| Coprime | Indbyrdes primiske | $\gcd(a,b)=1$; the numbers share no common factor besides 1. |
| Euler's totient | Eulers phi-funktion | $\varphi(n)$ counts integers in $\{1,\dots,n\}$ coprime to $n$. |
| Perfect number | Perfekt tal | Equals the sum of its proper positive divisors; equivalently $\sigma(n)=2n$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Fundamental Theorem of Arithmetic | Every $n>1$ has a unique prime factorization $n=\prod p_i^{e_i}$ up to order. | To compute gcd and lcm via prime exponents. |
| Euclid's lemma | Prime $p\mid ab\Rightarrow p\mid a$ or $p\mid b$. | To split a divisibility statement by a prime. |
| Bézout's identity | $\gcd(a,b)=sa+tb$ for some $s,t\in\mathbb Z$. | To write a gcd as a linear combination and find inverses. |
| GCD–LCM product | $\gcd(a,b)\operatorname{lcm}(a,b)=\lvert ab\rvert$. | To compute the lcm from the gcd. |
| Fermat's little theorem | Prime $p$, $p\nmid a\Rightarrow a^{p-1}\equiv1\pmod p$; also $a^p\equiv a\pmod p$. | To reduce powers modulo a prime. |
| Euler's theorem | $\gcd(a,n)=1\Rightarrow a^{\varphi(n)}\equiv1\pmod n$. | To reduce powers modulo composite $n$ when coprime. |
| Chinese Remainder Theorem | Pairwise coprime moduli $\Rightarrow$ a unique solution modulo the product. | To solve simultaneous congruences. |

## Formulae & identities

### Divisibility and the division algorithm

**Divisibility.** $a\mid b$ reads “$a$ divides $b$” and means there exists an integer $q$ such that $b=aq$. Here $a$ is the divisor (en deler), $b$ the multiple, and $q$ the quotient.

1. Does $3\mid18$? - $18=3\cdot6$, so yes with quotient $q=6$. **Answer:** Yes — exam trap: in $3\mid18$, $3$ is the divisor and $18$ is the multiple, not the other way around.
2. Does $5\mid17$? - $17=5\cdot3+2$, no integer quotient gives $17=5q$. **Answer:** No — exam trap: writing $17=5\cdot3+2$ proves non-divisibility, not divisibility.

**Division with remainder.** For $b\ne0$ there are unique integers $q$ (quotient) and $r$ (remainder/rest) with $a=bq+r$ and $0\le r<|b|$.

1. Divide $17$ by $5$: $17=5\cdot3+2$. - Quotient $3$, remainder $2$. **Answer:** $q=3,\ r=2$.
2. Divide $-17$ by $5$: $-17=5\cdot(-4)+3$. - Remainder must satisfy $0\le r<5$, so $r=3$ (not $-2$). **Answer:** $q=-4,\ r=3$ — exam trap: the remainder is always nonnegative, even when the dividend is negative.

**Greatest common divisor.** $\gcd(a,b)$ is the greatest positive integer dividing both $a$ and $b$; $\gcd(0,0)$ is undefined.

1. $\gcd(24,36)$? - Common divisors: $1,2,3,4,6,12$; greatest is $12$. **Answer:** 12.
2. $\gcd(17,5)$? - $17$ and $5$ are coprime. **Answer:** 1 — exam trap: coprime means gcd 1, not that either number is prime.

### Primes and the Fundamental Theorem of Arithmetic

**Prime.** A prime (et primtal) is an integer $p>1$ whose only positive divisors are $1$ and $p$; every other integer greater than $1$ is composite.

1. Is $7$ prime? - Its positive divisors are only $1$ and $7$. **Answer:** Yes.
2. Is $1$ prime? - No: primes must be greater than $1$. **Answer:** No — exam trap: $1$ is neither prime nor composite.

**Fundamental Theorem of Arithmetic.** Every integer $n>1$ has a unique prime factorization $n=p_1^{e_1}\cdots p_k^{e_k}$ apart from the order of the factors.

1. Factor $60$? - $60=2^2\cdot3\cdot5$. **Answer:** $2^2\cdot3\cdot5$.
3. Is $12=2^2\cdot3$ the same factorization as $12=3\cdot2^2$? - Yes: order does not matter. **Answer:** Yes — exam trap: prime-factor order is not part of the factorization.

**Primality cutoff.** To test whether $n$ is prime, it suffices to check prime divisors up to $\lfloor\sqrt n\rfloor$; if none divide $n$, then $n$ is prime.

1. Is $97$ prime? - Check primes $\le\lfloor\sqrt{97}\rfloor=9$: $2,3,5,7$; none divide $97$. **Answer:** Yes — exam trap: only primes up to $\sqrt n$, not up to $n-1$, need testing.
2. Is $91$ prime? - $91=7\cdot13$ and $7\le\sqrt{91}\approx9.5$. **Answer:** No — exam trap: $91$ looks prime but is composite ($7\cdot13$).

**Euclid’s lemma.** If $p$ is prime and $p\mid ab$, then $p\mid a$ or $p\mid b$ (or both).

1. From $7\mid(2\cdot14)$ conclude $7\mid2$ or $7\mid14$. - $7\nmid2$ but $7\mid14$. **Answer:** $7\mid14$ — exam trap: Euclid’s lemma applies only to prime $p$, not to composite factors.
2. From $6\mid(2\cdot3)$ can we conclude $6\mid2$ or $6\mid3$? - No: $6$ is composite, so Euclid’s lemma does not apply. **Answer:** No — exam trap: do not apply Euclid’s lemma to composite numbers.

### GCD and the Euclidean algorithm

**Euclidean algorithm step.** $\gcd(a,b)=\gcd(b,a\bmod b)$; repeating replaces $(a,b)$ by $(b,a\bmod b)$ until the remainder is $0$.

1. $\gcd(48,18)$? - $\gcd(48,18)=\gcd(18,12)=\gcd(12,6)=\gcd(6,0)=6$. **Answer:** 6.
2. $\gcd(101,10)$? - $\gcd(101,10)=\gcd(10,1)=\gcd(1,0)=1$. **Answer:** 1 — exam trap: stop at the last non-zero remainder, not at zero.

**GCD via prime exponents.** If $a=\prod p_i^{e_i}$ and $b=\prod p_i^{f_i}$, then $\gcd(a,b)=\prod p_i^{\min(e_i,f_i)}$.

1. $\gcd(60,90)$ with $60=2^2\cdot3\cdot5,\ 90=2\cdot3^2\cdot5$? - $2^{\min(2,1)}3^{\min(1,2)}5^{\min(1,1)}=2\cdot3\cdot5=30$. **Answer:** 30.
2. $\gcd(2^3\cdot5,\ 2^2\cdot5^3)$? - $2^{\min(3,2)}5^{\min(1,3)}=2^2\cdot5=20$. **Answer:** 20.

### Bézout’s identity and the extended Euclidean algorithm

**Bézout’s identity.** There exist integers $s,t$ (Bézout coefficients) such that $\gcd(a,b)=sa+tb$.

1. Express $\gcd(24,36)=12$ as $12=24s+36t$. - One solution: $s=-1,\ t=1$ gives $-24+36=12$. **Answer:** $12=(-1)\cdot24+1\cdot36$ — exam trap: Bézout coefficients are not unique.
2. Express $\gcd(17,5)=1$ as $17s+5t$. - $1=2\cdot5-1\cdot17$, so $s=-1,\ t=2$. **Answer:** $1=(-1)\cdot17+2\cdot5$.

**Extended Euclidean recurrence.** With $r_0=a,\ r_1=b,\ r_{i+2}=r_i-q_{i+1}r_{i+1}$ and $s_{i+2}=s_i-q_{i+1}s_{i+1},\ t_{i+2}=t_i-q_{i+1}t_{i+1}$ starting from $(s_0,t_0)=(1,0),\ (s_1,t_1)=(0,1)$, each $r_i=s_i a+t_i b$.

1. Last non-zero remainder of Euclid on $(662,414)$? - From the table: $r_5=2$, so $\gcd=2$. **Answer:** 2.
2. Bézout coefficients for $(662,414)$? - $2=-5\cdot662+8\cdot414$. **Answer:** $s=-5,\ t=8$ — check: $-3310+3312=2$.

### LCM

**LCM via GCD.** $\operatorname{lcm}(a,b)\cdot\gcd(a,b)=|ab|$, so $\operatorname{lcm}(a,b)=\dfrac{|ab|}{\gcd(a,b)}$.

1. $\operatorname{lcm}(24,36)$? - $\gcd=12$, so $\frac{24\cdot36}{12}=72$. **Answer:** 72 — exam trap: compute $\gcd$ first; do not divide before checking divisibility.
2. $\operatorname{lcm}(5,7)$? - Coprime, so $\operatorname{lcm}=5\cdot7=35$. **Answer:** 35.

**LCM via prime exponents.** $\operatorname{lcm}(a,b)=\prod p_i^{\max(e_i,f_i)}$.

1. $\operatorname{lcm}(60,90)$? - $2^{\max(2,1)}3^{\max(1,2)}5^{\max(1,1)}=2^2\cdot3^2\cdot5=180$. **Answer:** 180.
2. $\operatorname{lcm}(8,9)$? - $2^3\cdot3^2=72$. **Answer:** 72 — exam trap: coprime numbers have LCM equal to their product.

### Modular arithmetic, floor/ceiling

**Floor and ceiling.** $\lfloor x\rfloor$ is the greatest integer $\le x$ (floor/gulv), $\lceil x\rceil$ is the least integer $\ge x$ (ceiling/loft).

1. $\lfloor3.7\rfloor$? - Greatest integer $\le3.7$ is $3$. **Answer:** 3.
2. $\lceil-2.3\rceil$? - Least integer $\ge-2.3$ is $-2$ (not $-3$). **Answer:** $-2$ — exam trap: rounding negative numbers toward zero for the ceiling.

**Congruence.** $a\equiv b\pmod m$ means $m\mid(a-b)$; equivalently $a$ and $b$ have the same remainder modulo $m$.

1. Is $17\equiv5\pmod6$? - $17-5=12$ and $6\mid12$. **Answer:** Yes.
2. Is $17\equiv5\pmod7$? - $17-5=12$ and $7\nmid12$. **Answer:** No — exam trap: check divisibility of the difference, not the numbers themselves.

**Congruence is compatible with addition and multiplication.** If $a\equiv b\pmod m$ and $c\equiv d\pmod m$, then $a+c\equiv b+d\pmod m$ and $ac\equiv bd\pmod m$.

1. $7\equiv2\pmod5,\ 11\equiv1\pmod5$: $7\cdot11$ mod $5$? - $2\cdot1=2$, so $77\equiv2\pmod5$; indeed $77=15\cdot5+2$. **Answer:** 2.
2. Same congruences for addition: $7+11\bmod5$? - $2+1=3$, so $18\equiv3\pmod5$; indeed $18=3\cdot5+3$. **Answer:** 3 — exam trap: you may reduce each operand before adding or multiplying.

**Solving linear congruences.** $ax\equiv b\pmod m$ has solutions iff $\gcd(a,m)\mid b$; then there are exactly $\gcd(a,m)$ solutions modulo $m$.

1. $2x\equiv4\pmod6$: solutions? - $\gcd(2,6)=2\mid4$, so solutions exist; divide by $2$: $x\equiv2\pmod3$, giving $x\equiv2,5\pmod6$. **Answer:** $x\equiv2,5\pmod6$ — exam trap: there are $\gcd(a,m)$ solutions modulo $m$, not just one.
2. $2x\equiv3\pmod6$: solutions? - $\gcd(2,6)=2\nmid3$. **Answer:** No solutions — exam trap: the gcd condition is necessary.

### Euler’s totient, Fermat, Euler’s theorem

**Euler’s totient.** $\varphi(n)$ counts integers in $\{1,\dots,n\}$ coprime to $n$; for prime power $p^k$, $\varphi(p^k)=p^k-p^{k-1}=p^{k-1}(p-1)$; $\varphi$ is multiplicative: $\varphi(mn)=\varphi(m)\varphi(n)$ when $\gcd(m,n)=1$.

1. $\varphi(12)$? - Numbers coprime to $12$ in $\{1,\dots,12\}$: $1,5,7,11$. **Answer:** 4 — also $12(1-\tfrac12)(1-\tfrac13)=4$.
2. $\varphi(7^2)$? - $7^2-7=42$. **Answer:** 42 — exam trap: use $\varphi(p^k)=p^k-p^{k-1}$, not $p^k-1$, unless $k=1$.

**Fermat’s little theorem.** If $p$ is prime and $p\nmid a$, then $a^{p-1}\equiv1\pmod p$; equivalently $a^p\equiv a\pmod p$ for all $a$.

1. $3^{10}\bmod{11}$? - $11\nmid3$, so $3^{10}\equiv1\pmod{11}$. **Answer:** 1.
2. $2^7\bmod7$? - By the equivalent form $2^7\equiv2\pmod7$. **Answer:** 2 — exam trap: $a^p\equiv a$ holds even when $p\mid a$; the first form needs $p\nmid a$.

**Euler’s theorem.** If $\gcd(a,n)=1$, then $a^{\varphi(n)}\equiv1\pmod n$.

1. $3^{\varphi(12)}\bmod{12}$? - $\gcd(3,12)=3\ne1$, so Euler’s theorem does not apply. **Answer:** Not applicable — exam trap: check $\gcd(a,n)=1$ before using Euler’s theorem.
2. $5^{\varphi(12)}\bmod{12}$? - $\varphi(12)=4,\ \gcd(5,12)=1$, so $5^4\equiv1\pmod{12}$. **Answer:** 1.

**Fermat/Euler exponent reduction.** To compute $a^b\bmod n$ with $\gcd(a,n)=1$, reduce the exponent $b$ modulo $\varphi(n)$: $a^b\equiv a^{\,b\bmod\varphi(n)}\pmod n$.

1. $3^{100}\bmod{11}$? - $100\bmod10=0$ (since $\varphi(11)=10$), so $3^{100}\equiv3^0=1\pmod{11}$. **Answer:** 1 — exam trap: reduce the exponent modulo $\varphi(n)$, not modulo $n$.
2. $2^{100}\bmod7$? - $\varphi(7)=6,\ 100\bmod6=4$, so $2^{100}\equiv2^4=16\equiv2\pmod7$. **Answer:** 2.

### Perfect numbers

**Perfect number.** $n$ is perfect iff it equals the sum of its proper positive divisors, equivalently $\sigma(n)=2n$ where $\sigma(n)$ is the sum of all positive divisors.

1. Is $6$ perfect? - Proper divisors: $1,2,3$; sum $6$. **Answer:** Yes — exam trap: do not include $n$ itself among the proper divisors.
2. Is $8$ perfect? - Proper divisors: $1,2,4$; sum $7\ne8$. **Answer:** No — exam trap: $8$ is abundant? no, deficient ($7<8$).

**Even perfect numbers (Euclid–Euler).** Every even perfect number has the form $2^{p-1}(2^p-1)$ where $2^p-1$ is prime (a Mersenne prime).

1. Perfect number from $p=2$: $2^{1}(2^2-1)=6$. - Prime $2^2-1=3$. **Answer:** 6.
2. From $p=3$: $2^{2}(2^3-1)=4\cdot7=28$. - Proper divisors $1,2,4,7,14$ sum to $28$. **Answer:** 28 — exam trap: $2^p-1$ must be prime; e.g. $p=11$ gives $2047=23\cdot89$, not prime.

### Chinese Remainder Theorem

**CRT.** If $\gcd(m_1,m_2)=1$, the system $x\equiv a_1\pmod{m_1},\ x\equiv a_2\pmod{m_2}$ has a unique solution modulo $m_1m_2$.

1. $x\equiv1\pmod2,\ x\equiv2\pmod3$? - Candidates mod $6$: $x=5$ works ($5\equiv1\pmod2,\ 5\equiv2\pmod3$). **Answer:** $x\equiv5\pmod6$.
2. $x\equiv1\pmod2,\ x\equiv3\pmod4$? - Moduli not coprime ($\gcd=2$); consistency requires $a_1\equiv a_2\pmod{\gcd}$, but $1\not\equiv3\pmod2$. **Answer:** No solution — exam trap: CRT needs coprime moduli; otherwise check consistency modulo the gcd.

**General CRT consistency.** A system $x\equiv a_i\pmod{m_i}$ is solvable iff $a_i\equiv a_j\pmod{\gcd(m_i,m_j)}$ for all pairs; the solution is unique modulo $\operatorname{lcm}(m_i)$.

1. $x\equiv1\pmod4,\ x\equiv3\pmod6$: solvable? - $\gcd(4,6)=2$; $1\equiv3\pmod2$ holds. **Answer:** Yes; unique modulo $\operatorname{lcm}=12$: $x\equiv9\pmod{12}$.
2. $x\equiv1\pmod4,\ x\equiv2\pmod6$: solvable? - $1\not\equiv2\pmod2$. **Answer:** No — exam trap: pairwise consistency modulo pairwise gcds is the exact criterion.

### Euclidean algorithm step

$\gcd(a,b)=\gcd(b,a\bmod b)$; repeat until the remainder is 0, and the gcd is the last non-zero remainder.

1. $\gcd(48,18)$? - $\gcd(48,18)=\gcd(18,12)=\gcd(12,6)=\gcd(6,0)=6$. **Answer:** 6.
2. Where to stop? - At the last non-zero remainder, not at zero. **Answer:** Last non-zero remainder.

### Prime exponent formulas for gcd and lcm

$a=\prod p_i^{e_i},\ b=\prod p_i^{f_i}$ gives $\gcd(a,b)=\prod p_i^{\min(e_i,f_i)}$ and $\operatorname{lcm}(a,b)=\prod p_i^{\max(e_i,f_i)}$.

1. $\gcd(60,90)$ with $60=2^2\cdot3\cdot5,\ 90=2\cdot3^2\cdot5$? - $2^1\cdot3^1\cdot5^1=30$. **Answer:** 30.
2. $\operatorname{lcm}(8,9)$? - $2^3\cdot3^2=72$ (coprime, so the product). **Answer:** 72.

### Linear congruence solving

$ax\equiv b\pmod m$ is solvable iff $d=\gcd(a,m)\mid b$; then there are exactly $d$ solutions modulo $m$ with period $m/d$.

1. $6x\equiv3\pmod{27}$? - $d=3\mid3$: three solutions, $x\equiv5,14,23\pmod{27}$. **Answer:** $5,14,23\pmod{27}$.
2. $2x\equiv3\pmod6$? - $d=2\nmid3$: no solutions. **Answer:** No solutions.

### Exponent reduction

$\gcd(a,n)=1\Rightarrow a^b\equiv a^{\,b\bmod\varphi(n)}\pmod n$: reduce the exponent modulo $\varphi(n)$, not modulo $n$.

1. $3^{100}\bmod{11}$? - $\varphi(11)=10$ and $100\equiv0\pmod{10}$, so $3^{100}\equiv1\pmod{11}$. **Answer:** 1.
2. $2^{100}\bmod7$? - $\varphi(7)=6$ and $100\equiv4\pmod6$, so $2^{100}\equiv2^4=16\equiv2\pmod7$. **Answer:** 2.

### Primality cutoff and perfect numbers

Test prime divisors only up to $\lfloor\sqrt n\rfloor$; even perfect numbers have the form $2^{p-1}(2^p-1)$ with $2^p-1$ a Mersenne prime.

1. Is 97 prime? - Check $2,3,5,7\le\lfloor\sqrt{97}\rfloor=9$; none divide 97. **Answer:** Yes.
2. Perfect number from $p=3$? - $2^{2}(2^3-1)=4\cdot7=28$. **Answer:** 28.

## Formulas

| Formula | When to use |
|---|---|
| $a=bq+r,\quad 0\le r<\lvert b\rvert$ | Divide integers and identify quotient and remainder (rest). |
| $a\mid b\iff\exists q\in\mathbb Z,\ b=aq$ | Decide a divisibility claim (delelighed). |
| $n=p_1^{e_1}\cdots p_k^{e_k}$ | Record the unique prime factorization of $n>1$. |
| $p\mid ab\Rightarrow p\mid a\text{ or }p\mid b$ for prime $p$ | Use Euclid’s lemma to split a divisibility statement. |
| $r_0=a,\ r_1=b,\ r_i=r_{i-2}\bmod r_{i-1}$ | Compute $\gcd(a,b)$ with Euclid’s algorithm. |
| $r_{i-2}=q_i r_{i-1}+r_i$ | Record each division line in an Euclidean-algorithm table. |
| $r_i=s_i a+t_i b$ | Track the Bézout coefficients in the extended Euclidean table. |
| $\gcd(a,b)=sa+tb,\quad s,t\in\mathbb Z$ | Prove a gcd can be written as an integer linear combination. |
| $\operatorname{lcm}(a,b)=\dfrac{\lvert ab\rvert}{\gcd(a,b)}$ | Compute the least common multiple. |
| $\gcd(a,b)=\prod p_i^{\min(e_i,f_i)}$ | Compute gcd from prime factorizations. |
| $\operatorname{lcm}(a,b)=\prod p_i^{\max(e_i,f_i)}$ | Compute lcm from prime factorizations. |
| $\lfloor x\rfloor,\ \lceil x\rceil$ | Greatest integer $\le x$; least integer $\ge x$. |
| $a\equiv b\pmod m\iff m\mid(a-b)$ | Decide a congruence claim. |
| $a\equiv b,\ c\equiv d\pmod m\Rightarrow a+c\equiv b+d,\ ac\equiv bd\pmod m$ | Reduce before adding or multiplying modulo $m$. |
| $ax\equiv b\pmod m$ solvable iff $\gcd(a,m)\mid b$ | Decide existence of solutions to a linear congruence. |
| $\varphi(p^k)=p^k-p^{k-1}$ | Compute Euler’s totient on a prime power. |
| $\gcd(m,n)=1\Rightarrow\varphi(mn)=\varphi(m)\varphi(n)$ | Compute totient multiplicatively on coprime factors. |
| $p$ prime, $p\nmid a\Rightarrow a^{p-1}\equiv1\pmod p$ | Fermat’s little theorem: reduce powers modulo a prime. |
| $\gcd(a,n)=1\Rightarrow a^{\varphi(n)}\equiv1\pmod n$ | Euler’s theorem: reduce powers modulo $n$. |
| $a^b\equiv a^{\,b\bmod\varphi(n)}\pmod n$ when $\gcd(a,n)=1$ | Reduce a large exponent before computing a power. |
| $\sigma(n)=2n$ | Test whether $n$ is a perfect number. |
| $n=2^{p-1}(2^p-1)$ with $2^p-1$ prime | Construct an even perfect number (Euclid–Euler). |
| $x\equiv a_1\pmod{m_1},\ x\equiv a_2\pmod{m_2},\ \gcd(m_1,m_2)=1$ | CRT: unique solution modulo $m_1m_2$. |
| $a_i\equiv a_j\pmod{\gcd(m_i,m_j)}$ for all pairs | Consistency criterion for a general CRT system. |

## Worked example

**Example 1 — possible gcd values.** Positive integers $a,b$ satisfy

$$
ab=5292=2^2\cdot3^3\cdot7^2.
$$

Which number cannot be $\gcd(a,b)$?

1. $1$
2. $3$
3. $36$
4. $42$

**Solution.**

Let $d=\gcd(a,b)$. Since $d\mid a$ and $d\mid b$, both factors contain $d$, so

$$
d^2\mid ab=5292.
$$

Test each option by prime exponents:

| Candidate $d$ | $d^2$ | Does $d^2\mid5292$? |
|---|---:|---|
| $1$ | $1$ | Yes |
| $3$ | $3^2$ | Yes: $5292/9=588$ |
| $36=2^2\cdot3^2$ | $2^4\cdot3^4$ | No: $5292$ contains only $2^2$ and $3^3$ |
| $42=2\cdot3\cdot7$ | $2^2\cdot3^2\cdot7^2$ | Yes: $5292/1764=3$ |

Thus $36$ is impossible, while the other candidates occur, for example:

$$
(a,b)=(1,5292),\ (3,1764),\ (42,126),
$$

whose gcds are $1,3,42$, respectively. The correct choice is **option 3**.

**Example 2 — full extended Euclidean table.** Compute $\gcd(662,414)$ and Bézout coefficients.

Keep columns $r_i=q_{i+1}r_{i+1}+r_{i+2}$, $s_i$, and $t_i$, where $r_i=s_i a+t_i b$. Start with $(s_0,t_0)=(1,0)$ and $(s_1,t_1)=(0,1)$, then use

$$
s_{i+2}=s_i-q_{i+1}s_{i+1},\qquad
t_{i+2}=t_i-q_{i+1}t_{i+1}.
$$

| $i$ | Division $r_i=q_{i+1}r_{i+1}+r_{i+2}$ | $r_i$ | $s_i$ | $t_i$ |
|---:|---|---:|---:|---:|
| 0 | — | 662 | 1 | 0 |
| 1 | — | 414 | 0 | 1 |
| 2 | $662=1\cdot414+248$ | 248 | 1 | $-1$ |
| 3 | $414=1\cdot248+166$ | 166 | $-1$ | 2 |
| 4 | $248=1\cdot166+82$ | 82 | 2 | $-3$ |
| 5 | $166=2\cdot82+2$ | 2 | $-5$ | 8 |

The last non-zero remainder is $2$, so $\gcd(662,414)=2$, and the last row gives

$$
2=-5\cdot662+8\cdot414.
$$

Check: $-3310+3312=2$.

## Calculator

```python
from discrete_tools import extended_euclidean_table, lcm, primes_below

table = extended_euclidean_table(662, 414)
print(table)          # last non-zero remainder: 2; Bézout: -5*662 + 8*414
print(lcm(24, 36))    # 72
print(primes_below(30))  # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

## Common exam traps

- Confusing a divisor with the number being divided. In $3\mid12$, $3$ is the divisor and $12$ is the multiple.
- Using $a\mid b$ when only a remainder was computed. For example, $17=3\cdot5+2$ shows $5\nmid17$.
- Testing primality only up to $n-1$. For composite $n$, it is enough to test prime divisors up to $\sqrt n$.
- Assuming prime-factor order is part of the factorization. $12=2^2\cdot3=3\cdot2^2$ is the same factorization.
- Applying Euclid’s lemma to a composite factor. From $6\mid ab$ it does **not** follow that $6\mid a$ or $6\mid b$.
- Stopping the Euclidean algorithm at the zero remainder and reporting zero as the gcd. The gcd is the **last non-zero** remainder.
- Confusing $\gcd(a,b)$ with a Bézout coefficient. The coefficients are $s,t$ in $sa+tb=\gcd(a,b)$.
- Dividing by the gcd without checking divisibility. For example, $\operatorname{lcm}(12,18)=36$ because $12\cdot18=216$ and $216/6=36$.
- Assuming $\gcd(a,b)\mid\gcd(c,d)$ follows from $ab\mid cd$. It does not: $6\cdot1\mid2\cdot3$, but $\gcd(6,1)=6\nmid1=\gcd(2,3)$.
- Checking only $d\mid ab$ for a candidate gcd. The stronger necessary test is $d^2\mid ab$; compare prime exponents rather than decimal digits.
- Reducing the exponent modulo $n$ instead of modulo $\varphi(n)$ in Euler’s theorem. The exponent reduction works modulo $\varphi(n)$, and only when $\gcd(a,n)=1$.
- Applying Fermat’s little theorem when the modulus is composite. Euler’s theorem is the composite-modulus analogue, again requiring coprimality.
- Forgetting that CRT requires coprime moduli; with non-coprime moduli the system may be inconsistent, checked via congruences modulo pairwise gcds.
- 1 is neither prime nor composite.
- The remainder is always nonnegative, even for a negative dividend: $-17=5(-4)+3$.
- Euclid's lemma applies only to a prime $p$, not to composite factors.
- The gcd is the last non-zero remainder, not zero.
- Reduce exponents modulo $\varphi(n)$, not modulo $n$, and only when $\gcd(a,n)=1$.
- Fermat's little theorem needs a prime modulus; Euler's theorem is the composite analogue and still needs coprimality.
- CRT with non-coprime moduli requires consistency modulo pairwise gcds; non-coprime does not automatically mean inconsistent.

## Quick self-check

1. $\gcd(24,36)$? - $12$. **Answer:** 12.
2. Is 91 prime? - No: $91=7\cdot13$. **Answer:** No.
3. $\varphi(12)$? - $4$ (1, 5, 7, 11 are coprime to 12). **Answer:** 4.
4. $3^{10}\bmod{11}$? - $1$ by Fermat's little theorem. **Answer:** 1.
5. $\operatorname{lcm}(5,7)$? - Coprime, so the product $35$. **Answer:** 35.

## Worked examples

**Example 3 — Fermat’s little theorem.** Compute $7^{100}\bmod{11}$.

**Statement.** Reduce a large power modulo a prime.

**Method.** Since $11$ is prime and $11\nmid7$, Fermat gives $7^{10}\equiv1\pmod{11}$; reduce the exponent $100$ modulo $10$.

**Steps.**

1. $100=10\cdot10$, so $100\equiv0\pmod{10}$.
2. $7^{100}=(7^{10})^{10}\equiv1^{10}=1\pmod{11}$.

**Answer.** $7^{100}\equiv1\pmod{11}$ — exam trap: reduce the exponent modulo $p-1=\varphi(p)$, not modulo $p$.

**Example 4 — linear congruence.** Solve $6x\equiv9\pmod{15}$.

**Statement.** Find all solutions modulo $15$, if any exist.

**Method.** Check $\gcd(6,15)\mid9$; if yes, divide through by the gcd and solve the reduced congruence.

**Steps.**

1. $\gcd(6,15)=3$, and $3\mid9$, so solutions exist: exactly $3$ solutions modulo $15$.
2. Divide by $3$: $2x\equiv3\pmod5$.
3. Multiply by the inverse of $2$ mod $5$, which is $3$ ($2\cdot3=6\equiv1$): $x\equiv9\equiv4\pmod5$.
4. Lift to modulo $15$: $x\equiv4,9,14\pmod{15}$.

**Answer.** $x\equiv4,9,14\pmod{15}$ — exam trap: there are $\gcd(6,15)=3$ solutions, not one.

**Example 5 — Euler’s theorem with exponent reduction.** Compute $3^{1000}\bmod{12}$.

**Statement.** Decide whether Euler’s theorem applies and reduce the exponent.

**Method.** Check $\gcd(3,12)$; since it is not $1$, Euler’s theorem does not apply, so compute directly via the cycle of powers.

**Steps.**

1. $\gcd(3,12)=3\ne1$, so Euler’s theorem does not apply — exam trap: do not reduce the exponent modulo $\varphi(12)$ here.
2. Powers of $3$ mod $12$: $3^1=3,\ 3^2=9,\ 3^3=27\equiv3,\ 3^4\equiv9$. The cycle is $3,9,3,9,\ldots$ with period $2$.
3. $1000$ is even, so $3^{1000}\equiv9\pmod{12}$.

**Answer.** $3^{1000}\equiv9\pmod{12}$ — exam trap: coprimality is required before reducing exponents modulo $\varphi(n)$.

**Example 6 — CRT.** Solve $x\equiv2\pmod3,\ x\equiv3\pmod5,\ x\equiv2\pmod7$.

**Statement.** Find the unique solution modulo $3\cdot5\cdot7=105$.

**Method.** Combine the first two congruences, then combine with the third.

**Steps.**

1. $x\equiv2\pmod3,\ x\equiv3\pmod5$: numbers $\equiv3\pmod5$ are $3,8,13,\ldots$; $8\equiv2\pmod3$, so $x\equiv8\pmod{15}$.
2. Now $x\equiv8\pmod{15},\ x\equiv2\pmod7$: numbers $\equiv8\pmod{15}$ are $8,23,38,\ldots$; $23\equiv2\pmod7$. So $x\equiv23\pmod{105}$.
3. Check: $23\equiv2\pmod3,\ 23\equiv3\pmod5,\ 23\equiv2\pmod7$. ✓

**Answer.** $x\equiv23\pmod{105}$ — exam trap: the moduli are pairwise coprime, so uniqueness modulo $105$ is guaranteed.

## Related

- Cheatsheet: `../cheatsheets/number-theory.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e25.md`
- Guides: `../guides/modular-arithmetic.md`, `../guides/primes-and-factorization.md`
