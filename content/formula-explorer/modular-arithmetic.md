# Formula explorer: Modular Arithmetic

This page collects the modular arithmetic formulas used across the congruences and number-theory workthroughs.

---

## 1. Congruence definition

**Formula:** $$a \equiv b \pmod m \iff m \mid (a-b)$$

**Variables:** $a,b,m$ are integers; $m>0$ is the modulus. Reads "$a$ is congruent to $b$ modulo $m$".

**Conditions:** $m>0$. Equivalently, $a = b + km$ for some $k\in\mathbb Z$.

**When it applies:** To express that two integers have the same remainder when divided by $m$. Foundation of all modular arithmetic.

---

## 2. Congruence arithmetic

**Formula:** $$a\equiv b,\ c\equiv d\pmod m \Rightarrow a+c\equiv b+d,\quad ac\equiv bd\pmod m$$

**Variables:** $a,b,c,d,m$ integers, $m>0$.

**Conditions:** $m>0$.

**When it applies:** To add and multiply congruences term-by-term. Subtraction works the same way.

**Not valid for division** in general: $ac\equiv bc\pmod m \Rightarrow a\equiv b\pmod{m/\gcd(c,m)}$.

---

## 3. Modular inverse existence

**Formula:** $$a^{-1}\pmod m \text{ exists } \iff \gcd(a,m) = 1$$

**Variables:** $a,m$ integers, $m>1$.

**Conditions:** $\gcd(a,m)=1$ (coprime).

**When it applies:** To determine whether $a$ has a multiplicative inverse modulo $m$. Found via Extended Euclidean Algorithm: if $sa+tm=1$, then $s\equiv a^{-1}\pmod m$.

---

## 4. Solving linear congruence

**Formula:** $$ax \equiv b \pmod m$$

**Variables:** $a,b,m$ integers, $m>0$, $x$ unknown.

**Conditions:** Solutions exist iff $g=\gcd(a,m)$ divides $b$. If so, exactly $g$ distinct solutions modulo $m$, spaced $m/g$ apart.

**When it applies:** To solve equations of the form $ax\equiv b\pmod m$. Reduce by dividing everything by $g$: $(a/g)x \equiv b/g \pmod{m/g}$.

---

## 5. Fermat's Little Theorem

**Formula:** $$p\text{ prime},\ p\nmid a \Rightarrow a^{p-1}\equiv 1 \pmod p$$

**Variables:** $p$ prime, $a$ integer not divisible by $p$.

**Conditions:** $p$ must be prime and $p\nmid a$. Equivalently $a^p\equiv a\pmod p$ for all $a$.

**When it applies:** To reduce large powers modulo a prime. Compute the exponent modulo $p-1$.

---

## 6. Euler's Totient Theorem

**Formula:** $$\gcd(a,m)=1 \Rightarrow a^{\varphi(m)}\equiv 1 \pmod m$$

**Variables:** $a,m$ integers with $\gcd(a,m)=1$; $\varphi(m)$ is Euler's totient.

**Conditions:** $\gcd(a,m)=1$.

**When it applies:** Generalization of Fermat's Little Theorem to composite moduli. Reduce exponents modulo $\varphi(m)$.

---

## 7. Euler's totient function

**Formula:** $$\varphi(m) = m\prod_{p\mid m}\left(1-\frac1p\right)$$

**Variables:** Product over distinct prime factors $p$ of $m$.

**Conditions:** $m\ge1$. $\varphi(1)=1$.

**When it applies:** To compute the number of units modulo $m$. Used in Euler's theorem and RSA.

---

## 8. Wilson's Theorem

**Formula:** $$p\text{ prime} \iff (p-1)!\equiv -1 \pmod p$$

**Variables:** $p$ integer $>1$.

**Conditions:** $p>1$.

**When it applies:** Characterization of primes (primality testing, though not efficient for large $p$).

---

## 9. Chinese Remainder Theorem

**Formula:** $$m_1,\dots,m_k\text{ pairwise coprime} \Rightarrow x\equiv a_i\pmod{m_i}\text{ has unique solution mod }M=\prod m_i$$

**Variables:** $m_i$ pairwise coprime positive integers; $a_i$ residues.

**Conditions:** Moduli must be pairwise coprime.

**When it applies:** To solve systems of simultaneous congruences with different moduli.

---

## 10. Residue systems, units, and zero divisors

**Complete residue system:** $\{0,1,\dots,m-1\}$ contains exactly one representative of each class mod $m$.

**Reduced residue system:** one representative from each class $[a]_m$ with $\gcd(a,m)=1$; these are the units, and there are $\varphi(m)$ of them.

**Zero divisors:** nonzero $a$ with $ab\equiv0\pmod m$ for some nonzero $b$. They exist exactly when $m$ is composite.

**Field:** if $m=p$ is prime, every nonzero class is a unit, so $\mathbb Z/p\mathbb Z$ is a field and there are no zero divisors.

**When it applies:** To decide whether division by $a$ is possible ($\gcd(a,m)=1$) and to understand the multiplicative structure $(\mathbb Z/m\mathbb Z)^\times$.

---

## 11. Order of an element and primitive roots

**Order:** if $\gcd(a,m)=1$, the smallest $t\ge1$ with $a^t\equiv1\pmod m$ is $\operatorname{ord}_m(a)$, and $\operatorname{ord}_m(a)\mid\varphi(m)$.

**Primitive root:** a class $g$ mod prime $p$ with $\operatorname{ord}_p(g)=p-1$; every prime has one, and its powers generate $(\mathbb Z/p\mathbb Z)^\times$.

**When it applies:** To bound exponents and to describe generators of the unit group.

---

## 12. Fast modular exponentiation (square-and-multiply)

**Formula:** $$a^k\bmod m \text{ in } O(\log k) \text{ multiplications}$$

**Variables:** $a$ base; $k$ exponent; $m$ modulus.

**Conditions:** Reduce modulo $m$ after every squaring and multiplication.

**When it applies:** To compute large powers $a^k\bmod m$ without ever forming the unreduced giant $a^k$. Write $k$ in binary, scan the bits, square each step and multiply by $a$ on each 1-bit.

---

## Related

- Topic guide: [Congruences](../pages/topic-congruences.html)
- Topic: [Number theory](../pages/topic-number-theory.html)
- Cheatsheet: [Modular arithmetic](../pages/cheatsheet-modular-arithmetic.html)
- Cheatsheet: [Congruences](../pages/cheatsheet-congruences.html)
- Derivation: [Modular inverse](../derivations/modular-inverse.md)
- Exam index: [../../exams.html]
- Calculator: [../../calculators.html]
