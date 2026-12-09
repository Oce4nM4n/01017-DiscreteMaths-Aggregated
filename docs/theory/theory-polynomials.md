# Theory — Polynomials

## Purpose

Polynomials are expressions built from variables and coefficients using addition, subtraction, and multiplication — for example `3x² − 5x + 7` or `x³ − 2x + 1`. They are among the most important objects in discrete mathematics because they mirror the integers: you can add, subtract, multiply, and divide them, they have a notion of "divisibility" and "prime" (irreducible polynomials), and they have a division algorithm with remainders.

Polynomials let us find **roots** (solutions to `p(x) = 0`), factor expressions, and reason about divisibility. The factor theorem connects roots to factors, the division algorithm mirrors long division of integers, and Euclid's algorithm finds greatest common divisors — just like for whole numbers. These ideas underpin coding theory, cryptography, and computer algebra.

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `F[x]` | polynomials with coefficients from a field F (e.g. ℝ[x], ℂ[x], ℚ[x]) |
| `p(x)` | a polynomial in variable x |
| `deg(p)` | degree of p = highest power of x with a nonzero coefficient |
| `p | q` | p divides q: q = p·r for some polynomial r |
| `gcd(p,q)` | greatest common divisor of p and q (monic, up to units) |
| `p(α)` | evaluate p at α: plug α in for x |
| `α` is a root / zero | `p(α) = 0` |
| `p = q·s + r`, `deg(r) < deg(s)` | division algorithm: divide p by s, get quotient q and remainder r |
| `Φ` (or "irreducible") | a polynomial that cannot be factored nontrivially (like a prime number) |
| `p ≡ q (mod m)` | p and q have the same remainder when divided by m |

---

## Core syllabus

### Polynomial arithmetic

Polynomials are added and subtracted by combining like terms, and multiplied by distributing each term of one across each term of the other.

**Key fact:** over a field, `deg(p·q) = deg(p) + deg(q)`. This is because there are no zero divisors: if p and q are nonzero, their leading terms multiply to a nonzero leading term of degree `deg(p)+deg(q)`.

