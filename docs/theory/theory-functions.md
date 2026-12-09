# Theory — Functions

## Purpose

A **function** is a rule that assigns to each input exactly one output. You can think of it as a machine: you put in a value from the **domain**, and the machine produces a value in the **codomain**. The crucial point is *exactly one output per input* — the same input never gives two different outputs.

**Why it matters.** Functions are everywhere in this course and beyond. Counting problems ask "how many functions are there from set A to set B?" Properties like injective (one-to-one), surjective (onto), and bijective (both) tell you whether two sets have the same size and whether you can reverse the process. Composition lets you build complicated transformations from simple ones. These ideas underpin combinatorics, number theory, and computer science (programs are functions).

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `f : A → B` | A function named f with domain A and codomain B | `f : {1,2,3} → {a,b}` |
| `A` | **Domain**: the set of allowed inputs | `{1, 2, 3}` |
| `B` | **Codomain**: the set of possible outputs | `{a, b, c}` |
| `f(x)` | The output that f assigns to input x | `f(1) = a` |
| `f(A)` | **Image of A**: all outputs `f(x)` for x in A | `{a, b}` |
| `f ∘ g` | **Composition**: apply g first, then f | `(f ∘ g)(x) = f(g(x))` |
| `f⁻¹` | **Inverse function**: reverses f (exists only if f is bijective) | `f⁻¹(b) = 1` |
| `Range` / `Im(f)` | The set of outputs actually produced | subset of the codomain |
| `|A|`, `|B|` | Sizes of domain and codomain | n and m |

**Function vs relation:** A relation allows an input to pair with many outputs. A function allows exactly one output per input. Every function is a relation, but not every relation is a function.

**Domain vs codomain vs range:** The codomain is what we *declare* outputs can be; the range (image) is what actually comes out. Example: `f : ℝ → ℝ` given by `f(x) = x²` has domain ℝ, codomain ℝ, but range `[0, ∞)` — negative numbers are in the codomain but never produced.

## Core syllabus

### 1. Definition of a function

A function `f : A → B` assigns to every element `a ∈ A` exactly one element `f(a) ∈ B`. Two requirements:

1. **Total:** every element of A has an output.
2. **Well-defined:** each input has only one output (no ambiguity).

### 2. Counting all functions: mⁿ

If `|A| = n` and `|B| = m`, the number of functions from A to B is
$$m^n.$$

*Why:* Each of the n domain elements independently chooses one of m outputs. That is n sequential independent choices with m options each — the product rule — giving `m · m · … · m = mⁿ`.

**The exponent is the domain size n.** This is the most common error: people write `n^m`, but it is `m^n`. Think: each domain element picks a codomain value, so there are n "choices" each with m options.

### 3. Injective (one-to-one) functions

`f` is **injective** when distinct inputs give distinct outputs:
$$f(x_1) = f(x_2) \implies x_1 = x_2.$$

Equivalently, no two inputs share the same output. Each output is hit by **at most one** input.

**Counting injective functions `A → B`** with `|A| = n`, `|B| = m`:
$$P(m, n) = \frac{m!}{(m-n)!} = m \cdot (m-1) \cdot \dots \cdot (m-n+1),$$
and `0` if `n > m` (pigeonhole: more inputs than outputs means two inputs must share an output).

*Why:* Assign outputs to the n domain elements one at a time: the first input has m choices, the second must avoid the first output so m−1 choices, and so on, down to `m − n + 1`. Multiply: `P(m, n)`.

### 4. Surjective (onto) functions

`f` is **surjective** when every element of the codomain is hit: for every `b ∈ B`, there exists `a ∈ A` with `f(a) = b`. Every output is hit by **at least one** input.

**Counting surjective functions `A → B`** with `|A| = n`, `|B| = m`:
$$\sum_{j=0}^{m} (-1)^j \binom{m}{j} (m-j)^n.$$

*Why (inclusion–exclusion):* Start with all `mⁿ` functions. Subtract those missing at least one output value: choose j values of B to be missed (`C(m, j)`), then the n inputs map to the remaining `m − j` values: `(m−j)ⁿ`. Add/subtract alternately by inclusion–exclusion so functions missing multiple values are corrected. This formula is the number of surjections; it appears in counting and in Stirling numbers (extension).

