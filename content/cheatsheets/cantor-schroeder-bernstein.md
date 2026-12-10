# Cantor–Schröder–Bernstein cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Injection | en injektion | One-to-one function: $f(x)=f(y)\Rightarrow x=y$. |
| Surjection | en surjektion | Onto function: every codomain element is hit. |
| Bijection | en bijektion | Both injective and surjective; one-to-one correspondence. |
| Cardinality comparison | størrelses-relation | $\lvert A\rvert \le \lvert B\rvert \iff$ there exists injection $A\to B$. |
| Layer / set-theoretic construction | lags-konstruktion | $A_0=A\setminus g(B)$, $A_{n+1}=g(f(A_n))$, $C=\bigcup_{n\ge0}A_n$. |
| Alternating graph | skiftende graf | Tagged $A$-vertices and $B$-vertices; arrows $a\to f(a)$, $b\to g(b)$. |
| Component types | komponent-typer | Cycle, doubly infinite path, $A$-starting ray, $B$-starting ray. |
| Image of $f$ | billedet af $f$ | $f(A) \subseteq B$; endpoints of $f$-arrows. |
| $B$-starting ray | $B$-startende stråle | Component beginning with a $B$-vertex having no incoming $f$-arrow. |
| Countable | tællelig | Finite or in bijection with $\mathbb N$; equivalently $\lvert A\rvert\le\aleph_0$. |
| Countably infinite | regneligt uendelig | $\lvert A\rvert = \lvert\mathbb N\rvert = \aleph_0$. |
| Uncountable | omtællelig | Not countable; e.g. $\mathbb R$ and $P(\mathbb N)$. |
| Continuum | kontinuum | $\mathfrak c = \lvert\mathbb R\rvert = 2^{\aleph_0}$. |
| Cantor's theorem | Cantors sætning | No surjection $A\to P(A)$ exists; $\lvert P(A)\rvert > \lvert A\rvert$ for every set $A$. |
| Equinumerous | equipotente | $\lvert A\rvert = \lvert B\rvert$ exactly when a bijection $A\to B$ exists. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| CSB theorem | Injections $f:A\to B$ and $g:B\to A$ $\Rightarrow$ bijection $h:A\to B$ | Prove equal cardinality without constructing explicit bijection. |
| Finite sets | $\lvert A\rvert\le\lvert B\rvert\land\lvert B\rvert\le\lvert A\rvert \Rightarrow \lvert A\rvert=\lvert B\rvert$ | Trivial for finite; theorem extends to infinite. |
| Set-theoretic bijection | $h(a)=f(a)$ for $a\in C$; $h(a)=g^{-1}(a)$ for $a\notin C$ | Explicit construction from $f,g$. |
| Graph bijection rule | Use $f$ on cycles, doubly infinite paths, $A$-rays; use $g^{-1}$ on $B$-rays | Visual construction on alternating graph. |
| Layer definition | $A_0=A\setminus g(B)$, $A_{n+1}=g(f(A_n))$, $C=\bigcup_{n\ge0}A_n$ | Build the "core" set where $f$ is used. |
| $B$-ray identification | $B\setminus f(A) = \{b\in B: b\text{ has no incoming }f\text{-arrow}\}$ | Exactly the components needing shifted matching. |
| Cantor's theorem | No surjection $A\to P(A)$; the diagonal set $D=\{a:a\notin f(a)\}$ misses the image | Strict increase $\lvert A\rvert < \lvert P(A)\rvert$ for every set $A$. |
| Countability of $\mathbb Z$ | $\lvert\mathbb Z\rvert = \aleph_0$ | Injections both ways ($n\mapsto 2n$ and the fold map), then CSB. |
| Countability of $\mathbb Q$ | $\lvert\mathbb Q\rvert = \aleph_0$ | $\frac pq\mapsto(p,q)\in\mathbb Z\times\mathbb N$ is injective; $\mathbb N^2$ is countable via pairing. |
| Cantor pairing | $\pi(a,b) = \frac{(a+b)(a+b+1)}2 + b$ is a bijection $\mathbb N^2\to\mathbb N$ | Finite tuples of natural numbers are countable. |
| Countable union | A countable union of countable sets is countable | $\left\lvert\bigcup_n A_n\right\rvert\le\aleph_0$ when each $A_n$ is countable. |
| Cardinal arithmetic | $\lvert A\times B\rvert = \lvert A\rvert\cdot\lvert B\rvert$; $\lvert A\sqcup B\rvert = \lvert A\rvert+\lvert B\rvert$ | Product and disjoint union of cardinals. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $\lvert A\rvert\le\lvert B\rvert \iff \exists\text{ injection }f:A\to B$ | Translate cardinality to function existence. |
| $f:A\to B,\ g:B\to A$ injective $\implies \exists$ bijection $h:A\to B$ | Apply CSB theorem. |
| $A_0=A\setminus g(B),\ A_{n+1}=g(f(A_n)),\ C=\bigcup_{n\ge0}A_n$ | Construct CSB layers. |
| $h(a)=\begin{cases}f(a),&a\in C\\g^{-1}(a),&a\notin C\end{cases}$ | Define the explicit bijection. |
| Graph: use $f$ on cycles, double-infinite paths, $A$-rays | Matching rule for non-$B$-ray components. |
| Graph: use $g^{-1}$ on $B$-rays | Shifted matching covers first $B$-vertex. |
| $B\setminus f(A)=\{b\in B:b\text{ has no incoming }f\text{-arrow}\}$ | Identify $B$-rays in graph proof. |
| $\lvert A\rvert<\lvert P(A)\rvert = 2^{\lvert A\rvert}$ | Cantor: the power set is strictly larger. |
| $\pi(a,b) = \frac{(a+b)(a+b+1)}2 + b$ | Cantor pairing function $\mathbb N^2\to\mathbb N$. |
| $D = \{a\in A : a\notin f(a)\}$ | Diagonal set; $D\notin\operatorname{im}(f)$ for any $f:A\to P(A)$. |
| $\lvert\mathbb Q\rvert = \lvert\mathbb Z\rvert = \lvert\mathbb N\rvert = \aleph_0$ | The standard countable infinite sets. |
| $\lvert\mathbb R\rvert = \mathfrak c = 2^{\aleph_0} > \aleph_0$ | The continuum is uncountable. |

