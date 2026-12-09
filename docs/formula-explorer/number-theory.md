# Number theory formulae

## F20 · gcd–lcm identity: `gcd(a,b)·lcm(a,b) = a·b`

**Conditions.** a, b positive integers.

**Variables.** `a,b` = the integers.

**When it applies.** Relate gcd and lcm; find one from the other.

**Why.** Prime factorization: for each prime, gcd takes min exponent, lcm takes max; min+max = sum of exponents → product = a·b.

**Example.** gcd(343,105)=7 → lcm = 343·105/7 = 5145.

**Related.** F21 Bézout. Topic: number-theory.

---

## F21 · Bézout: `gcd(a,b) = s·a + t·b`

**Conditions.** a, b integers (not both zero). s, t exist by extended Euclid.

**Variables.** `a,b` = integers; `s,t` = Bézout coefficients.

**When it applies.** "Write gcd as sa+tb", linear Diophantine, modular inverse.

**Why.** Extended Euclidean algorithm expresses each remainder as sa+tb; last non-zero remainder (gcd) = s·a+t·b. Every linear combination s·a+t·b is a multiple of gcd(a,b).

**Example.** gcd(343,105) = 7 = 4·343 + (−13)·105 → s=4, t=−13.

**Links.** derivation: `../derivations/gcd-lcm-bezout.md`.

---

## F22 · Euclid's lemma (prime): `p prime, p|ab ⇒ p|a or p|b`

**Conditions.** p is prime.

**Variables.** `p` prime, `a,b` integers.

**When it applies.** "p divides a product, which factor does p divide?"

**Why.** If p∤a, gcd(p,a)=1; Bézout gives 1=s·p+t·a; multiply by b → p|b.

**Trap.** Without p prime (or coprimality), `a|bc` does NOT imply `a|b` or `a|c` (e.g. 6|6 but 6∤2, 6∤3).

---

## F23 · General Euclid's lemma: `gcd(a,b)=1 and a|bc ⇒ a|c`

**Conditions.** gcd(a,b)=1 (coprime), a divides bc.

**Variables.** `a,b,c` positive integers.

**When it applies.** "a|bc and gcd(a,b)=1, what follows?" → `a|c`.

**Why.** 1 = s·a+t·b; multiply by c: c = s·ac + t·bc; a divides both terms → a|c.

**Links.** derivation: `../derivations/gcd-lcm-bezout.md`.

---

## F24 · Chinese remainder theorem

**Conditions.** System x≡aᵢ (mod mᵢ); moduli mᵢ pairwise coprime (gcd(mᵢ,mⱼ)=1).

**Variables.** `mᵢ` = moduli, `aᵢ` = residues, `M = ∏mᵢ`.

**When it applies.** "Solve system of congruences", "find x satisfying several mods".

**Why.** Pairwise coprime → each mᵢ invertible mod the others → unique solution mod M.

**If not coprime.** Solution exists iff aᵢ≡aⱼ (mod gcd(mᵢ,mⱼ)) for all pairs; modulus is lcm(mᵢ), not product.

**Example.** x≡4(mod14), x≡2(mod3), gcd(14,3)=1 → x≡32(mod42).

**Links.** derivation: `../derivations/crt.md`; topic: congruences.

---
