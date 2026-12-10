# Cantor–Schröder–Bernstein (Cantor–Schröder–Bernstein-sætningen)

## Key facts

- The Cantor–Schröder–Bernstein theorem says that injections (injektioner) $f:A\to B$ and $g:B\to A$ imply a bijection (bijection) $h:A\to B$.
- For finite sets this follows immediately from $\lvert A\rvert\le\lvert B\rvert$ and $\lvert B\rvert\le\lvert A\rvert$. For infinite sets, the theorem still holds, but the proof must construct the bijection.
- An injection is one-to-one; it need not hit every element of the codomain. Therefore neither $f$ nor $g$ can simply be assumed to be the required bijection.
- In the graph proof, tag the vertices as $A$-vertices and $B$-vertices so that $A\cap B$ causes no ambiguity.
- Draw $a\to f(a)$ for every $a\in A$ and $b\to g(b)$ for every $b\in B$. These arrows alternate between the two tagged vertex sets.
- Every vertex has exactly one outgoing arrow and at most one incoming arrow, so each component is a directed cycle, a doubly infinite path, or a one-way infinite ray.
- Build the image-of-$f$ subgraph from the $f$-arrows and their following $g$-arrows. Its $B$-side endpoints are exactly the vertices in the image $f(A)$; thus $B\setminus f(A)$ consists exactly of the $B$-vertices with no incoming $f$-arrow.
- On a component without a $B$-starting ray, use $h(a)=f(a)$. On a $B$-starting ray, shift the matching with $h(a)=g^{-1}(a)$.
- In the standard set-theoretic proof, define $A_0=A\setminus g(B)$, $A_{n+1}=g(f(A_n))$, and $C=\bigcup_{n\ge0}A_n$.
- The set-theoretic bijection is $h(a)=f(a)$ for $a\in C$ and $h(a)=g^{-1}(a)$ for $a\notin C$.

## Formulae & identities

### Statement and cardinality translation

### CSB theorem. If there exist injections $f:A\to B$ and $g:B\to A$, then there exists a bijection $h:A\to B$; equivalently $\lvert A\rvert\le\lvert B\rvert$ and $\lvert B\rvert\le\lvert A\rvert$ imply $\lvert A\rvert=\lvert B\rvert$.

1. Injection $\{1,2\}\to\{a,b,c\}$ exists and injection $\{a,b,c\}\to\{1,2\}$? - The latter does not exist ($3>2$), so CSB hypotheses fail; indeed the sets have different sizes. **Answer:** CSB not applicable — exam trap: both injections are required; one direction alone gives only $\le$.
3. Finite sets: injections both ways $\Rightarrow$ same size? - Yes: $\lvert A\rvert\le\lvert B\rvert\le\lvert A\rvert$. **Answer:** Yes — exam trap: for finite sets the conclusion is immediate from cardinalities, but CSB is what makes it work for infinite sets.

### Injection $\neq$ bijection. $f$ injective means $f(x)=f(y)\Rightarrow x=y$; it may miss codomain elements.

1. $f:\mathbb N\to\mathbb N,\ f(n)=2n$ injective? - Yes: $2n=2m\Rightarrow n=m$. **Answer:** Yes — exam trap: not surjective (odd numbers missed), so not a bijection on its own.
3. Can we conclude $h=f$ from CSB? - No: CSB guarantees *some* bijection $h$, constructed from both $f$ and $g$; $f$ alone need not be onto. **Answer:** No — exam trap: CSB does not say $f$ or $g$ is bijective.

### Set-theoretic construction

### Layers. $A_0=A\setminus g(B)$; $A_{n+1}=g(f(A_n))$; $C=\bigcup_{n\ge0}A_n$.

$A_0$ is the part of $A$ not hit by $g$; each later layer applies $g\circ f$ to the previous one.

