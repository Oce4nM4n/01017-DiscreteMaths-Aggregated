# Functions

## Key facts

- A function $f:A\to B$ assigns **exactly one** element of $B$ to every element of $A$. The domain is $A$ and the codomain is $B$.
- “Well-defined” (veldefineret) means every domain input has an output that actually lies in the codomain.
- $f$ is injective (injektiv, one-to-one) if $f(x)=f(y)$ forces $x=y$.
- $f$ is surjective (surjektiv, onto) if every element of the codomain occurs as an output.
- A function that is both injective and surjective is bijective (bijektiv).
- For finite sets of equal size, injectivity and surjectivity are equivalent. The size test alone does not work for unequal finite sets.
- A function has a two-sided inverse $f^{-1}:B\to A$ exactly when it is bijective.
- In a composition $f\circ g$, apply $g$ first and $f$ second: $(f\circ g)(x)=f(g(x))$.
- The image $f(S)$ consists of outputs; the inverse image $f^{-1}(S)$ consists of inputs. They are different operations.
- Restricting the codomain can change surjectivity without changing the rule for the function.

## Formulae & identities

### Functions, domain, codomain, well-definedness

### Function. $f:A\to B$ assigns exactly one element $f(x)\in B$ to every $x\in A$. $A$ is the domain, $B$ the codomain. Being a function is not the same as being injective or surjective.

1. Is $f:\{1,2\}\to\{a,b\}$ with $f(1)=a,\ f(1)=b$ a function? - No: input 1 has two outputs. **Answer:** No — exam trap: exactly one output per input.
2. Is $f:\mathbb R\to\mathbb R,\ f(x)=\sqrt x$ well-defined? - No: negative inputs have no real square root; the rule does not map all of $\mathbb R$ into $\mathbb R$. **Answer:** No — exam trap: check well-definedness before any other property.

### Well-definedness. A proposed rule $f:A\to B$ is well-defined iff $\forall x\in A,\ f(x)\in B$.

1. Is $f:\mathbb N\to\mathbb N,\ f(x)=x-5$ well-defined? - No: $f(1)=-4\notin\mathbb N$. **Answer:** No.
2. Is $f:\mathbb Z\to\mathbb Z,\ f(x)=x^2$ well-defined? - Yes: every integer squared is an integer. **Answer:** Yes.

### Image and inverse image. $f(S)=\{f(x):x\in S\}$ (image of $S\subseteq A$) and $f^{-1}(S)=\{x\in A:f(x)\in S\}$ (inverse image of $S\subseteq B$) are different operations; $f^{-1}$ here need not be an inverse function.

1. $f:\{1,2,3\}\to\{a,b\},\ f(1)=f(2)=a,\ f(3)=b$: $f(\{1,3\})$? - $\{a,b\}$. **Answer:** $\{a,b\}$.
2. Same $f$: $f^{-1}(\{a\})$? - $\{1,2\}$. **Answer:** $\{1,2\}$ — exam trap: $f^{-1}(\{a\})$ is a set of inputs, not "1 divided by a."

### Restriction. $f|_S:S\to B$ is $f$ with domain limited to $S\subseteq A$: $f|_S(x)=f(x)$ for $x\in S$.

1. $f:\mathbb R\to\mathbb R,\ f(x)=x^2$: $f|_{\mathbb R_{\ge0}}$ is injective though $f$ is not. - Restricting to nonnegative inputs removes the sign ambiguity. **Answer:** Yes, injective after restriction — exam trap: restricting the domain can change injectivity/surjectivity.
2. Does restriction change the function's rule? - No: $f|_S(x)=f(x)$; only the domain changes. **Answer:** No.

### Iterated functions. $f^1=f$, $f^{n+1}=f\circ f^n$: the $n$-fold composition $f(f(\cdots f(x)\cdots))$.

1. $f(x)=x+1$: $f^3(x)$? - $x+3$. **Answer:** $x+3$.
2. $f(x)=2x$: $f^4(x)$? - $16x$. **Answer:** $16x$ — exam trap: do not confuse $f^n(x)$ with $(f(x))^n$.

### Injective, surjective, bijective

### Injective. $f$ is injective (one-to-one) iff $f(x)=f(y)\Rightarrow x=y$ for all $x,y\in A$.

