# Functions cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Function | en funktion | $f: A \to B$ assigns exactly one $b\in B$ to each $a\in A$. |
| Domain | definitionsmængden | The set $A$ of inputs. |
| Codomain | målmængden | The set $B$ of allowed outputs. |
| Well-defined | veldefineret | Every $a\in A$ has $f(a)\in B$. |
| Injective / one-to-one | injektiv | $f(x)=f(y) \Rightarrow x=y$. Distinct inputs give distinct outputs. |
| Surjective / onto | surjektiv | $\forall y\in B\,\exists x\in A: f(x)=y$. Every codomain element is hit. |
| Bijective | bijektiv | Both injective and surjective. |
| Inverse function | invers funktionen | $f^{-1}: B \to A$ with $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$. Exists iff $f$ bijective. |
| Composition | sammensætningen | $(f \circ g)(x) = f(g(x))$: apply $g$ first, then $f$. |
| Image | billedet | $f(S) = \{f(x): x \in S\}$ for $S \subseteq A$. |
| Inverse image | inversbilledet | $f^{-1}(T) = \{x \in A: f(x) \in T\}$ for $T \subseteq B$. |
| Restriction | en restriktion | $f\vert_S: S \to B$ for $S \subseteq A$. |
| Finite set bijection test | | For finite $A,B$ with $\lvert A\rvert = \lvert B\rvert$: injective $\iff$ surjective $\iff$ bijective. |
| Identity function | identitetsfunktionen | $\mathrm{id}_A(x) = x$ for all $x\in A$; the identity is always bijective. |
| Constant function | konstantfunktion | $f(x) = c$ for all $x$; surjective only if $|B|=1$, injective only if $|A|\le1$. |
| Strictly increasing | strengt stigende | $x<y \Rightarrow f(x)<f(y)$; implies injective, but not surjective. |
| Fiber | fiber | $f^{-1}(\{y\}) = \{x\in A:f(x)=y\}$, all inputs mapping to one output $y$. |
| Graph of a function | grafen af en funktion | $\{(x,f(x)):x\in A\}\subseteq A\times B$; the vertical line test. |
| Floor and ceiling | gulvfunktion og loftfunktion | $\lfloor x\rfloor = \max\{n\in\mathbb Z:n\le x\}$, $\lceil x\rceil = \min\{n\in\mathbb Z:n\ge x\}$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Inverse exists | $f$ has two-sided inverse $\iff$ $f$ is bijective | Check bijectivity before finding $f^{-1}$. |
| Composition injective | $f\circ g$ injective $\Rightarrow$ $g$ injective | Deduce injectivity of parts from composition. |
| Composition surjective | $f\circ g$ surjective $\Rightarrow$ $f$ surjective | Deduce surjectivity of parts from composition. |
| Finite equal-size | $\lvert A\rvert = \lvert B\rvert < \infty$, $f:A\to B$; then inj. $\iff$ surj. $\iff$ bij. | Quick test for bijections on finite sets. |
| Inverse of composition | $(f \circ g)^{-1} = g^{-1} \circ f^{-1}$ | Reverse order when inverting composition. |
| Image/inverse image | $f(S \cup T) = f(S) \cup f(T)$; $f^{-1}(U \cup V) = f^{-1}(U) \cup f^{-1}(V)$ | Distributivity over unions. |
| Image intersection | $f(S \cap T) \subseteq f(S) \cap f(T)$ (equality iff injective) | Check injectivity via image of intersection. |
| Composition preserves injectivity | $f,g$ injective ⇒ $f\circ g$ injective | Build injective maps from components. |
| Composition preserves surjectivity | $f,g$ surjective ⇒ $f\circ g$ surjective | Build surjective maps from components. |
| Bijective composition | $f\circ g$ bijective ⇒ $g$ injective and $f$ surjective | Split the necessary conditions on the factors. |
| Inverse image over intersection | $f^{-1}(U\cap V) = f^{-1}(U)\cap f^{-1}(V)$ | Exact distributivity — unlike images. |
| Image size bound | $|f(S)|\le|S|$, equality iff $f$ is injective on $S$ | Detect collisions via shrinking images. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $f: A \to B,\ \forall x\in A,\ f(x)\in B$ | Well-definedness check. |
| $f(x)=f(y) \Rightarrow x=y$ | Injectivity test. |
| $\forall y\in B\,\exists x\in A:\ f(x)=y$ | Surjectivity test. |
| $f$ bijective $\iff$ inj. $\land$ surj. | Combine both tests. |
| $\lvert A\rvert = \lvert B\rvert < \infty \land f:A\to B$ inj. $\Rightarrow$ surj. | Finite equal-cardinality shortcut. |
| $(f \circ g)(x) = f(g(x))$ | Evaluate composition (apply $g$ first). |
| $(f^{-1} \circ g^{-1}) = (g \circ f)^{-1}$ | Inverse of composition. |
| $f(S) = \{f(x): x\in S\}$ | Compute image of subset. |
| $f^{-1}(T) = \{x\in A: f(x)\in T\}$ | Compute inverse image of subset. |
| $f^{-1}(f(x)) = x$ (if $f$ injective) | Left inverse property. |
| $f(f^{-1}(y)) = y$ (if $f$ surjective) | Right inverse property. |
| $f^{-1}(U\cup V) = f^{-1}(U)\cup f^{-1}(V)$ | Inverse image distributes over unions. |
| $f^{-1}(U\cap V) = f^{-1}(U)\cap f^{-1}(V)$ | Inverse image distributes over intersections — exactly. |
| $|f(S)|\le|S|$ | Image cannot grow; equality iff $f$ is injective on $S$. |
| $(f\circ g)^{-1} = g^{-1}\circ f^{-1}$ | Inverse of composition reverses the order. |
| $\mathrm{id}_A(x) = x$ | Identity function on $A$. |
| Constant map $f(x)=c$ | Injective iff $|A|\le1$; surjective iff $|B|=1$. |

