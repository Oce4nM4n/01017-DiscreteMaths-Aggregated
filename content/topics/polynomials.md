# Polynomials (Polynomier)

## Key facts

- A polynomial over a field is $P(x)=a_nx^n+\cdots+a_1x+a_0$, where $a_n\ne0$ and the coefficients (koefficienter) lie in the field.
- The degree (grad) is $\deg P=n$. The course convention is $\deg 0=-1$ for the zero polynomial (nulpolynomiet).
- The coefficient of $x^k$ is written $[x^k]P(x)$; it is $0$ when $k>\deg P$.
- The polynomial division algorithm (polynomisk divisionsalgoritme) gives unique $Q,R$ with $N=QM+R$ and $\deg R<\deg M$.
- The factor theorem says $x-x_0$ divides $P(x)$ if and only if $P(x_0)=0$.
- For nonzero polynomials, $\deg(PQ)=\deg P+\deg Q$.
- A polynomial gcd (største fælles divisor) is determined only up to multiplication by a nonzero constant. The standard unique normalization is the monic gcd (den moniske gcd).
- The Euclidean algorithm works for polynomials because every nonzero remainder has smaller degree than the divisor.
- The extended Euclidean algorithm (udvidet Euklidisk algoritme) tracks coefficients $s_i,t_i$ and maintains $r_i=s_iN+t_iM$ at every row.
- Bézout’s identity is $D=sN+tM$, where $D$ is a gcd of $N$ and $M$. The coefficients are called Bézout coefficients (Bézout-koefficienter).
- $N$ and $M$ have a common root exactly when their gcd has a root. In particular, a nonconstant monic gcd proves that common roots exist.
- The rational-root theorem says that if $a/b$ in lowest terms is a root of an integer polynomial, then $a$ divides the constant coefficient and $b$ divides the leading coefficient.
- Congruence modulo a polynomial: $N\equiv M\pmod P$ means $P\mid(N-M)$; arithmetic works like modular arithmetic with $\deg$ in place of absolute value, reducing remainders modulo $P$.

## Formulae & identities

### Polynomials, degree, coefficients

### Polynomial over a field. $P(x)=a_nx^n+\cdots+a_1x+a_0$, $a_n\ne0$; $\deg P=n$; $\deg 0=-1$ by course convention.

1. $\deg(x^5+3x^2-7)$? - $5$. **Answer:** 5 — exam trap: the degree is the highest power with a nonzero coefficient.
2. $\deg 0$? - $-1$ by convention, not $0$. **Answer:** $-1$ — exam trap: the zero polynomial has no nonzero coefficient, so its degree is defined as $-1$.

### Coefficient extraction. $[x^k]P(x)$ is the coefficient of $x^k$; $[x^k]P=0$ for $k>\deg P$.

1. $[x^2](3x^4+5x^2-1)$? - $5$. **Answer:** 5.
3. $[x^5](x^2+1)$? - $0$ since $5>\deg=2$. **Answer:** 0 — exam trap: coefficients beyond the degree are zero.

### Division algorithm

### Polynomial division. $N=QM+R$ with $\deg R<\deg M$ (or $R=0$); $Q,R$ unique.

1. Divide $x^3+x+1$ by $x^2+x+1$? - $x^3+x+1=(x-1)(x^2+x+1)+(x+2)$, since $(x-1)(x^2+x+1)=x^3-1$ and remainder $x+2$ has degree $1<2$. **Answer:** $Q=x-1,\ R=x+2$.
3. Is $\deg R<\deg M$ the right stopping test? - Yes: stop when the remainder's degree is strictly below the divisor's. **Answer:** Yes — exam trap: do not stop just because the remainder “looks small.”

### Factor theorem and roots

### Factor theorem. $x-x_0\mid P(x)\iff P(x_0)=0$: root $\iff$ linear factor.