## Identities & manipulation techniques

- **Set-theoretic construction recipe**:
  1. Given injections $f:A\to B$, $g:B\to A$.
  2. Compute $A_0 = A \setminus g(B)$ (elements of $A$ not hit by $g$).
  3. Iterate: $A_{n+1} = g(f(A_n))$.
  4. Let $C = \bigcup_{n\ge0} A_n$.
  5. Define $h(a) = f(a)$ if $a\in C$, else $h(a) = g^{-1}(a)$.
  6. Verify $h$ is bijection: well-defined, injective, surjective.
- **Graph proof recipe**:
  1. Draw disjoint copies of $A$ and $B$ (tag them to avoid overlap confusion).
  2. Draw $a \xrightarrow{f} f(a)$ for all $a\in A$; $b \xrightarrow{g} g(b)$ for all $b\in B$.
  3. Each vertex has exactly 1 outgoing arrow; at most 1 incoming.
  4. Components are: cycles, doubly infinite paths, $A$-starting rays, $B$-starting rays.
  5. On $B$-rays (starting with $b_0$ having no $f$-arrow): use $h(a_1)=b_0$, $h(a_2)=b_1,\dots$ i.e., $h(a)=g^{-1}(a)$.
  6. On all other components: use $h(a)=f(a)$.
- **Finding injections**: To prove $\lvert A\rvert=\lvert B\rvert$, find ANY injection $f:A\to B$ and $g:B\to A$. They need not be bijections. Common tricks:
  - For intervals: $(0,1)\to(0,1]$ use $f(x)=x$ (misses 1); $(0,1]\to(0,1)$ use $g(x)=x/2$.
  - For $\mathbb N$ and $\mathbb Z$: $f(n)=2n$, $g(z)=2\lvert z\rvert + [z<0]$.
  - For $\mathbb R$ and $(0,1)$: $f(x)=\arctan(x)/\pi+1/2$, $g(y)=y$.
- **Verification checklist for $h$**:
  - Well-defined into $B$: $a\in C \Rightarrow f(a)\in B$; $a\notin C \Rightarrow a\in g(B) \Rightarrow g^{-1}(a)$ exists.
  - Injective: $f$ on $C$, $g^{-1}$ on complement; images disjoint because $f(C)\subseteq f(A)$ and $g^{-1}(A\setminus C)\subseteq B\setminus f(A)$.
  - Surjective: $f(C) \cup g^{-1}(A\setminus C) = f(A) \cup (B\setminus f(A)) = B$.
- **Calculator**: `cantor_schroeder_bernstein_bijection(A, B, f, g)` returns a bijection $h:A\to B$ from injections $f,g$.
- **Proving countability**: Find an injection $A\to\mathbb N$ (gives $\lvert A\rvert\le\aleph_0$) and an injection $\mathbb N\to A$, then CSB gives $\lvert A\rvert=\aleph_0$. Example: $\mathbb Z$ via $f(n)=2n$ for $n\ge0$, $f(n)=2|n|-1$ for $n<0$, a bijection $\mathbb Z\to\mathbb N$.
- **$\mathbb Q$ is countable**: Map a reduced fraction $p/q$ ($q>0$) injectively to $(p,q)\in\mathbb Z\times\mathbb N$; then $\mathbb Z\times\mathbb N$ is countable by iterating the pairing function.
- **Cantor's theorem**: For any $f:A\to P(A)$, the diagonal set $D=\{a:a\notin f(a)\}$ cannot lie in the image of $f$ ($a\in D \iff a\notin f(a)$ contradicts either way).
- **Intervals via CSB**: $(0,1)\cong(0,1]$: use $f(x)=x$ (misses 1) and $g(x)=x/2$; the first layer is $A_0 = (0,1)\setminus(0,1/2] = (1/2,1)$.
- **Pairing function**: $\pi(0,0)=0,\ \pi(1,0)=1,\ \pi(0,1)=2,\ \pi(2,0)=3,\dots$ enumerates $\mathbb N^2$ diagonal by diagonal.

