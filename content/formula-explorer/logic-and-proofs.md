# Formula explorer: Logic and Proofs

This page collects the core logical equivalences and inference rules used across the logic-and-proofs workthroughs (E16 q1–q14, E19 q1–q13, q27, E20 q1–q20). Each entry names the formula, states the variables and conditions, and explains when it applies.

---

## 1. Implication rewrite

**Formula:** $$p \to q \equiv \neg p \lor q$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** Always, for any material implication $p \to q$. It rewrites an "if-then" as a disjunction ("not p or q"), which is useful because disjunction and negation are easier to manipulate with De Morgan's laws and distribution.

**Why it works:** The only case where $p \to q$ is false is $p = \top$ and $q = \bot$. The formula $\neg p \lor q$ is false in exactly that same case ($\neg p = \bot$ and $q = \bot$), so they are logically equivalent.

**Derivation:** [implication-rewrite](../derivations/implication-rewrite.md)

---

## 2. Negation of an implication

**Formula:** $$\neg(p \to q) \equiv p \land \neg q$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** When you need to negate an "if-then" statement. The negation of "$p$ implies $q$" is "$p$ is true and $q$ is false" — the single case that makes the implication fail.

**Why it works:** Applying the implication rewrite to $\neg(p \to q)$ gives $\neg(\neg p \lor q)$, and De Morgan turns that into $\neg\neg p \land \neg q \equiv p \land \neg q$.

**Derivation:** [negation-of-implication](../derivations/negation-of-implication.md)

---

## 3. Contrapositive

**Formula:** $$p \to q \equiv \neg q \to \neg p$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** Always. Replacing an implication by its contrapositive preserves truth. This is the basis of modus tollens and of proof by contraposition.

**Why it works:** Both sides are false only in the case $p = \top, q = \bot$:
- $p \to q$ is false exactly when $p$ is true and $q$ is false.
- $\neg q \to \neg p$ is false exactly when $\neg q = \top$ (so $q = \bot$) and $\neg p = \bot$ (so $p = \top$).

Same single failing case, so equivalent.

**Derivation:** [contrapositive](../derivations/contrapositive.md)

---

## 4. Biconditional expansion

**Formula:** $$p \leftrightarrow q \equiv (p \to q) \land (q \to p)$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** Always. The biconditional "p if and only if q" means both directions hold: $p$ implies $q$ and $q$ implies $p$. It is true exactly when $p$ and $q$ have the same truth value.

**Derivation:** [biconditional](../derivations/biconditional.md)

---

## 5. De Morgan's laws

**Formulas:** $$\neg(p \land q) \equiv \neg p \lor \neg q$$ and $$\neg(p \lor q) \equiv \neg p \land \neg q$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** When negating a conjunction or disjunction. The negation of "and" becomes "or" of the negations, and vice versa.

**Why it works:** Check the single falsifying case. $\neg(p \land q)$ is false exactly when $p \land q$ is true, i.e. $p = \top$ and $q = \top$. Meanwhile $\neg p \lor \neg q$ is false exactly when both $\neg p = \bot$ and $\neg q = \bot$, i.e. $p = \top$ and $q = \top$. Same case.

**Derivation:** [de-morgan-laws](../derivations/de-morgan-laws.md)

---

## 6. Quantifier negation

**Formulas:** $$\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$$ and $$\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$$

**Variables:** $x$ is a variable; $P(x)$ is a predicate (formula with free variable $x$). The domain of discourse must be fixed and non-empty.

**When it applies:** When negating a quantified statement. "Not for all x, P(x)" means "there exists an x for which P(x) is false". "There does not exist an x such that P(x)" means "for all x, P(x) is false".

**Derivation:** [quantifier-negation](../derivations/quantifier-negation.md)

---

## 7. Modus ponens

**Rule:** $$p,\quad p \to q \;\Rightarrow\; q$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** When you have established $p$ and also established $p \to q$, you may conclude $q$. This is the fundamental rule of deduction (detachment).

**Derivation:** [modus-ponens](../derivations/modus-ponens.md)

---

## 8. Modus tollens

**Rule:** $$p \to q,\quad \neg q \;\Rightarrow\; \neg p$$

**Variables:** $p, q$ are any propositional formulas.

**When it applies:** When you have established $p \to q$ and also established that $q$ is false, you may conclude that $p$ is false. Follows from the contrapositive plus modus ponens.

**Derivation:** [modus-tollens](../derivations/modus-tollens.md)

---

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Notebook: [logic_proofs.ipynb](../notebooks/logic_proofs.ipynb)