1. Is $x-1$ a factor of $x^3-1$? - $1^3-1=0$, so yes. **Answer:** Yes — exam trap: check $P(1)=0$, not $P(-1)=0$.
3. Root $x_0=2$ of $x^2-5x+6$? - $4-10+6=0$, so yes; hence $x-2\mid P$. **Answer:** Yes.

### Fundamental theorem of algebra. Every nonconstant polynomial over $\mathbb C$ has a root; over $\mathbb C$, $P$ of degree $n$ has exactly $n$ roots counted with multiplicity.

1. $x^2+1$ over $\mathbb R$: root? - No real root. **Answer:** None over $\mathbb R$ — exam trap: over $\mathbb C$, roots $i,-i$ exist.
3. Over $\mathbb C$, degree-3 polynomial has how many roots? - $3$ counted with multiplicity. **Answer:** 3 — exam trap: “counted with multiplicity” means repeated roots are counted repeatedly.

### Degree of product

**$\deg(PQ)=\deg P+\deg Q$** for nonzero $P,Q$ over a field.

1. $\deg((x^2+1)(x^3-x))$? - $2+3=5$. **Answer:** 5 — exam trap: degrees add; leading coefficients multiply and are nonzero over a field.
3. Over $\mathbb Z/4\mathbb Z$ (not a field)? - The formula can fail because leading coefficients may be zero divisors. **Answer:** Field assumption matters — exam trap: the course works over fields ($\mathbb Q,\mathbb R,\mathbb C$).

### Polynomial gcd

### Polynomial gcd. Determined only up to a nonzero constant factor; monic normalization makes it unique. $D\mid N$ and $D\mid M$, and every common divisor divides $D$.

1. Monic gcd of $x^2-1$ and $x-1$? - $x-1$ (already monic). **Answer:** $x-1$ — exam trap: $2x-2$ is also a gcd but not monic.
3. Gcd up to constant: $2x-2$ vs $x-1$? - Associates; both valid gcds, monic one is $x-1$. **Answer:** Associates — exam trap: uniqueness only up to units.

### EEA and Bézout

### EEA initialization. $(r_0,s_0,t_0)=(N,1,0),\ (r_1,s_1,t_1)=(M,0,1)$; invariant $r_i=s_iN+t_iM$ holds at every row.

1. Initial row for $N=x^3+x+1,\ M=x^2+x+1$? - $r_0=N,s_0=1,t_0=0;\ r_1=M,s_1=0,t_1=1$. **Answer:** Confirmed — exam trap: get the initial rows right before iterating.

### EEA remainder update. $r_i=r_{i-2}-q_i r_{i-1}$ where $q_i$ is the quotient of $r_{i-2}$ divided by $r_{i-1}$; update $s_i=s_{i-2}-q_i s_{i-1}$, $t_i=t_{i-2}-q_i t_{i-1}$ in the same step.

1. Row 2 of the worked table: $q_2=x-1,\ r_2=x+2,\ s_2=1,\ t_2=1-x$. - Check: $r_0-q_2r_1=N-(x-1)M=x+2$ ✓. **Answer:** Confirmed — exam trap: update $s$ and $t$ together with $r$, using the same $q_i$.
3. Read last nonzero remainder: $r_3=3$, Bézout $3=(1-x)N+(x^2-2x+2)M$. - From the table. **Answer:** Confirmed — exam trap: read from the last **nonzero** row, not the zero row.

### Bézout identity. $D=sN+tM$ where $D$ is a gcd; monic normalization: divide $D,s,t$ by the leading coefficient of $D$.

1. Monic form of $3=(1-x)N+(x^2-2x+2)M$? - Divide by $3$: $1=\frac{1-x}{3}N+\frac{x^2-2x+2}{3}M$. **Answer:** Monic gcd $1$ with coefficients divided by $3$ — exam trap: MCQs may ask for the table's literal gcd ($3$) or the monic one ($1$); read the question carefully.

### Integer vs polynomial EEA. Same table structure and invariant; remainders decrease in degree (polynomial) vs numerically (integer); gcd monic vs positive; coefficients in the field vs integers.

