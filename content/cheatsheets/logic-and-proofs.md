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
| Direct proof | direkte bevis | Assume hypothesis, derive conclusion by logical steps. |
| Proof by cases | bevis ved tilfælde | Split into exhaustive cases and prove the claim in each. |
| Vacuous truth | tom sandhed | $p\to q$ is true when $p$ is false, regardless of $q$. |
| Tautological consequence | tautologisk følgeslutning | $q$ follows from premises if the implication is a tautology. |
| Logical equivalence | logisk ekvivalens | $p\equiv q$ when $p\leftrightarrow q$ is a tautology (same truth table). |
| Free variable | fri variabel | A variable not bound by a quantifier; expression is not a proposition until bound. |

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
| Hypothetical syllogism | hypothetisk syllogisme | $p\to q,\ q\to r \vdash p\to r$. Chain implications. |
| Disjunctive syllogism | disjunktiv syllogisme | $p\lor q,\ \neg p \vdash q$. Eliminate one disjunct. |
| Resolution | resolution | $(p\lor q)\land(\neg p\lor r)\vdash q\lor r$. Core of automated theorem proving. |
| Conjunction introduction | konjunktions-indførelse | $p,\ q \vdash p\land q$. Combine two established facts. |
| Universal instantiation | universiel instantiation | $\forall x\,P(x)\vdash P(c)$ for any particular $c$. |
| Existential generalization | eksistensiel generalisering | $P(c)\vdash \exists x\,P(x)$. From an instance to an existence claim. |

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
| $p\to q,\ q\to r \Rightarrow p\to r$ | Hypothetical syllogism (chain implications). |
| $p\lor q,\ \neg p \Rightarrow q$ | Disjunctive syllogism (eliminate a disjunct). |
| $(p\lor q)\land(\neg p\lor r) \Rightarrow q\lor r$ | Resolution rule. |
| $p,\ q \Rightarrow p\land q$ | Conjunction introduction. |
| $\forall x\,P(x) \Rightarrow P(c)$ | Universal instantiation. |
| $P(c) \Rightarrow \exists x\,P(x)$ | Existential generalization. |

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
- **Distribute $\forall$ over $\land$**: $\forall x\,(P(x)\land Q(x))\equiv(\forall x\,P(x))\land(\forall x\,Q(x))$. Valid.
- **Distribute $\exists$ over $\lor$**: $\exists x\,(P(x)\lor Q(x))\equiv(\exists x\,P(x))\lor(\exists x\,Q(x))$. Valid.
- **Do NOT distribute $\forall$ over $\to$**: $\forall x\,(P(x)\to Q(x))\not\equiv(\forall x\,P(x))\to(\forall x\,Q(x))$.
- **Nested quantifier order matters**: $\forall x\,\exists y\,P(x,y)$ means for each $x$ there is (possibly different) $y$; $\exists y\,\forall x\,P(x,y)$ means one $y$ works for all $x$. The latter implies the former, not conversely.
- **Proof by cases setup**: To prove $C$ from $A\lor B$, prove $A\Rightarrow C$ and $B\Rightarrow C$ separately.
- **Vacuous truth check**: An implication $p\to q$ with false antecedent $p$ is automatically true; watch for empty-domain universal statements $\forall x\in\varnothing\,P(x)$ which are vacuously true.

## Common exam traps

- Reading $p \to q$ as "$p$ and $q$". It is false ONLY for $T \to F$.
- Treating ordinary "or" as exclusive-or. Unless "but not both" is stated, use inclusive-or.
- Claiming $p\to q$, $q\to p$, $\neg p\to\neg q$, $\neg q\to\neg p$ are all equivalent. Only statement and contrapositive are.
- Negating "for every" as "for every ... not". Correct: "there exists ... not".
- Moving negation past connective but forgetting to flip $\forall \leftrightarrow \exists$.
- Concluding a universal statement true after checking several cases. Only induction or general argument proves it.
- Treating a statement with a free variable (e.g. "$x+1>0$") as a proposition before domain/quantifiers are specified.
- Selecting converse or inverse as a proof method. Reverse implication only after verifying the converse is true.
- Swapping quantifier order: $\forall x\,\exists y$ is not the same as $\exists y\,\forall x$.
- Distributing $\forall$ over $\to$ incorrectly: $\forall x(P(x)\to Q(x))\not\equiv(\forall xP(x))\to(\forall xQ(x))$.
- Treating vacuously true implications as false; $F\to anything$ is true.
- Assuming $\exists x\,P(x)\lor\exists x\,Q(x)$ implies $\exists x\,(P(x)\land Q(x))$ — witnesses may differ.
- Negating only the inner proposition but not flipping the quantifier.
- Confusing logical equivalence ($\equiv$, same truth table) with material implication ($\to$).
- Using a specific instance $P(c)$ to prove a universal $\forall x\,P(x)$; one example never proves a universal.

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

6. **Negate** $\exists x\in\mathbb R\,(x^2<0)$.  
   Answer: $\forall x\in\mathbb R\,(x^2\ge0)$.

7. **Rewrite** $p\leftrightarrow q$ using only $\neg,\land,\lor$.  
   Answer: $(p\land q)\lor(\neg p\land\neg q)$.

8. **Is** $\forall x\,(P(x)\to Q(x))\equiv(\forall x\,P(x))\to(\forall x\,Q(x))$?  
   Answer: No. Counterexample: domain $\{1,2\}$, $P=\{1\}$, $Q=\varnothing$: LHS false? Actually LHS: for x=1, P(1)→Q(1) = T→F = F, so LHS false. RHS: $(\forall xP(x))=F$, so $F\to(\forall xQ(x))=T$. LHS F vs RHS T, not equivalent.

9. **Proof by cases**: Prove $n^2$ is even or odd for any integer $n$.  
   Answer: Case $n=2k$: $n^2=4k^2$ even. Case $n=2k+1$: $n^2=4k^2+4k+1$ odd. Exhaustive.

10. **Vacuous truth**: Is $\forall x\in\varnothing\,(x^2=-1)$ true?  
    Answer: Yes, vacuously — no element in empty set violates it.

## Related

- Topic guide: `/topics/logic-and-proofs/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
