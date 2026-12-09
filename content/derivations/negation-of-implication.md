# Derivation: Negation of an implication

**Formula:** $$\neg(p \to q) \equiv p \land \neg q$$

## Derivation

1. Start with $\neg(p \to q)$.
2. Rewrite the implication: $\neg(\neg p \lor q)$ (by $p \to q \equiv \neg p \lor q$).
3. Apply De Morgan's law: $\neg\neg p \land \neg q$.
4. Eliminate double negation: $p \land \neg q$.

## Truth-table check

| $p$ | $q$ | $p \to q$ | $\neg(p \to q)$ | $p \land \neg q$ |
|:---:|:---:|:---------:|:---------------:|:----------------:|
| T   | T   | T         | F               | F                |
| T   | F   | F         | T               | T                |
| F   | T   | T         | F               | F                |
| F   | F   | T         | F               | F                |

The last two columns match, confirming equivalence.

## Intuition

The negation of "if $p$ then $q$" is NOT "if $p$ then not $q$". It is: "$p$ happens, and yet $q$ does not happen." That is exactly $p \land \neg q$: the one scenario in which the conditional fails.

**Related workthroughs:** All logic-and-proofs workthroughs.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
