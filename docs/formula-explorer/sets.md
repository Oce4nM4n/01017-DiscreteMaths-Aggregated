# Sets formulae

## F26 · Powerset: `2ⁿ`

**Conditions.** All subsets of an n-element set (including ∅ and itself).

**Variables.** `n` = set size.

**When it applies.** "How many subsets", binary strings length n.

**Why.** Each element independently in or out → 2ⁿ.

**Nonempty subsets:** 2ⁿ−1 (subtract 1 only if empty set excluded).

**Examples.** Subsets of {a,b,c} = 2³ = 8.

---

## F19 · Inclusion–exclusion, 2 sets: `|A ∪ B| = |A| + |B| − |A∩B|`

**Conditions.** Two finite sets.

**Why.** |A|+|B| counts A∩B twice → subtract once.

---

## 3-set inclusion–exclusion

`|A ∪ B ∪ C| = |A|+|B|+|C| − |A∩B|−|A∩C|−|B∩C| + |A∩B∩C|`.

**Why.** Singles over-count 2- and 3-set elements; pairwise fixes 2-set elements but nets triple to 0 → add triple back.

**General element in r sets.** Net contribution C(r,1)−C(r,2)+…+(−1)ʳ⁺¹C(r,r) = 1 → every element counted exactly once.

---

## "None of several" → complement

Count with none of several properties = total − |union| (use inclusion–exclusion for the union).

**Examples.** |A|=10,|B|=8,|A∩B|=3 → |A∪B|=15.

**Links.** derivation: `../derivations/inclusion-exclusion.md`; sim: `../../content/simulations/sim-inclusion-exclusion.html`; topic: sets.
