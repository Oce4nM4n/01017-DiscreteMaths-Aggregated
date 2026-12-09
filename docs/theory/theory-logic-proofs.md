# Theory — Logic & proofs

## Purpose
Logic gives the language for precise mathematical statements and proofs: propositions,
connectives, quantifiers, implication, and how to establish validity or invalidity.

## Notation

| Symbol | Meaning |
|---|---|
| `¬, ∧, ∨, →, ↔` | not, and, or, implies, if-and-only-if |
| `∀, ∃` | for all, there exists |
| `⊨, ⊭` | valid / not valid (taology / not) |
| `P(x)` | predicate |

## Core syllabus

### Propositions & connectives
- p→q is false ONLY when p=true, q=false (otherwise true).
- p∨q is inclusive-or unless "but not both" stated.
- p↔q ≡ (p→q)∧(q→p).

### Implication
- p→q ≡ ¬p∨q (rewrite to eliminate →).
- Contrapositive p→q ≡ ¬q→¬p (equivalent).
- Converse q→p and inverse ¬p→¬q are NOT equivalent.

### Quantifiers
- `∀x∀y P ≡ ∀y∀x P` (universals commute).
- `∃x∃y P ≡ ∃y∃x P` (existentials commute).
- Mixed do NOT commute: `∀x∃y P ↛ ∃y∀x P`.
- But `∃y∀x P → ∀x∃y P` IS valid (one fixed y₀ works for every x).

### Negation rules (De Morgan for quantifiers)
- `¬∀x P(x) ≡ ∃x ¬P(x)`
- `¬∃x P(x) ≡ ∀x ¬P(x)`
- `¬(p∧q) ≡ ¬p∨¬q`; `¬(p∨q) ≡ ¬p∧¬q`
- `¬(p→q) ≡ p∧¬q`

### Validity / counterexamples
A formula is valid if true under every valuation/model. To show invalid, give a counterexample: domain + interpretation making premise true and conclusion false.

Classic counterexample: domain ℕ, P(x,y) ≡ x<y.
- `∀x∃y(x<y)` true (take y=x+1).
- `∃y∀x(x<y)` false (no natural exceeds all naturals).
So `∀x∃y → ∃y∀x` is INVALID.

## Worked examples

**Example.** Show `∀x∃y P → ∃y∀x P` invalid.
Domain ℕ, P(x,y): x<y. Premise true (every x has y=x+1). Conclusion false (no single y > all x). So implication false in this model → not valid.

**Example.** Show `∃y∀x P → ∀x∃y P` valid.
If one fixed y₀ satisfies P(x,y₀) for all x, then for each x choose y=y₀ → ∃y P(x,y). So implication holds.

## Connections
- Tableau method: systematic search for a counterexample model.
- Quantifier negation needed when negating complex statements in proofs.
- Contrapositive is the standard tool for proving implications indirectly.

## Common traps
- Reading p→q as "p and q" — it's ¬p∨q.
- Treating converse as equivalent — only contrapositive is.
- Negating "for every" as "for every … not" — correct negation starts with "there exists".
- Confusing ∀x∃y with ∃y∀x — different meaning.

## Core vs extension
**Core:** connectives, implication/contrapositive, quantifiers, negation, validity, counterexamples, tableau.
**Extension:** natural deduction, soundness/completeness, predicate logic with equality.

## Links
- Topic guide: `../../content/topics/logic-and-proofs.md`
- Exams: logic-and-proofs questions in e16 (q1–q14).
