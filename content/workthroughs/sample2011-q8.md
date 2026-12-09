# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 8

**Question id:** sample2011-q8
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Gyldig (den logiske ækvivalens holder).

## The question

Brug tableau-metoden til at vise at $\forall x$ $\forall y$ P(x, y) $\equiv$ $\forall y$ $\forall x$ P(x, y).
$$
\begin{array}{c|l}

\end{array}
$$

## Strategy

This is a propositional/predicate-logic question. Recognise it by the connectives (\(\land, \lor, \to, \leftrightarrow, \neg\)) and quantifiers (\(\forall, \exists\)). Reach for the implication rewrite \(p \to q \equiv \neg p \lor q\), De Morgan's laws and the quantifier-negation rules, then simplify until the answer is Gyldig (den logiske ækvivalens holder)..

## How to recognize this question
Look for propositional and predicate-logic symbols: connectives (\(\land, \lor, \to, \leftrightarrow, \neg\)) and quantifiers (\(\forall, \exists\)). Phrases such as "logical consequence", "valid", "tautology", "counterexample", "tableau", "equivalent", or "interpretation" signal this question type. You may be asked to judge a formula as true/false, complete a tableau, or decide whether one formula entails another.
## Generalizable procedure
1. Translate the statement into symbolic logic.
2. Identify the main connective and the order of quantifiers.
3. For implication/equivalence questions, rewrite using \(p \to q \equiv \neg p \lor q\) and \(p \leftrightarrow q \equiv (p\to q)\land(q\to p)\).
4. For truth/falsity, either prove validity (all models) or exhibit a counterexample (one model where it fails).
5. Check quantifier order carefully: \(\forall x\exists y\) is NOT the same as \(\exists y\forall x\).
6. Conclude True/False and justify with the governing rule.
## Step-by-step solution

1. Equivalence reduces to validity of $\forall x$ $\forall y$ P(x, y) $\leftrightarrow$ $\forall y$ $\forall x$ P(x, y).
2. Tableau with root ... : F closes on both branches (as shown in the official solution), so the formula is valid and the equivalence holds.
3. Final answer: Gyldig (den logiske ækvivalens holder).

## Why this works
Propositional logic is truth-functional: the truth of a compound formula depends only on the truth values of its parts. Quantifier order matters because \(\forall x\exists y\) lets y depend on x, while \(\exists y\forall x\) requires one y to work for every x. A tableau closes when a branch contains a contradiction, proving the original set unsatisfiable.
## Formulae used

- $p \to q \equiv \neg p \lor q$
- $\neg(p \to q) \equiv p \land \neg q$
- $p \to q \equiv \neg q \to \neg p$
- $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$
- $\neg(p \land q) \equiv \neg p \lor \neg q$
- $\neg(p \lor q) \equiv \neg p \land \neg q$
- $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$
- $\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$
- $p,\ p \to q\ \Rightarrow q$
- $p \to q,\ \neg q\ \Rightarrow \neg p$

## Common traps

- Reading \(p \to q\) as "\(p\) and \(q\)." The conditional is false only for \(T \to F\).
- Treating ordinary "or" as exclusive-or. Unless the text says "but not both," use inclusive-or.
- Confusing the converse/inverse with the contrapositive. Only a statement and its contrapositive are always equivalent.
- Negating "for every" as "for every ... not." The correct negation begins with "there exists."

## Search terms / keywords
logic, propositional logic, predicate logic, quantifier, tautology, valid, counterexample, tableau, logical consequence, implication, equivalence, De Morgan
## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Notebook: [logic_proofs.ipynb](../notebooks/logic_proofs.ipynb)
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 8
