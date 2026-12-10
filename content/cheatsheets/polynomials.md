# Polynomials cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Polynomial | et polynomium | $P(x)=a_nx^n+\cdots+a_1x+a_0$, $a_n\ne0$, coefficients in a field. |
| Degree | grad | $\deg P = n$ for $P\ne0$; $\deg 0 = -1$ (course convention). |
| Leading coefficient | ledende koefficient | $a_n$ (coefficient of highest degree term). |
| Monic | monisk | Leading coefficient is $1$. |
| Root / zero | en rod / nul | $x_0$ with $P(x_0)=0$. |
| Multiplicity | multiplicitet | Largest $m$ with $(x-x_0)^m \mid P(x)$. |
| Polynomial division | polynomisk division | $N = QM + R$ with $\deg R < \deg M$; unique $Q,R$. |
| Factor theorem | faktorsætningen | $x-x_0 \mid P(x) \iff P(x_0)=0$. |
| Remainder theorem | rest-sætningen | Remainder of $P(x)$ divided by $x-x_0$ is $P(x_0)$. |
| Polynomial gcd | største fælles divisor | $D\mid N$, $D\mid M$, maximal degree; unique up to scalar multiple. Monic gcd is standard. |
| Bézout identity | Bézout-identiteten | $D = sN + tM$ for some polynomials $s,t$. |
| Extended Euclidean algorithm (EEA) | udvidede Euclid-algoritme | Computes gcd and Bézout coefficients $s_i,t_i$ with $r_i = s_iN + t_iM$. |
| Rational root theorem | rationel-rod-sætningen | Reduced $a/b$ root of integer polynomial $\Rightarrow a\mid c_0$, $b\mid c_n$. |
| Polynomial modulo $M$ | polynomium modulo $M$ | Remainder class $[P]_M$ under division by $M$; arithmetic mod $M$. |
| Polynomial inverse modulo $M$ | polynomisk invers modulo $M$ | $Q$ with $PQ\equiv1\pmod M$; exists iff $\gcd(P,M)=1$. |
| Resultant | resultant | Determinant of Sylvester matrix; zero iff $N,M$ have a common root. |
| Polynomial composition | sammensætning | $(P\circ Q)(x)=P(Q(x))$; degree multiplies: $\deg(P\circ Q)=\deg P\cdot\deg Q$. |
| Formal derivative | formel afledt | $P'(x)=na_nx^{n-1}+\cdots+a_1$; used for multiple-root detection. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Division algorithm | $\forall N,M\ne0\ \exists! Q,R:\ N=QM+R,\ \deg R<\deg M$ | Divide polynomials; find quotient/remainder. |
| Factor theorem | $x-x_0\mid P(x) \iff P(x_0)=0$ | Test roots; factor polynomials. |
| Remainder theorem | $P(x) = Q(x)(x-x_0) + P(x_0)$ | Quick remainder evaluation. |
| Polynomial EEA | Works like integer EEA; remainders decrease in degree | Find gcd and Bézout coefficients. |
| Bézout identity | $\gcd(N,M) = sN + tM$ | Prove gcd is linear combination; find inverses. |
| Common root criterion | $N,M$ have common root $\iff \gcd(N,M)$ has a root $\iff \gcd$ nonconstant | Check common roots without factoring. |
| Rational root theorem | $a/b$ reduced root of $c_nx^n+\cdots+c_0 \in\mathbb Z[x] \Rightarrow a\mid c_0,\ b\mid c_n$ | List candidate rational roots. |
| Field gcd uniqueness | Over a field, gcds unique up to nonzero constant; monic normalizes | Compare gcds from different computations. |
| Degree of product | $\deg(PQ) = \deg P + \deg Q$ for nonzero $P,Q$ | Compute degree without expanding. |
| Fundamental Theorem of Algebra | Every nonconstant complex polynomial has a complex root; degree $n$ has $n$ roots counted with multiplicity. | Guarantees roots over $\mathbb C$. |
| Multiple root criterion | $x_0$ is a multiple root of $P$ iff $P(x_0)=0$ and $P'(x_0)=0$. | Detect repeated roots via derivative. |
| Root-factor correspondence | $P$ degree $n$ over $\mathbb C$ factors as $a_n\prod_{i=1}^n(x-r_i)$ counting multiplicity. | Write polynomial from its roots. |
| Vieta's formulas | Sum of roots $=-a_{n-1}/a_n$; product $=(-1)^n a_0/a_n$. | Relate roots to coefficients. |
| Polynomial modulo field | $\mathbb F[x]/(M)$ is a field iff $M$ irreducible over $\mathbb F$. | Construct finite field extensions. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $P(x)=a_nx^n+\cdots+a_0,\ \deg P=n$ | Identify degree and coefficients. |
| $[x^k]P(x)$ | Read one coefficient without full expansion. |
| $N=QM+R,\ \deg R<\deg M$ | Polynomial division; $Q,R$ unique. |
| $x-x_0\mid P(x) \iff P(x_0)=0$ | Root $\iff$ linear factor. |
| $\deg(PQ)=\deg P+\deg Q$ for nonzero | Degree of product. |
| $D\mid N\land D\mid M$ | Check candidate gcd divisibility. |
| $(r_0,s_0,t_0)=(N,1,0),\ (r_1,s_1,t_1)=(M,0,1)$ | Initialize polynomial EEA table. |
| $r_i = r_{i-2} - q_i r_{i-1}$ | Next remainder ($q_i$ quotient from division). |
| $s_i = s_{i-2} - q_i s_{i-1},\ t_i = t_{i-2} - q_i t_{i-1}$ | Update Bézout coefficients. |
| $r_i = s_i N + t_i M$ for all rows | Invariant; proves final Bézout identity. |
| $D=r_{n-1}=s_{n-1}N+t_{n-1}M$ | Read last nonzero remainder and coefficients. |
| $D(x_0)=0 \iff N(x_0)=M(x_0)=0$ | Common root test via gcd. |
| $a/b$ reduced root $\Rightarrow a\mid c_0,\ b\mid c_n$ | Rational root candidates. |
| Integer EEA: $r_i=r_{i-2}-q_i r_{i-1}$ with $q_i\in\mathbb Z$ | Compare structure with polynomial EEA. |
| $(P\circ Q)(x)=P(Q(x))$ | Polynomial composition; $\deg(P\circ Q)=\deg P\cdot\deg Q$. |
| $P'(x)=na_nx^{n-1}+\cdots+a_1$ | Formal derivative; multiple root iff $P(x_0)=P'(x_0)=0$. |
| Sum of roots $=-a_{n-1}/a_n$ | Vieta: roots relate to coefficients. |
| Product of roots $=(-1)^n a_0/a_n$ | Vieta: product of roots. |
| Multiple root: $\gcd(P,P')$ nonconstant | $P$ has a repeated root iff $\gcd(P,P')$ has degree $\ge1$. |

