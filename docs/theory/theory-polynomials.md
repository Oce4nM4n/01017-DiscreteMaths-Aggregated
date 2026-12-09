# Theory — Polynomials

## Purpose

Polynomials are expressions built from variables and coefficients using addition,
subtraction and multiplication. The division algorithm, factor theorem and
Euclidean gcd let us find roots, factor polynomials, and reason about divisibility
— the polynomial analogue of integer arithmetic.

## Notation

| Symbol | Meaning |
|---|---|
| `F[x]` | polynomials with coefficients in field F |
| `deg(p)` | degree of p = highest power with nonzero coefficient |
| `p | q` | p divides q: q = p·r for some polynomial r |
| `gcd(p,q)` | greatest common divisor (monic, up to units) |
| `p(α)` | value of p at α (evaluation) |
| `α` is a root | `p(α) = 0` |
| `p = q·s + r`, `deg(r) < deg(s)` | division algorithm: quotient q, remainder r |
| `Φ` | irreducible polynomial (cannot factor nontrivially) |

## Core syllabus

### Polynomial arithmetic

Addition, subtraction, multiplication coefficient-wise; `deg(p·q) = deg(p)+deg(q)` over a field (no zero divisors). Division algorithm: for any p, s (s≠0), unique q, r with p = q·s + r and deg(r) < deg(s) (or r = 0).

### Roots and the factor theorem

- **Remainder theorem:** dividing p(x) by (x−α) gives remainder p(α).
- **Factor theorem:** (x−α) divides p(x) ⇔ p(α) = 0, i.e. α is a root.
- A degree-n polynomial over a field has at most n roots (counted without multiplicity).
- **Fundamental theorem of algebra:** every nonconstant complex polynomial has a complex root; degree n ⇒ n roots over ℂ counted with multiplicity.

### Polynomial gcd via Euclid

Repeated division (Euclidean algorithm) gives gcd(p,q), and back-substitution gives Bézout: `gcd(p,q) = a·p + b·q` for polynomials a, b.

### Irreducibility and factorisation

Over a field, every polynomial factors uniquely (up to units/order) into irreducibles — analogous to prime factorisation of integers. Linear factors (x−α) correspond to roots.

## Intuition & why

- **Division algorithm mirrors integer division:** repeatedly subtract multiples of the divisor to reduce the degree until it's smaller than the divisor. Termination guaranteed since degree drops each step.
- **Factor theorem:** if α is a root, p(x) − p(α) = p(x) is divisible by (x−α) because every term xᵏ − αᵏ is divisible by (x−α).
- **At most n roots:** each root α gives a factor (x−α); n+1 distinct roots would give degree ≥ n+1, contradiction.
- **Euclidean gcd:** gcd is the last nonzero remainder; it divides both p and q and is divisible by every common divisor — same invariant as integers.

## Worked examples

**Example.** Divide p(x)=x³+2x²+4x+5 by s(x)=x+1.
- x³/x = x² → multiply: x³+x²; subtract: x²+4x+5.
- x²/x = x → multiply: x²+x; subtract: 3x+5.
- 3x/x = 3 → multiply: 3x+3; subtract: 2.
- Quotient x²+x+3, remainder 2. Check p(−1) = −1+2−4+5 = 2 ✓ (remainder theorem).

**Example.** Is x−2 a factor of p(x)=x³−3x+2? p(2) = 8−6+2 = 4 ≠ 0 → not a factor. p(1)=1−3+2=0 → x−1 is a factor.

**Example.** gcd(x²−1, x²−2x+1) = gcd(x²−1, (x²−2x+1)−(x²−1) = −2x+2 = −2(x−1)). x²−1=(x−1)(x+1), so gcd = x−1. Check: x−1 divides both ✓.

**Example.** Roots of x²+1 over ℝ: none (x²+1 ≥ 1). Over ℂ: x = ±i, two roots = degree ✓ (fundamental theorem of algebra).

## Connections

- Polynomial gcd mirrors integer gcd (Bézout, Euclid's lemma): if irreducible p|qr then p|q or p|r.
- Roots ↔ linear factors ↔ (x−α); connects to the factor theorem and remainder theorem.
- Congruence of polynomials mod an irreducible polynomial constructs field extensions (extension topic).
- Connects to number theory (divisibility, gcd, Bézout) and functions (evaluation maps).

## Common traps

- `deg(p+q)` can be < max(deg p, deg q) due to leading-term cancellation (unlike deg(p·q)).
- Forgetting that "at most n roots" requires a field — over ℤ/m with composite m, more roots possible (e.g. x²−1 mod 8 has 4 roots).
- Confusing root counted with multiplicity vs distinct roots.
- Assuming factor theorem works without checking the coefficient domain is a field.

## Core vs extension

**Core:** polynomial arithmetic, division algorithm, remainder & factor theorems,
at-most-n-roots, polynomial gcd via Euclid, irreducibility & unique factorisation,
fundamental theorem of algebra (statement).
**Extension:** field extensions via quotient F[x]/(irreducible), cyclotomic
polynomials, rational root theorem, Eisenstein criterion, resultants, Gröbner bases.

## Links
- Topic guide: `../../content/topics/polynomials.md`
- Number theory: `theory-number-theory.md` (gcd, Bézout, Euclid's lemma — same structure)
- Functions: `theory-functions.md` (evaluation, roots as zeros)
