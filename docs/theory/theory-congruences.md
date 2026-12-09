# Theory — Congruences

## Purpose
Modular arithmetic: working with remainders. Solving linear congruences and systems
via the Chinese remainder theorem.

## Notation

| Symbol | Meaning |
|---|---|
| `a ≡ b (mod m)` | a and b have same remainder mod m (m | a−b) |
| `gcd(a,m)` | greatest common divisor |
| `a⁻¹ (mod m)` | modular inverse of a mod m |

## Core syllabus

### Congruence rules
- `a ≡ b (mod m)` iff `m | (a−b)`.
- If a≡b and c≡d (mod m): a+c≡b+d, a−c≡b−d, ac≡bd (mod m).
- `a·c ≡ b·c (mod m)` does NOT let you cancel c unless gcd(c,m)=1.
- `a^k ≡ b^k (mod m)` if a≡b.

### Linear congruence
`ax ≡ b (mod m)` has a solution iff `gcd(a,m) | b`. If solvable, there are `gcd(a,m)` solutions mod m. Divide through by g=gcd(a,m): `(a/g)x ≡ b/g (mod m/g)`, then a/g invertible → `x ≡ (b/g)·(a/g)⁻¹ (mod m/g)`.

### Chinese remainder theorem
System x≡aᵢ (mod mᵢ) with pairwise coprime mᵢ → unique solution mod M=∏mᵢ.

**Method (2 moduli):** x=a₁+m₁k; substitute into x≡a₂(mod m₂): m₁k≡a₂−a₁ (mod m₂); since gcd(m₁,m₂)=1, invert m₁ → solve for k → x unique mod m₁m₂.

## Why it works

- Congruence respects +, −, × (well-defined on residue classes).
- Cancellation needs invertibility → gcd(c,m)=1.
- CRT: invertibility of each modulus mod the others (pairwise coprime) is exactly what lets you solve stepwise.

## Worked examples

**Example.** x≡4(mod14), x≡2(mod3). gcd(14,3)=1. x=4+14k. 4+14k≡2(mod3) → 1+2k≡2 → 2k≡1 → k≡2 (mod3) (2·2=4≡1). k=2+3m → x=4+14(2+3m)=32+42m → x≡32(mod42). ✓

**Example.** Solve 6x≡4(mod10). gcd(6,10)=2, and 2|4 → solvable, 2 solutions. Divide: 3x≡2(mod5) → 3⁻¹ mod5 = 2 (3·2=6≡1) → x≡4(mod5) → x≡4 or 9 (mod10).

## Common traps
- Cancelling a factor without checking gcd(c,m)=1.
- Assuming CRT applies when moduli aren't coprime (check compatibility first).
- Forgetting `ax≡b(mod m)` solvability condition `gcd(a,m)|b`.

## Core vs extension
**Core:** congruence rules, linear congruence solvability, CRT (pairwise coprime).
**Extension:** Euler's theorem, Fermat, primitive roots, quadratic residues.

## Links
- Derivation: `../derivations/crt.md`
- Formula explorer: `../formula-explorer/number-theory.md`
- Topic guide: `../../content/topics/congruences.md`