(Note: `deg(p+q)` can be **less than** `max(deg p, deg q)` if the leading terms cancel — unlike multiplication, addition doesn't have a clean degree formula.)

### The division algorithm

For any polynomials `p` and `s` (with `s ≠ 0`), there exist **unique** polynomials `q` (quotient) and `r` (remainder) such that:

$$p = q \cdot s + r, \quad \text{with either } r = 0 \text{ or } \deg(r) < \deg(s)$$

This is exactly like integer division: `dividend = divisor × quotient + remainder`, with `0 ≤ remainder < divisor`. Here "less than" means lower degree instead of smaller absolute value.

**Uniqueness matters:** there's only one pair (q, r) that works.

### Roots and the factor theorem

- **Remainder theorem:** dividing `p(x)` by `(x − α)` gives remainder `p(α)`.
- **Factor theorem:** `(x − α)` divides `p(x)` if and only if `p(α) = 0` — i.e., α is a root (zero) of p.
- **At most n roots:** a nonzero degree-n polynomial over a field has at most n roots (counting distinct roots).
- **Fundamental theorem of algebra:** every nonconstant polynomial with complex coefficients has at least one complex root. Equivalently, a degree-n polynomial has exactly n roots over ℂ, counted with multiplicity.

### Polynomial gcd via Euclid's algorithm

Repeatedly apply the division algorithm:

```
p = q₁·s + r₁
s = q₂·r₁ + r₂
r₁ = q₃·r₂ + r₃
...
```

until some remainder is 0. The **last nonzero remainder** is `gcd(p,q)`. By back-substitution (Bézout's identity for polynomials), there exist polynomials `a, b` such that:

$$gcd(p,q) = a \cdot p + b \cdot q$$

### Irreducibility and unique factorisation

A polynomial is **irreducible** over a field F if it cannot be written as a product of two lower-degree polynomials over F — the polynomial analogue of a prime number.

**Unique factorisation:** over a field, every polynomial factors uniquely (up to multiplication by nonzero constants and ordering) into a product of irreducibles. This is exactly like the fundamental theorem of arithmetic for integers.

Linear factors `(x − α)` correspond to roots: each root α gives one linear factor.

---

## Intuition & why — building from fundamentals

**Division algorithm mirrors integer division.** You repeatedly subtract multiples of the divisor to reduce the degree of what's left, stopping when the degree is smaller than the divisor's. Termination is guaranteed because the degree drops at every step (a non-negative integer can't drop forever).

**Why `(x − α)` divides p(x) − p(α).** Every term `xᵏ − αᵏ` factors as `(x − α)(xᵏ⁻¹ + xᵏ⁻²α + … + αᵏ⁻¹)`. So `p(x) − p(α)` is a sum of terms each divisible by `(x − α)`, meaning `(x − α) | (p(x) − p(α))`. If `p(α) = 0`, then `(x − α) | p(x)` — that's the factor theorem.

**Why at most n roots.** Each root α gives a factor `(x − α)`. If a degree-n polynomial had `n+1` distinct roots, it would have `n+1` linear factors, giving degree at least `n+1` — a contradiction. So at most n roots. (This fails over rings like ℤ/m with composite m — see common traps.)

**Why Euclidean gcd works.** The same invariant as for integers: `gcd(p, s) = gcd(s, r)` where `p = q·s + r`. Any common divisor of p and s divides r, and any common divisor of s and r divides p. The last nonzero remainder divides both original polynomials, and every common divisor divides it — so it is the greatest common divisor.

**Fundamental theorem of algebra.** Over ℝ, `x² + 1` has no root. Over ℂ, every polynomial splits completely into linear factors. ℂ is "algebraically closed" — no further extension is needed to find roots.

---

## Worked examples

### Example 1 — Polynomial long division

Divide `p(x) = x³ + 2x² + 4x + 5` by `s(x) = x + 1`.

Step 1: `x³ / x = x²`. Multiply: `x²(x+1) = x³ + x²`. Subtract: `(x³+2x²+4x+5) − (x³+x²) = x² + 4x + 5`.

Step 2: `x² / x = x`. Multiply: `x(x+1) = x² + x`. Subtract: `(x²+4x+5) − (x²+x) = 3x + 5`.

Step 3: `3x / x = 3`. Multiply: `3(x+1) = 3x + 3`. Subtract: `(3x+5) − (3x+3) = 2`.

Degree of remainder (2 is degree 0) < degree of divisor (x+1 is degree 1). ✓

**Result:** quotient `q(x) = x² + x + 3`, remainder `r = 2`.

**Check (remainder theorem):** `p(−1) = (−1)³ + 2(−1)² + 4(−1) + 5 = −1 + 2 − 4 + 5 = 2`. Matches the remainder ✓.

### Example 2 — Factor theorem

Is `x − 2` a factor of `p(x) = x³ − 3x + 2`?

Evaluate `p(2) = 8 − 6 + 2 = 4 ≠ 0`. So `x − 2` is **not** a factor.

Check `p(1) = 1 − 3 + 2 = 0`. So `x − 1` **is** a factor. Indeed:

`x³ − 3x + 2 = (x − 1)(x² + x − 2) = (x − 1)(x − 1)(x + 2) = (x−1)²(x+2)`

Roots: `1` (multiplicity 2) and `−1` (multiplicity 1). Total multiplicity = 3 = degree ✓.

### Example 3 — Euclidean gcd of polynomials

Find `gcd(x² − 1, x² − 2x + 1)`.

Step 1: `x² − 2x + 1 = 1·(x² − 1) + (−2x + 2)`, so remainder `r₁ = −2x + 2 = −2(x − 1)`.

Step 2: divide `x² − 1` by `−2x + 2` (equivalently by `x − 1`):
`x² − 1 = (x − 1)(x + 1) + 0`. Remainder 0.

Last nonzero remainder = `x − 1` (up to a nonzero constant factor). So `gcd = x − 1`.

**Check:** `x − 1` divides `x² − 1 = (x−1)(x+1)` ✓ and divides `x² − 2x + 1 = (x−1)²` ✓.

Bézout: `x − 1 = 1·(x² − 2x + 1) − 1·(x² − 1)` — verify: `(x²−2x+1) − (x²−1) = −2x + 2 = −2(x−1)`. So `x−1 = −½[(x²−2x+1) − (x²−1)]`. ✓

### Example 4 — Roots over ℝ vs ℂ

`p(x) = x² + 1`.

Over ℝ: `x² + 1 ≥ 1` for all real x, so **no real roots**. Degree 2 but 0 real roots — consistent with "at most n roots" (0 ≤ 2).

Over ℂ: `x² + 1 = 0` → `x² = −1` → `x = i` or `x = −i`. Two roots = degree 2 ✓ (fundamental theorem of algebra).

`x² + 1 = (x − i)(x + i)` over ℂ — splits into linear factors.

### Example 5 — At most n roots fails over composite modulus

Consider `p(x) = x² − 1` over ℤ/8 (integers mod 8).

Roots: `x² ≡ 1 (mod 8)` → x = 1 (1²=1), 3 (9≡1), 5 (25≡1), 7 (49≡1). So **4 roots** — but degree is only 2!

This does not violate "at most n roots" because ℤ/8 is **not a field** (8 is composite, so zero divisors exist: 2·4 ≡ 0 mod 8). The at-most-n-roots theorem requires a field.

---

## Connections — how this topic links to the rest of the course

- **Number theory:** polynomial gcd and Bézout mirror integer gcd; Euclid's lemma "if irreducible p | q·r then p|q or p|r" is identical in structure (theory-number-theory.md).
- **Relations / functions:** evaluation `p ↦ p(α)` is a function; roots are zeros of that function (theory-functions.md).
- **Binomial theorem:** expanding `(a+b)ⁿ` gives a polynomial whose coefficients are binomial coefficients (theory-binomial.md).
- **Field extensions (extension):** dividing by an irreducible polynomial and taking remainders constructs new fields — e.g. ℝ[x]/(x²+1) ≅ ℂ.

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| `deg(p+q) = max(deg p, deg q)` | Leading terms can cancel, lowering the degree. | Only true for multiplication: `deg(p·q) = deg(p) + deg(q)`. |
| "At most n roots" over any ring | Fails over ℤ/m with composite m (x²−1 mod 8 has 4 roots). | Requires a field (ℝ, ℂ, ℚ, ℤ/p for prime p). |
| Root counted with multiplicity vs distinct | `(x−1)²` has one distinct root (1) but multiplicity 2; degree counts multiplicity. | Be clear whether you're counting distinct roots or total multiplicity. |
| Assuming factor theorem without a field | Over non-fields, `(x−α)|p(x)` does not necessarily ⇔ p(α) = 0. | Check the coefficient domain is a field. |
| Forgetting remainder must have lower degree | If `deg(r) ≥ deg(s)`, you haven't finished dividing. | Keep dividing until `deg(r) < deg(s)` or `r = 0`. |

---

## Core vs extension

**Core syllabus (examined):**
- Polynomial addition, subtraction, multiplication; `deg(p·q) = deg(p) + deg(q)` over a field
- Division algorithm: `p = q·s + r`, `deg(r) < deg(s)`; uniqueness
- Remainder theorem; factor theorem
- At most n roots over a field
- Fundamental theorem of algebra (statement)
- Polynomial gcd via Euclid; Bézout identity
- Irreducibility; unique factorisation into irreducibles

**Extension (useful, not usually examined in depth):**
- Field extensions via `F[x]/(irreducible polynomial)`
- Rational root theorem; Eisenstein's irreducibility criterion
- Cyclotomic polynomials
- Resultants; Gröbner bases
- Polynomial interpolation (Lagrange, Newton)

---

## Links

- Topic guide: `../../content/topics/polynomials.md`
- Number theory: `theory-number-theory.md` (gcd, Bézout, Euclid's lemma — same structure)
- Functions: `theory-functions.md` (evaluation, roots as zeros)
- Binomial theorem: `theory-binomial.md` (coefficients of (a+b)ⁿ)