1. $f:\mathbb R\to\mathbb R,\ f(x)=2x+3$ injective? - $2x+3=2y+3\Rightarrow x=y$. **Answer:** Yes.
2. $f:\mathbb R\to\mathbb R,\ f(x)=x^2$ injective? - No: $f(2)=f(-2)=4$ but $2\ne-2$. **Answer:** No — exam trap: one collision disproves injectivity.

### Surjective. $f$ is surjective (onto) iff $\forall y\in B\ \exists x\in A:\ f(x)=y$: every codomain value is hit.

1. $f:\mathbb R\to\mathbb R,\ f(x)=x^2$ surjective? - No: $-1$ is not a square. **Answer:** No — exam trap: codomain matters.
2. $f:\mathbb R\to[0,\infty),\ f(x)=x^2$ surjective? - Yes: every $y\ge0$ has $x=\sqrt y$. **Answer:** Yes — same rule, different codomain.

### Bijective. $f$ is bijective iff it is both injective and surjective; then $f^{-1}:B\to A$ exists.

1. $f:\{1,2,3\}\to\{a,b,c\},\ f(1)=a,\ f(2)=b,\ f(3)=c$ bijective? - Yes: it is a one-to-one correspondence. **Answer:** Yes.
2. $f:\mathbb N\to\mathbb N,\ f(x)=x+1$ bijective? - Injective yes, surjective no (1 is not hit if $\mathbb N=\{1,2,\ldots\}$). **Answer:** No — exam trap: injectivity $\neq$ bijectivity.

### Finite equal cardinality. If $A,B$ are finite with $|A|=|B|$, then for $f:A\to B$: injective $\iff$ surjective $\iff$ bijective. This fails for unequal finite or infinite sets.

1. $f:\{1,2,3\}\to\{a,b,c\}$ injective? Then bijective too. - Yes, by the equal-size theorem. **Answer:** Yes.
2. $f:\mathbb N\to\mathbb N,\ f(x)=2x$ injective but not surjective - equal finite-size shortcut does not apply to infinite sets. **Answer:** Injective, not surjective — exam trap.

### Inverse function. $f$ has a two-sided inverse $f^{-1}:B\to A$ iff $f$ is bijective, with $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$.

1. $f(x)=2x+3$ on $\mathbb R$: find $f^{-1}$. - Solve $y=2x+3$: $x=(y-3)/2$, so $f^{-1}(y)=\frac{y-3}{2}$. **Answer:** $f^{-1}(y)=\frac{y-3}{2}$.
2. $f(x)=x^2:\mathbb R\to\mathbb R$ has an inverse? - No: not bijective. **Answer:** No — exam trap: only bijections have two-sided inverses.

### Composition. $(f\circ g)(x)=f(g(x))$: apply $g$ first, then $f$.

1. $f(x)=x+1,\ g(x)=2x$: $(f\circ g)(3)$? - $g(3)=6,\ f(6)=7$. **Answer:** 7 — exam trap: not 8 (that is $g\circ f$).
2. $(g\circ f)(3)$? - $f(3)=4,\ g(4)=8$. **Answer:** 8.

### Inverse of a composition. $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ (reverse order), provided both are bijective.

1. Verify $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ on one value with $f(x)=x+1,\ g(x)=2x$. - $(f\circ g)(x)=2x+1$, inverse $(y-1)/2$; $g^{-1}(x)=x/2,\ f^{-1}(x)=x-1$; $g^{-1}(f^{-1}(y))=(y-1)/2$. **Answer:** Matches.
2. Reverse-order mistake: is $(f\circ g)^{-1}=f^{-1}\circ g^{-1}$? - Generally no; the order reverses. **Answer:** No — exam trap.

### Composition properties. If $g$ and $f$ are injective then $f\circ g$ is injective; if both are surjective then $f\circ g$ is surjective; $f\circ g$ injective requires $g$ injective (and $f$ injective on $g(A)$); $f\circ g$ surjective requires $f$ surjective.

1. $f:\mathbb R\to\mathbb R,\ f(x)=x^2$ (not injective), $g:\mathbb R_{>0}\to\mathbb R,\ g(x)=e^x$ (injective): is $f\circ g$ injective? - $f(g(x))=e^{2x}$ is injective on $\mathbb R_{>0}$: yes here. **Answer:** Yes — exam trap: $f$ need not be globally injective, only on $g(A)$.
2. $g:\{1,2\}\to\{a\},\ f:\{a\}\to\{x,y\}$: can $f\circ g$ be surjective? - No: codomain of composition has 2 elements, image has at most 1. **Answer:** No.

