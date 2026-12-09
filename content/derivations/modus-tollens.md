# Derivation: Modus tollens

**Rule:** $$p \to q,\quad \neg q \;\Rightarrow\; \neg p$$

## Statement

Modus tollens ("denying the consequent", Latin "mode that denies"): from the premises $p \to q$ and $\neg q$, conclude $\neg p$. If the consequent is false, then the antecedent cannot have been true — otherwise the conditional would be violated.

## Derivation

By contraposition, $p \to q \equiv \neg q \to \neg p$.

- We are given $\neg q$ (true).
- Apply modus ponens to $\neg q \to \neg p$ with antecedent $\neg q$: conclude $\neg p$.

Equivalently, $((p \to q) \land \neg q) \to \neg p$ is a tautology: if $p$ were true, then $p \to q$ would force $q$ true, contradicting $\neg q$.

## Example

- Premise 1: If it is raining, then the street is wet. ($p \to q$)
- Premise 2: The street is not wet. ($\neg q$)
- Conclusion: It is not raining. ($\neg p$)

## Common confusion

- Valid: modus tollens — from $\neg q$ and $p \to q$, conclude $\neg p$.
- Invalid (fallacy of denying the antecedent): from $\neg p$ and $p \to q$, conclude $\neg q$.
- Invalid (fallacy of affirming the consequent): from $q$ and $p \to q$, conclude $p$.

## When to use

Whenever a conditional and the negation of its consequent have been established, to infer the negation of the antecedent. It follows directly from contraposition plus modus ponens, and is used in indirect-style reasoning across the logic-and-proofs workthroughs.

**Related workthroughs:** E16 q1–q14, E19 q1–q13, q27, E20 q1–q20.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