If `n < m`, there are no surjections (not enough inputs to hit every output).

### 5. Bijective functions

`f` is **bijective** when it is both injective and surjective: every input has a unique output, and every output is hit by exactly one input. Inputs and outputs are in **perfect one-to-one correspondence**.

When `|A| = |B| = n`, the number of bijections is `n!` — line up the n outputs and assign them to the n inputs in any order.

A bijective function is **invertible**: there is an inverse `f⁻¹ : B → A` with `f⁻¹(f(a)) = a` and `f(f⁻¹(b)) = b`. Only bijections have inverses.

### 6. Composition

Given `g : A → B` and `f : B → C`, their **composition** `f ∘ g : A → C` is
$$(f \circ g)(x) = f(g(x)).$$

**Apply g first, then f.** The notation reads right-to-left: `g` acts on x first, then `f` acts on the result.

- The domain of `f ∘ g` is the domain of g (A).
- The codomain is the codomain of f (C).
- Composition is associative: `h ∘ (f ∘ g) = (h ∘ f) ∘ g`.
- `f ∘ g` is injective if both f and g are injective; surjective if both are surjective; bijective if both are bijective.

## Intuition & why

**Why mⁿ and not nᵐ?** Label the domain elements 1…n. For input 1, choose any of m outputs; for input 2, again any of m (choices are independent). That's n independent m-way choices → mⁿ. `nᵐ` would mean each codomain element chooses a domain element — that's a different thing (a function B → A, or a choice for each output).