### Image identities. $f(S\cup T)=f(S)\cup f(T)$; $f(S\cap T)\subseteq f(S)\cap f(T)$ (equality if $f$ injective).

1. $f:\mathbb R\to\mathbb R,\ f(x)=x^2$, $S=\{-2\},T=\{2\}$: $f(S\cap T)$ vs $f(S)\cap f(T)$. - LHS $f(\varnothing)=\varnothing$; RHS $\{4\}\cap\{4\}=\{4\}$. **Answer:** Strict inclusion — exam trap: image does not distribute over intersection unless injective.
2. $f(S\cup T)=f(S)\cup f(T)$ always holds. - Example: any $f$; e.g. above with $S=\{-2\},T=\{3\}$: $f(\{-2,3\})=\{4,9\}=\{4\}\cup\{9\}$. **Answer:** Holds.

### Inverse image identities. $f^{-1}(S\cup T)=f^{-1}(S)\cup f^{-1}(T)$; $f^{-1}(S\cap T)=f^{-1}(S)\cap f^{-1}(T)$; $f^{-1}(B\setminus S)=A\setminus f^{-1}(S)$ (inverse image distributes over everything).

1. $f(x)=x^2,\ f^{-1}(\{1,4\})$? - $\{-2,-1,1,2\}$. **Answer:** $\{-2,-1,1,2\}$.
2. $f^{-1}(\{1\}\cap\{4\})=f^{-1}(\varnothing)=\varnothing$ vs $f^{-1}(\{1\})\cap f^{-1}(\{4\})=\{-1,1\}\cap\{-2,2\}=\varnothing$. **Answer:** Equal — inverse image distributes over intersection.

### Counting functions

### Total number of functions. There are $m^n$ functions from an $n$-element domain to an $m$-element codomain: each of the $n$ inputs has $m$ independent output choices.

1. Functions from $\{1,2,3\}$ to $\{a,b\}$? - $2^3=8$. **Answer:** 8.
2. Functions from $\{a,b\}$ to $\{1,2,3,4,5\}$? - $5^2=25$. **Answer:** 25 — exam trap: it is $5^2$, not $2^5$ (domain size is the exponent).

### Injective functions. The number of injective functions from an $n$-element set to an $m$-element set ($m\ge n$) is $P(m,n)=\frac{m!}{(m-n)!}=m(m-1)\cdots(m-n+1)$.

1. Injective functions $\{1,2,3\}\to\{a,b,c,d\}$? - $4\cdot3\cdot2=24$. **Answer:** 24 — exam trap: not $4^3$, since outputs must be distinct.
2. Injective functions $\{1,2,3,4,5\}\to\{a,b,c\}$? - 0 since $5>3$ (pigeonhole). **Answer:** 0.

### Surjections. The number of surjections from an $n$-element set onto a $k$-element set is $k!\,S(n,k)=\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$ (inclusion–exclusion; see inclusion-exclusion).

1. Surjections from a 3-element set onto a 2-element set? - $2!S(3,2)=2\cdot3=6$, or $2^3-2=6$. **Answer:** 6.
2. Surjections from a 2-element set onto a 3-element set? - 0 since $2<3$. **Answer:** 0 — exam trap: impossible when domain smaller than codomain.

### Bijections and permutations. The number of bijections $A\to A$ on an $n$-element set is $n!$; these are the permutations of $A$. A permutation is a bijection from a set to itself.

1. Permutations of $\{a,b,c\}$? - $3!=6$. **Answer:** 6.
2. Bijections $\{1,2,3\}\to\{a,b,c\}$? - Also $3!=6$ (fix any bijection as reference; all others are compositions with it). **Answer:** 6 — exam trap: domain and codomain need not be the same set, but sizes must match.

### Well-defined composition. If $g:A\to B$ and $f:B\to C$ are well-defined, then $f\circ g:A\to C$ is well-defined.

1. $g:\mathbb N\to\mathbb N,\ g(x)=x-1$ — not well-defined at 0 (if $0\in\mathbb N$, $g(0)=-1$); hence any $f\circ g$ built on it is ill-defined too. **Answer:** Ill-defined — exam trap: check each component.
2. $g:\mathbb N\to\mathbb N,\ g(x)=x+1,\ f:\mathbb N\to\mathbb N,\ f(x)=2x$: $f\circ g$ well-defined? - Yes. **Answer:** Yes.


