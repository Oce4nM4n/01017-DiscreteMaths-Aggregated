# Condition-changed variations for practice

Adapt known exam questions by changing conditions — practise reconstructing the
method, not memorising the answer. Each variation links to its source question
and the relevant derivation.

## V1 — Circular → bracelet
**Source:** "Seat 6 people at a round table" (counting).
**Change:** "Make a necklace with 6 distinct beads; flipping the necklace over
gives the same necklace."
**Method:** Circular (n−1)! then divide by 2 for reflections.
**Answer:** (6−1)!/2 = 60.
**Derivation:** `../derivations/circular-arrangements.md`

## V2 — Exactly k fixed points
**Source:** Derangement D₄ = 9.
**Change:** "4 students redistribute notebooks so exactly 2 get their own."
**Method:** Choose which 2 fixed: C(4,2); derange the other 2: D₂=1.
**Answer:** C(4,2)·D₂ = 6·1 = 6.
**Derivation:** `../derivations/derangements.md`

## V3 — Stars & bars nonempty
**Source:** "5 identical candies, 3 distinct children, empty allowed" (=21).
**Change:** "Each child must get at least one."
**Method:** C(n−1, m−1) = C(4,2) = 6.
**Answer:** 6.
**Derivation:** `../derivations/stars-and-bars.md`

## V4 — Functions injective impossible
**Source:** Functions {1,2,3}→{a,b} (=8).
**Change:** "Injective functions {1,2,3,4,5}→{a,b,c}."
**Method:** n=5 > m=3 → 0 by pigeonhole.
**Answer:** 0.
**Derivation:** `../derivations/functions-injections-surjections.md`

## V5 — Adjacency NOT together
**Source:** "5 people in a row, A and B together" (=48).
**Change:** "A and B must NOT sit together."
**Method:** Total 5! − together 2·4! = 120−48.
**Answer:** 72.
**Derivation:** block method (sum-product rule).

## V6 — Circular, numbered seats
**Source:** Round table 6 people (=120).
**Change:** "6 numbered seats around a round table (seat 1 is distinct)."
**Method:** Rotations distinct → n! = 720.
**Answer:** 720.
**Derivation:** `../derivations/circular-arrangements.md`

## V7 — Euclid lemma trap
**Source:** Prime p|ab ⇒ p|a or p|b.
**Change:** "6 | 2·3. Does 6|2 or 6|3?"
**Method:** 6 not prime → Euclid's lemma doesn't apply; neither holds.
**Answer:** Neither — trap: need primality/coprimality.
**Derivation:** `../derivations/gcd-lcm-bezout.md`

## V8 — CRT non-coprime
**Source:** x≡4(mod14), x≡2(mod3) (=32 mod 42).
**Change:** x≡4(mod6), x≡2(mod9). gcd(6,9)=3 not 1.
**Method:** Check compatibility: 4≡2 (mod3)? 4 mod3=1, 2 mod3=2 → 1≠2 → no solution.
**Answer:** No solution.
**Derivation:** `../derivations/crt.md`

## V9 — Inclusion-exclusion "none"
**Source:** |A∪B| with |A|=10,|B|=8,|A∩B|=3 (=15).
**Change:** "Elements in NEITHER A nor B" from universe of 20.
**Method:** 20 − |A∪B| = 20−15 = 5.
**Answer:** 5.
**Derivation:** `../derivations/inclusion-exclusion.md`

## V10 — Surjection vs function
**Source:** Functions {1,2,3}→{a,b} (=8).
**Change:** "Onto (surjective) functions {1,2,3}→{a,b}."
**Method:** mⁿ − missing = 2³ − C(2,1)·1³ = 8−2 = 6.
**Answer:** 6.
**Derivation:** `../derivations/functions-injections-surjections.md`

Each variation: identify the changed condition, pick the right formula family,
reconstruct from the linked derivation, then compute.
