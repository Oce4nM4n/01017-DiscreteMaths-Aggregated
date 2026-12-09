# Derivation: Modus ponens and Modus tollens

## 1. Modus ponens (affirming the antecedent)

**Rule:** $$p,\quad p \to q \;\Rightarrow\; q$$

### Derivation

By the implication rewrite, $p \to q \equiv \neg p \lor q$.
- We are given $p$ (true) and $\neg p \lor q$ (true).
- Since $p$ is true, $\neg p$ is false.
- For $\neg p \lor q$ to be true when $\neg p$ is false, $q$ must be true.
- Therefore $q$.

### Intuition

"If $p$ then $q$, and $p$ is the case, so $q$ is the case." This is the fundamental deductive step: from a conditional and its antecedent, detach the consequent.

## 2. Modus tollens (denying the consequent)

**Rule:** $$p \to q,\quad \neg q \;\Rightarrow\; \neg p$$

### Derivation

By contraposition, $p \to q \equiv \neg q \to \neg p$.
- We are given $\neg q$.
- Apply modus ponens to $\neg q \to \neg p$ with antecedent $\neg q$: conclude $\neg p$.

### Intuition

"If $p$ then $q$, and $q$ is false, so $p$ must be false." If the consequent fails, the antecedent cannot have held (otherwise the conditional would be violated).

## Common confusion

- Modus ponens: from $p$ and $p \to q$, get $q$. (Valid)
- Modus tollens: from $\neg q$ and $p \to q$, get $\neg p$. (Valid)
- Fallacy of affirming the consequent: from $q$ and $p \to q$, conclude $p$. (INVALID — $q$ could be true for other reasons.)
- Fallacy of denying the antecedent: from $\neg p$ and $p \to q$, conclude $\neg q$. (INVALID — $q$ could still be true.)

**Related workthroughs:** All logic-and-proofs workthroughs.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