**Why injective count is P(m, n):** We need distinct outputs. Think of placing n labeled balls (inputs) into m labeled bins (outputs) with at most one ball per bin. First ball: m bins; second: m−1 (can't reuse); … nth: m−n+1. Product gives P(m, n). If n > m, pigeonhole forces a collision, so 0.

**Why surjective needs inclusion–exclusion:** "Every output hit at least once" is hard to count directly because hits overlap. Count the opposite: functions missing at least one output. Use inclusion–exclusion over the m possible missing values, alternating so each function is counted correctly. This is the same inclusion–exclusion idea from sets, applied to "which output values are unused."

**Why composition is right-to-left:** `f ∘ g` means "do g, then f" — like saying "put on shoes (g) then put on socks (f)" would be backwards; you apply the one closest to the input first. In math notation `(f ∘ g)(x) = f(g(x))`, the innermost `g(x)` is evaluated first, then `f` wraps around it.

**Why only bijections are invertible:** To reverse f, every output must point back to exactly one input. Injective guarantees at most one input per output (no ambiguity reversing); surjective guarantees at least one (no output left without a preimage). Both together = exactly one → a well-defined reverse function.

## Worked examples

### Example 1 — Counting all functions (the exponent trap)

How many functions `{1, 2, 3} → {a, b}`?

Each of the 3 domain elements chooses one of 2 outputs: `2 · 2 · 2 = 2³ = 8`.

**Not** `3² = 9`. The exponent is the domain size (3), because each domain element makes a choice. List them to confirm: each element maps to a or b, giving 2³ = 8 patterns (aaa, aab, aba, abb, baa, bab, bba, bbb where each letter is f(1), f(2), f(3)). ✓

### Example 2 — Injective functions

How many injective functions `{1, 2, 3} → {a, b, c, d}`?

m = 4 outputs, n = 3 inputs:
$$P(4, 3) = 4 \cdot 3 \cdot 2 = 24.$$

Input 1: 4 choices. Input 2: 3 (avoid input 1's output). Input 3: 2 (avoid both used outputs). Total 24.

If we tried `{1, 2, 3, 4, 5} → {a, b}` (n = 5 > m = 2): result is 0 by pigeonhole — five inputs, only two outputs, so at least two inputs share an output, not injective.

### Example 3 — Surjective functions via inclusion–exclusion

How many surjective functions `{1, 2, 3} → {a, b}`?

Total functions: 2³ = 8. Functions missing at least one output:
- missing a: everything maps to b → 1 function.
- missing b: everything maps to a → 1 function.
- missing both: impossible (inputs must map somewhere) → 0.

Surjections = 8 − 1 − 1 = **6**.

Using the formula with m = 2, n = 3:
$$j=0:\ \binom{2}{0} 2^3 = 8;\quad j=1:\ -\binom{2}{1} 1^3 = -2;\quad j=2:\ \binom{2}{2} 0^3 = 0.$$
Total `8 − 2 + 0 = 6`. ✓

The 6 surjections are all functions except the two constant ones (all-a, all-b).

### Example 4 — Composition order matters

Let `g : ℝ → ℝ` be `g(x) = x + 1` and `f : ℝ → ℝ` be `f(x) = 2x`.

`(f ∘ g)(x) = f(g(x)) = 2(x + 1) = 2x + 2` — add 1 first, then double.
`(g ∘ f)(x) = g(f(x)) = 2x + 1` — double first, then add 1.

These are different functions (`2x + 2` vs `2x + 1`), so `f ∘ g ≠ g ∘ f` in general. **Apply the function nearest the input first.** At x = 0: `f ∘ g` gives 2, `g ∘ f` gives 1.

### Example 5 — Bijection and inverse

`f : {1, 2, 3} → {a, b, c}` given by `f(1) = b, f(2) = c, f(3) = a` is a bijection. Its inverse:
`f⁻¹(a) = 3, f⁻¹(b) = 1, f⁻¹(c) = 2`.

Check: `f⁻¹(f(2)) = f⁻¹(c) = 2` ✓ and `f(f⁻¹(a)) = f(3) = a` ✓.

A non-bijective example: `f : {1, 2} → {a}` with `f(1) = f(2) = a`. Not injective (two inputs, one output), not surjective... actually it IS surjective (a is hit) but not injective, so no inverse: `f⁻¹(a)` would have to be both 1 and 2 — ambiguous, not a function.

## Connections — how functions link to other topics

- **Counting:** mⁿ (all functions), P(m, n) (injective), surjection formula, and n! (bijections) are core counting results. "Distinct balls into distinct boxes" = functions from balls to boxes = mⁿ.
- **Sets:** The image `f(A)` is a set; injectivity/surjectivity are statements about sets of outputs. A bijection between two sets is exactly the tool used to prove they have the same cardinality.
- **Logic:** Injective is `∀x₁∀x₂ (f(x₁)=f(x₂) → x₁=x₂)`; surjective is `∀y ∃x f(x)=y` — both are quantified logical statements you must prove.
- **Number theory:** `f(n) = n mod m` is a function from ℤ to `{0,…,m−1}`. Modular arithmetic is full of functions.
- **Induction & recursion:** Recursively defined functions (e.g., factorial, Fibonacci) are functions defined by a base case and a rule in terms of earlier values.
- **Relations:** Functions are special relations (one output per input).

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Writing `nᵐ` instead of `mⁿ` | Confusing which set is the domain | The exponent is always the **domain** size: each domain element chooses. |
| Forgetting injective → 0 when n > m | Overlooking pigeonhole | More inputs than outputs ⇒ two inputs share an output ⇒ not injective. |
| Reversing composition order | `f ∘ g` reads left-to-right in English | Apply `g` first (innermost): `(f ∘ g)(x) = f(g(x))`. |
| Confusing codomain with range | "Possible outputs" vs "actual outputs" | Codomain is declared; range is what is produced. |
| Thinking surjective = injective | They sound similar | Independent properties: a function can be one, both, or neither. |
| Assuming every function has an inverse | Inverses feel natural | Only bijections are invertible; need exactly one input per output. |
| Misusing `f(A)` as a single value | `f(A)` is a set of outputs | `f(A) = {f(x) : x ∈ A}`, not one number. |

## Core vs extension

**Core (examined):** definition of a function; domain/codomain/range; counting all functions mⁿ; injective/surjective/bijective definitions; counting injective P(m, n) (0 if n>m); counting surjective via inclusion–exclusion; bijections = n! and invertibility; composition `(f ∘ g)(x) = f(g(x))` and right-to-left order.

**Extension (useful, not core):** inverse functions in detail; cardinality and countability; isomorphisms; permutations as bijections; Stirling numbers (surjections onto unlabeled boxes); partial functions.

## Links

- Derivation: `../derivations/functions-injections-surjections.md`
- Formula explorer: `../formula-explorer/functions.md`
- Topic guide: `../../content/topics/functions.md`
