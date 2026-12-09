# Derivation: Implication rewrite

**Formula:** $$p \to q \equiv \neg p \lor q$$

## Derivation by truth table

| $p$ | $q$ | $p \to q$ | $\neg p$ | $\neg p \lor q$ |
|:---:|:---:|:---------:|:--------:|:---------------:|
| T   | T   | T         | F        | T               |
| T   | F   | F         | F        | F               |
| F   | T   | T         | T        | T               |
| F   | F   | T         | T        | T               |

The columns for $p \to q$ and $\neg p \lor q$ are identical, so the formulas are logically equivalent.

## Why this is the definition of material implication

The conditional $p \to q$ is false in exactly one situation: the antecedent $p$ is true and the consequent $q$ is false ($T \to F$). The disjunction $\neg p \lor q$ is false in exactly the same situation: both disjuncts false means $\neg p = \bot$ (so $p = \top$) and $q = \bot$. Since both formulas fail in precisely the same case and are true otherwise, they are equivalent.

## When to use it

Use the implication rewrite whenever you need to manipulate a conditional using the tools of propositional logic (De Morgan's laws, distribution, etc.), because implications do not distribute over $\land$/$\lor$ directly, but $\neg p \lor q$ does.

**Related workthroughs:** All logic-and-proofs workthroughs (E16 q1–q14, E19 q1–q13/q27, E20 q1–q20).

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
