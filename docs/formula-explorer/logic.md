# Logic formulae

## Quantifier equivalences

| Formula | Meaning |
|---|---|
| `∀x∀y P ≡ ∀y∀x P` | universal quantifiers commute |
| `∃x∃y P ≡ ∃y∃x P` | existential quantifiers commute |
| `∀x∃y P ↛/≢ ∃y∀x P` | mixed quantifiers do NOT commute (classic invalid swap) |
| `∃y∀x P → ∀x∃y P` | valid: one fixed y serves all x |

## Negation rules

- `¬∀x P(x) ≡ ∃x ¬P(x)`
- `¬∃x P(x) ≡ ∀x ¬P(x)`
- `¬(p∧q) ≡ ¬p ∨ ¬q` (De Morgan)
- `¬(p∨q) ≡ ¬p ∧ ¬q` (De Morgan)
- `¬(p→q) ≡ p ∧ ¬q`

## Implication

- `p → q ≡ ¬p ∨ q`
- `p → q ≡ ¬q → ¬p` (contrapositive — equivalent)
- Converse `q → p` and inverse `¬p → ¬q` are NOT equivalent to p→q.

## Biconditional

- `p ↔ q ≡ (p→q) ∧ (q→p)`

## Validity

A formula is valid (taology) if true under every valuation; invalid if a counterexample model exists.

**Classic trap.** `∀x∃y P → ∃y∀x P` is INVALID (counterexample: ℕ, P(x,y)=x<y). The converse direction `∃y∀x P → ∀x∃y P` IS valid.

**Links.** topic: `../../content/topics/logic-and-proofs.md`.
