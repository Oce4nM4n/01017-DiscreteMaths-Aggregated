# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 6

**Question id:** sample2011-q6
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Sand / True.

## Search keywords

logic, propositional logic, predicate logic, quantifier, vacuous truth, implication, truth table, interpretation, R, real numbers, true, sand, forall exists, witness

## The question

**Danish (original):**

1. Oversæt ∀x ∃y (x · y > 0 → x < 0) til naturligt sprog og afgør hvorvidt den er sand i fortolkningen R.

**English restatement:**

Translate ∀x ∃y (x · y > 0 → x < 0) into natural language and decide whether it is true in the interpretation ℝ (the real numbers).

**Answer:** Sand / True — for every real x, choosing y = 0 makes the implication true.

## Recognise this type

This is a predicate-logic question about truth in an interpretation, with mixed quantifiers and an implication. The giveaways are:

- quantifiers ∀ and ∃,
- "til naturligt sprog" (translate into natural language),
- "fortolkningen R" (the interpretation/domain is the real numbers ℝ),
- an implication inside the quantifier scope.

The method: translate into natural language, then evaluate. Because the quantifier prefix is ∀x ∃y, for each x we need some witness y (y may depend on x) making the inner implication true. Recall the implication truth table: p → q is false only when p is true and q is false — otherwise true, including vacuously when p is false.

## Why this method

∀x ∃y means: for every x there exists a y (possibly depending on x) such that the inner formula holds. The inner formula is an implication A → B with A = (x · y > 0) and B = (x < 0). To make A → B true, the easiest route is to make A false — then the implication is true regardless of B (vacuous truth). Choosing y = 0 gives x · y = 0 for every x, so A = (0 > 0) is false, and the implication is true for every x. Hence ∀x ∃y (...) holds in ℝ.

Quantifier order matters here: ∀x ∃y lets y depend on x, while ∃y ∀x would demand one y working for all x. Fortunately y = 0 works uniformly, so this statement is true either way — but the reasoning only needs the weaker ∀x ∃y reading. Vacuous truth (y = 0 makes the antecedent false) is the key idea.

## Step-by-step solution

1. **Translation into natural language:**

   "For every real number x, there exists a real number y such that if x · y > 0 then x < 0."

2. **Analyse the inner formula.** It is an implication A → B where A = "x · y > 0" and B = "x < 0". By the implication truth table, A → B is false only when A = true and B = false; in every other case — including when A is false — it is true.

3. **Choose a witness.** For any x, take y = 0. Then x · y = x · 0 = 0, so A = "0 > 0" is false.

4. **Apply vacuous truth.** Since A is false, A → B is true for every x, regardless of whether x < 0 holds. So y = 0 is a valid witness for every x.

5. **Conclusion.** For every real x there exists a real y (namely y = 0) such that x · y > 0 → x < 0. Therefore ∀x ∃y (x · y > 0 → x < 0) is true in ℝ.

**Answer:** Sand / True.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Implication truth table:** p → q is false only for p = T, q = F; otherwise true (including p = F, vacuous truth).
  - Variables: p, q propositions.
  - Condition: classical (two-valued) logic.
  - When to use: evaluating any implication; here x · y > 0 → x < 0.
  - Link: [Logic and Proofs topic guide](../topics/logic-and-proofs.md), [Logic and Proofs cheatsheet](../cheatsheets/logic-and-proofs.md)

- **Quantifier order matters:** ∀x ∃y P(x, y) is not, in general, equivalent to ∃y ∀x P(x, y). The former lets y depend on x; the latter requires one y for all x.
  - When to use: reading the prefix ∀x ∃y correctly.
  - Link: same as above

- **Vacuous truth:** if the antecedent of an implication is false, the implication is true.
  - When to use: making an implication true by falsifying its premise (the y = 0 trick here).
  - Link: same as above

- **Implication rewrite:** p → q ≡ ¬p ∨ q
  - Link: same as above

- **Quantifier negation:** ¬∀x P(x) ≡ ∃x ¬P(x);   ¬∃x P(x) ≡ ∀x ¬P(x)
  - Link: same as above

- **Other connectives:** p ↔ q ≡ (p → q) ∧ (q → p); De Morgan: ¬(p ∧ q) ≡ ¬p ∨ ¬q, ¬(p ∨ q) ≡ ¬p ∧ ¬q
  - Link: same as above

### Formulae used

Implication truth table (incl. vacuous truth); quantifier prefix ∀x ∃y; witness y = 0; implication rewrite p → q ≡ ¬p ∨ q.

## Common traps

- **Translating → as "iff":** the arrow is one-way; x · y > 0 → x < 0 does not claim x < 0 → x · y > 0.
- **Missing vacuous truth:** thinking the implication "says nothing" when the antecedent is false — in classical logic it is simply true. That is exactly why y = 0 works.
- **Swapping the quantifiers:** ∃y ∀x would be a stronger claim; here it happens to also be true (y = 0 works for all x), but in general ∀x ∃y ≠ ∃y ∀x.
- **Thinking y must make the antecedent true:** no — we only need the implication true, and falsifying the antecedent is a legitimate way.
- **Misreading the domain:** "i fortolkningen R" means x and y range over all real numbers, not just positive ones.

## If the condition changed

- **Conjunction instead of implication:** ∀x ∃y (x · y > 0 ∧ x < 0) becomes **false**: take x = 1; then x < 0 is false for every y, so no witness exists for x = 1. This shows how much the result depends on the implication being vacuously true.
- **Positive naturals domain ℕ⁺:** over the positive natural numbers, x < 0 is never true. Any statement that requires the consequent to hold (e.g. with ∧) fails, whereas the original implication stays true via y = 0 and vacuous truth — the answer depends on the domain.
- **Consequent x > 0 instead of x < 0:** still true, since y = 0 makes the antecedent false for every x — the consequent becomes irrelevant.

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Previous: [Sample Exam 1, question 5](sample2011-q5.md) — propositional validity
- Next: [Sample Exam 1, question 7](sample2011-q7.md) — translating "π is not rational" into predicate logic
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 6