1. Polynomial remainders decrease by what? - Degree. **Answer:** Degree — exam trap: not numerical size.

### Common roots

### Common root criterion. $N,M$ have a common root iff their gcd has a root; nonconstant gcd $\Rightarrow$ common root; constant (nonzero) gcd $\Rightarrow$ no common root.

1. Gcd of $N,M$ from the worked example is $1$: common root? - No: constant gcd has no root. **Answer:** No common roots — exam trap: a constant gcd means coprime, not “common root everywhere.”
3. Gcd $x-2$: common root? - Yes: $x=2$ is a root of the gcd, hence of both. **Answer:** Yes — exam trap: root of gcd = common root.

### Rational root theorem

### Rational root theorem. Reduced root $a/b$ of $c_nx^n+\cdots+c_0\in\mathbb Z[x]$: $a\mid c_0$, $b\mid c_n$.

1. $p(x)=2x^2+x-1$: candidates? - $a\mid-1\Rightarrow a=\pm1$; $b\mid2\Rightarrow b=1,2$; candidates $\pm1,\pm\tfrac12$. **Answer:** $\pm1,\pm1/2$ — exam trap: numerator divides the *constant* term; denominator divides the *leading* coefficient (do not reverse).
3. Test $p(-1)$? - $2-1-1=0$ ✓; $p(\tfrac12)=2(\tfrac14)+\tfrac12-1=0$ ✓. **Answer:** Both are roots — exam trap: candidates must be tested; the theorem only lists candidates.

### Congruences modulo a polynomial

### Polynomial congruence. $N\equiv M\pmod P\iff P\mid(N-M)$; add, subtract, multiply as usual; reduce any polynomial by division modulo $P$ to a remainder of degree $<\deg P$.

1. $x^3\equiv?\pmod{x^2+1}$: $x^3=x(x^2+1)-x$, so $x^3\equiv-x\pmod{x^2+1}$. **Answer:** $-x$ — exam trap: reduce by replacing $x^2\equiv-1$.
3. $(x^2+1)\equiv0\pmod{x^2+1}$? - Yes: any polynomial is $0$ modulo itself. **Answer:** Yes — exam trap: the modulus is $0$ modulo itself.


### More polynomial facts
**Remainder theorem.** $P(x)$ divided by $x-x_0$ gives remainder $P(x_0)$: $P(x)=(x-x_0)Q(x)+P(x_0)$.

1. Remainder of $x^3-1$ divided by $x-1$? - $P(1)=0$. **Answer:** 0.
2. Remainder of $x^2+1$ divided by $x-2$? - $P(2)=5$. **Answer:** 5.

### Evaluation homomorphism. $P\mapsto P(x_0)$ is a ring homomorphism from the polynomial ring to the field.

1. $(P+Q)(x_0)=P(x_0)+Q(x_0)$? - Yes: evaluation preserves addition. **Answer:** Yes.
2. $(PQ)(x_0)=P(x_0)Q(x_0)$? - Yes: evaluation preserves multiplication. **Answer:** Yes.

### Polynomial long division uniqueness. $Q,R$ with $\deg R<\deg M$ are unique; if $N=Q_1M+R_1=Q_2M+R_2$ then $(Q_1-Q_2)M=R_2-R_1$, forcing $Q_1=Q_2,R_1=R_2$.

1. Uniqueness relies on $\deg R<\deg M$. **Answer:** Yes.
2. If two remainders both have degree $<\deg M$ and agree on division, they are equal. **Answer:** Yes.

### Roots and factorization over $\mathbb C$. Degree $n$ polynomial has $n$ linear factors over $\mathbb C$: $P(x)=a_n\prod_{i=1}^n(x-r_i)$.

1. $x^2+1=(x-i)(x+i)$ over $\mathbb C$. **Answer:** $(x-i)(x+i)$.
2. Over $\mathbb R$, $x^2+1$ is irreducible (no real root). **Answer:** Irreducible over $\mathbb R$.

