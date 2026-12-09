# Derivation: Quantifier negation

**Formulas:** $$\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$$ and $$\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$$

## First law: negation of a universal

$\neg \forall x\, P(x)$ reads "it is not the case that $P(x)$ holds for every $x$". For this to be true, there must be at least one $x$ for which $P(x)$ fails. That is exactly $\exists x\, \neg P(x)$: "there exists an $x$ such that $P(x)$ is false."

**Counterexample to the common mistake:** The negation is NOT $\forall x\, \neg P(x)$ ("for every $x$, $P(x)$ is false"). That is much stronger: it says nothing satisfies $P$, whereas the correct negation only says at least one thing fails $P$.

## Second law: negation of an existential

$\neg \exists x\, P(x)$ reads "there does not exist an $x$ such that $P(x)$". That means $P(x)$ is false for every $x$, i.e. $\forall x\, \neg P(x)$.

## Conditions

The domain of discourse must be fixed and non-empty. If the domain is empty, $\forall x\, P(x)$ is vacuously true and $\exists x\, P(x)$ is false, but the equivalences still hold in standard (non-empty) first-order logic.

## Examples

- Negation of "All humans are mortal" ($\forall x\, H(x) \to M(x)$): "There exists a human who is not mortal" ($\exists x\, H(x) \land \neg M(x)$).
- Negation of "Some students passed" ($\exists x\, S(x) \land P(x)$): "No students passed" ($\forall x\, S(x) \to \neg P(x)$).

**Related workthroughs:** All logic-and-proofs workthroughs (quantifier questions).

**Formula explorer:** [logic-and-proofs](../formula-explorer/logic-and-proofs.md)
