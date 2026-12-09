# Derivation: Principle of mathematical induction

**Formula:** $$[P(b) \land \forall k \ge b\, (P(k) \Rightarrow P(k+1))] \Rightarrow \forall n \ge b\, P(n)$$

## The two steps

1. **Base case:** Prove $P(b)$ for the smallest value $b$ (usually $b = 0$ or $b = 1$).
2. **Inductive step:** Fix an arbitrary $k \ge b$. Assume $P(k)$ (this is the *inductive hypothesis*). Using only that assumption, prove $P(k+1)$.

## Why it works (the domino argument)

Think of $P(0), P(1), P(2), \ldots$ as an infinite row of dominoes.
- The base case knocks over the first domino ($P(b)$ is true).
- The inductive step says: whenever domino $k$ is knocked over, domino $k+1$ is also knocked over ($P(k) \Rightarrow P(k+1)$).
- By induction, every domino falls: $P(n)$ is true for all $n \ge b$.

## Formal justification (well-ordering)

Suppose, for contradiction, that some $n \ge b$ has $P(n)$ false. Let $n_0$ be the *smallest* such counterexample (well-ordering of $\mathbb{N}$ ensures a smallest one exists).
- Since $P(b)$ is true, $n_0 > b$, so $n_0 - 1 \ge b$.
- By minimality of $n_0$, $P(n_0 - 1)$ is true.
- The inductive step with $k = n_0 - 1$ gives $P((n_0 - 1) + 1) = P(n_0)$, contradicting that $P(n_0)$ is false.
- Hence no counterexample exists; $P(n)$ holds for all $n \ge b$.

## Common errors

- **Wrong base case:** Proving $P(1)$ when the claim starts at $n = 0$, or vice versa. The base must match the smallest claimed $n$.
- **Assuming the conclusion:** In the inductive step, assume $P(k)$, not $P(k+1)$. You must derive $P(k+1)$ from $P(k)$, not assume it.
- **Skipping the algebra:** The inductive step must explicitly connect the hypothesis to the conclusion (e.g. substitute $P(k)$ into the definition of $P(k+1)$ and simplify).

**Related workthroughs:** E16 q15–q16, E19 q16–q18.

**Formula explorer:** [induction-and-recursion](../formula-explorer/induction-and-recursion.md)