## Identities & manipulation techniques

- **Polynomial division recipe**:
  1. Divide leading term of $N$ by leading term of $M$ to get quotient term.
  2. Multiply $M$ by that term, subtract from $N$.
  3. Repeat until degree of remainder $<$ degree of $M$.
  4. Result: $N = QM + R$.
- **EEA table structure** (identical to integer EEA):
  - Columns: $q_i$ (quotient), $r_i$ (remainder), $s_i$, $t_i$.
  - Start: $(r_0,s_0,t_0)=(N,1,0)$, $(r_1,s_1,t_1)=(M,0,1)$.
  - For $i\ge2$: divide $r_{i-2}$ by $r_{i-1}$ to get $q_i$ and $r_i$.
  - Update: $(r_i,s_i,t_i) = (r_{i-2},s_{i-2},t_{i-2}) - q_i(r_{i-1},s_{i-1},t_{i-1})$.
  - Last nonzero $r_i$ is gcd; its $s_i,t_i$ are Bézout coefficients.
- **Monic normalization**: Last nonzero remainder $D$ may not be monic. Monic gcd = $D/\text{LC}(D)$; scale $s,t$ by $1/\text{LC}(D)$.
- **Constant gcd $\neq$ common root**: If gcd is nonzero constant (e.g., $3$ or $1$), polynomials have NO common roots. Only nonconstant gcd detects common roots.
- **Polynomial inverse modulo $M$**: If $\gcd(N,M)=1$, EEA gives $sN+tM=1 \Rightarrow sN\equiv1\pmod M$. So $N^{-1}\equiv s\pmod M$.
- **Rational root candidates**: For $2x^2+x-1$, $c_0=-1$, $c_2=2$. $a\mid-1$, $b\mid2 \Rightarrow \pm1,\pm1/2$.
- **Difference from integer EEA**:
  - Integer: remainders decrease numerically; gcd positive.
  - Polynomial: remainders decrease in degree; gcd monic; coefficients in field.