### Polynomial congruence addition. $N\equiv N',\ M\equiv M'\pmod P\Rightarrow N+M\equiv N'+M'\pmod P$ and $NM\equiv N'M'\pmod P$.

1. Congruence modulo a polynomial is an equivalence relation. **Answer:** True.
2. You may add, subtract, multiply both sides of a polynomial congruence. **Answer:** True.

### Irreducible polynomials. A nonconstant polynomial with no nontrivial factorization; over $\mathbb C$ only degree-1 polynomials are irreducible.

1. $x-2$ irreducible? - Yes (degree 1). **Answer:** Yes.
2. $x^2+1$ irreducible over $\mathbb R$ but not over $\mathbb C$. **Answer:** Field-dependent.

### GCD via factorization. Factor both polynomials and take the product of common irreducible factors to the minimum exponent.

1. $\gcd(x^2-1,x-1)=x-1$. **Answer:** $x-1$.
2. $\gcd(x^2+1,x-1)$ over $\mathbb R$? - 1 (coprime). **Answer:** 1.

**Common root and gcd already in main section; distinct entry:** a nonconstant gcd proves common roots; a constant gcd means coprime.

1. Already main section. **Answer:** Nonconstant gcd $\Rightarrow$ common root.
2. Constant nonzero gcd $\Rightarrow$ no common root. **Answer:** No common root.

**Rational root theorem already in main section; distinct entry:** candidates must be tested; the theorem gives only candidates.

1. Candidates need substitution to confirm. **Answer:** Test each candidate.
2. Reduced form $a/b$ required; $\pm2/2$ is not a separate candidate from $\pm1$. **Answer:** Use reduced fractions.

**Modulo a polynomial, reduce remainders to degree $<\deg P$. Already main section; distinct entry:** use $x^2\equiv-x-1$ style substitutions.

1. Already main section. **Answer:** Reduce by division.
2. The remainder has degree strictly less than the modulus. **Answer:** $\deg R<\deg P$.


### Remainder theorem. Dividing $P(x)$ by $x-x_0$ gives remainder $P(x_0)$: $P(x)=(x-x_0)Q(x)+P(x_0)$; $x_0$ is a root iff $P(x_0)=0$.

1. Remainder of $x^3-1$ divided by $x-1$? - $P(1)=0$. **Answer:** 0.
2. Remainder of $x^2+1$ divided by $x-2$? - $P(2)=5$. **Answer:** 5 — exam trap: remainder need not be 0.

### Roots and factor theorem. $x_0$ is a root of $P$ iff $(x-x_0)\mid P$; over $\mathbb C$ a degree-$n$ polynomial splits into $n$ linear factors.

1. Is $x-1$ a factor of $x^3-1$? - Yes: $P(1)=0$. **Answer:** Yes.
2. Is $x^2+1$ irreducible over $\mathbb R$? - Yes: no real root. **Answer:** Irreducible over $\mathbb R$ (factors over $\mathbb C$).

### Polynomial congruences. Modulo a polynomial $M$, $N\equiv N'\pmod M$ iff $M\mid(N-N')$; you may add, subtract and multiply both sides, then reduce remainders to degree $<\deg M$.

1. $x^2\equiv-1\pmod{x^2+1}$? - Yes: $x^2-(-1)=x^2+1$ is divisible by $x^2+1$. **Answer:** Yes.
2. Can you divide both sides of a polynomial congruence by a non-unit polynomial? - No: only by units (nonzero constants) generally. **Answer:** No — exam trap: cancellation needs a unit.

### Common roots and gcd. $P,Q$ have a common root over a field iff $\gcd(P,Q)$ is nonconstant; Euclid's algorithm computes the gcd via repeated division with remainder.

1. $\gcd(x^2-1,x-1)$? - $x-1$. **Answer:** $x-1$ (nonconstant $\Rightarrow$ common root $1$).
2. $\gcd(x^2+1,x-1)$ over $\mathbb R$? - $1$ (coprime, no common real root). **Answer:** 1 — exam trap: constant gcd means no common root.

