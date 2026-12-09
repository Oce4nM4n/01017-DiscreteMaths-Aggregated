# Theory — Cantor–Schröder–Bernstein

## Purpose

The Cantor–Schröder–Bernstein theorem (CSB) gives a powerful way to prove two
sets have the same cardinality without explicitly constructing a bijection: if
each set injects into the other, then a bijection exists. It is the cardinality
analogue of "≤ and ⇒ =" and underpins countable vs uncountable distinctions.

## Notation

| Symbol | Meaning |
|---|---|
| `f: A ↪ B` | f is an injection from A to B |
| `g: B ↪ A` | g is an injection from B to A |
| `|A| ≤ |B|` | an injection A → B exists |
| `|A| = |B|` | a bijection A ↔ B exists |
| `ℕ`, `ℝ` | natural numbers, real numbers |
| `ℵ₀` | cardinality of ℕ (countably infinite) |
| `𝔠` | cardinality of ℝ (continuum, 2^ℵ₀) |

## Core syllabus

### Statement

If there exist injections `f: A → B` and `g: B → A`, then there exists a
bijection `h: A → B`. Equivalently: `|A| ≤ |B|` and `|B| ≤ |A|` imply `|A| = |B|`.

### Proof idea (constructive)

Partition A into points whose ancestry under f and g terminates in A, terminates
in B, or continues forever (alternating chains). Define h piecewise: use f on
chains traceable back to A, use g⁻¹ on chains traceable back to B, and either on
two-way-infinite chains. The result is a bijection. (Exams usually cite the
theorem rather than reproduce the full proof.)

### Consequences

- **Comparability of cardinalities:** CSB lets us chain inequalities to prove equality.
- **Countability proofs:** to show A countable, find injections A → ℕ and ℕ → A, then |A| = |A|... actually |A| = ℵ₀ follows from |A| ≤ ℵ₀ and ℵ₀ ≤ |A| via CSB.
- **ℝ uncountable:** Cantor's diagonal argument shows no surjection ℕ → ℝ, hence |ℝ| > |ℕ| = ℵ₀, so 𝔠 > ℵ₀.

## Intuition & why

- **Two one-way streets make a two-way street:** if A fits inside B (injection) and B fits inside A (injection), they must be the same size — CSB formalises this intuition.
- **Why not just combine f and g?** f:A→B and g:B→A are generally not inverses (domains/codomains don't match up cleanly), so CSB's chain argument stitches pieces of f and g⁻¹ into a genuine bijection.
- **Avoids explicit bijection:** often easy to give two injections but hard to write a bijection; CSB bridges the gap.

## Worked examples

**Example.** Show ℕ and the positive even numbers 2ℕ have the same cardinality.
- f:ℕ→2ℕ, f(n)=2n (injection). g:2ℕ→ℕ, g(2n)=n (injection, actually a bijection). CSB ⇒ |ℕ|=|2ℕ|. (Direct bijection f is simpler here; CSB is overkill but valid.)

**Example.** Show (0,1) and ℝ have the same cardinality.
- f:(0,1)→ℝ, f(x)=x (injection). g:ℝ→(0,1), g(x)=1/2 + arctan(x)/π (injection into (0,1)). CSB ⇒ |(0,1)| = |ℝ| = 𝔠.

**Example.** Show ℚ is countable (|ℚ| = ℵ₀).
- Injection ℚ→ℕ: map p/q (reduced, q>0) → 2^p·3^q (with sign handling), injective by unique factorisation.
- Injection ℕ→ℚ: n → n/1.
- CSB ⇒ |ℚ| = ℵ₀. (Enumeration is the standard direct proof; CSB confirms.)

**Example.** Show |ℝ| = |ℝ²| (plane has same cardinality as line).
- Interleave decimal digits: (0.a₁a₂a₃…, 0.b₁b₂b₃…) → 0.a₁b₁a₂b₂… (needs care with non-unique decimals; use CSB with two injections to avoid the ambiguity). Injection ℝ→ℝ²: x→(x,0). Injection ℝ²→ℝ via digit interleaving (blocks of 9s handled). CSB ⇒ |ℝ| = |ℝ²|.

## Connections

- Connects to cardinality, countable vs uncountable, ℵ₀, 𝔠.
- Cantor's theorem: |A| < |P(A)| (no surjection A → P(A)) — strict inequality, CSB's equality counterpart.
- Underpins comparing sizes of infinite sets: ℕ, ℤ, ℚ all ℵ₀; ℝ, (0,1), ℝⁿ all 𝔠.
- Connects to functions (injections/bijections are the core notion).

## Common traps

- Assuming CSB gives an *explicit* bijection — the standard proof is non-constructive/chain-based; it proves existence, not a formula.
- Confusing `|A| ≤ |B|` (injection exists) with `|A| < |B|` (strictly smaller, no bijection).
- Forgetting CSB needs injections *both directions*; one injection only gives ≤.
- Applying CSB to finite sets is fine but unnecessary — counting directly suffices.

## Core vs extension

**Core:** statement of CSB, injection/bijection definitions, countability of ℚ,
ℝ uncountable (diagonal), ℵ₀ vs 𝔠, |ℝ| = |ℝⁿ|.
**Extension:** full chain proof of CSB, Cantor's theorem |A|<|P(A)|,
cardinal arithmetic, continuum hypothesis, ordinal vs cardinal numbers.

## Links
- Topic guide: `../../content/topics/cantor-schroeder-bernstein.md`
- Functions: `theory-functions.md` (injections, bijections)
- Logic & proofs: `theory-logic-proofs.md` (diagonal argument, proof by contradiction)
