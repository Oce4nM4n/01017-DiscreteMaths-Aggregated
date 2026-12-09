# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 7

**Question id:** sample2011-q7
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

## Search keywords

logic, predicate logic, translation, rational number, irrational, not rational, pi, exists, forall, integer predicate, I(x), ¬∃∃, naturals language to formula

## The question

**Danish (original):**

2. Oversæt "π er ikke et rationelt tal" til en formel i prædikatlogik.

**English restatement:**

Translate "π is not a rational number" into a predicate-logic formula.

**Answer:** $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$, where I(x) means "x is an integer".

## Recognise this type

This is a predicate-logic translation question. The giveaways are:

- "Oversæt … til en formel i prædikatlogik" (translate … into a predicate-logic formula),
- a mathematical sentence about a specific constant (π) and a property (rationality),
- the need to define a predicate (I(x): x is an integer) because the domain is not restricted to integers.

The method: unpack the definition of the property ("rational = a ratio of two integers with nonzero denominator"), write the positive claim as an existential statement, then negate it. Division is rewritten as multiplication (π = y/x ⇔ π · x = y, since x ≠ 0) so the formula stays in the first-order language with equality and multiplication.

## Why this method

"π is not rational" means: it is not the case that π = m/n for some integers m, n with n ≠ 0. Rewriting π = n... careful: π = y/x with x denominator. Multiply both sides by x (valid since x ≠ 0): π · x = y. So the positive claim is "there exist integers x, y with x ≠ 0 such that π · x = y", i.e. ∃x ∃y (I(x) ∧ I(y) ∧ x ≠ 0 ∧ π · x = y). Negating gives the answer.

Why this works: the two existential quantifiers can be swapped (∃x ∃y ≡ ∃y ∃x) since same-type quantifiers commute — unlike the mixed ∀/∃ case, where order matters (topic guidance). The predicate I(x) makes the integer restriction explicit because we quantify over a broader domain (e.g. reals) but only want integers. The condition x ≠ 0 is essential: without it, x = 0, y = 0 would satisfy π · 0 = 0 for any π, "proving" every number rational.

Related topic points: negation of existence ¬∃x P(x) ≡ ∀x ¬P(x); translating "not" as negation of the whole existential claim; defining predicates explicitly.

## Step-by-step solution

1. **Unpack the definition.** A rational number is a number of the form y/x where x and y are integers and x ≠ 0 (x is the denominator, y the numerator).

2. **Write the positive claim.** "π is rational" would be: there exist integers x, y with x ≠ 0 such that π = y/x.

3. **Remove division.** Since x ≠ 0, π = y/x is equivalent to π · x = y. So the positive claim becomes:

   ∃x ∃y (I(x) ∧ I(y) ∧ x ≠ 0 ∧ π · x = y)

   where I(t) means "t is an integer".

4. **Negate.** "π is not rational" negates the entire claim:

   $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

5. **Final answer:** $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

   Equivalent (by quantifier negation, not required): ∀x ∀y ((I(x) ∧ I(y) ∧ x ≠ 0) → π · x ≠ y).

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Rational-number definition:** q ∈ ℚ ⟺ ∃m ∃n (I(m) ∧ I(n) ∧ n ≠ 0 ∧ q = m/n)
  - Variables: q the number, m numerator, n denominator.
  - Condition: n ≠ 0 is essential (no division by zero).
  - When to use: translating "is rational" / "is not rational".
  - Link: [Logic and Proofs topic guide](../topics/logic-and-proofs.md), [Logic and Proofs cheatsheet](../cheatsheets/logic-and-proofs.md)

- **Negation of existence:** ¬∃x P(x) ≡ ∀x ¬P(x);   ¬∀x P(x) ≡ ∃x ¬P(x)
  - When to use: turning "not rational" (¬∃) into the final formula; equivalent universal form.
  - Link: same as above

- **Same-type quantifiers commute:** ∃x ∃y P ≡ ∃y ∃x P (and likewise ∀∀). Mixed order does not: ∀x ∃y ≢ ∃y ∀x.
  - When to use: knowing the order of the two ∃'s here does not matter.
  - Link: same as above

- **Implication and connectives:** p → q ≡ ¬p ∨ q; De Morgan's laws; contrapositive.
  - Link: same as above

### Formulae used

¬∃x ∃y (I(x) ∧ I(y) ∧ x ≠ 0 ∧ π · x = y); rational-number definition q = m/n with n ≠ 0; predicate I(x) = "x is an integer"; quantifier negation.

## Common traps

- **Forgetting x ≠ 0:** without it, x = 0, y = 0 satisfies π · 0 = 0 for any π, so the positive claim would be true for every number — the formula would be meaningless. The nonzero-denominator condition is essential.
- **Writing ∀x ∃y instead of ¬∃∃:** "π is not rational" is a negation of existence, not a universal claim (though ∀x∀y(...) → … is equivalent via quantifier negation, the direct translation is ¬∃∃).
- **Confusing "not rational" with "not an integer":** rationality is about being a ratio of integers; π is not an integer either, but that is a different formula.
- **Using division inside the formula:** π = y/x is acceptable informally but π · x = y is cleaner and keeps the formula within multiplication/equality, avoiding division-by-zero issues.
- **Quantifier order:** the two ∃'s commute, so order doesn't matter here — but don't carry that habit into mixed ∀/∃ statements, where order changes the meaning.

## If the condition changed

- **√2 instead of π:** same shape: ¬∃x ∃y (I(x) ∧ I(y) ∧ x ≠ 0 ∧ √2 · x = y) — the structure of the translation is identical for any specific constant.
- **"Every real is rational" (false):** ∀x ∃m ∃n (I(m) ∧ I(n) ∧ n ≠ 0 ∧ x = m/n) — replacing ¬∃∃ with ∀∃∃ changes the claim entirely and makes it false.
- **Dropping x ≠ 0:** ¬∃x ∃y (I(x) ∧ I(y) ∧ π · x = y) is false for every π, since x = 0, y = 0 is always a witness — again showing why x ≠ 0 is indispensable.

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Previous: [Sample Exam 1, question 6](sample2011-q6.md) — quantifiers and truth in an interpretation
- Next: [Sample Exam 1, question 8](sample2011-q8.md) — tableau proof that ∀x ∀y P ≡ ∀y ∀x P
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 7