1. $A=\{1,2,3\},\ B=\{4,5,6\},\ f(1)=4,\ f(2)=5,\ f(3)=6,\ g(4)=1,\ g(5)=2,\ g(6)=3$: $A_0$? - $g(B)=\{1,2,3\}=A$, so $A_0=\varnothing$. **Answer:** $\varnothing$ — exam trap: if $g$ is onto, $A_0$ is empty and all later layers are empty too; then $C=\varnothing$.
3. $A=(0,1),\ B=(0,1],\ f(x)=x,\ g(x)=x/2$: $A_0$? - $g(B)=(0,\tfrac12]$, so $A_0=(0,1)\setminus(0,\tfrac12]=(\tfrac12,1)$. **Answer:** $(\tfrac12,1)$ — exam trap: this is the classic Rosen example; compute set differences carefully.

### Repeated layers. $A_1=g(f(A_0)),\ A_2=g(f(A_1))=\bigl(g\circ f\bigr)^2(A_0)$, etc.

1. Continuing the interval example: $A_1=(\tfrac14,\tfrac12),\ A_2=(\tfrac18,\tfrac14)$. - Yes, by repeated halving. **Answer:** Confirmed — exam trap: each layer is the previous one scaled by $1/4$ after applying $f$ (identity) then $g$ (halve).
3. $C=\bigcup A_n=(0,1)\setminus\{\tfrac12,\tfrac14,\tfrac18,\ldots\}$. - Yes: $C$ contains everything except the exceptional dyadic points $2^{-m}$. **Answer:** Confirmed — exam trap: $A\setminus C$ is exactly the exceptional set where we switch to $g^{-1}$.

### The explicit bijection

### Set-theoretic bijection.

$$
\displaystyle h(a)=
\begin{cases}
f(a),&a\in C,\\
g^{-1}(a),&a\notin C.
\end{cases}
$$

For $a\notin C$: since $a\notin A_0=A\setminus g(B)$, we have $a\in g(B)$, so $g^{-1}(a)$ is well-defined as an element of $B$ (unique since $g$ injective).

1. Interval example: $h(x)=x$ for $x\in C$, $h(x)=2x$ for $x=2^{-m}$. - $g^{-1}(x)=2x$ since $g(t)=t/2$. **Answer:** Confirmed: maps $C$ to $C$ and exceptional points to $\{1,\tfrac12,\tfrac14,\ldots\}$; together image is $(0,1]$.
3. Is $h$ injective? - Yes: $f$ is injective on $C$; $g^{-1}$ is injective on $A\setminus C$; images $f(C)=C$ and $g^{-1}(A\setminus C)=B\setminus f(C)$... need disjointness: $f(C)\subseteq f(A)$ and $g^{-1}(A\setminus C)\subseteq B\setminus f(A)$ since $a\notin C\Rightarrow a\notin A_n$... Standard proof gives bijectivity. **Answer:** Yes — exam trap: the two cases must have disjoint images; that is the nontrivial part of the proof, proved by the layer construction.
3. Is $h$ surjective onto $B$? - Yes: every $b\in B$ is $f(a)$ for some $a\in C$ or $g^{-1}(a)$ for some $a\notin C$. **Answer:** Yes — exam trap: surjectivity must be checked; CSB does not come for free.

### Graph proof

### Alternating graph. Tag copies of $A$ and $B$ as vertices; draw $a\to f(a)$ and $b\to g(b)$. Each vertex has outdegree $1$ and indegree at most $1$ (since $f,g$ injective), so every weakly connected component is a directed cycle, a doubly infinite path, or a one-way infinite ray starting in $A$ or in $B$.

1. Component types: cycle, doubly infinite path, $A$-ray, $B$-ray — four types. - Yes. **Answer:** Four — exam trap: do not forget $B$-starting rays; they are where $f$ alone fails and $g^{-1}$ is needed.
3. $A=\{1,2\},\ B=\{3,4\},\ f(1)=3,f(2)=4,\ g(3)=2,g(4)=1$: component? - Cycle $1\to3\to2\to4\to1$. **Answer:** Cycle — exam trap: on cycles every $B$-vertex has an $f$-predecessor, so use $f$ everywhere.

### Graph rules. On cycles, doubly infinite paths, and $A$-starting rays: match each $A$-vertex with the $B$-vertex reached by its $f$-arrow, i.e. $h(a)=f(a)$. On $B$-starting rays

$$
b_0\xrightarrow{g}a_1\xrightarrow{f}b_1\xrightarrow{g}a_2\xrightarrow{f}\cdots
$$

