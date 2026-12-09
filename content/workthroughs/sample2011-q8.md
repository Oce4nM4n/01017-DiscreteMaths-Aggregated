# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 8

**Question id:** sample2011-q8
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Gyldig (den logiske ækvivalens holder).

## Search keywords

logic, predicate logic, tableau, equivalence, quantifiers, forall forall, commutation, valid, gyldig, universal instantiation, quantifier negation, tableau closes

## The question

**Danish (original):**

Brug tableau-metoden til at vise at $\forall x$ $\forall y$ P(x, y) $\equiv$ $\forall y$ $\forall x$ P(x, y).

$$
\begin{array}{c|l}

\end{array}
$$

**English restatement:**

Use the tableau method to show that ∀x ∀y P(x, y) ≡ ∀y ∀x P(x, y) — i.e. prove that two adjacent universal quantifiers commute.

**Answer:** Gyldig — the logical equivalence holds; universal quantifiers in a block commute.

## Recognise this type

This is a predicate-logic tableau/proof question. The giveaways are:

- "tableau-metoden" (the tableau method),
- an equivalence ≡ between two quantified formulas,
- the same quantifier type (∀∀) in a different order.

The method: to prove A ≡ B with a tableau, show that ¬(A ↔ B) is unsatisfiable — equivalently, assume one side and the negation of the other and derive a contradiction on every branch. If every branch closes, the assumption was unsatisfiable and the equivalence holds.

## Why this method

An equivalence A ≡ B means A ↔ B is valid, i.e. there is no interpretation making A and B differ. In a tableau we start from the assumption that they differ — A true and B false — and decompose formulas using the tableau rules until each branch contains a contradiction. A closed branch means that assumption is impossible in any interpretation.

Intuitively, ∀x ∀y P(x, y) and ∀y ∀x P(x, y) both say "P holds for every pair (x, y)". The order in which we range over all pairs does not matter, so the two statements are true in exactly the same interpretations. The tableau makes this formal: from ¬∀y ∀x P(x, y) we get ∃y ∃x ¬P(x, y), pick witnesses a and b with ¬P(a, b), and from ∀x ∀y P(x, y) instantiate x := a, y := b to get P(a, b) — contradiction.

Topic-specific points: quantifier order matters in general — ∀x ∃y is not the same as ∃y ∀x — but same-type blocks commute (∀∀ and ∃∃ commute). This question is the ∀∀ case. Vacuous truth also matters: if the domain is empty, both universal statements are vacuously true, so the equivalence still holds there.

## Step-by-step solution

1. **Set up the equivalence proof.** Showing ∀x ∀y P(x, y) ≡ ∀y ∀x P(x, y) means showing both entailments. By symmetry (swap x and y), one direction suffices; the other is identical. We prove: if ∀x ∀y P(x, y) is true then ∀y ∀x P(x, y) is true.

2. **Tableau assumption.** Assume the premise and the negated conclusion:

   - ∀x ∀y P(x, y)       (assumed true)
   - ¬∀y ∀x P(x, y)       (conclusion assumed false)

   Equivalently we close the tableau for the set {∀x ∀y P(x, y), ¬∀y ∀x P(x, y)}.

3. **Decompose the negated universal:**

   ¬∀y ∀x P(x, y)
   ⇒ ∃y ¬∀x P(x, y)           (quantifier negation: ¬∀y Q(y) ≡ ∃y ¬Q(y))
   ⇒ ∃y ∃x ¬P(x, y)           (quantifier negation again)
   ⇒ introduce witness b: ¬∀x P(x, b)
   ⇒ ∃x ¬P(x, b)
   ⇒ introduce witness a: ¬P(a, b)

4. **Instantiate the positive universal.** From ∀x ∀y P(x, y), instantiate with the same witnesses that appeared on the negative side: x := a, y := b:

   ⇒ P(a, b)        (universal instantiation: ∀x ∀y P(x, y) ⇒ P(a, b))

   Using the same terms a, b is essential — that is where the two sides meet.

