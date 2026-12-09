# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 2

**Question id:** sample2011-q2
**Topic:** counting
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** $a_i = \frac{1}{2}(2^i + (-2)^i)$

## Search keywords

geometric series, power series, coefficient extraction, a_i, generating function, 1/(1-2x), 1/(1+2x), partial fractions, counting, sequence, (-2)^i, even and odd coefficients

## The question

**Danish (original):**

2. Bestem en talfølge a0, a1, a2, ... således at $1/(1-4x^2) = \sum_{i=0}^{\infty} a_i x^i$.

**English restatement:**

Determine a sequence a₀, a₁, a₂, ... such that 1/(1 − 4x²) = Σᵢ₌₀^∞ aᵢxⁱ. Find a formula for the general coefficient aᵢ.

## Recognise this type

This is a generating-function / coefficient-extraction question in the counting topic. The giveaways are:

- an equality between a rational function and a power series: 1/(1 − 4x²) = Σ aᵢxⁱ,
- "bestem en talfølge" (determine a sequence): you are asked for the coefficient sequence of a generating function,
- the rational function was just split into partial fractions in question 1.

The formula family that applies: the geometric series 1/(1 − cx) = Σ cⁱxⁱ, plus linearity of power series (the coefficient of a sum is the sum of the coefficients). Partial fractions from question 1 turn one unknown fraction into two pieces we already know how to expand.

## Why this method

A generating function encodes a sequence in its coefficients: f(x) = Σ aᵢxⁱ means aᵢ is exactly the coefficient of xᵢ in f. If f is written as a sum of pieces whose expansions we know, the coefficient of xⁱ in the sum is the sum of the coefficients — power series add term by term (linearity). Here:

1/(1 − 4x²) = (1/2)·1/(1 − 2x) + (1/2)·1/(1 + 2x)

so aᵢ = (1/2)·(coefficient of xⁱ in 1/(1 − 2x)) + (1/2)·(coefficient of xⁱ in 1/(1 + 2x)).

The geometric series formula gives those coefficients directly: 1/(1 − 2x) = Σ 2ⁱxⁱ contributes 2ⁱ, and 1/(1 + 2x) = 1/(1 − (−2x)) = Σ (−2)ⁱxⁱ contributes (−2)ⁱ. Hence aᵢ = (1/2)(2ⁱ + (−2)ⁱ).

We treat x as a formal symbol here, so convergence (|2x| < 1) is never an issue — generating functions are algebraic objects, not functions we plug numbers into.

## Step-by-step solution

1. From question 1:

   1/(1 − 4x²) = (1/2)·1/(1 − 2x) + (1/2)·1/(1 + 2x)

2. Expand the first piece as a geometric series with c = 2:

   1/(1 − 2x) = Σᵢ₌₀^∞ 2ⁱxⁱ = 1 + 2x + 4x² + 8x³ + …

3. Expand the second piece, writing 1 + 2x = 1 − (−2x), so c = −2:

   1/(1 + 2x) = 1/(1 − (−2x)) = Σᵢ₌₀^∞ (−2)ⁱxⁱ = 1 − 2x + 4x² − 8x³ + …

4. Multiply each series by 1/2 and add them:

   1/(1 − 4x²) = Σᵢ₌₀^∞ [(1/2)·2ⁱ + (1/2)·(−2)ⁱ] xⁱ

5. Match the coefficient of xⁱ with the definition 1/(1 − 4x²) = Σ aᵢxⁱ:

   aᵢ = (1/2)(2ⁱ + (−2)ⁱ)

6. Sanity checks:

   - a₀ = (1/2)(1 + 1) = 1 ✓ — the constant term of 1/(1 − 4x²) is 1.
   - a₁ = (1/2)(2 − 2) = 0 ✓ — the original fraction has no x term (only even powers).
   - a₂ = (1/2)(4 + 4) = 4 ✓ — expanding 1/(1 − 4x²) = 1 + 4x² + 16x⁴ + … gives 4 for x².
   - a₃ = (1/2)(8 − 8) = 0 ✓ — all odd coefficients vanish.

**Answer:** $a_i = \frac{1}{2}(2^i + (-2)^i)$, with aᵢ = 0 for odd i and aᵢ = 2ⁱ for even i.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Geometric series**
  - Formula: 1/(1 − cx) = Σᵢ₌₀^∞ cⁱxⁱ
  - Variables: c is a constant; x is the indeterminate.
  - Condition: |cx| < 1 as an analytic series; as a generating function, formal — no restriction needed.
  - When to use: expanding any fraction of the form 1/(linear expression in x) into a power series.
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

- **Linearity of power series**
  - Formula: if f(x) = Σ aᵢxⁱ and g(x) = Σ bᵢxⁱ, then αf(x) + βg(x) = Σ (αaᵢ + βbᵢ)xⁱ
  - Variables: α, β are constants; aᵢ, bᵢ are coefficient sequences.
  - Condition: none (formal power series).
  - When to use: combining partial-fraction pieces into one coefficient formula.
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

- **Coefficient extraction from partial fractions**
  - Formula: from f(x) = A/(1 − 2x) + B/(1 + 2x), the coefficient is aᵢ = A·2ⁱ + B·(−2)ⁱ
  - Variables: A, B are the partial-fraction constants; i ≥ 0.
  - Condition: the two denominators must be 1 − 2x and 1 + 2x (as obtained in question 1).
  - When to use: reading the sequence aᵢ directly off a decomposed generating function.
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

### Formulae used

Geometric series 1/(1 − cx) = Σ cⁱxⁱ; linearity of power series; coefficient extraction aᵢ = (1/2)(2ⁱ + (−2)ⁱ); partial fractions from question 1.

## Common traps

- **Sign error on the second piece:** 1/(1 + 2x) = 1/(1 − (−2x)) gives (−2)ⁱ, whose sign alternates — do not write +2ⁱ for both pieces.
- **Forgetting the factor 1/2:** each piece is weighted by 1/2 from the partial fractions in question 1.
- **Confusing aᵢ with f(i):** aᵢ is the coefficient of xⁱ in the series, not the value of the function at x = i.
- **Missing that odd coefficients vanish:** since 1/(1 − 4x²) contains only even powers of x, a₁ = a₃ = … = 0, which the formula correctly gives because 2ⁱ + (−2)ⁱ = 0 for odd i.

## If the condition changed

- **Different base:** For 1/(1 − 9x²), question 1's decomposition still gives A = B = 1/2, so aᵢ = (1/2)(3ⁱ + (−3)ⁱ) — odd coefficients still vanish, and a₂ = 9.
- **Changed weighting:** If the decomposition were A/(1 − 2x) + B/(1 + 2x) with A = 1, B = 0, then aᵢ = 2ⁱ only — you would lose the cancellation that makes odd terms zero.
- **Numerator changed:** For x/(1 − 4x²) = Σ aᵢxⁱ, shift indices: x/(1 − 4x²) = Σ 4ᵏx²ᵏ⁺¹, so aᵢ = 4ᵏ when i = 2k+1 (odd) and 0 when i is even — the roles of even and odd swap.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Previous part: [Sample Exam 1, question 1](sample2011-q1.md) — the partial fractions used in step 1
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 2