### Inverse of a composition (revisited)

$(f\circ g)^{-1}=g^{-1}\circ f^{-1}$: undo $g$ first, then $f$; the order reverses.

1. With $f(x)=x+1,\ g(x)=2x$, verify on $y=7$. - $(f\circ g)(x)=2x+1$ has inverse $(y-1)/2$, giving 3 at $y=7$; $g^{-1}(f^{-1}(7))=g^{-1}(6)=3$. **Answer:** Matches — order reverses.
2. Is $(f\circ g)^{-1}=f^{-1}\circ g^{-1}$? - Generally no; the order must reverse. **Answer:** No — exam trap.

### Counting functions by cases

Total $m^n$; injective $P(m,n)=\frac{m!}{(m-n)!}$; surjections $\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$ by inclusion–exclusion.

1. Functions $\{1,2,3\}\to\{a,b\}$? - $2^3=8$. **Answer:** 8 — exam trap: the domain size is the exponent.
2. Injective functions $\{1,2,3\}\to\{a,b,c,d\}$? - $4\cdot3\cdot2=24$. **Answer:** 24 — outputs must be distinct.

### Image and inverse image computation

$f(S)=\{f(x):x\in S\}$ is a set of outputs; $f^{-1}(S)=\{x\in A:f(x)\in S\}$ is a set of inputs, not division.

1. $f(x)=x^2,\ f^{-1}(\{1,4\})$? - $\{-2,-1,1,2\}$. **Answer:** $\{-2,-1,1,2\}$.
2. $f^{-1}(\{1\})\cap f^{-1}(\{4\})$ vs $f^{-1}(\{1\}\cap\{4\})$? - Both are $\varnothing$: inverse image distributes over intersection. **Answer:** Equal.

### Restriction changes properties

$f|_S:S\to B$ keeps the rule but shrinks the domain; restriction can turn a non-injective function injective.

1. $f(x)=x^2$ on $\mathbb R$: is $f|_{\mathbb R_{\ge0}}$ injective? - Yes: $x,y\ge0$ and $x^2=y^2\Rightarrow x=y$. **Answer:** Yes — restriction can repair injectivity.
2. Does restriction change the rule? - No: $f|_S(x)=f(x)$; only the domain shrinks. **Answer:** No.

### Empty and constant functions

The empty function $\varnothing\to B$ is unique and vacuously injective; a constant function is injective only when the domain has size at most 1.

1. Functions $\varnothing\to\{a,b\}$? - Exactly one: the empty function. **Answer:** 1 — exam trap: $2^0=1$, not 0.
2. Constant $f:\{1,2\}\to\{a\},\ f(x)=a$ injective? - No: $f(1)=f(2)$ but $1\ne2$. **Answer:** No.

### More function algebra
**Image of a composition.** $(f\circ g)(S)=f(g(S))$ for $S\subseteq A$: the image of $S$ under $f\circ g$ is the image under $g$ then under $f$.

1. $g:\{1,2\}\to\{a,b\},\ g(1)=a,\ g(2)=b$; $f:\{a,b\}\to\{x,y\},\ f(a)=x,\ f(b)=y$: $(f\circ g)(\{1,2\})$? - $\{f(g(1)),f(g(2))\}=\{x,y\}$. **Answer:** $\{x,y\}$.
2. Is $(f\circ g)(S)=f(g(S))$ always? - Yes by definition of composition and image. **Answer:** Yes.

### Inverse image of a composition. $(f\circ g)^{-1}(T)=g^{-1}(f^{-1}(T))$ for $T\subseteq C$: pull back along $f$ first, then along $g$.

1. $g:\{1,2\}\to\{a,b\},\ f:\{a,b\}\to\{x\},\ f(a)=f(b)=x$: $(f\circ g)^{-1}(\{x\})$? - $f^{-1}(\{x\})=\{a,b\}$, then $g^{-1}(\{a,b\})=\{1,2\}$. **Answer:** $\{1,2\}$.
2. Does inverse image distribute this way for any functions? - Yes, inverse image distributes over composition for arbitrary functions. **Answer:** Yes.

### Restriction of an injection stays injective. If $f:A\to B$ is injective and $S\subseteq A$, then $f|_S:S\to B$ is injective.

