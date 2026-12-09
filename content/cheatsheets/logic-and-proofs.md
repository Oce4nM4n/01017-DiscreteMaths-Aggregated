# Logic and Proofs cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Proposition | et udsagn | A declarative sentence that is true or false, not both. |
| Implication | en implikation | $p \to q$; false only when $p=T, q=F$. |
| Biconditional | en bikonditional | $p \leftrightarrow q$; true when $p,q$ have same truth value. |
| Tautology | en tautologi | True for every valuation. |
| Contradiction | en kontradiktion | False for every valuation. |
| Contrapositive | kontrapositionen | $\neg q \to \neg p$ of $p \to q$; logically equivalent. |
| Converse | den omvendte implikation | $q \to p$; not equivalent to original. |
| Inverse | den modsatte implikation | $\neg p \to \neg q$; not equivalent to original. |
| Quantifier | kvantifikator | $\forall$ (for alle) or $\exists$ (der findes). |
| Counterexample | et mod eksempel | A single case falsifying a universal statement. |
| Modus ponens | modus ponens | $p, p\to q \Rightarrow q$. |
| Modus tollens | modus tollens | $p\to q, \neg q \Rightarrow \neg p$. |
| Proof by contradiction | bevis ved kontradiktion | Assume $\neg P$, derive contradiction, conclude $P$. |
| Proof by contraposition | bevis ved kontraposition | Prove $\neg q \to \neg p$ instead of $p \to q$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Contrapositive equivalence | $p \to q \equiv \neg q \to \neg p$ | Proving an implication by flipping and negating. |
| De Morgan (propositional) | $\neg(p \land q) \equiv \neg p \lor \neg q$; $\neg(p \lor q) \equiv \neg p \land \neg q$ | Pushing negation inside conjunctions/disjunctions. |
| Quantifier negation | $\neg\forall x\,P(x) \equiv \exists x\,\neg P(x)$; $\neg\exists x\,P(x) \equiv \forall x\,\neg P(x)$ | Negating universally/existentially quantified statements. |
| Implication rewrite | $p \to q \equiv \neg p \lor q$ | Converting implications to disjunctions for truth tables. |
| Exclusive or | $p \oplus q \equiv (p \land \neg q) \lor (\neg p \land q)$ | "Præcis én af" statements. |
| Modus ponens | $p, p\to q \vdash q$ | Direct deduction from premise and implication. |
| Modus tollens | $p\to q, \neg q \vdash \neg p$ | Deduction by negating the conclusion. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $p \to q \equiv \neg p \lor q$ | Rewrite implication as disjunction. |
| $\neg(p \to q) \equiv p \land \neg q$ | Negate an implication. |
| $p \to q \equiv \neg q \to \neg p$ | Contrapositive — use for proof by contraposition. |
| $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$ | Expand biconditional. |
| $p \oplus q \equiv (p \land \neg q) \lor (\neg p \land q)$ | "Exactly one of $p,q$". |
| $\neg(p \land q) \equiv \neg p \lor \neg q$ | De Morgan: negate conjunction. |
| $\neg(p \lor q) \equiv \neg p \land \neg q$ | De Morgan: negate disjunction. |
| $\neg\forall x\,P(x) \equiv \exists x\,\neg P(x)$ | Negate universal quantifier. |
| $\neg\exists x\,P(x) \equiv \forall x\,\neg P(x)$ | Negate existential quantifier. |
| $p, p\to q \Rightarrow q$ | Modus ponens. |
| $p\to q, \neg q \Rightarrow \neg p$ | Modus tollens. |

## Identities & manipulation techniques

- **Implication ↔ disjunction**: $p \to q \iff \neg p \lor q$. Use this to eliminate $\to$ in truth tables or algebraic proofs.
- **Contrapositive recipe**: To prove $p \to q$, instead prove $\neg q \to \neg p$. The hypotheses and conclusion are swapped and negated.
- **Negation drill**:
  - $\neg(p \land q) \to \neg p \lor \neg q$
  - $\neg(p \lor q) \to \neg p \land \neg q$
  - $\neg(p \to q) \to p \land \neg q$
  - $\neg(p \leftrightarrow q) \to (p \land \neg q) \lor (\neg p \land q)$
  - $\neg\forall x\,P(x) \to \exists x\,\neg P(x)$
  - $\neg\exists x\,P(x) \to \forall x\,\neg P(x)$
- **Proof method checklist**:
  - Direct: Assume $p$, derive $q$.
  - Contraposition: Assume $\neg q$, derive $\neg p$.
  - Contradiction: Assume $\neg(p \to q)$ i.e. $p \land \neg q$, derive $\bot$.
  - Cases: Split on a disjunction $r \lor \neg r$ or cases of a variable.
- **Quantifier manipulation**:
  - $\forall x\,(P(x) \land Q(x)) \equiv (\forall x\,P(x)) \land (\forall x\,Q(x))$
  - $\exists x\,(P(x) \lor Q(x)) \equiv (\exists x\,P(x)) \lor (\exists x\,Q(x))$
  - $\forall x\,(P(x) \to Q(x)) \not\equiv (\forall x\,P(x)) \to (\forall x\,Q(x))$ — do NOT distribute $\forall$ over $\to$.
- **Counterexample search order**: For $\forall x\,P(x)$, test boundary values ($0,1,n$, empty set, singletons) first; a single counterexample suffices.
- **Calculator**: `tautology_checker("(p => q) <=> (not q => not p)")` returns `is_tautology=True`.

## Common exam traps

- Reading $p \to q$ as "$p$ and $q$". It is false ONLY for $T \to F$.
- Treating ordinary "or" as exclusive-or. Unless "but not both" is stated, use inclusive-or.
- Claiming $p\to q$, $q\to p$, $\neg p\to\neg q$, $\neg q\to\neg p$ are all equivalent. Only statement and contrapositive are.
- Negating "for every" as "for every ... not". Correct: "there exists ... not".
- Moving negation past connective but forgetting to flip $\forall \leftrightarrow \exists$.
- Concluding a universal statement true after checking several cases. Only induction or general argument proves it.
- Treating a statement with a free variable (e.g. "$x+1>0$") as a proposition before domain/quantifiers are specified.
- Selecting converse or inverse as a proof method. Reverse implication only after verifying the converse is true.

## Quick self-check

1. **Negate** $\forall x\in\mathbb N\,(x^2 \ge x)$.  
   Answer: $\exists x\in\mathbb N\,(x^2 < x)$.

2. **Rewrite** $p \to (q \lor r)$ using only $\neg, \land, \lor$.  
   Answer: $\neg p \lor q \lor r$.

3. **Prove by contraposition**: If $n^2$ is odd, then $n$ is odd.  
   Answer: Assume $n$ even ($n=2k$), then $n^2=4k^2$ even. Contrapositive proven.

4. **Is** $(p \to q) \to (\neg p \to \neg q)$ a tautology?  
   Answer: No (inverse is not equivalent). Counterexample: $p=F, q=T$.

5. **Calculator check**: Run `tautology_checker("(p => q) <=> (not q => not p)")`.  
   Answer: `True` — confirms contrapositive equivalence.

## Related

- Topic guide: `/topics/logic-and-proofs/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