## Common exam traps

- Proving only $\lvert A\rvert\le\lvert B\rvert$ and $\lvert B\rvert\le\lvert A\rvert$ then assuming bijection without invoking theorem.
- Treating an injection as a bijection. It may omit elements of its codomain.
- Swapping $f$ and $g$ in layer construction. First layer is $A\setminus g(B)$; next is $g(f(A_n))$.
- Writing $g^{-1}(a)$ without checking $a\in g(B)$. For $a\notin C$, $a\notin A_0$ guarantees $a\in g(B)$.
- Reversing the two cases of $h$: use $f$ on $C$ and $g^{-1}$ outside $C$.
- Forgetting graph proof needs tagged copies of $A$ and $B$ when sets overlap.
- Believing alternating graph can have only cycles. Infinite components can be doubly infinite paths or rays.
- Applying $f$ to every $A$-vertex in graph proof. Misses first $B$-vertex of $B$-rays.
- Applying $g^{-1}$ on component with no $B$-predecessor; no value to use.
- Confusing $f(A)$ with $g(B)$. $f(A)$ identifies $f$-arrow endpoints; $g(B)$ defines first layer.
- Assuming finite-cardinality subtraction works for infinite sets. Layered proof is what makes theorem general.
- Calling $f(x)=x$ a bijection from $(0,1)$ to $(0,1]$; it is only an injection (misses 1).
- Stopping after constructing candidate $h$ without verifying it is injective and surjective.
- One injection $A\to B$ alone gives $\lvert A\rvert\le\lvert B\rvert$, not equality; you need both directions (then CSB) or an explicit bijection.
- Cantor's theorem is strict: $\lvert P(A)\rvert>\lvert A\rvert$, so no bijection $A\leftrightarrow P(A)$ ever exists.
- The diagonal set $D$ depends on $f$; a different $f$ gives a different $D$.
- Countable $\ne$ finite: $\mathbb N$ is countable but infinite.
- $\mathbb Q$ is countable despite being dense; $\mathbb R$ is not.

## Quick self-check

1. **Graph component**: $A=\{1,2\}$, $B=\{3,4\}$, $f(1)=3,f(2)=4$, $g(3)=2,g(4)=1$. Component type?  
   Answer: Cycle $1\xrightarrow{f}3\xrightarrow{g}2\xrightarrow{f}4\xrightarrow{g}1$. Use $f$ throughout: $h(1)=3,h(2)=4$.

2. **Set-theoretic layers**: $(0,1)\to(0,1]$ with $f(x)=x$, $g(x)=x/2$. Compute $A_0$.  
   Answer: $A_0 = (0,1)\setminus(0,1/2] = (1/2,1)$.

3. **Find injections**: $\mathbb N$ and $\mathbb Z$.  
   Answer: $f(n)=2n$ ($\mathbb N\to\mathbb Z$ even nonnegatives); $g(z)=2\lvert z\rvert + [z<0]$ ($\mathbb Z\to\mathbb N$).

4. **True/False**: $h(a)=f(a)$ for $a\notin C$, $g^{-1}(a)$ for $a\in C$.  
   Answer: False. Reverse: $f$ on $C$, $g^{-1}$ on complement.

5. **Calculator**: Run `cantor_schroeder_bernstein_bijection({1,2,3},{4,5,6}, {1:4,2:5,3:6}, {4:2,5:3,6:1})`.  
   Answer: Returns a bijection, e.g., `{1:4, 2:5, 3:6}` or `{1:6, 2:4, 3:5}` depending on construction.

6. **Countability of $\mathbb Z$**: Show $\lvert\mathbb Z\rvert=\aleph_0$.  
   Answer: Injections both ways ($f(n)=2n$ for $n\ge0$, $f(n)=2|n|-1$ for $n<0$ is a bijection $\mathbb Z\to\mathbb N$; plus inclusion $\mathbb N\to\mathbb Z$), so CSB gives $\lvert\mathbb Z\rvert=\aleph_0$.

7. **Cantor's theorem**: Why is there no surjection $f:\mathbb N\to P(\mathbb N)$?  
   Answer: The diagonal set $D=\{n:n\notin f(n)\}$ is not $f(m)$ for any $m$ ($m\in D \iff m\notin f(m)=D$, contradiction).

8. **Pairing**: Compute $\pi(2,3)$.  
   Answer: $\pi(2,3) = \frac{5\cdot6}{2}+3 = 18$.

9. **Intervals**: $\lvert(0,1)\rvert=\lvert(0,1]\rvert$.  
   Answer: Injections $f(x)=x$ and $g(x)=x/2$; CSB yields a bijection.

10. **True/False**: $\lvert P(\mathbb N)\rvert = \lvert\mathbb R\rvert$.  
    Answer: True — both equal $2^{\aleph_0}=\mathfrak c$.

## Related

- Topic guide: `/topics/cantor-schroeder-bernstein/`
- Topic: `/topics/functions/` (injections, bijections)
- Topic: `/topics/sets/` (cardinality)
- Exam index: `/exams/`
- Calculator: `/calculators/`
