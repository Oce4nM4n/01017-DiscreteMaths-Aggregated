# Derivation: Modus ponens

**Rule:** $$p,\quad p \to q \;\Rightarrow\; q$$

## Statement

Modus ponens ("affirming the antecedent", Latin "mode that affirms"): from the premises $p$ and $p \to q$, conclude $q$. It is the fundamental rule of detachment: if the antecedent holds and the conditional holds, the consequent follows.

## Derivation

By the implication rewrite, $p \to q \equiv \neg p \lor q$.

- We are given $p$ (true) and $\neg p \lor q$ (true).
- Since $p$ is true, $\neg p$ is false.
- For the disjunction $\neg p \lor q$ to be true while $\neg p$ is false, $q$ must be true.

Therefore $q$ follows from the two premises. Equivalently, $((p \land (p \to q)) \to q)$ is a tautology: the only case where $p \to q$ is false is $p = \top, q = \bot$, which is ruled out by the premise $p = \top$.

## Example

- Premise 1: If it is raining, then the street is wet. ($p \to q$)
- Premise 2: It is raining. ($p$)
- Conclusion: The street is wet. ($q$)

## Common confusion

- Valid: modus ponens — from $p$ and $p \to q$, conclude $q$.
- Invalid (fallacy of affirming the consequent): from $q$ and $p \to q$, conclude $p$. ($q$ may be true for other reasons.)
- Invalid (fallacy of denying the antecedent): from $\neg p$ and $p \to q$, conclude $\neg q$. ($q$ may still hold.)

## When to use

Whenever a conditional and its antecedent have both been established, to detach the consequent. One of the core inference rules in propositional logic, used in direct proofs across the logic-and-proofs workthroughs.

**Related workthroughs:** E16 q1–q14, E19 q1–q13, q27, E20 q1–q20.

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