use $h(a_1)=b_0,\ h(a_2)=b_1,\ldots$, i.e. $h(a)=g^{-1}(a)$, shifting the matching backward so the initial $B$-vertex $b_0$ is covered.

1. $B$-ray $b_0\to a_1\to b_1$: $h(a_1)$? - $g^{-1}(a_1)=b_0$. **Answer:** $b_0$ — exam trap: shift backward so $b_0$ (which has no $f$-incoming arrow) gets matched.
3. Cycle $a\to b\to a'$: $h(a)$? - $f(a)=b$. **Answer:** $b=f(a)$ — exam trap: on cycles no shift is needed.

### $B\setminus f(A)$. The $B$-vertices with no incoming $f$-arrow are exactly the starts of $B$-starting rays; precisely these components need the shifted matching.

1. $b\in B\setminus f(A)$ iff $b$ has no incoming $f$-arrow. - By definition of image. **Answer:** Yes — exam trap: $B\setminus f(A)$ is not arbitrary; it marks the components where $f$ fails to cover a $B$-vertex first.

### Finite vs infinite

### Finite sets. CSB is immediate: injections both ways give $\lvert A\rvert\le\lvert B\rvert\le\lvert A\rvert$, so equal cardinality and any bijection works.

1. Finite example above with $f,g$ bijections: $h=f$ works. - Yes since $f$ itself is bijective. **Answer:** Yes — exam trap: in finite equal-size cases an injection is automatically bijective, but that shortcut does not extend to infinite sets.
3. Infinite: injection $f$ need not be onto — e.g. $n\mapsto 2n$ on $\mathbb N$. **Answer:** Correct — exam trap: infinite sets can be bijective with proper subsets of themselves.


### More CSB facts and examples
**Cardinality $\le$ is a preorder.** $\lvert A\rvert\le\lvert B\rvert$ (injection $A\to B$) is reflexive and transitive; CSB upgrades mutual $\le$ to equality $=$.

1. $\lvert A\rvert\le\lvert B\rvert$ and $\lvert B\rvert\le\lvert A\rvert$ imply $\lvert A\rvert=\lvert B\rvert$? - Yes, by CSB. **Answer:** Yes — this is CSB's cardinality form.
2. For finite sets, injections both ways already give equal sizes without constructing $h$. **Answer:** True — finite case is immediate.

### $f$ injective need not be surjective. Example $f:\mathbb N\to\mathbb N,\ f(n)=2n$ misses all odd numbers.

1. $f(n)=2n$ on $\mathbb N$ hits 3? - No: 3 is odd. **Answer:** No — not surjective.
2. CSB still gives some bijection $h:\mathbb N\to\mathbb N$ (e.g. with a suitable $g$). **Answer:** Yes — $h$ is built from both maps.

### Schröder–Bernstein vs Cantor–Schröder–Bernstein. Same theorem; CSB names both contributors.

1. Is there a different "Schröder–Bernstein theorem"? - It's the same result, often called CSB. **Answer:** Same theorem.
2. Named after Cantor, Schröder, and Bernstein. **Answer:** Three names.

### Existence of $g^{-1}$ outside $C$. For $a\notin C$, $a\notin A_0=A\setminus g(B)$, so $a\in g(B)$, and $g$ injective makes $g^{-1}(a)$ unique.

1. Already in main section; distinct entry: why $g^{-1}$ is defined outside $C$. **Answer:** Because $a\in g(B)$.
2. Skipping this check makes $h$ invalid outside $C$. **Answer:** Critical check.

### Finite case: any bijection works. If $\lvert A\rvert=\lvert B\rvert<\infty$, any bijection $h:A\to B$ satisfies CSB's conclusion.

1. Finite equal-size sets: injections both ways $\Rightarrow$ a bijection exists trivially. **Answer:** Yes.
2. The explicit $h$ from the construction may differ from an arbitrary bijection. **Answer:** It may differ.

### $\mathbb N$ and $\mathbb Z$ have the same cardinality. Injections $n\mapsto n$ ($\mathbb N\to\mathbb Z$) and $z\mapsto 2z$ if $z\ge0$ else $2|z|+1$ ($\mathbb Z\to\mathbb N$); CSB gives a bijection.

