# Theory — Induction & recursion

## Purpose

**Mathematical induction** is a method for proving that a statement holds for every natural number. **Recursion** is a method for defining a function or sequence in terms of itself. The two rest on the same idea: a **base** (the simplest case) plus a **step** (how to go from one case to the next).

**Why it matters.** Induction is the standard tool for proving formulas that involve "for all n" — sums, inequalities, divisibility, recursive sequences, correctness of algorithms. Recursion is how sequences (factorial, Fibonacci), data structures (lists, trees), and many algorithms are defined. Understanding both lets you prove statements about infinite collections using only finite reasoning, and it connects directly to computer science (recursive functions, loops, correctness).

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `P(n)` | A proposition (statement) that depends on an integer n | "n² ≥ n" |
| `ℕ` | The natural numbers `{0, 1, 2, …}` (or `{1, 2, 3, …}`; state your convention) | — |
| Base case | The starting case, usually `P(0)` or `P(1)` | Prove `P(1)` directly |
| Inductive hypothesis | The assumption `P(n)` (or `P(0)…P(n)` in strong induction) used in the step | Assume the formula holds for n |
| Inductive step | Showing `P(n) → P(n+1)` | Derive `P(n+1)` from `P(n)` |
| `f(n)` | A recursively defined function | `f(0) = 1, f(n) = 2·f(n−1)` |
| `Σ` | Summation | `Σₖ₌₀ⁿ f(k)` |

## Core syllabus

### 1. The principle of (weak) induction

To prove `∀n ∈ ℕ, P(n)`:

1. **Base case:** prove `P(0)` (or `P(1)`, depending on where you start).
2. **Inductive step:** assume `P(n)` is true for an arbitrary n (this is the **inductive hypothesis**), and prove `P(n + 1)`.

If both hold, then `P(n)` is true for all n ≥ the base.

*Why it works (the intuition):* The natural numbers are **well-ordered**: every non-empty set of natural numbers has a smallest element. Suppose P(n) were false for some n. Then there is a smallest counterexample n₀. The base case rules out n₀ = 0 (or 1). For n₀ > 0, n₀ − 1 is a smaller natural number, so P(n₀ − 1) is true (by minimality of n₀). But the inductive step says `P(n₀ − 1) → P(n₀)`, so P(n₀) is true — contradiction. Therefore there is no counterexample, and P holds for all n.

Think of it as an infinite row of dominoes: the base case knocks over the first domino, and the inductive step guarantees that if domino n falls, domino n+1 falls. So all dominoes fall.

### 2. Strong induction

**Strong induction:** to prove `∀n, P(n)`:
1. **Base case:** prove `P(0)` (and sometimes the first few cases).
2. **Inductive step:** assume `P(0), P(1), …, P(n)` are all true, and prove `P(n + 1)`.

The difference from weak induction: in the step you may use *any or all* of the previous cases, not just the immediately preceding one.

*When to use strong induction:* when `P(n + 1)` depends on several earlier values (e.g., `P(n+1)` uses `P(n)` and `P(n−1)`), or when you cannot reduce `n+1` cleanly to just `n`. Classic examples: Fibonacci numbers, factoring integers into primes, divide-and-conquer recurrences.

Strong induction and weak induction are logically equivalent — either can prove what the other can — but strong induction is more convenient when the step needs multiple earlier cases.

### 3. Recursive definitions

A **recursive definition** defines something in terms of simpler versions of itself, with a base case to stop:

- **Base:** define the simplest value(s) directly.
- **Rule:** define `f(n)` in terms of `f(0), …, f(n−1)` (or `f(n−1)`, `f(n−2)`).

Example:
$$f(0) = 1,\qquad f(n) = 2 \cdot \sum_{k=0}^{n-1} f(k).$$

This defines f(0), then f(1) from f(0), f(2) from f(0) and f(1), and so on. Every value is well-defined because it only depends on smaller indices, which eventually reach the base.

Other familiar recursive definitions:
- Factorial: `0! = 1`, `n! = n · (n−1)!`.
- Fibonacci: `F(0) = 0`, `F(1) = 1`, `F(n) = F(n−1) + F(n−2)` (needs two bases because the step looks back two steps).

### 4. Structural induction (brief)

Structural induction proves properties of recursively defined **structures** (strings, trees, formulas, lists) rather than numbers:
- **Base:** prove the property for the simplest structure (empty string, single node, atomic formula).
- **Step:** prove that if the property holds for the pieces used to build a structure, it holds for the structure built from them.

It is induction on the way the object is constructed, exactly analogous to induction on n.

