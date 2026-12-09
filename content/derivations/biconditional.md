# Derivation: Biconditional expansion

**Formula:** $$p \leftrightarrow q \equiv (p \to q) \land (q \to p)$$

## Meaning

The biconditional "$p$ if and only if $q$" asserts that $p$ and $q$ have the same truth value: either both true or both false.

## Derivation by cases

- If $p$ and $q$ are both true: $p \to q$ is true, $q \to p$ is true, so $(p \to q) \land (q \to p)$ is true, and $p \leftrightarrow q$ is true.
- If $p$ and $q$ are both false: $p \to q$ is true ($F \to T$), $q \to p$ is true, so the conjunction is true, and $p \leftrightarrow q$ is true.
- If $p$ is true and $q$ is false: $p \to q$ is false, so the conjunction is false, and $p \leftrightarrow q$ is false.
- If $p$ is false and $q$ is true: $q \to p$ is false, so the conjunction is false, and $p \leftrightarrow q$ is false.

## Truth-table check

| $p$ | $q$ | $p \leftrightarrow q$ | $p \to q$ | $q \to p$ | $(p \to q) \land (q \to p)$ |
|:---:|:---:|:---------------------:|:---------:|:---------:|:---------------------------:|
| T   | T   | T                     | T         | T         | T                           |
| T   | F   | F                     | F         | T         | F                           |
| F   | T   | F                     | T         | F         | F                           |
| F   | F   | T                     | T         | T         | T                           |

## When to use

Expand a biconditional into two implications whenever you need to prove an "if and only if" statement: prove both directions separately ($p \Rightarrow q$ and $q \Rightarrow p$).

**Related workthroughs:** All logic-and-proofs workthroughs.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