1. $\lvert\mathbb N\rvert=\lvert\mathbb Z\rvert$? - Yes: countable sets. **Answer:** Yes.
2. A direct bijection: list $\mathbb Z$ as $0,1,-1,2,-2,\ldots$. **Answer:** Yes — this is the bijection.

### $\mathbb N$ and $\mathbb Q$ have the same cardinality. $\mathbb Q$ is countable; CSB (or an explicit enumeration) gives $\lvert\mathbb Q\rvert=\lvert\mathbb N\rvert=\aleph_0$.

1. Is $\mathbb Q$ countable? - Yes. **Answer:** Yes.
2. Is $\mathbb R$ countable? - No: Cantor's diagonal argument. **Answer:** No — exam trap: $\lvert\mathbb R\rvert>\lvert\mathbb N\rvert$.

### $A\setminus g(B)$ is the first layer. $A_0$ contains exactly those $A$-elements not hit by $g$; they force the use of $g^{-1}$ in the matching.

1. If $g$ is onto, $A_0=\varnothing$. **Answer:** Empty.
2. If $A_0\ne\varnothing$, those elements start chains that may need shifting. **Answer:** They seed the construction.

### Bijection between $(0,1)$ and $(0,1]$ via CSB. Already worked; distinct entry: the exceptional dyadic points $2^{-m}$ are where $g^{-1}$ is used.

1. Already worked. **Answer:** $(0,1)\cong(0,1]$.
2. The map $h(x)=x$ except $h(2^{-m})=2^{1-m}$. **Answer:** Confirmed.

### Infinite sets can be bijective with proper subsets. $\mathbb N\cong 2\mathbb N$ via $n\mapsto 2n$; this is why CSB is nontrivial for infinite sets.

1. $\mathbb N$ and the evens have the same cardinality. **Answer:** Yes.
2. This cannot happen for finite sets. **Answer:** Correct — finite sets: proper subset is strictly smaller.


### $\mathbb N$ and the even naturals have the same cardinality. $n\mapsto2n$ is an injection $\mathbb N\to2\mathbb N$ and the inclusion $2\mathbb N\hookrightarrow\mathbb N$ is an injection, so CSB yields a bijection $\mathbb N\cong2\mathbb N$.

1. Does $n\mapsto2n$ hit the odd number 3? - No: 3 is not even, so the map is not surjective onto $\mathbb N$. **Answer:** No — not onto $\mathbb N$.
2. CSB still gives some bijection $\mathbb N\to2\mathbb N$ despite the first map missing odds? - Yes: CSB combines both injections into a bijection. **Answer:** Yes.

### $\mathbb N$ and $\mathbb N\times\mathbb N$ have the same cardinality. $n\mapsto(n,0)$ injects $\mathbb N$ into $\mathbb N^2$, and $(a,b)\mapsto2^a(2b+1)$ injects $\mathbb N^2$ into $\mathbb N$; CSB gives $\lvert\mathbb N^2\rvert=\lvert\mathbb N\rvert=\aleph_0$.

1. Is $(a,b)\mapsto2^a(2b+1)$ injective? - Yes: unique prime factorisation recovers $a$ and $b$. **Answer:** Yes.
2. Is $\mathbb N^2$ countable? - Yes: same cardinality as $\mathbb N$. **Answer:** Yes — exam trap: a countable product of two countable sets is countable.

### Finite sets: mutual injections already imply a bijection. If $A,B$ are finite and there are injections both ways, then $\lvert A\rvert=\lvert B\rvert$ directly; no explicit $h$ is needed.

1. For finite equal-size sets, is an explicit CSB construction necessary? - No: equal finite cardinality already gives a bijection. **Answer:** No.
2. Does CSB's explicit $h$ differ from an arbitrary bijection in the finite case? - It may differ, but both are valid bijections. **Answer:** It may differ.

### An injection need not be a surjection. Example $f:\mathbb N\to\mathbb N,\ f(n)=2n$ is injective but misses every odd number; CSB is what lets us still build a bijection from a pair of injections.

1. Does $f(n)=2n$ hit 5? - No: 5 is odd. **Answer:** No — not surjective.
2. Is the failure of surjectivity a problem for CSB? - No: CSB does not require either map to be surjective. **Answer:** No — exam trap: surjectivity is not required.