5. **Branch closes.** The branch now contains both P(a, b) and ¬P(a, b), a contradiction, so it closes.

6. **Result.** The only branch closes, so the assumption {∀x ∀y P(x, y), ¬∀y ∀x P(x, y)} is unsatisfiable; hence ∀x ∀y P(x, y) entails ∀y ∀x P(x, y). By symmetry the reverse entailment holds too, and the equivalence is valid.

7. **Empty-domain note.** If the domain is empty, both ∀x ∀y P(x, y) and ∀y ∀x P(x, y) are vacuously true, so the equivalence holds in that interpretation as well.

**Answer:** Gyldig (den logiske ækvivalens holder).

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Equivalence via tableau:** A ≡ B is valid iff ¬(A ↔ B) is unsatisfiable iff a tableau for {A, ¬B} (and symmetrically {B, ¬A}) closes on every branch.
  - When to use: proving quantified equivalences with the tableau method.
  - Link: [Logic and Proofs topic guide](../topics/logic-and-proofs.md), [Logic and Proofs cheatsheet](../cheatsheets/logic-and-proofs.md)

- **Quantifier negation:** ¬∀x P(x) ≡ ∃x ¬P(x);   ¬∃x P(x) ≡ ∀x ¬P(x)
  - When to use: decomposing ¬∀y ∀x P(x, y) into ∃y ∃x ¬P(x, y).
  - Link: same as above

- **Universal instantiation:** ∀x P(x) ⇒ P(a) for any term a.
  - When to use: getting P(a, b) from ∀x ∀y P(x, y).
  - Link: same as above

- **Same-type quantifiers commute:** ∀x ∀y P(x, y) ≡ ∀y ∀x P(x, y), and ∃x ∃y P(x, y) ≡ ∃y ∃x P(x, y). Mixed order does not commute: ∀x ∃y P(x, y) ≢ ∃y ∀x P(x, y).
  - When to use: the core result of this question; contrast with question 6.
  - Link: same as above

- **Vacuous truth:** a universal statement over an empty domain is true.
  - When to use: checking the empty-domain edge case for the equivalence.
  - Link: same as above

### Formulae used

¬(A ↔ B) unsatisfiable ⟺ A ≡ B; quantifier negation ¬∀x P ≡ ∃x ¬P; universal instantiation; ∀x ∀y P(x, y) ≡ ∀y ∀x P(x, y).

## Common traps

- **Skipping the proof because it "seems obvious":** in a tableau exam you must show the decomposition steps and the closing branch with the same witnesses on both sides.
- **Confusing with ∀∃ vs ∃∀:** those do not commute (counterexample: P(x, y) = "y > x" over ℝ — every x has a larger y, but no single y is larger than every x). Only same-type blocks (∀∀, ∃∃) commute.
- **Using different witnesses:** instantiating the positive side with terms different from a, b leaves no contradiction — you must meet at P(a, b) ∧ ¬P(a, b).
- **Proving only one direction:** equivalence needs both entailments (or one biconditional tableau); by symmetry the second direction is identical here.
- **Empty domain:** both sides are vacuously true over an empty domain, so no counterexample arises there either.

## If the condition changed

- **Existentials instead:** ∃x ∃y P(x, y) ≡ ∃y ∃x P(x, y) — the same proof shape, also valid (existentials commute).
- **Mixed quantifiers:** ∀x ∃y P(x, y) ≡ ∃y ∀x P(x, y) is **not valid**: over ℝ, P(x, y) = "y > x" makes the left side true (for every x there is a larger y) and the right side false (no single y is larger than every x).
- **Specific relation P(x, y) = "x = y":** both sides are true trivially; P(x, y) = "x < y": both sides false (over ℕ, ∀x∀y x < y fails since x = y is a counterexample) — false ≡ false, so equivalence still holds.

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Previous: [Sample Exam 1, question 7](sample2011-q7.md) — translating "π is not rational" into predicate logic
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 8