## Formulas

| Formula | When to use |
|---|---|
| $P(x)=a_nx^n+\cdots+a_0,\quad \deg P=n,\ \deg0=-1$ | Identify degree and coefficients; zero polynomial convention. |
| $[x^k]P(x)$ | Coefficient of $x^k$; $0$ when $k>\deg P$. |
| $N=QM+R,\quad \deg R<\deg M$ | Polynomial division; $Q,R$ unique. |
| $x-x_0\mid P(x)\iff P(x_0)=0$ | Factor theorem: root test as divisibility test. |
| $\deg(PQ)=\deg P+\deg Q\ (P,Q\ne0)$ | Degree of a product over a field. |
| $D=\gcd(N,M)$ unique up to nonzero constant; monic normalization | Polynomial gcd: associates are equivalent. |
| $(r_0,s_0,t_0)=(N,1,0),\ (r_1,s_1,t_1)=(M,0,1)$ | Initialize polynomial extended Euclidean algorithm. |
| $r_i=r_{i-2}-q_i r_{i-1},\ s_i=s_{i-2}-q_i s_{i-1},\ t_i=t_{i-2}-q_i t_{i-1}$ | EEA row update with the same $q_i$. |
| $r_i=s_iN+t_iM$ | EEA invariant; read Bézout coefficients from last nonzero row. |
| $D=sN+tM$ | Bézout identity for polynomial gcd. |
| $N,M$ share a root $\iff\gcd(N,M)$ has a root | Common-root test via the gcd. |
| $a/b$ reduced root of $c_nx^n+\cdots+c_0\in\mathbb Z[x]\Rightarrow a\mid c_0,\ b\mid c_n$ | Rational-root theorem candidates. |
| $N\equiv M\pmod P\iff P\mid(N-M)$ | Congruence modulo a polynomial; reduce remainders to degree $<\deg P$. |

## Worked example

**Problem.** Use the extended Euclidean algorithm for

$$
N(x)=x^3+x+1,\qquad M(x)=x^2+x+1
$$

to find a gcd and Bézout coefficients.

**Step 1 — perform the divisions.**

$$
N=(x-1)M+(x+2),
$$

because

$$
(x-1)(x^2+x+1)=x^3-1.
$$

Next,

$$
M=(x-1)(x+2)+3,
$$

since

$$
(x-1)(x+2)=x^2+x-2.
$$

Finally,

$$
x+2=\frac{x+2}{3}\cdot3+0.
$$

**Step 2 — build the full EEA table.** Start with

$$
(r_0,s_0,t_0)=(N,1,0),\qquad
(r_1,s_1,t_1)=(M,0,1).
$$

For each $i\ge2$, divide $r_{i-2}$ by $r_{i-1}$ to get $q_i$ and $r_i$, then update

$$
(r_i,s_i,t_i)
=(r_{i-2},s_{i-2},t_{i-2})
-q_i(r_{i-1},s_{i-1},t_{i-1}).
$$

| $i$ | $q_i$ | $r_i$ | $s_i$ | $t_i$ |
|---|---|---|---|---|
| $0$ | — | $x^3+x+1$ | $1$ | $0$ |
| $1$ | — | $x^2+x+1$ | $0$ | $1$ |
| $2$ | $x-1$ | $x+2$ | $1$ | $1-x$ |
| $3$ | $x-1$ | $3$ | $1-x$ | $x^2-2x+2$ |
| $4$ | $\dfrac{x+2}{3}$ | $0$ | $\dfrac{x^2+x+1}{3}$ | $-\dfrac{x^3+x+1}{3}$ |

The last **nonzero** remainder is $r_3=3$. Therefore

$$
\boxed{3=(1-x)N+(x^2-2x+2)M}.
$$

Thus $3$ is a gcd in the course-book algorithm, and the Bézout coefficients are

$$
s(x)=1-x,\qquad t(x)=x^2-2x+2.
$$