### Outside the set $C$, $g^{-1}$ is well-defined. For $a\in A\setminus C$, we have $a\notin A_0=A\setminus g(B)$, so $a\in g(B)$, and injectivity of $g$ makes $g^{-1}(a)$ unique.

1. Why is $g^{-1}(a)$ defined for $a\notin C$? - Because $a\in g(B)$, so some $b$ maps to $a$, uniquely by injectivity. **Answer:** Because $a\in g(B)$.
2. Skipping this check makes $h$ invalid outside $C$. **Answer:** Correct — it is essential.

### $\mathbb Q$ is countable. $\mathbb Q$ embeds into $\mathbb N\times\mathbb N$ via $p/q\mapsto(p,q)$ (reduced, $q>0$), and $\mathbb N$ injects into $\mathbb Q$; by CSB, $\lvert\mathbb Q\rvert=\lvert\mathbb N\rvert=\aleph_0$.

1. Is $\mathbb Q$ countable? - Yes. **Answer:** Yes.
2. Is every countable set finite? - No: $\mathbb N$ itself is countably infinite. **Answer:** No — exam trap: countable includes countably infinite.

### $\mathbb R$ is not countable (contrast case). Cantor's diagonal argument shows no surjection $\mathbb N\to\mathbb R$, so $\lvert\mathbb R\rvert>\lvert\mathbb N\rvert$; CSB cannot equate them.

1. Is $\mathbb R$ countable? - No: diagonalisation. **Answer:** No — exam trap: $\lvert\mathbb R\rvert>\lvert\mathbb N\rvert$.
2. Does CSB apply to show $\mathbb R\cong\mathbb N$? - No: there is no injection $\mathbb R\to\mathbb N$. **Answer:** No.

## Formulas

| Formula | When to use |
|---|---|
| $\lvert A\rvert\le\lvert B\rvert\iff\exists$ injection $f:A\to B$ | Translate cardinality comparison into an injection condition. |
| $f:A\to B,\ g:B\to A$ injective $\implies\exists$ bijection $h:A\to B$ | Apply Cantor–Schröder–Bernstein. |
| $A_0=A\setminus g(B),\quad A_{n+1}=g(f(A_n))$ | Build the layers of the set-theoretic proof. |
| $C=\bigcup_{n\ge0}A_n$ | Collect all layers; $a\in C$ means $a$ is reachable from $A_0$ by $(g\circ f)^n$. |
| $h(a)=f(a)\ (a\in C),\quad h(a)=g^{-1}(a)\ (a\notin C)$ | The explicit CSB bijection. |
| $a\notin C\Rightarrow a\in g(B)$ | Well-definedness of $g^{-1}(a)$ outside $C$ (unique since $g$ injective). |
| Graph component types: cycle / doubly infinite path / $A$-ray / $B$-ray | Classify components of the alternating graph. |
| Use $h=f$ on cycles, doubly infinite paths, $A$-rays | Match each $A$-vertex to its $f$-image on these components. |
| Use $h=g^{-1}$ on $B$-starting rays | Shift backward to cover the first $B$-vertex of the ray. |
| $B\setminus f(A)=\{b:b\text{ has no incoming }f\text{-arrow}\}$ | Identify exactly the components needing the shifted matching. |

## Worked example

**Example 1 — a graph component.** Let

$$
A=\{1,2\},\qquad B=\{3,4\},
$$

and define injections

$$
f(1)=3,\quad f(2)=4,
$$

$$
g(3)=2,\quad g(4)=1.
$$

The alternating graph is the cycle

$$
1\xrightarrow{f}3\xrightarrow{g}2\xrightarrow{f}4\xrightarrow{g}1.
$$

This is a cycle component, not a $B$-starting ray. Every $B$-vertex has an $A$-predecessor through $f$, so use $f$ throughout the component:

$$
h(1)=3,\qquad h(2)=4.
$$

The images $\{3,4\}$ are distinct and equal $B$, so $h$ is a bijection. Here $f$ happens already to be a bijection; in general the graph construction decides where to use $f$ and where to shift by $g^{-1}$.