## Intuition & why

**Why induction is valid:** It is not magic — it follows from well-ordering of ℕ (above). The base case gets you started; the step lets you climb one rung at a time. Together they cover every natural number, no matter how large, because every n is reached by starting at the base and applying the step repeatedly.

**Why you may assume P(n) in the step:** The inductive hypothesis is not "assuming what you want to prove" in a circular way. You are proving a conditional: *if* P(n) holds *then* P(n+1) holds. Combined with the base (P(0) is actually true), this chains up: P(0) → P(1) → P(2) → … You never assume P(n+1); you derive it from P(n).

**Why the base case is essential:** Without it, the step alone proves nothing. Example of failure: "prove" `P(n): n = n + 1` for all n. The step "assume n = n+1, add 1 to both sides → n+1 = n+2, so P(n+1)" works! But there's no true base case, so the conclusion is false. The step preserves truth; the base provides the starting truth. Both are needed.

**Why strong induction allows multiple predecessors:** Some statements about n+1 naturally depend on n and n−1 (Fibonacci) or on n/2 (divide-and-conquer). Weak induction forces you to re-derive those dependencies; strong induction lets you assume all earlier cases at once.

**Why recursion needs a base case:** Without a base, the definition never bottoms out — f(1) depends on f(0) depends on f(−1)… circular or infinite. The base case anchors the definition so every value is computable in finitely many steps.

**Where multiplication/subtraction/symmetry appear:** Recurrence relations often involve multiplying by a constant (`f(n) = c·f(n−1)` gives geometric growth cⁿ), subtracting indices (looking back), and summing over previous values (symmetry across earlier cases). These patterns show up in counting and algorithm analysis.

## Worked examples

### Example 1 — Computing a recursively defined function

Given `f(0) = 1` and `f(n) = 2 · Σₖ₌₀ⁿ⁻¹ f(k)`, find f(4).

Compute step by step:
- `f(0) = 1`
- `f(1) = 2 · f(0) = 2 · 1 = 2`
- `f(2) = 2 · (f(0) + f(1)) = 2 · (1 + 2) = 6`
- `f(3) = 2 · (f(0) + f(1) + f(2)) = 2 · (1 + 2 + 6) = 2 · 9 = 18`
- `f(4) = 2 · (f(0) + f(1) + f(2) + f(3)) = 2 · (1 + 2 + 6 + 18) = 2 · 27 = 54`

So **f(4) = 54**.

Notice the pattern 1, 2, 6, 18, 54 — each term (from f(1) on) is 3 times the previous. This is because `f(n) = 2·Σₖ₌₀ⁿ⁻¹ f(k)` and `f(n−1) = 2·Σₖ₌₀ⁿ⁻² f(k)`, so `f(n) − f(n−1) = 2·f(n−1)`, i.e. `f(n) = 3·f(n−1)` for n ≥ 2. You could prove this by induction — induction and recursion are two sides of the same coin.

### Example 2 — Proving a closed form by induction

Given `f(0) = 6` and `f(n+1) = 4·f(n) − 3`, prove `f(n) = 1 + 5·4ⁿ` for all n ≥ 0.

**Base case (n = 0):** `f(0) = 6`, and `1 + 5·4⁰ = 1 + 5·1 = 6`. ✓

**Inductive step:** Assume `f(n) = 1 + 5·4ⁿ` (inductive hypothesis). Show `f(n+1) = 1 + 5·4ⁿ⁺¹`.

$$f(n+1) = 4·f(n) − 3 = 4(1 + 5·4ⁿ) − 3 = 4 + 20·4ⁿ − 3 = 1 + 20·4ⁿ.$$

Now `20·4ⁿ = 5·4·4ⁿ = 5·4ⁿ⁺¹`, so
$$f(n+1) = 1 + 5·4^{n+1}.$$

This is exactly the desired form for n+1. ✓

By induction, `f(n) = 1 + 5·4ⁿ` for all n ≥ 0.

### Example 3 — Strong induction: every integer > 1 is a product of primes

Claim: Every integer n > 1 can be written as a product of primes.

**Base case (n = 2):** 2 is prime, so it is a (one-prime) product. ✓

**Inductive step:** Assume every integer `2, 3, …, n` is a product of primes. Consider `n + 1`.
- If `n + 1` is prime, done.
- If `n + 1` is composite, then `n + 1 = a·b` with `2 ≤ a, b ≤ n`. By the inductive hypothesis (strong — we assume it for *all* values up to n, including a and b), both a and b are products of primes. Therefore `n + 1 = a·b` is a product of primes. ✓