**Normalization trap.** Over a field, nonzero constant multiples of a gcd are also gcds. The polynomial $3$ and the polynomial $1$ are associates, so both represent “coprime up to a unit.” The course-book EEA stops at the literal last nonzero remainder $3$; the usual monic gcd is $1$. Dividing the Bézout identity by $3$ gives the monic form

$$
\boxed{
1=\frac{1-x}{3}N+
\frac{x^2-2x+2}{3}M
}.
$$

If an MCQ asks for the gcd produced by the displayed course table, choose $3$; if it explicitly asks for the **monic** gcd, choose $1$.

Since the monic gcd is the constant $1$, it has no root, so $N$ and $M$ have **no common roots**.

**Rational-root example.** For

$$
p(x)=2x^2+x-1,
$$

the constant coefficient is $c_0=-1$ and the leading coefficient is $c_2=2$. If $a/b$ is a reduced rational root, then

$$
a\mid-1,\qquad b\mid2.
$$

Hence the only candidates are

$$
\pm1,\quad\pm\frac12.
$$

Testing gives

$$
p(-1)=0,\qquad p\left(\frac12\right)=0,
$$

and indeed

$$
p(x)=(2x-1)(x+1).
$$

**How this differs from the integer EEA.** The table structure and invariant are the same:

$$
r_i=s_iN+t_iM.
$$

The differences are:

| Integer EEA | Polynomial EEA |
|---|---|
| Remainders decrease numerically. | Remainders decrease in degree. |
| The gcd is conventionally positive. | The gcd is conventionally monic. |
| Bézout coefficients are integers. | Bézout coefficients lie in the coefficient field. |
| Division uses integer quotients. | Division uses polynomial quotients in the field. |

## Calculator

```python
from sympy import expand, symbols

from discrete_tools import polynomial_extended_gcd, polynomial_gcd

x = symbols("x")
N = x**3 + x + 1
M = x**2 + x + 1

g, s, t = polynomial_extended_gcd(N, M)

print(g.as_expr())  # 1 (the normalized monic gcd)
print(s.as_expr())  # -x/3 + 1/3
print(t.as_expr())  # x**2/3 - 2*x/3 + 2/3

identity = expand(s.as_expr() * N + t.as_expr() * M)
print(identity)  # 1

print(polynomial_gcd(N, M).as_expr())  # 1
```

## Common exam traps

- Giving the degree of the zero polynomial as $0$. The course convention is $\deg0=-1$.
- Stopping the division algorithm when the remainder is “small-looking” instead of checking $\deg R<\deg M$.
- Using $x+x_0$ instead of $x-x_0$ in the factor theorem.
- Reading the gcd from the zero row. The gcd is the **last nonzero** remainder.
- Reporting $3$ as the monic gcd in the worked example. The literal course-table gcd is $3$, but its monic normalization is $1$.
- Forgetting that gcds over a field are unique only up to a nonzero constant.
- Using the quotient where the remainder belongs, or indexing $q_i$ one step too early.
- Updating only the remainders and forgetting the corresponding updates for both $s_i$ and $t_i$.
- Losing track of which polynomial is $N$ and which is $M$ in the Bézout identity.
- Believing a constant gcd means the original polynomials have a common root. A nonzero constant has no root; a nonconstant gcd is what detects common roots.
- Reversing the rational-root theorem: the numerator divides the **constant** coefficient, while the denominator divides the **leading** coefficient.
- Listing non-reduced fractions as separate rational-root candidates or omitting negative candidates.
- Treating the polynomial EEA as if integer remainders must decrease numerically. Polynomial remainders decrease by degree.
- Applying field gcd rules without checking the coefficient domain; this course works over a field such as $\mathbb R$, $\mathbb C$, or $\mathbb Q$.

## Worked examples

**Example 2 — division with remainder.** Divide $N=x^4+1$ by $M=x^2+1$.

**Statement.** Find $Q,R$ with $N=QM+R$, $\deg R<2$.

**Method.** Polynomial long division, replacing $x^2\equiv-1$ as a check.

