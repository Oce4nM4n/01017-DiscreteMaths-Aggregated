# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 4

**Question id:** sample2011-q4
**Topic:** number-theory
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Nej

## Search keywords

linear combination, solvable, solvability, gcd, greatest common divisor, sfd, 110, 38, Bézout, number theory, divisibility, "nej", no solution, multiple of gcd

## The question

**Danish (original):**

2. Findes der heltal r og s så 1 = r · 110 + s · 38?

**English restatement:**

Do there exist integers r and s such that 1 = r · 110 + s · 38? Answer: Nej (No).

## Recognise this type

This is a number-theory solvability question about linear combinations. The giveaways are:

- "Findes der heltal" (do there exist integers),
- a linear combination r · a + s · b set equal to a constant (here 1),
- Bézout territory: which values can be written as r · a + s · b?

The deciding rule: c = r · a + s · b has integer solutions **if and only if gcd(a, b) divides c**. Everything hinges on the gcd computed in question 3.

## Why this method

Every integer combination r · a + s · b is a multiple of gcd(a, b): since gcd(a, b) divides both a and b, it divides any combination of them. Conversely, Bézout's identity says gcd(a, b) itself is such a combination (gcd = s·a + t·b), and multiplying by any integer gives every multiple of the gcd. So the set of all values r · a + s · b can take is exactly the set of multiples of gcd(a, b).

Therefore 1 = r · 110 + s · 38 is solvable **iff gcd(110, 38) divides 1**. From question 3, gcd(110, 38) = 2, and 2 does not divide 1 — so no such integers exist. An equivalent, concrete way to see it: r · 110 + s · 38 = 2(55r + 19s) is always even, while 1 is odd.

## Step-by-step solution

1. Compute gcd(110, 38) — from question 3:

   110 = 2 · 38 + 34
   38 = 1 · 34 + 4
   34 = 8 · 4 + 2

   The last nonzero remainder is 2, so gcd(110, 38) = 2.

2. Apply the general fact: every combination r · 110 + s · 38 is a multiple of gcd(110, 38) = 2 — i.e. it is always even.

3. The target on the left-hand side is 1, which is odd — not divisible by 2.

4. Therefore no integers r, s satisfy the equation.

5. Equivalently, by the solvability rule: solvable iff gcd(110, 38) | 1, but 2 ∤ 1, so unsolvable.

**Answer:** Nej — no such integers r and s exist.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Division with remainder**
  - Formula: a = bq + r,  0 ≤ r < |b|
  - Variables: a = dividend, b = divisor, q = quotient, r = remainder.
  - Condition: b ≠ 0.
  - When to use: computing the gcd in step 1 (carried over from question 3).
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Gcd preservation**
  - Formula: gcd(a, b) = gcd(b, a mod b)
  - When to use: justifies the Euclidean-algorithm steps in step 1.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Bézout's identity**
  - Formula: gcd(a, b) = s · a + t · b for some integers s, t
  - When to use: shows the gcd itself is a linear combination, hence every multiple of the gcd is too.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Solvability of linear combinations**
  - Formula: c = r · a + s · b has an integer solution ⟺ gcd(a, b) | c
  - Variables: a, b, c integers, a and b not both zero; r, s the unknowns.
  - Condition: none beyond gcd defined.
  - When to use: the core test in this question — decide existence without finding r and s.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Linear-combination fact**
  - Formula: every r · a + s · b is a multiple of gcd(a, b).
  - When to use: the parity argument r · 110 + s · 38 = 2(55r + 19s).
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Gcd–lcm product**
  - Formula: gcd(a, b) · lcm(a, b) = |ab|
  - When to use: related gcd/lcm conversions in this topic (not needed for the final answer here).
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

### Formulae used

Division with remainder; gcd(a, b) = gcd(b, a mod b); Bézout gcd(a, b) = s·a + t·b; linear-combination solvability c = r·a + s·b ⟺ gcd(a, b) | c; every linear combination is a multiple of gcd(a, b); gcd·lcm = |ab|.

## Common traps

- **Answering "yes" just because Bézout exists:** Bézout guarantees some combination equals the gcd — here 2 — not every integer. Only multiples of the gcd are reachable.
- **Computing the wrong thing:** don't argue "1 is not a multiple of 110 or 38" — combinations can be smaller than the inputs (here the reachable values are multiples of 2, including 2 itself).
- **Confusing this with Euclid's lemma:** Euclid's lemma (p | ab ⇒ p | a or p | b) applies only to primes. The relevant fact here is the gcd/linear-combination fact, valid for all integers.
- **Sign errors:** they don't affect existence here, but they matter if you later need actual values of r and s (as in question 3).

## If the condition changed

- **Target 2 instead of 1:** 2 = 9 · 110 − 26 · 38 from question 3, so yes — solvable, since gcd = 2 divides 2.
- **Target 3:** gcd = 2 does not divide 3 (3 is odd), so no solutions.
- **Coprime pair (110, 37):** gcd(110, 37) = 1, and 1 divides every integer c, so **every** target c is solvable: c = (cr) · 110 + (cs) · 37 where 1 = r · 110 + s · 37 from extended Euclid.
- **Different target with same pair:** any even target is solvable (it's a multiple of 2); any odd target is not.

## Related

- Topic guide: [Number Theory](../topics/number-theory.md)
- Cheatsheet: [Number Theory](../cheatsheets/number-theory.md)
- Previous part: [Sample Exam 1, question 3](sample2011-q3.md) — computes gcd(110, 38) = 2, used in step 1
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 4