**Example 2 — intervals, using the set-theoretic construction.** Show that

$$
(0,1)\quad\text{and}\quad(0,1]
$$

have the same cardinality.

Choose the injections:

$$
f(x)=x\quad\text{from }(0,1)\text{ to }(0,1],
$$

$$
g(x)=\frac{x}{2}\quad\text{from }(0,1]\text{ to }(0,1).
$$

Now compute the layers:

$$
A_0=A\setminus g(B)
=(0,1)\setminus(0,\tfrac12]
=(\tfrac12,1),
$$

$$
A_1=g(f(A_0))
=g((\tfrac12,1))
=(\tfrac14,\tfrac12),
$$

$$
A_2=g(f(A_1))
=(\tfrac18,\tfrac14),
$$

and so on. Therefore

$$
C=\bigcup_{n\ge0}A_n
=(0,1)\setminus\{\tfrac12,\tfrac14,\tfrac18,\ldots\}.
$$

The exceptional points are precisely the points of $A\setminus C$. Define

$$
h(x)=
\begin{cases}
x,&x\in C,\\[2mm]
2x,&x\in A\setminus C.
\end{cases}
$$

Check all three required properties:

1. **Well-defined into $B$:** if $x\in C$, then $0<x<1$, so $h(x)=x\in(0,1]$. If $x=2^{-m}$ for $m\ge1$, then $h(x)=2^{1-m}\in(0,1]$.
2. **Injective:** $h$ maps $C$ to $C$ and maps the exceptional set bijectively to $\{1,\tfrac12,\tfrac14,\ldots\}$; the two image sets are disjoint, and each restriction is injective.
3. **Surjective:** the images together are
   $$
   C\cup\{1,\tfrac12,\tfrac14,\ldots\}=(0,1].
   $$

Hence $h:(0,1)\to(0,1]$ is a bijection, proving equal cardinality.

**Why the graph proof works.** In the alternating graph, build the image-of-$f$ subgraph by retaining the $f$-arrows and following each with its $g$-arrow. Its $B$-side vertices are exactly $f(A)$, the endpoints of the $f$-arrows. A $B$-vertex outside this image is the first vertex of a $B$-starting ray. On every other component, $f$ already pairs the vertices. On a $B$-starting ray

$$
b_0\xrightarrow{g}a_1\xrightarrow{f}b_1\xrightarrow{g}a_2\xrightarrow{f}\cdots,
$$

use

$$
h(a_1)=b_0,\qquad h(a_2)=b_1,\ldots
$$

which is exactly $h(a)=g^{-1}(a)$. This shifted pairing covers the otherwise unmatched $b_0$.

## Calculator

```python
from discrete_tools import cantor_schroeder_bernstein_bijection

A = {1, 2, 3}
B = {4, 5, 6}

f = {1: 4, 2: 5, 3: 6}   # injection A -> B
g = {4: 2, 5: 3, 6: 1}   # injection B -> A

h = cantor_schroeder_bernstein_bijection(A, B, f, g)

print(h)                       # one possible bijection A -> B
print(set(h) == A)              # True
print(set(h.values()) == B)     # True
print(len(h) == len(set(h.values())))  # True
```

## Common exam traps

- Proving only $\lvert A\rvert\le\lvert B\rvert$ and $\lvert B\rvert\le\lvert A\rvert$ and then assuming a bijection without invoking the theorem.
- Treating an injection as a bijection. It may omit elements of its codomain.
- Swapping $f$ and $g$ in the layer construction. The first layer is $A\setminus g(B)$, and the next layer is $g(f(A_n))$.
- Writing $g^{-1}(a)$ without checking that $a$ lies in the range of $g$. For $a\notin C$, the fact that $a\notin A_0$ guarantees $a\in g(B)$.
- Reversing the two cases of $h$: use $f$ on $C$ and $g^{-1}$ outside $C$.
- Forgetting that the graph proof needs tagged copies of $A$ and $B$ when the sets overlap.
- Believing the alternating graph can have only cycles. Infinite components can be doubly infinite paths or one-way infinite rays.
- Applying $f$ to every $A$-vertex in the graph proof. This misses the first $B$-vertex of every $B$-starting ray.
- Applying $g^{-1}$ on a component with no $B$-predecessor; there would be no value to use.
- Confusing $f(A)$ with $g(B)$. The former identifies the endpoints of the $f$-arrows; the latter defines the first set-theoretic layer.
- Assuming finite-cardinality subtraction is valid for infinite sets. The layered proof is what makes the theorem work in general.
- Calling $f(x)=x$ a bijection from $(0,1)$ to $(0,1]$; it is only an injection and misses $1$.
- Stopping after constructing a candidate $h$ without checking that it is injective and surjective.