**Steps.**

1. $x^4+1=x^2(x^2+1)-x^2+1=x^2(x^2+1)-(x^2+1)+2=(x^2-1)(x^2+1)+2$.
2. So $Q=x^2-1,\ R=2$; $\deg R=0<2$ ✓.
3. Check: $(x^2-1)(x^2+1)+2=x^4-1+2=x^4+1$ ✓.

**Answer.** $Q=x^2-1,\ R=2$ — exam trap: verify $\deg R<\deg M$ as the stopping condition.

**Example 3 — factor theorem.** Is $x+2$ a factor of $x^3+8$?

**Statement.** Test $P(-2)$.

**Method.** Factor theorem with $x_0=-2$ (note the sign: $x-(-2)=x+2$).

**Steps.**

1. $P(-2)=(-2)^3+8=-8+8=0$ ✓.
2. Hence $x+2\mid x^3+8$; indeed $x^3+8=(x+2)(x^2-2x+4)$.

**Answer.** Yes — exam trap: use $x_0=-2$ because the factor is $x+2=x-(-2)$.

**Example 4 — monic gcd vs table gcd.** For the worked example pair, which value answers “find the monic gcd”?

**Statement.** Distinguish the literal EEA output from its monic normalization.

**Method.** Last nonzero remainder is $3$; monic form is $1$.

**Steps.**

1. Table gcd: $3$ (non-monic, but a valid gcd since units are invertible over $\mathbb Q$).
2. Monic gcd: divide by leading coefficient $3$: $1$.

**Answer.** $1$ is the monic gcd; $3$ is the table's literal gcd — exam trap: read whether the question says “monic.”

**Example 5 — common root.** $N=x^2-1,\ M=x-1$: common root?

**Statement.** Compute gcd and check whether it has a root.

**Method.** $\gcd(x^2-1,x-1)=x-1$, nonconstant with root $1$.

**Steps.**

1. $x^2-1=(x+1)(x-1)$; gcd is $x-1$.
2. $x-1$ has root $x=1$; check $N(1)=0,\ M(1)=0$ ✓.

**Answer.** Yes, common root $1$ — exam trap: the gcd's root is the common root.

**Example 6 — rational root theorem.** Candidates for $3x^3-7x^2+2x+2=0$.

**Statement.** List possible reduced rational roots.

**Method.** $a\mid c_0=2\Rightarrow a\in\{\pm1,\pm2\}$; $b\mid c_3=3\Rightarrow b\in\{1,3\}$; candidates $\pm1,\pm2,\pm\tfrac13,\pm\tfrac23$.

**Steps.**

1. Numerator: $\pm1,\pm2$. Denominator: $1,3$.
2. Combined reduced candidates: $\pm1,\pm2,\pm\frac13,\pm\frac23$.
3. Each must still be tested by substitution; the theorem gives only candidates.

**Answer.** Eight candidates — exam trap: numerator $\mid$ constant, denominator $\mid$ leading; do not reverse.

**Example 7 — reduce modulo a polynomial.** Reduce $x^4+x+1$ modulo $x^2+x+1$ over $\mathbb Q$.

**Statement.** Compute the remainder of degree $<2$.

**Method.** Divide or use $x^2\equiv-x-1$.

**Steps.**

1. $x^2\equiv-x-1$; $x^3\equiv x(-x-1)=-x^2-x\equiv(x+1)-x=1$; so $x^3\equiv1\pmod{x^2+x+1}$.
2. $x^4\equiv x$. Hence $x^4+x+1\equiv x+x+1=2x+1$.
3. Check by division: $x^4+x+1=(x^2-x)(x^2+x+1)+? $ Let's verify: $(x^2-x)(x^2+x+1)=x^4-x$; so $x^4+x+1-(x^4-x)=2x+1$ ✓. Remainder $2x+1$, degree $1<2$ ✓.

**Answer.** $2x+1$ — exam trap: reduce using $x^2\equiv-x-1$, or divide; the remainder must have degree $<\deg$ modulus.

