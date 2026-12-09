# Derivation: Euler's totient theorem

**Formula:** $$a^{\varphi(m)}\equiv1\pmod m\qquad\text{whenever }\gcd(a,m)=1$$

## Statement

Let $m>1$ and let $\gcd(a,m)=1$. Then

$$a^{\varphi(m)}\equiv1\pmod m,$$

where $\varphi(m)$ is Euler's totient function: the number of integers in $\{1,\dots,m\}$ coprime to $m$.

The totient is computed from the prime factorization $m=\prod_i p_i^{e_i}$ by

$$\varphi(m)=m\prod_{p\mid m}\left(1-\frac1p\right)=\prod_i p_i^{e_i-1}(p_i-1),$$

with the product over the distinct prime factors of $m$.

Fermat's little theorem is the special case $m=p$ prime: $\varphi(p)=p-1$, so $a^{p-1}\equiv1\pmod p$ whenever $p\nmid a$; equivalently $a^p\equiv a\pmod p$ for all $a$.

## Proof sketch

Let $U_m=\{u\in\{1,\dots,m\}:\gcd(u,m)=1\}$, so $|U_m|=\varphi(m)$. Fix $a$ with $\gcd(a,m)=1$.

1. **Multiplication by $a$ maps $U_m$ to itself.** If $\gcd(u,m)=1$ then $\gcd(au,m)=1$: any prime dividing both $au$ and $m$ divides $a$ or $u$ (Euclid's lemma), contradicting $\gcd(a,m)=\gcd(u,m)=1$.

2. **The map is injective.** If $au_1\equiv au_2\pmod m$, then $a$ can be cancelled because $\gcd(a,m)=1$ makes $a$ invertible modulo $m$ (Bézout: $sa+tm=1$ gives $s$ as the inverse). Hence $u_1\equiv u_2\pmod m$.

3. **Multiplication by $a$ permutes $U_m$.** An injective map from a finite set to itself is a permutation, so the $\varphi(m)$ values $au\bmod m$ ($u\in U_m$) are exactly $U_m$ in some order.

4. **Multiply all elements before and after the permutation:**

   $$\prod_{u\in U_m}u\equiv\prod_{u\in U_m}(au)=a^{\varphi(m)}\prod_{u\in U_m}u\pmod m.$$

5. **Cancel the product.** $P=\prod_{u\in U_m}u$ is a product of units modulo $m$, hence itself coprime to $m$ and invertible. Cancelling $P$ from both sides gives

   $$a^{\varphi(m)}\equiv1\pmod m.$$

## Example

$m=12=2^2\cdot3$:

$$\varphi(12)=12\left(1-\frac12\right)\left(1-\frac13\right)=12\cdot\frac12\cdot\frac23=4.$$

The units modulo 12 are $\{1,5,7,11\}$. Take $a=5$ ($\gcd(5,12)=1$):

$$5^4=625=52\cdot12+1\equiv1\pmod{12}.$$

Check: multiplication by 5 permutes the units: $1\mapsto5$, $5\mapsto25\equiv1$, $7\mapsto35\equiv11$, $11\mapsto55\equiv7$. ✓

Another check of the formula: $m=30=2\cdot3\cdot5$ gives

$$\varphi(30)=30\cdot\frac12\cdot\frac23\cdot\frac45=8,$$

and the units modulo 30 are $\{1,7,11,13,17,19,23,29\}$ — exactly 8. ✓

## When to use

- **Reduce large exponents:** if $\gcd(a,m)=1$ then $a^x\equiv a^{\,x\bmod\varphi(m)}\pmod m$ (with $a^0=1$), so exponents shrink modulo $\varphi(m)$ rather than modulo $m$.
- **Composite-modulus Fermat:** use Euler's theorem when the modulus is not prime; Fermat's little theorem is just the prime case.
- **RSA:** key generation chooses $e,d$ with $ed\equiv1\pmod{\varphi(n)}$ so that $x^{ed}\equiv x\pmod n$.
- **Cancelling powers:** combined with the linear-congruence rule, this decides when powers can be cancelled in modular equations.

**Related workthroughs:** E16 q18, E19 q19–q20 (congruences; appears in formula lists).

**Formula explorer:** [modular arithmetic](../formula-explorer/modular-arithmetic.md)