1. $f(x)=2x$ on $\mathbb R$ injective; $f|_{\mathbb N}$ injective? - Yes: restriction of an injection is injective. **Answer:** Yes.
2. $f(x)=x^2$ on $\mathbb R$ not injective; is $f|_{\mathbb R_{\ge0}}$ injective? - Yes: $x^2=y^2$ with $x,y\ge0$ gives $x=y$. **Answer:** Yes — restriction can repair injectivity.

### Composite of bijections is a bijection. If $f:A\to B$ and $g:B\to C$ are bijective, then $g\circ f:A\to C$ is bijective.

1. $f:\{1,2\}\to\{a,b\}$ bijective, $g:\{a,b\}\to\{x,y\}$ bijective: $g\circ f$ bijective? - Yes: composite of bijections. **Answer:** Yes.
2. Does bijectivity of $g\circ f$ imply both $f$ and $g$ bijective? - Not necessarily; $g\circ f$ bijective implies $f$ injective and $g$ surjective, not both bijective. **Answer:** No — exam trap.

### Empty function. There is exactly one function $\varnothing\to B$ (the empty function), and it is vacuously injective.

1. Functions $\varnothing\to\{a,b\}$? - Exactly one: the empty function. **Answer:** 1 — exam trap: $2^0=1$, not 0.
2. Is the empty function injective? - Yes vacuously: no two inputs collide. **Answer:** Yes.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Function | Funktion | $f:A\to B$ assigns exactly one element $f(x)\in B$ to every $x\in A$; $A$ is the domain and $B$ the codomain. |
| Domain | Definitionsmængde | The set $A$ of all allowed inputs of $f:A\to B$. |
| Codomain | Værdimængde | The set $B$ into which all outputs must fall; part of the function's definition and affects surjectivity. |
| Injective | Injektiv | $f(x)=f(y)\Rightarrow x=y$; distinct inputs give distinct outputs (one-to-one). |
| Surjective | Surjektiv | $\forall y\in B\ \exists x\in A:\ f(x)=y$; every codomain value occurs as an output. |
| Bijective | Bijektiv | Both injective and surjective; exactly then a two-sided inverse $f^{-1}:B\to A$ exists. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Finite equal cardinality | If $|A|=|B|$ finite, then $f:A\to B$ injective $\iff$ surjective $\iff$ bijective. | To classify a function between equal-size finite sets from one property. |
| Composition of bijections | If $f:A\to B$ and $g:B\to C$ are bijective, then $g\circ f:A\to C$ is bijective. | To build larger bijections from smaller ones. |
| Inverse of a composition | $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$ when both are bijective. | To invert a composition; the order reverses. |
| Inverse image distributes | $f^{-1}(S\cap T)=f^{-1}(S)\cap f^{-1}(T)$ and similarly over union and complement. | To pull back set operations through a function. |
| Image over intersection | $f(S\cap T)\subseteq f(S)\cap f(T)$, with equality iff $f$ is injective. | To know when an image distributes over intersection. |

## Formulas

| Formula | When to use |
|---|---|
| $f:A\to B,\quad \forall x\in A,\ f(x)\in B$ | Check that a proposed function is well-defined. |
| $f(x)=f(y)\Rightarrow x=y$ | Test injectivity (injektivitet). |
| $\forall y\in B,\ \exists x\in A:\ f(x)=y$ | Test surjectivity (surjektivitet). |
| Injective and surjective | Conclude that $f$ is bijective (bijektivitet). |
| $\lvert A\rvert=\lvert B\rvert$ and $f:A\to B$ finite | If $f$ is injective, it is also surjective, and conversely. |
| $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$ | Verify the two inverse identities. |
| $(f\circ g)(x)=f(g(x))$ | Evaluate or compare compositions (sammensætninger). |
| $(f^{-1}\circ g^{-1})(x)=(g\circ f)^{-1}(x)$ | Reverse the order when finding the inverse of a composition. |
| $f(S)=\{f(x):x\in S\}$ | Compute the image (billedet) of a subset. |
| $f^{-1}(S)=\{x\in A:f(x)\in S\}$ | Compute the inverse image (inversbilledet) of a subset. |
| $f:A\to A$ is bijective | Conclude that $f^{-1}:A\to A$ exists. |
| $f\circ g$ is injective | Requires $g$ injective and $f$ injective on $g(A)$. |
| $f:B\to C$ surjective and $g:A\to B$ surjective $\Rightarrow f\circ g:A\to C$ surjective | Use as a sufficient criterion for surjectivity of a composition. |
| $m^n$ | Count all functions from an $n$-element domain to an $m$-element codomain. |
| $\dfrac{m!}{(m-n)!}$ for $m\ge n$ | Count injective functions from an $n$-element set to an $m$-element set. |
| $\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$ | Count surjections from an $n$-element set to a $k$-element set. |
| $n!$ | Count bijections $A\to A$ (permutations) on an $n$-element set. |