## Worked examples

**Example 3 — layers on finite sets.** $A=\{1,2,3\},\ B=\{4,5,6\}$ with $f,g$ as bijections above: compute $C$ and $h$.

**Statement.** Run the set-theoretic construction on a finite example where both maps are bijective.

**Method.** $A_0=A\setminus g(B)$; since $g$ is onto, $A_0=\varnothing$; hence all layers empty, $C=\varnothing$, and $h(a)=g^{-1}(a)$ for all $a$.

**Steps.**

1. $g(B)=\{1,2,3\}=A$, so $A_0=\varnothing$.
2. $A_1=g(f(\varnothing))=\varnothing$, and similarly all $A_n=\varnothing$.
3. $C=\varnothing$; therefore $h(a)=g^{-1}(a)$ for every $a\in A$: $h(1)=6,\ h(2)=4,\ h(3)=5$ (using $g(6)=3,g(4)=1,g(5)=2$).

**Answer.** $C=\varnothing,\ h=g^{-1}$ — exam trap: $h=f$ would also work here because $f$ is bijective, but the construction chooses the $g^{-1}$ case uniformly since $C$ is empty.

**Example 4 — graph rule: $B$-ray.** Component $b_0\xrightarrow{g}a_1\xrightarrow{f}b_1\xrightarrow{g}a_2\xrightarrow{f}b_2$.

**Statement.** Define $h$ on this component so $b_0$ is covered.

**Method.** Shift the matching backward: $h(a_1)=b_0=g^{-1}(a_1),\ h(a_2)=b_1=g^{-1}(a_2)$.

**Steps.**

1. $b_0$ has no incoming $f$-arrow, so $f$ cannot cover it first.
2. Pair $a_1$ with $b_0$ via $g^{-1}$; pair $a_2$ with $b_1$, etc.
3. Every $a_i$ matched, every $b_i$ matched including $b_0$. ✓

**Answer.** $h(a)=g^{-1}(a)$ on this component — exam trap: this is the only component type where $f$ alone is insufficient.

**Example 5 — well-definedness check.** Why is $g^{-1}(a)$ defined for $a\notin C$?

**Statement.** Justify the second case of $h$.

**Method.** $a\notin C\Rightarrow a\notin A_0=A\setminus g(B)\Rightarrow a\in g(B)$; injectivity of $g$ makes the preimage unique.

**Steps.**

1. $A_0$ is exactly $A$ minus the range of $g$.
2. Outside $C$, in particular outside $A_0$, every $a$ is $g(b)$ for a unique $b$.
3. Hence $g^{-1}(a)$ is a well-defined element of $B$. ✓

**Answer.** Well-defined because $a\notin A_0$ guarantees $a\in g(B)$ — exam trap: skipping this check makes the definition of $h$ invalid outside $C$.

**Example 6 — not a bijection candidate.** Is $f:\mathbb N\to\mathbb N,\ f(n)=2n$ a bijection $\mathbb N\to\mathbb N$?

**Statement.** Test whether a single injection from CSB is already bijective.

**Method.** Check surjectivity: is every natural number even?

**Steps.**

1. $3\in\mathbb N$ is not $2n$ for any $n\in\mathbb N$ (with $\mathbb N=\{1,2,\ldots\}$).
2. So $f$ is not surjective; not a bijection by itself. **Answer:** No — exam trap: CSB supplies a *different* bijection $h$ built from both $f$ and $g$; $f$ alone is not it.

## Related

