# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 3

**Question id:** sample2011-q3
**Topic:** number-theory
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** sfd(110, 38) = 2, r = 9, s = -26

## Search keywords

gcd, greatest common divisor, sfd (største fælles divisor), extended Euclidean algorithm, Bézout, back-substitution, linear combination, 110, 38, number theory, r*110 + s*38, extended euclidean

## The question

**Danish (original):**

1. Udfør Euklids udvidede algoritme på tallene 110 og 38. Find sfd(110, 38) og tal r og s så sfd(110, 38) = r · 110 + s · 38.

**English restatement:**

Run the extended Euclidean algorithm on the numbers 110 and 38. Find gcd(110, 38) ("sfd") and integers r and s such that gcd(110, 38) = r · 110 + s · 38.

## Recognise this type

This is a number-theory question about the extended Euclidean algorithm and Bézout's identity. The giveaways are:

- "Euklids udvidede algoritme" (extended Euclidean algorithm),
- "sfd(110, 38)" = greatest common divisor of 110 and 38,
- a request for a linear combination r · a + s · b equal to the gcd.

The method family that applies: Euclid's algorithm (repeated division with remainder) to find the gcd, then back-substitution (or tracking coefficient columns through the divisions) to express the gcd as s·a + t·b. Related facts in the same family: gcd(a,b)·lcm(a,b) = |ab|, and Euclid's lemma (prime p | ab ⇒ p | a or p | b) — which applies only to primes.

## Why this method

The Euclidean algorithm preserves the gcd at every step: gcd(a, b) = gcd(b, a mod b). Reason: any common divisor of a and b also divides a − qb = a mod b, and conversely any divisor of b and a mod b divides a = qb + (a mod b). So the set of common divisors is unchanged, and the greatest one is unchanged. Repeating the division makes the numbers strictly smaller until the remainder is 0; the last nonzero remainder is the gcd.

Bézout's identity then guarantees that gcd(a, b) can be written as an integer combination s·a + t·b. Back-substitution finds concrete coefficients: each remainder is rewritten as a combination of a and b using the previous division equations, until the gcd is expressed in terms of the original numbers. A key fact used throughout this topic: every integer combination r·a + s·b is a multiple of gcd(a, b), and gcd(a, b) itself is the smallest positive such combination — which is exactly what question 4 builds on.

## Step-by-step solution

**Phase 1 — Euclidean algorithm (division with remainder, 0 ≤ r < |b|):**

1. 110 = 2 · 38 + 34   →  gcd(110, 38) = gcd(38, 34)
2. 38 = 1 · 34 + 4      →  gcd(38, 34) = gcd(34, 4)
3. 34 = 8 · 4 + 2       →  gcd(34, 4) = gcd(4, 2)
4. 4 = 2 · 2 + 0        →  stop: remainder 0

The last nonzero remainder is 2, so **sfd(110, 38) = gcd(110, 38) = 2**.

**Phase 2 — Back-substitution (Bézout coefficients):**

From step 3:  2 = 34 − 8 · 4

From step 2:  4 = 38 − 1 · 34, so substitute:

2 = 34 − 8 · (38 − 1 · 34)
  = 34 − 8 · 38 + 8 · 34
  = 9 · 34 − 8 · 38

From step 1:  34 = 110 − 2 · 38, so substitute:

2 = 9 · (110 − 2 · 38) − 8 · 38
  = 9 · 110 − 18 · 38 − 8 · 38
  = 9 · 110 − 26 · 38

So **r = 9** (multiplies 110) and **s = −26** (multiplies 38).

**Check:** 9 · 110 + (−26) · 38 = 990 − 988 = 2 ✓

**Answer:** sfd(110, 38) = 2, r = 9, s = −26, i.e. 2 = 9 · 110 − 26 · 38.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Division with remainder**
  - Formula: a = bq + r,  0 ≤ r < |b|
  - Variables: a = dividend, b = divisor, q = quotient, r = remainder.
  - Condition: b ≠ 0; the remainder is nonnegative and strictly smaller than |b|.
  - When to use: every step of the Euclidean algorithm.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Gcd preservation**
  - Formula: gcd(a, b) = gcd(b, a mod b)
  - Variables: a, b integers, not both zero.
  - Condition: none beyond b ≠ 0 for the mod step.
  - When to use: justifies repeating the division until the remainder is 0.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Bézout's identity**
  - Formula: gcd(a, b) = s · a + t · b for some integers s, t
  - Variables: s, t are the Bézout coefficients (not unique).
  - Condition: a, b not both zero.
  - When to use: extended Euclidean algorithm; expressing the gcd as a linear combination.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Gcd–lcm product**
  - Formula: gcd(a, b) · lcm(a, b) = |ab|
  - Variables: a, b nonzero integers.
  - Condition: follows from prime factorisation — each prime's exponent is split between the gcd (minimum) and the lcm (maximum).
  - When to use: moving between gcd and lcm questions.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Linear-combination fact**
  - Formula: every r · a + s · b is a multiple of gcd(a, b); gcd(a, b) is the smallest positive such combination.
  - When to use: deciding whether an equation like r · 110 + s · 38 = 1 has solutions (question 4).
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

- **Euclid's lemma (prime-only)**
  - Formula: if prime p | ab, then p | a or p | b.
  - Condition: p must be prime; it fails for composite divisors.
  - When to use: divisibility arguments involving primes — do not use it for composite numbers.
  - Link: [Number Theory topic guide](../topics/number-theory.md), [Number Theory cheatsheet](../cheatsheets/number-theory.md)

### Formulae used

Division with remainder a = bq + r; gcd(a, b) = gcd(b, a mod b); Bézout gcd(a, b) = s·a + t·b; gcd·lcm = |ab|; every linear combination r·a+s·b is a multiple of gcd(a, b).

## Common traps

- **Remainder sign:** the remainder must satisfy 0 ≤ r < |b| — a negative remainder is wrong, even if it "works" arithmetically.
- **Arithmetic slips in back-substitution:** keep parentheses when substituting, e.g. 34 − 8 · (38 − 34) = 9 · 34 − 8 · 38, not 34 − 8·38 − 34.
- **Mixing up r and s:** r multiplies 110 (here r = 9), s multiplies 38 (here s = −26).
- **Forgetting to verify:** always check 9 · 110 − 26 · 38 = 990 − 988 = 2.
- **Applying Euclid's lemma to composites:** Euclid's lemma (p | ab ⇒ p | a or p | b) is valid only for prime p — 2 is prime, but 4 or 6 would not work this way.

## If the condition changed

- **Smaller second number:** For (110, 36): 110 = 3 · 36 + 2, so gcd = 2 immediately and 2 = 110 − 3 · 36, giving r = 1, s = −3 — far fewer steps.
- **Coprime pair:** For (110, 37): gcd(110, 37) = 1, and extended Euclid gives r · 110 + s · 37 = 1 — then 110 has a multiplicative inverse modulo 37, which is what you need to solve linear congruences.
- **Bigger numbers:** the same two-phase method scales; the bookkeeping gets longer but the idea (divide, then back-substitute) is identical.

## Related

- Topic guide: [Number Theory](../topics/number-theory.md)
- Cheatsheet: [Number Theory](../cheatsheets/number-theory.md)
- Next part: [Sample Exam 1, question 4](sample2011-q4.md) — uses gcd(110, 38) = 2 to decide whether 1 = r · 110 + s · 38 is solvable
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 3