## Worked example

**Problem.** Let

$$
f:\{1,2,3,4,5,6,7,8\}\to\{0,1,2,3\},
\qquad f(x)=\lfloor\log_2x\rfloor.
$$

Which classification is correct?

1. Well-defined and injective, but not surjective.
2. Well-defined and surjective, but not injective.
3. Bijective.
4. Not well-defined.

**Solution.**

Compute the complete image list:

$$
\begin{array}{c|cccccccc}
x&1&2&3&4&5&6&7&8\\ \hline
f(x)&0&1&1&2&2&2&2&3
\end{array}
$$

- **Well-defined:** every output is one of $0,1,2,3$, so the function is well-defined. This eliminates option 4.
- **Injective:** $f(2)=f(3)=1$ although $2\ne3$. Hence $f$ is not injective, eliminating options 1 and 3.
- **Surjective:** all four codomain values occur: $f(1)=0$, $f(2)=1$, $f(4)=2$, and $f(8)=3$.

Therefore the correct choice is **option 2**.

**Second check — composition order.** If $f(x)=2x+1$ and $g(x)=x^2$, then

$$
(f\circ g)(x)=f(x^2)=2x^2+1,
\qquad
(g\circ f)(x)=g(2x+1)=(2x+1)^2.
$$

At $x=2$ these are $9$ and $25$, respectively. If an answer choice swaps the two formulas, it has reversed the composition order.

## Calculator

```python
from math import floor, log2
from discrete_tools import classify_function_finite

result = classify_function_finite(
    domain=range(1, 9),
    codomain=range(4),
    func=lambda x: floor(log2(x)),
)

print(result["classification"])
# Surjective but not injective
```

Use the exact domain and codomain from the question: changing the codomain changes the surjectivity question.

## Common exam traps

- Checking injectivity and surjectivity before checking well-definedness. A value outside the codomain makes the proposed function invalid.
- Confusing injective and surjective. Injective compares **inputs** that give the same output; surjective compares **codomain elements** with produced outputs.
- Using $|A|=|B|$ as the only test for bijectivity on infinite sets. The equal-cardinality shortcut is valid only for finite sets.
- Claiming that a strictly increasing function is surjective. Strict increase proves injectivity, not that every codomain value is hit.
- Reading $f^{-1}(S)$ as the inverse function applied to a set. Here it means the inverse image, a set of inputs.
- Evaluating $f\circ g$ in the written order. Apply $g$ first.
- Assuming every function has an inverse. A two-sided inverse exists exactly for bijections.
- Forgetting that changing the codomain changes the surjectivity question: $x\mapsto x^2$ from $\mathbb R$ to $[0,\infty)$ is surjective, while the same rule into $\mathbb R$ is not.
- Inferring surjectivity merely because the function has many outputs. Every codomain element must occur.
- Checking injectivity and surjectivity before well-definedness: a value outside the codomain invalidates the proposed function.
- $f^{-1}(S)$ means the inverse image, a set of inputs — not "1 divided by $S$" and not necessarily an inverse function.
- Changing the codomain changes surjectivity: $x\mapsto x^2$ into $\mathbb R$ is not surjective, but into $[0,\infty)$ it is.
- $f^n(x)$ means iteration, not $(f(x))^n$; e.g. $f(x)=2x\Rightarrow f^4(x)=16x$, not $(2x)^4$.
- Injectivity does not imply surjectivity on infinite sets: $f(n)=2n$ on $\mathbb N$ is injective but not surjective.

## Worked examples

**Example 1 — classification of a small function.** Let $f:\{1,2,3\}\to\{a,b\}$ with $f(1)=a,\ f(2)=a,\ f(3)=b$. Classify $f$.

**Statement.** Decide whether $f$ is well-defined, injective, surjective, bijective.

**Method.** Check well-definedness, then $f(x)=f(y)\Rightarrow x=y$, then whether every codomain value occurs.

**Steps.**