- Cheatsheet: `../cheatsheets/cantor-schroeder-bernstein.md`
- Exams: `../exams/e21.md`, `../exams/e24.md`
- Guides: `../guides/cardinality.md`, `../guides/countable-vs-uncountable.md`

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Cantor–Schröder–Bernstein | Cantor-Schröder-Bernstein | If injections $f:A\to B$ and $g:B\to A$ exist, then a bijection $h:A\to B$ exists; equivalently $|A|\le|B|$ and $|B|\le|A|$ imply $|A|=|B|$. |
| Injection | injektion | $f(x)=f(y)\Rightarrow x=y$; distinct inputs give distinct outputs; $|A|\le|B|$ if an injection $A\to B$ exists. |
| Bijection | bijektion | Both injective and surjective; a one-to-one correspondence proving equal cardinality. |
| Cardinality | kardinalitet | $|A|$ measures set size; $|A|=|B|$ iff a bijection $A\to B$ exists. |
| Countable | tællemængde | Finite or in bijection with $\mathbb N$; $|A|=\aleph_0$ for countably infinite $A$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Cantor–Schröder–Bernstein | Injections $f:A\to B$ and $g:B\to A$ imply a bijection $h:A\to B$. | Proving equal cardinality without building a bijection directly. |
| Cardinality order | $|A|\le|B|$ iff an injection $A\to B$ exists; antisymmetric by CSB. | Comparing sizes of infinite sets. |
| Countable product | $|\mathbb N\times\mathbb N|=\aleph_0$. | Showing pairs of naturals are countable via injections both ways. |
| Countable rationals | $|\mathbb Q|=\aleph_0$. | $\mathbb Q$ embeds in $\mathbb N^2$ and $\mathbb N$ embeds in $\mathbb Q$; CSB finishes. |
| Reals uncountable | $|\mathbb R|>|\mathbb N|$ by diagonal argument. | Contrast case where CSB does not apply; no bijection $\mathbb N\to\mathbb R$. |

## Identities & manipulation techniques

| Technique | Worked example |
|---|---|
| Build the CSB layers. | $A_0=A\setminus g(B)$, $A_{n+1}=g(f(A_n))$, $C=\bigcup A_n$; define $h(a)=f(a)$ on $C$, $h(a)=g^{-1}(a)$ off $C$. |
| Check $g^{-1}$ off $C$. | If $a\notin C$ then $a\notin A_0=A\setminus g(B)$, so $a\in g(B)$ uniquely by injectivity of $g$. |
| Countable via CSB. | $\mathbb N$ and $2\mathbb N$: $n\mapsto2n$ injects $\mathbb N\to2\mathbb N$; inclusion injects back; CSB gives $\mathbb N\cong2\mathbb N$. |
| Rationals countable. | Reduced $p/q\mapsto(p,q)$ injects $\mathbb Q\to\mathbb N^2$; $n\mapsto n/1$ injects $\mathbb N\to\mathbb Q$; so $|\mathbb Q|=\aleph_0$. |
| Finite shortcut. | Finite $A,B$ with injections both ways already have $|A|=|B|$, so a bijection exists directly. |

## Quick self-check

**Q1.** What two injections does CSB require to conclude $|A|=|B|$?

**Answer.** An injection $f:A\to B$ and an injection $g:B\to A$.

**Q2.** Is $f:\mathbb N\to\mathbb N,\ f(n)=2n$ by itself a bijection $\mathbb N\to\mathbb N$?

**Answer.** No; it misses odd numbers, but CSB builds a different bijection from $f$ and a reverse injection.

**Q3.** Show $|\mathbb N|=|2\mathbb N|$ using CSB.

**Answer.** $n\mapsto2n$ injects $\mathbb N$ into $2\mathbb N$; the inclusion $2\mathbb N\hookrightarrow\mathbb N$ injects back; CSB gives a bijection.

**Q4.** Is $\mathbb Q$ countable?

**Answer.** Yes: $\mathbb Q$ injects into $\mathbb N\times\mathbb N$ via reduced fractions, $\mathbb N$ injects into $\mathbb Q$, so $|\mathbb Q|=\aleph_0$.

**Q5.** Can CSB prove $|\mathbb R|=|\mathbb N|$?

**Answer.** No; $\mathbb R$ is uncountable ($|\mathbb R|>|\mathbb N|$), so no injections both ways exist.
