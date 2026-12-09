# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 7

**Question id:** sample2011-q7
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

## The question

2. Oversæt "π er ikke et rationelt tal" til en formel i prædikatlogik.

## Strategy

This is a propositional/predicate-logic question. Recognise it by the connectives (\(\land, \lor, \to, \leftrightarrow, \neg\)) and quantifiers (\(\forall, \exists\)). Reach for the implication rewrite \(p \to q \equiv \neg p \lor q\), De Morgan's laws and the quantifier-negation rules, then simplify until the answer is $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$.

## Step-by-step solution

1. A rational number is m/n for integers m, n with n $\neq$ 0. "$\pi$ is not rational" means there are no integers x, y with x $\neq$ 0 such that $\pi$ $\cdot$ x = y (i.e. $\pi$ = y/x).
2. I(x) means x is an integer.
3. So the formula is $\lnot$ $\exists x$ $\exists y$ (I(x) $\land$ I(y) $\land$ x $\neq$ 0 $\land$ $\pi$ $\cdot$ x = y).
4. Final answer: $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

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

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Notebook: [logic_proofs.ipynb](../notebooks/logic_proofs.ipynb)
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 7