1. Well-defined: yes — every input has exactly one output in $\{a,b\}$.
2. Injective: no — $f(1)=f(2)=a$ but $1\ne2$.
3. Surjective: yes — both $a$ and $b$ occur.
4. Bijective: no — not injective.

**Answer.** Well-defined and surjective, but not injective — exam trap: surjectivity does not require distinct outputs.

**Example 2 — inverse function.** Find the inverse of $f:\mathbb R\to\mathbb R,\ f(x)=2x+3$.

**Statement.** Compute $f^{-1}$ and verify both identities.

**Method.** Solve $y=2x+3$ for $x$, then check $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$.

**Steps.**

1. $y=2x+3\iff x=\frac{y-3}{2}$, so $f^{-1}(y)=\frac{y-3}{2}$.
2. $f^{-1}(f(x))=\frac{(2x+3)-3}{2}=x$.
3. $f(f^{-1}(y))=2\cdot\frac{y-3}{2}+3=y$.

**Answer.** $f^{-1}(y)=\frac{y-3}{2}$.

**Example 3 — composition order.** Let $f(x)=x+1$ and $g(x)=2x$. Compute $(f\circ g)(x)$ and $(g\circ f)(x)$, and evaluate both at $x=3$.

**Statement.** Show that composition is not commutative.

**Method.** Apply the inner function first: $(f\circ g)(x)=f(g(x))$.

**Steps.**

1. $(f\circ g)(x)=f(2x)=2x+1$; at $x=3$: 7.
2. $(g\circ f)(x)=g(x+1)=2(x+1)=2x+2$; at $x=3$: 8.
3. $7\ne8$, so $f\circ g\ne g\circ f$.

**Answer.** $(f\circ g)(3)=7,\ (g\circ f)(3)=8$ — exam trap: apply $g$ first in $f\circ g$.

**Example 4 — inverse image.** Let $f:\{1,2,3,4\}\to\{0,1\}$ with $f(x)=x\bmod 2$. Find $f^{-1}(\{0\})$ and $f(\{1,2\})$.

**Statement.** Compute one inverse image and one image.

**Method.** $f^{-1}(\{0\})=\{x:f(x)=0\}$; $f(\{1,2\})=\{f(1),f(2)\}$.

**Steps.**

1. Even inputs: $f^{-1}(\{0\})=\{2,4\}$.
2. $f(1)=1,\ f(2)=0$, so $f(\{1,2\})=\{0,1\}$.

**Answer.** $f^{-1}(\{0\})=\{2,4\},\ f(\{1,2\})=\{0,1\}$ — exam trap: $f^{-1}(\{0\})$ is the set $\{2,4\}$, not a single number.

**Example 5 — codomain changes surjectivity.** Is $f:\mathbb R\to\mathbb R,\ f(x)=x^2$ surjective? Is $g:\mathbb R\to[0,\infty),\ g(x)=x^2$ surjective?

**Statement.** Compare surjectivity of the same rule with different codomains.

**Method.** Every $y$ in the codomain must be $x^2$ for some real $x$.

**Steps.**

1. For $f$: $y=-1$ is not a square, so not surjective.
2. For $g$: every $y\ge0$ is $(\sqrt y)^2$, so surjective.

**Answer.** $f$ not surjective, $g$ surjective — exam trap: the codomain is part of the function definition.

## Quick self-check

1. Is $f(x)=x^2:\mathbb R\to\mathbb R$ injective? - No: $f(2)=f(-2)=4$ but $2\ne-2$. **Answer:** No.
2. Is it surjective? - No: $-1$ is not a square of a real number. **Answer:** No.
3. $(f\circ g)(x)$ for $f(x)=x+1,\ g(x)=2x$? - Apply $g$ first: $f(2x)=2x+1$. **Answer:** $2x+1$.
4. Functions $\{1,2\}\to\{a,b,c\}$? - Each of 2 inputs has 3 choices: $3^2=9$. **Answer:** 9 — domain size is the exponent.
5. $f^{-1}(\{0\})$ for $f(x)=x\bmod2$ on $\{1,2,3,4\}$? - The even inputs: $\{2,4\}$. **Answer:** $\{2,4\}$.

## Related

- Cheatsheet: `../cheatsheets/functions.md`
- Exams: `../exams/e24.md`, `../exams/e23.md`, `../exams/e25.md`
- Guides: no topic-specific guide exists yet in `../guides/`.