## Identities & manipulation techniques

- **Well-definedness FIRST**: Before testing inj./surj., verify $\forall x\in A,\ f(x)\in B$. A single output outside $B$ invalidates the function.
- **Injectivity test**: Assume $f(x_1)=f(x_2)$, algebraically deduce $x_1=x_2$. Or find $x_1\ne x_2$ with $f(x_1)=f(x_2)$ as counterexample.
- **Surjectivity test**: For arbitrary $y\in B$, solve $f(x)=y$ for $x\in A$. Must work for EVERY $y\in B$.
- **Finite equal-size shortcut**: If $\lvert A\rvert = \lvert B\rvert < \infty$, proving injective OR surjective suffices for bijection. Does NOT work for infinite sets.
- **Composition order**: $(f \circ g)(x) = f(g(x))$ — $g$ is applied FIRST. Common trap: evaluating left-to-right.
- **Inverse of composition**: $(f \circ g)^{-1} = g^{-1} \circ f^{-1}$ — order REVERSES.
- **Image vs inverse image**: $f(S)$ is outputs (subset of $B$); $f^{-1}(T)$ is inputs (subset of $A$). They are different operations — don't confuse $f^{-1}(T)$ with inverse function.
- **Codomain change**: Surjectivity depends on codomain. $x\mapsto x^2: \mathbb R \to [0,\infty)$ is surjective; same rule into $\mathbb R$ is not.
- **Strictly increasing $\Rightarrow$ injective**: But NOT surjective. E.g. $f(x)=e^x: \mathbb R \to \mathbb R$ is injective, not surjective.
- **Calculator**: `classify_function_finite(domain, codomain, func)` returns `{"well_defined", "injective", "surjective", "classification"}`.
- **Injectivity counterexample**: $f(x)=x^2$ on $\mathbb R$: $f(2)=f(-2)=4$ but $2\ne-2$ → not injective.
- **Surjectivity counterexample**: $f(x)=x^2:\mathbb R\to\mathbb R$: $y=-1$ is never hit → not surjective; onto $[0,\infty)$ it is surjective.
- **Composition order**: $(f\circ g)(x)=f(g(x))$: $g$ is applied first. With $f(x)=2x+1,\ g(x)=x+3$: $(f\circ g)(x)=2x+7$ but $(g\circ f)(x)=2x+4$.
- **Inverse image**: $f(x)=x^2$, $f^{-1}(\{4\})=\{-2,2\}$ — set-valued and different from the inverse function (which does not exist here).
- **Floor function**: $\lfloor\cdot\rfloor:\mathbb R\to\mathbb Z$ is well-defined and surjective (every integer $n$ equals $\lfloor n\rfloor$), not injective ($\lfloor0.5\rfloor=\lfloor0.9\rfloor=0$).
- **Horizontal line test**: A function is injective iff every horizontal line meets its graph at most once; bijective iff exactly once.

