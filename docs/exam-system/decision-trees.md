# Decision trees & recognition guides

Match question wording to the correct formula family. Read top to bottom; stop at
the first match.

## Counting — which rule?

```
"Choose / select / committee / hand / subset"?
  └─ Order matters? → P(n,k)   (officers, ranking)
     └─ Order doesn't matter? → C(n,k)  (committee, group)
"Arrange / order / rank / line up"?
  └─ All n objects? → n!
     └─ Choose k ordered? → P(n,k)
"Round table / circle / necklace"?
  └─ Rotations same → (n−1)!
     └─ Reflections/flipping same too (n≥3) → (n−1)!/2
"Identical items into boxes / candies to children"?
  └─ Boxes may be empty → C(n+m−1, m−1)  (stars & bars)
     └─ Every box ≥1 → C(n−1, m−1)
"Nobody gets their own / no fixed point"?
  → Dₙ
"Exactly k get their own"?
  → C(n,k)·Dₙ₋ₖ
"A and B together / adjacent"?
  └─ Row → 2·(n−1)!   Circle → 2·(n−2)!
"A and B separated / not adjacent"?
  → total − together  (complement)
"Words with repeated letters"?
  → n!/(m₁!…mᵣ!)  (multinomial)
"Functions from n-set to m-set"?
  └─ Any → mⁿ
     └─ Injective/distinct outputs → P(m,n) (0 if n>m)
     └─ Onto/every value hit → surjection IE
"At least one of several properties"?
  → inclusion–exclusion union
"None of several / avoid all"?
  → total − inclusion–exclusion union
```

## Number theory — which tool?

```
"gcd as sa+tb / Bézout"?
  → extended Euclid / back-substitution
"a·b = ? given gcd, or lcm given gcd"?
  → a·b = gcd·lcm
"p prime, p|ab → which divides?"
  → Euclid's lemma: p|a or p|b
"gcd(a,b)=1, a|bc → what?"
  → a|c  (general Euclid)
"System x≡aᵢ (mod mᵢ)"?
  └─ Moduli pairwise coprime → CRT
     └─ Not coprime → check compatibility, use lcm
"ax≡b (mod m) solvable?"
  → solvable iff gcd(a,m)|b
```

## Logic — which equivalence?

```
"Negate ∀x P"?
  → ∃x ¬P
"Negate ∃x P"?
  → ∀x ¬P
"p→q equivalent?"
  → ¬p∨q  or  contrapositive ¬q→¬p
   (converse q→p NOT equivalent)
"∀x∃y vs ∃y∀x?"
  → NOT equivalent; ∀x∃y→∃y∀x invalid
"∃y∀x→∀x∃y?"
  → VALID (fixed y₀ serves all x)
```

## How conditions change the answer

| Change | Effect |
|---|---|
| Distinct → identical | P/C → stars & bars / multinomial |
| Row → circle | n! → (n−1)! |
| Add "reflections same" | (n−1)! → (n−1)!/2 |
| Add "together/adjacent" | block method ×2 internal swap |
| Add "exactly k fixed" | Dₙ → C(n,k)·Dₙ₋ₖ |
| Add "onto/surjective" | mⁿ → IE surjection |
| Coprime → not coprime (CRT) | product modulus → lcm; check compatibility |