## Related

- Cheatsheet: `../cheatsheets/polynomials.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e25.md`
- Guides: `../guides/polynomial-gcd.md`, `../guides/rational-root-theorem.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Polynomial | polynomium | $P(x)=a_nx^n+\cdots+a_1x+a_0$ over a field, $a_n\ne0$; degree is $n$, the highest power with nonzero coefficient. |
| Rod / root | rod | A value $x_0$ with $P(x_0)=0$; equivalently $(x-x_0)\mid P(x)$ by the factor theorem. |
| Factor theorem | faktorteoremet | $x-x_0\mid P(x)\iff P(x_0)=0$: roots are exactly the linear factors. |
| Polynomial division | polynomiedivision | $N=QM+R$ with $\deg R<\deg M$ (or $R=0$); quotient $Q$ and remainder $R$ are unique. |
| GCD of polynomials | polynomernes største fælles divisor | A common divisor of greatest degree, unique up to a nonzero constant; made unique by monic normalization. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Division algorithm | $N=QM+R$ with $\deg R<\deg M$; $Q,R$ unique. | Reducing polynomials modulo another, computing remainders. |
| Factor theorem | $x-x_0\mid P(x)\iff P(x_0)=0$. | Finding linear factors from roots; checking whether $x_0$ is a root. |
| Fundamental theorem of algebra | Every nonconstant $P\in\mathbb C[x]$ has a root; degree $n$ splits into $n$ linear factors. | Counting roots over $\mathbb C$; full factorization. |
| Rational root theorem | A reduced root $a/b$ of $c_nx^n+\cdots+c_0\in\mathbb Z[x]$ has $a\mid c_0$ and $b\mid c_n$. | Listing all possible rational roots to test by substitution. |
| Bézout identity | $\gcd(N,M)=sN+tM$ for some $s,t$; computed via EEA. | Expressing the gcd as a combination; finding inverses modulo a polynomial. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Synthetic/linear division by $x-x_0$. | Divide $x^3-2x+1$ by $x-1$: root $1$ since $1-2+1=0$; quotient $x^2+x-1$, remainder $0$. |
| Reduce using $x^2\equiv-x-1$. | Modulo $x^2+x+1$: $x^3\equiv1$, so $x^4+x+1\equiv x+x+1=2x+1$. |
| Rational root candidates. | For $3x^3-5x+2$: numerators $\mid2$ ($\pm1,\pm2$), denominators $\mid3$ ($1,3$): $\pm1,\pm2,\pm\frac13,\pm\frac23$. |
| GCD via Euclid. | Repeated division: $\gcd(x^2-1,x-1)=x-1$ since $x^2-1=(x+1)(x-1)+0$. |
| Splitting over $\mathbb C$. | Degree $n$ polynomial $P=a_n\prod_{i=1}^n(x-r_i)$ counts $n$ roots with multiplicity. |

## Quick self-check

**Q1.** Is $x-2$ a factor of $P(x)=x^3-8$?

**Answer.** $P(2)=8-8=0$, so yes by the factor theorem; $x^3-8=(x-2)(x^2+2x+4)$.

**Q2.** Divide $x^4+x+1$ by $x^2+x+1$ over $\mathbb Q$.

**Answer.** Remainder $2x+1$: $x^4+x+1=(x^2-x)(x^2+x+1)+(2x+1)$.

**Q3.** List rational root candidates of $2x^3-3x+1$.

**Answer.** Numerators $\mid1$ ($\pm1$), denominators $\mid2$ ($1,2$): $\pm1,\pm\frac12$.

**Q4.** What is $\deg(P\cdot Q)$ if $\deg P=3$, $\deg Q=4$?

**Answer.** $\deg(PQ)=\deg P+\deg Q=7$.

**Q5.** Over $\mathbb C$, how many linear factors does a degree-5 polynomial have?

**Answer.** 5 linear factors (counting multiplicity), by the fundamental theorem of algebra.
