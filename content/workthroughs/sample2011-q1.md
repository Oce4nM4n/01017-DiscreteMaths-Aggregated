# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 1

**Question id:** sample2011-q1
**Topic:** counting
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** A = 1/2, B = 1/2

## Search keywords

partial fractions, partial fraction decomposition, generating function, coefficient, geometric series, 1/(1-2x), 1/(1+2x), solve for A and B, difference of squares, counting

## The question

**Danish (original):**

1. Skriv 1/(1 − 4x^2) på formen A/(1 − 2x) + B/(1 + 2x) for visse tal A og B.

**English restatement:**

Write 1/(1 − 4x²) in the form A/(1 − 2x) + B/(1 + 2x) for certain numbers A and B. Find the values of A and B.

## Recognise this type

This is a partial-fractions question that sits inside the counting topic because generating functions are used to encode counting sequences. The giveaways are:

- a rational expression like 1/(1 − 4x²),
- a request to rewrite it "på formen ..." ("in the form ...") as A/(1 − 2x) + B/(1 + 2x),
- the denominator factorises as a difference of squares: 1 − 4x² = (1 − 2x)(1 + 2x).

The formula family that applies is partial fraction decomposition followed by geometric-series expansion: 1/(1 − cx) = Σ cⁱxⁱ, which lets you read off coefficients aᵢ — that is exactly what question 2 does with this result. So this question is the "split the fraction" half of a generating-function problem.

## Why this method

Partial fraction decomposition reverses adding fractions: instead of combining A/(1 − 2x) + B/(1 + 2x) into a single fraction, we split one fraction into two simpler pieces whose denominators are the factors of the original denominator. Multiplying both sides by the common denominator clears the fractions and gives a polynomial identity

1 = A(1 + 2x) + B(1 − 2x)

that must hold for every x. We can then choose convenient x values — the roots x = 1/2 and x = −1/2 — to kill one term at a time and solve for A and B separately. This works because if two polynomials agree for enough values of x, they are identical, so two well-chosen substitutions determine both unknowns.

## Step-by-step solution

1. Factor the denominator using the difference of squares:

   1 − 4x² = (1 − 2x)(1 + 2x)

2. Set up the decomposition with unknown constants A and B:

   1/((1 − 2x)(1 + 2x)) = A/(1 − 2x) + B/(1 + 2x)

3. Multiply both sides by the full denominator (1 − 2x)(1 + 2x) to clear fractions:

   1 = A(1 + 2x) + B(1 − 2x)

4. Solve for A: substitute x = 1/2, which makes the B term vanish:

   1 = A(1 + 2·1/2) + B(0) = 2A,  so  A = 1/2

5. Solve for B: substitute x = −1/2, which makes the A term vanish:

   1 = A(0) + B(1 − 2·(−1/2)) = B(2),  so  B = 1/2

6. Check by recombining the fractions:

   1/2 · 1/(1 − 2x) + 1/2 · 1/(1 + 2x)
   = 1/2 · [(1 + 2x) + (1 − 2x)] / ((1 − 2x)(1 + 2x))
   = 1/2 · [2 / (1 − 4x²)]
   = 1/(1 − 4x²)  ✓

7. **Answer:** A = 1/2, B = 1/2.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Partial fraction decomposition**
  - Formula: 1/((1 − 2x)(1 + 2x)) = A/(1 − 2x) + B/(1 + 2x)  ⟺  1 = A(1 + 2x) + B(1 − 2x)
  - Variables: A, B are constants to find; x is the formal variable.
  - Condition: the denominator factorises into distinct linear factors, here (1 − 2x) and (1 + 2x).
  - When to use: when you need to split a rational generating function into simpler pieces whose series you already know.
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

- **Geometric series**
  - Formula: 1/(1 − cx) = Σᵢ₌₀^∞ cⁱxⁱ = 1 + cx + c²x² + …
  - Variables: c is a constant; x is the indeterminate.
  - Condition: as an analytic series |cx| < 1; as a generating function it is treated formally, so no convergence restriction is needed.
  - When to use: expanding each partial fraction into a power series so coefficients can be extracted (used in question 2).
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

- **Difference of squares**
  - Formula: 1 − 4x² = (1 − 2x)(1 + 2x)
  - When to use: factorising the denominator before setting up partial fractions.
  - Link: [Counting topic guide](../topics/counting.md), [Counting cheatsheet](../cheatsheets/counting.md)

### Formulae used

Partial fraction decomposition; geometric series 1/(1 − cx) = Σ cⁱxⁱ; coefficient extraction (question 2); difference of squares 1 − 4x² = (1 − 2x)(1 + 2x).

## Common traps

- **Sign errors:** the denominator factor is (1 + 2x), so substitutions and signs must be handled carefully — x = −1/2 makes (1 − 2x) = 2, not −2.
- **Forgetting to multiply by the full denominator** before substituting — without this step you would be dividing by zero at the roots.
- **Choosing x values that don't isolate an unknown** — you must substitute a root of one of the factors (1 − 2x or 1 + 2x).
- **Assuming A and B must be different** — by symmetry here A = B = 1/2; don't force them apart.
- **Not checking by recombining** — recombining the two fractions should return exactly 1/(1 − 4x²).

## If the condition changed

- **Numerator doubled:** For 2/(1 − 4x²) the same decomposition gives A = B = 1 — every result scales linearly with the numerator.
- **Different base:** For 1/(1 − 9x²) = 1/((1 − 3x)(1 + 3x)), substituting x = 1/3 and x = −1/3 again gives A = B = 1/2 (the 1/2 values are independent of c for 1/(1 − c²x²)), but the series in question 2 would become aᵢ = (1/2)(3ⁱ + (−3)ⁱ).
- **Different split:** If you wrote 1/(1 − 4x²) = A/(1 − 2x) − B/(1 + 2x) you would get A = 1/2, B = −1/2 — the sign is attached to the term, so keep the form in the question fixed.

## Related

- Topic guide: [Counting](../topics/counting.md)
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Next part: [Sample Exam 1, question 2](sample2011-q2.md) — expands this decomposition into the power series Σ aᵢxⁱ
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 1