## Common exam traps

- Checking injectivity/surjectivity before well-definedness. An output outside codomain makes the function invalid.
- Confusing injective and surjective. Injective compares **inputs** giving same output; surjective compares **codomain elements** with produced outputs.
- Using $\lvert A\rvert = \lvert B\rvert$ as only test for bijectivity on infinite sets. Shortcut valid only for finite sets.
- Claiming strictly increasing function is surjective. Strict increase proves injectivity, not that every codomain value is hit.
- Reading $f^{-1}(S)$ as inverse function applied to a set. Here it means inverse image (set of inputs).
- Evaluating $f \circ g$ in written order. Apply $g$ FIRST.
- Assuming every function has an inverse. Two-sided inverse exists exactly for bijections.
- Forgetting that changing codomain changes surjectivity question.
- Inferring surjectivity merely because function has many outputs. Every codomain element must occur.
- Confusing $f^{-1}(T)$ (inverse image, a set of inputs) with the inverse function $f^{-1}$ (exists only for bijections).
- Image does not distribute over intersection unless $f$ is injective: $f(S\cap T)\subsetneq f(S)\cap f(T)$ is possible.
- The finite shortcut inj⇔surj⇔bij fails for infinite sets.
- Composition order: apply $g$ first in $f\circ g$; inverting a composition reverses the order.
- Strictly increasing proves injectivity only — not surjectivity.

## Quick self-check

1. **Classify** $f:\{1..8\}\to\{0,1,2,3\},\ f(x)=\lfloor\log_2 x\rfloor$.  
   Answer: Surjective but not injective (well-defined: yes; $f(2)=f(3)=1$; all $0,1,2,3$ hit).

2. **Compose**: $f(x)=2x+1,\ g(x)=x^2$. Find $(f\circ g)(2)$ and $(g\circ f)(2)$.  
   Answer: $(f\circ g)(2)=f(4)=9$; $(g\circ f)(2)=g(5)=25$. Order matters.

3. **Inverse**: If $f:A\to B$ bijective, what is $(f^{-1}\circ f)(x)$?  
   Answer: $x$ (identity on $A$). And $(f\circ f^{-1})(y)=y$ (identity on $B$).

4. **True/False**: $f: \mathbb N \to \mathbb N,\ f(n)=n+1$ is bijective.  
   Answer: False. Injective yes, but not surjective (0 not in image).

5. **Calculator**: Run `classify_function_finite(range(1,9), range(4), lambda x: floor(log2(x)))`.  
   Answer: `{"classification": "Surjective but not injective", ...}`.

6. **Classify**: $f(x)=x^2:\mathbb R\to\mathbb R$.  
   Answer: Neither injective ($2,-2$) nor surjective ($-1$ not hit).

7. **Same rule, different codomain**: $f(x)=x^2:\mathbb R\to[0,\infty)$.  
   Answer: Surjective, not injective.

8. **Inverse image**: $f(x)=x^2$, find $f^{-1}(\{9\})$.  
   Answer: $\{-3,3\}$.

9. **Composition**: $f(x)=2x+1,\ g(x)=x+3$.  
   Answer: $(f\circ g)(x)=2x+7$; $(g\circ f)(x)=2x+4$.

10. **Floor**: $\lfloor\cdot\rfloor:\mathbb R\to\mathbb Z$.  
    Answer: Surjective, not injective.

## Related

- Topic guide: `/topics/functions/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