We needed **strong** induction here because when `n + 1 = a·b`, the factors a and b can be *any* smaller numbers, not just n. Weak induction (assuming only P(n)) would not give us information about a and b. ✓

### Example 4 — Sum formula by induction

Prove `1 + 2 + … + n = n(n+1)/2` for all n ≥ 1.

**Base (n = 1):** LHS = 1; RHS = `1·2/2 = 1`. ✓

**Inductive step:** assume `1 + … + n = n(n+1)/2`. Show `1 + … + (n+1) = (n+1)(n+2)/2`.

$$1 + 2 + … + n + (n+1) = \frac{n(n+1)}{2} + (n+1) = (n+1)\left(\frac{n}{2} + 1\right) = (n+1)\frac{n+2}{2}.$$

This matches the formula with n replaced by n+1. ✓ By induction, the formula holds for all n ≥ 1.

### Example 5 — A divisibility proof by induction

Prove `3 | (n³ − n)` for all n ≥ 0 (i.e., n³ − n is always divisible by 3).

**Base (n = 0):** `0³ − 0 = 0`, and 3 | 0. ✓

**Inductive step:** assume `3 | (n³ − n)`, i.e. `n³ − n = 3k`. Show `3 | ((n+1)³ − (n+1))`.

$$(n+1)^3 − (n+1) = (n³ + 3n² + 3n + 1) − n − 1 = (n³ − n) + 3n² + 3n = 3k + 3(n² + n) = 3(k + n² + n),$$
which is divisible by 3. ✓

So `n³ − n` is divisible by 3 for all n. (In fact n³ − n = (n−1)·n·(n+1), the product of three consecutive integers, one of which is divisible by 3 — a non-inductive view of the same fact.)

## Connections — how induction & recursion link to other topics

- **Logic:** Induction is a logical principle justified by well-ordering; the inductive step is an implication `P(n) → P(n+1)` proven for all n. Strong induction is itself a quantified statement `∀n ((∀k≤n P(k)) → P(n+1)) → ∀n P(n)`.
- **Number theory:** Divisibility proofs (Example 5), properties of gcd, and correctness of Euclid's algorithm all use induction. The fundamental theorem of arithmetic uses strong induction.
- **Functions:** Recursively defined functions (factorial, Fibonacci, Example 1) are functions whose values are built from earlier values. Closed forms (Example 2) turn recursion into a direct formula.
- **Counting:** Many counting sequences satisfy recurrences (Fibonacci counts tilings; derangements satisfy `Dₙ = (n−1)(Dₙ₋₁ + Dₙ₋₂)`), and induction verifies counting formulas.
- **Congruences:** Induction can prove divisibility and modular patterns (e.g., `aⁿ ≡ ...`).
- **Computer science:** Recursive algorithms, loop invariants, and correctness proofs all use induction. Structural induction proves properties of trees, lists, and expressions.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Forgetting the base case | The step seems to do all the work | Always write and check the base case explicitly. |
| Assuming P(n+1) instead of deriving it | Circular reasoning | Assume P(n) (or P(0)…P(n)), derive P(n+1) from it. |
| Off-by-one in the base | Starting at 0 when the statement is for n ≥ 1 | Match the base to the range: if P(n) is claimed for n ≥ 1, base is n = 1. |
| Using weak induction when strong is needed | P(n+1) needs P(n−1) or earlier | If the step looks back more than one step, use strong induction. |
| Using strong induction when simple suffices | Overkill | Fine logically, but weak induction is simpler when only P(n) is needed. |
| Algebra mistakes in the inductive step | Expanding `n+1` expressions carelessly | Write `P(n+1)` explicitly, substitute the hypothesis, simplify carefully, and check it matches. |
| Thinking the inductive hypothesis is "assuming the conclusion" | Confusing a conditional with an assertion | You prove `P(n) → P(n+1)`, not `P(n+1)` outright. The base makes it real. |

## Core vs extension

**Core (examined):** weak induction (base + `P(n) → P(n+1)`); strong induction (base + assume all previous, prove next); when to use each; recursive definitions with base and rule; structural induction (idea; base on simplest structure, step on construction rules); the well-ordering intuition for why induction works.

**Extension (useful, not core):** transfinite induction; well-founded recursion beyond ℕ; loop invariants and program correctness; recurrence relations solved by characteristic equations (master theorem territory); inductive definitions of syntax (formulas, terms).

## Links

- Topic guide: `../../content/topics/induction-and-recursion.md`