- **Calculator**: `polynomial_extended_gcd(x**3+x+1, x**2+x+1)` returns $g=1$, $s=-x/3+1/3$, $t=x^2/3-2x/3+2/3$ (monic gcd). `polynomial_gcd(N, M)` returns monic gcd.
- **Multiple-root detection**: Compute $g=\gcd(P,P')$. If $\deg g\ge1$, $P$ has a repeated root; the roots of $g$ are precisely the multiple roots of $P$.
- **Squarefree part**: $P/\gcd(P,P')$ removes all repeated factors, leaving a squarefree polynomial with the same distinct roots.
- **Composition degree**: $\deg(P\circ Q)=\deg(P)\cdot\deg(Q)$; useful when checking whether a composed polynomial can match a target degree.
- **Root reconstruction**: Given roots $r_1,\dots,r_n$ and leading coefficient $a_n$, rebuild $P(x)=a_n\prod_{i=1}^n(x-r_i)$.
- **Modular inverse of polynomial**: If $\gcd(P,M)=1$, polynomial EEA gives $sP+tM=1$, so $P^{-1}\equiv s\pmod M$.
- **Rational root narrowing**: Test candidates $a/b$ where $a\mid c_0$, $b\mid c_n$; only reduced fractions, include both signs.

## Common exam traps

- Giving degree of zero polynomial as $0$. Course convention: $\deg 0 = -1$.
- Stopping division when remainder "looks small" instead of checking $\deg R < \deg M$.
- Using $x+x_0$ instead of $x-x_0$ in factor theorem.
- Reading gcd from zero row. Gcd is the **last nonzero** remainder.
- Reporting $3$ as monic gcd in $x^3+x+1$, $x^2+x+1$ example. Literal table gcd is $3$; monic is $1$.
- Forgetting gcds over a field are unique only up to nonzero constant.
- Using quotient where remainder belongs, or indexing $q_i$ one step too early.
- Updating only remainders and forgetting corresponding $s_i,t_i$ updates.
- Losing track of which polynomial is $N$ and which is $M$ in Bézout identity.
- Believing constant gcd means common root. Constant gcd has no root; nonconstant gcd does.
- Reversing rational root theorem: numerator divides **constant** term, denominator divides **leading** coefficient.
- Listing non-reduced fractions as separate candidates or omitting negative candidates.
- Treating polynomial EEA as if integer remainders must decrease numerically. Polynomial remainders decrease by degree.
- Applying field gcd rules without checking coefficient domain; this course works over $\mathbb R$, $\mathbb C$, $\mathbb Q$.
- Believing constant gcd means common root. Constant gcd has no root; nonconstant gcd does.
- Forgetting gcds over a field are unique only up to nonzero constant; monic normalizes.
- Using $x+x_0$ instead of $x-x_0$ in factor theorem.
- Reading gcd from zero row. Gcd is the **last nonzero** remainder.
- Reporting $3$ as monic gcd when literal table gcd is $3$; monic is $1$.
- Stopping division when remainder "looks small" instead of checking $\deg R<\deg M$.
- Reversing rational root theorem: numerator divides **constant** term, denominator divides **leading** coefficient.
- Listing non-reduced fractions as separate candidates or omitting negative candidates.
- Treating polynomial EEA remainders as if they must decrease numerically — they decrease by degree.

## Quick self-check

1. **Divide** $x^3+x+1$ by $x^2+x+1$.  
   Answer: Quotient $x-1$, remainder $x+2$. (Check: $(x-1)(x^2+x+1)+x+2 = x^3-1+x+2 = x^3+x+1$.)

2. **EEA** for $N=x^3+x+1$, $M=x^2+x+1$. Find monic gcd and Bézout.  
   Answer: Table gives last nonzero $r_3=3$. Monic gcd = $1$. Bézout: $1 = \frac{1-x}{3}N + \frac{x^2-2x+2}{3}M$.

3. **Common roots?** $\gcd(x^3+x+1,\ x^2+x+1)$.  
   Answer: Monic gcd = $1$ (constant) $\Rightarrow$ no common roots.

4. **Rational roots** of $2x^2+x-1$.  
   Answer: Candidates $\pm1,\pm1/2$. Roots: $-1$ and $1/2$. Factors: $(2x-1)(x+1)$.

5. **Calculator**: `polynomial_extended_gcd(x**3+x+1, x**2+x+1)` returns monic gcd $1$ and coefficients.

6. **Multiple root?** $P(x)=x^3-3x+2$.  
   Answer: $P(1)=0$, $P'(x)=3x^2-3$, $P'(1)=0$ $\Rightarrow$ $1$ is a multiple root. Indeed $P=(x-1)^2(x+2)$.

7. **Squarefree part**: $P=x^3-3x+2=(x-1)^2(x+2)$. Squarefree part?  
   Answer: $P/\gcd(P,P') = (x-1)(x+2)=x^2+x-2$.

8. **Degree of composition**: $P$ degree 3, $Q$ degree 2. Degree of $P\circ Q$?  
   Answer: $3\cdot2=6$.

9. **Vieta**: Roots of $x^2-5x+6$ sum and product?  
   Answer: Sum $=5$, product $=6$ (roots 2,3).

10. **Rational roots** of $3x^2-7x+2$.  
    Answer: $a\mid2$ ($\pm1,\pm2$), $b\mid3$ ($\pm1,\pm3$); candidates $\pm1,\pm2,\pm1/3,\pm2/3$. Roots: $2,\ 1/3$.

## Related

- Topic guide: `/topics/polynomials/`
- Guide: `/guides/euclidean-algorithm/` (integer and polynomial EEA parallels)
- Topic: `/topics/number-theory/` (integer EEA)
- Topic: `/topics/congruences/` (polynomial modular arithmetic)
- Exam index: `/exams/`
- Calculator: `/calculators/`
