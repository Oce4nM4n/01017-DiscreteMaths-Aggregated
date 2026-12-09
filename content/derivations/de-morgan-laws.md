# Derivation: De Morgan's laws

**Formulas:** $$\neg(p \land q) \equiv \neg p \lor \neg q$$ and $$\neg(p \lor q) \equiv \neg p \land \neg q$$

## First law: negation of a conjunction

Truth-table check:

| $p$ | $q$ | $p \land q$ | $\neg(p \land q)$ | $\neg p$ | $\neg q$ | $\neg p \lor \neg q$ |
|:---:|:---:|:-----------:|:-----------------:|:--------:|:--------:|:--------------------:|
| T   | T   | T           | F                 | F        | F        | F                    |
| T   | F   | F           | T                 | F        | T        | T                    |
| F   | T   | F           | T                 | T        | F        | T                    |
| F   | F   | F           | T                 | T        | T        | T                    |

The columns $\neg(p \land q)$ and $\neg p \lor \neg q$ match.

**Intuition:** "Not (both $p$ and $q$)" means at least one of them fails: "$p$ fails or $q$ fails."

## Second law: negation of a disjunction

Truth-table check:

| $p$ | $q$ | $p \lor q$ | $\neg(p \lor q)$ | $\neg p$ | $\neg q$ | $\neg p \land \neg q$ |
|:---:|:---:|:----------:|:----------------:|:--------:|:--------:|:---------------------:|
| T   | T   | T          | F                | F        | F        | F                     |
| T   | F   | T          | F                | F        | T        | F                     |
| F   | T   | T          | F                | T        | F        | F                     |
| F   | F   | F          | T                | T        | T        | T                     |

**Intuition:** "Not ($p$ or $q$)" means neither holds: "$p$ fails and $q$ fails."

## When to use

Use De Morgan's laws to push a negation through $\land$ or $\lor$, flipping the connective. This is essential when negating compound statements and when simplifying negated formulas in tableau proofs.

**Related workthroughs:** All logic-and-proofs workthroughs.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
