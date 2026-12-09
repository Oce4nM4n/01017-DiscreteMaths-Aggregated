# Derivation: Contrapositive

**Formula:** $$p \to q \equiv \neg q \to \neg p$$

## Derivation

1. Start with $p \to q \equiv \neg p \lor q$ (implication rewrite).
2. For the contrapositive: $\neg q \to \neg p \equiv \neg(\neg q) \lor \neg p$ (implication rewrite again).
3. Simplify double negation: $q \lor \neg p$.
4. By commutativity of $\lor$: $\neg p \lor q$.
5. So both sides equal $\neg p \lor q$, hence they are equivalent.

## Truth-table check

| $p$ | $q$ | $p \to q$ | $\neg q$ | $\neg p$ | $\neg q \to \neg p$ |
|:---:|:---:|:---------:|:--------:|:--------:|:-------------------:|
| T   | T   | T         | F        | F        | T                   |
| T   | F   | F         | T        | F        | F                   |
| F   | T   | T         | F        | T        | T                   |
| F   | F   | T         | T        | T        | T                   |

## Intuition

"If $p$ then $q$" and "if not $q$ then not $p$" say the same thing: whenever $p$ holds, $q$ must hold; equivalently, if $q$ fails, then $p$ must have failed too.

**Important:** The contrapositive is equivalent to the original, but the converse ($q \to p$) and inverse ($\neg p \to \neg q$) are NOT equivalent. Only the contrapositive preserves truth.

**Related workthroughs:** All logic-and-proofs workthroughs.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
