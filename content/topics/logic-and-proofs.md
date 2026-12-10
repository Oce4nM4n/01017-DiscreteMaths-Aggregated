# Logic and Proofs

## Key facts

- A proposition (et udsagn) is a declarative sentence that is true or false, but not both. Questions, commands, and sentences with free variables are not propositions.
- An implication $p\to q$ (en implikation) is false only in the row $p=T,\ q=F$. Thus $p\to q\equiv \neg p\lor q$.
- A biconditional $p\leftrightarrow q$ (en biconditional) is true exactly when $p$ and $q$ have the same truth value.
- “$p$ or $q$” is normally inclusive: it is true when either or both are true. Exclusive-or $\oplus$ is true only when exactly one is true.
- A tautology (en tautologi) is true for every valuation; a contradiction (en kontradiktion) is false for every valuation.
- A logically valid argument (et gyldigt argument) has a true conclusion whenever all its premises are true.
- The contrapositive (kontrapositionen) of $p\to q$ is $\neg q\to\neg p$. A statement and its contrapositive are equivalent; its converse and inverse need not be.
- The negation rules are $\neg(\forall x\,P(x))\equiv\exists x\,\neg P(x)$ and $\neg(\exists x\,P(x))\equiv\forall x\,\neg P(x)$.
- Direct proof, proof by contraposition (bevis ved kontraposition), and proof by contradiction (bevis ved kontradiktion) are the main conditional-proof methods.
- To disprove a universal statement, one counterexample (et mod eksempel) suffices. To prove an existential statement, exhibit one witness.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Proposition | Et udsagn | A declarative sentence that is true or false, but not both; questions and sentences with free variables are not propositions. |
| Tautology | En tautologi | A formula true under every valuation; example $p\lor\neg p$ (law of excluded middle). |
| Contradiction | En kontradiktion | A formula false under every valuation; example $p\land\neg p$. |
| Contrapositive | Kontrapositionen | Of $p\to q$, the statement $\neg q\to\neg p$; equivalent to the original implication. |
| Converse | Den omvendte | Of $p\to q$, the statement $q\to p$; not equivalent to the original in general. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Contrapositive equivalence | $p\to q\equiv\neg q\to\neg p$. | To prove an implication by assuming the negation of the conclusion. |
| De Morgan's laws | $\neg(p\land q)\equiv\neg p\lor\neg q$ and $\neg(p\lor q)\equiv\neg p\land\neg q$. | To negate a conjunction or disjunction; the connective flips. |
| Modus ponens | From $p$ and $p\to q$ infer $q$. | The basic direct inference step in a proof. |
| Modus tollens | From $p\to q$ and $\neg q$ infer $\neg p$. | To rule out the hypothesis when the conclusion fails. |
| Law of excluded middle | $p\lor\neg p$ is a tautology. | To justify proof by cases on $p$ and $\neg p$. |

## Formulae & identities

### Propositions and truth conditions

**Conjunction.** $p \land q$ is true exactly when both $p$ and $q$ are true, and false otherwise. $p$ and $q$ are propositional variables (statements that are true or false) and $\land$ reads "and."

1. Is $5 > 3 \land 7 < 2$ true? - Evaluate each side of $\land$: $5>3$ is true but $7<2$ is false, so the conjunction is false. **Answer:** False.
2. Symbolise "the integer $n$ is even and $n>10$." - Let $E(n)$ mean "$n$ is even" and $G(n)$ mean "$n>10$"; combine as $E(n)\land G(n)$. **Answer:** $E(n)\land G(n)$.

**Inclusive disjunction.** $p \lor q$ is true when either or both of $p,q$ are true; it is false only when both are false. $\lor$ reads "or" (inclusive unless the text says "but not both").

1. Is $2+2=5 \lor 3\times 3=9$ true? - The second disjunct is true, so the inclusive disjunction is true. **Answer:** True.
2. Symbolise "x is negative or x is zero." - Let $N(x)$ mean "$x<0$" and $Z(x)$ mean "$x=0$"; write $N(x)\lor Z(x)$. **Answer:** $N(x)\lor Z(x)$.

**Exclusive or.** $p \oplus q \equiv (p \land \neg q) \lor (\neg p \land q)$ is true exactly when exactly one of $p,q$ is true. Symbols: $\oplus$ exclusive-or, $\neg$ negation ("not").

1. For $x=2$, is "$x=2$ or $x=3$, but not both" true? - Exactly one disjunct holds, so the exclusive or is true. **Answer:** True.
2. Symbolise "the light is on or off, but not both." - Let $L$ mean "the light is on"; "off" is $\neg L$, so write $L\oplus\neg L$. **Answer:** $L\oplus\neg L$. (Exam trap: do not write $L\lor\neg L$, which is always true.)

**Implication.** $p \to q$ is false only for $p=T,q=F$; equivalently $p \to q \equiv \neg p \lor q$. $p$ is the hypothesis (antecedent) and $q$ the conclusion (consequent).

1. Is "if $2+2=4$ then Paris is the capital of France" true? - Antecedent true, consequent true, so the implication is true. **Answer:** True.
2. Symbolise "$n$ is prime only if $n>1$." - "$P$ only if $Q$" means $P\to Q$: $P(n)\to(n>1)$. **Answer:** $P(n)\to(n>1)$.

**Biconditional.** $p \leftrightarrow q \equiv (p \to q)\land(q \to p)$ is true exactly when $p$ and $q$ have the same truth value.

1. Is "$n$ is even if and only if $n+1$ is odd" true? - Both sides have the same truth value for every integer $n$, so the biconditional is true. **Answer:** True.
2. Expand $(x>0)\leftrightarrow(x^2>0)$ into implications. - $(x>0\to x^2>0)\land(x^2>0\to x>0)$. **Answer:** $(x>0\to x^2>0)\land(x^2>0\to x>0)$. (Exam trap: the second implication is false for $x=-1$, so the biconditional itself is not valid — expansion does not imply truth.)

**Negation.** $\neg p$ is true exactly when $p$ is false.

1. Negate "7 is prime." - "7 is not prime"; since 7 is prime, the negation is false. **Answer:** $\neg P$ where $P$ is "7 is prime"; the negation is false.
2. Simplify $\neg\neg p$. - Double negation cancels: $\neg\neg p\equiv p$. **Answer:** $p$.

### Tautology, contradiction, validity, satisfiability

**Tautology.** A tautology is true for every valuation; example $p\lor\neg p$ (law of excluded middle).

1. Is $(p\to q)\lor(p\to\neg q)$ a tautology? - If $p=T$ the two terms are $q$ and $\neg q$; if $p=F$ both implications are true; either way the result is true. **Answer:** Yes, tautology.
2. Is $p\land\neg p$ a tautology? - It is false for both values of $p$. **Answer:** No — it is a contradiction.

**Contradiction.** A contradiction is false for every valuation; example $p\land\neg p$.

1. Is $(p\lor q)\land\neg(p\lor q)$ a contradiction? - It has the form $A\land\neg A$ with $A=p\lor q$. **Answer:** Yes, contradiction.
2. Is $p\lor\neg q$ a contradiction? - No: $p=T$ makes it true, so it is satisfiable. **Answer:** No — satisfiable, not a contradiction.

**Validity.** A formula (or argument) is valid if true under every valuation; an invalid formula may still be satisfiable.

1. Is $p\to q$ valid? - No: $p=T,q=F$ falsifies it, though $p=F$ satisfies it. **Answer:** Satisfiable but not valid — exam trap.
2. Is $(p\land(p\to q))\to q$ valid? - This is modus ponens written as one formula; true under every valuation. **Answer:** Yes, valid.

**Logical equivalence.** $P\equiv Q$ means $P$ and $Q$ have the same truth table; equivalently $P\leftrightarrow Q$ is a tautology.

1. Are $p\to q$ and $\neg q\to\neg p$ equivalent? - Same truth table (contrapositive). **Answer:** Yes.
2. Are $p\to q$ and $q\to p$ equivalent? - No: $p=F,q=T$ makes the first true and the second false. **Answer:** No — exam trap: the converse is not equivalent.

### Conditionals and rules of inference

**Contrapositive.** $p \to q \equiv \neg q \to \neg p$.

1. Prove "if $n^2$ is even then $n$ is even" by contraposition. - Assume $n$ odd: $n=2k+1$, so $n^2=4k^2+4k+1$ is odd; hence $\neg q\to\neg p$. **Answer:** Proven via the contrapositive.
2. Prove "if $n^2$ is odd then $n$ is odd" by contraposition. - Assume $n$ even: $n=2k$, so $n^2=4k^2$ is even. **Answer:** Proven via the contrapositive.

**Converse and inverse.** The converse $q\to p$ and the inverse $\neg p\to\neg q$ are not equivalent to $p\to q$.

1. "If it rains, the street is wet" — does "the street is wet, so it rained" follow? - That is the converse; a sprinkler could wet the street. **Answer:** No — exam trap.
2. "If $n>5$ then $n>3$" — is the inverse "if $n\le5$ then $n\le3$" true? - No: $n=4$. **Answer:** No — exam trap.

**Modus ponens.** $p,\ p\to q \Rightarrow q$: from a premise and an implication, infer the conclusion.

1. Given "if $n$ is even then $n^2$ is even" and "$n$ is even," conclude $n^2$ is even. - Apply modus ponens directly. **Answer:** $n^2$ is even.
2. Given $p\to q$ and $q$, may we conclude $p$? - No; that is affirming the consequent, not modus ponens. **Answer:** No — exam trap.

**Modus tollens.** $p\to q,\ \neg q \Rightarrow \neg p$: negate the conclusion and infer the negation of the hypothesis.

1. "If $n$ is odd then $n^2$ is odd," and $n^2$ is even: conclude $n$ is even. - Apply modus tollens. **Answer:** $n$ is even.
2. From $p\to q$ and $\neg p$, may we conclude $\neg q$? - No; that is denying the antecedent. **Answer:** No — exam trap.

**Negation of an implication.** $\neg(p\to q)\equiv p\land\neg q$: an implication is false exactly when the hypothesis holds and the conclusion fails.

1. Negate "if $x>0$ then $x^2>0$." - "$x>0$ and $x^2\le0$." **Answer:** $x>0\land x^2\le0$.
2. When is "if $p$ then $q$" false? - Exactly when $p$ is true and $q$ is false. **Answer:** $p\land\neg q$.

### Algebra of propositions

**De Morgan's laws.** $\neg(p\land q)\equiv\neg p\lor\neg q$ and $\neg(p\lor q)\equiv\neg p\land\neg q$: negation flips $\land$ to $\lor$ and vice versa.

1. Negate "$x$ is positive and $x$ is even." - "$x$ is not positive or $x$ is not even." **Answer:** $\neg P\lor\neg E$.
2. Negate "$x<0$ or $x>10$." - "$x\ge0$ and $x\le10$." **Answer:** $0\le x\le10$.

**Idempotence, commutativity, associativity, distributivity.** $p\land p\equiv p$, $p\lor p\equiv p$; $p\land q\equiv q\land p$, $p\lor q\equiv q\lor p$; $(p\land q)\land r\equiv p\land(q\land r)$ and dually for $\lor$; $p\land(q\lor r)\equiv(p\land q)\lor(p\land r)$ and $p\lor(q\land r)\equiv(p\lor q)\land(p\lor r)$.

1. Simplify $p\lor(p\land q)$. - Absorption (from idempotence and distributivity): $\equiv p$. **Answer:** $p$.
2. Simplify $(p\land q)\lor(p\land\neg q)$. - Distributivity gives $p\land(q\lor\neg q)\equiv p\land\top\equiv p$. **Answer:** $p$.

### Predicate logic and quantifiers

**Universal quantifier.** $\forall x\,P(x)$ is true exactly when $P(a)$ is true for every $a$ in the domain.

1. Is $\forall x\in\mathbb N\,(x\ge0)$ true? - Every natural number is at least 0. **Answer:** True.
2. Disprove $\forall x\in\mathbb R\,(x^2\ge x)$. - Counterexample $x=\frac12$: $x^2=\frac14<\frac12=x$. **Answer:** False; witness $x=0.5$ — exam trap: checking finitely many cases never proves a universal statement.

**Existential quantifier.** $\exists x\,P(x)$ is true exactly when $P(a)$ is true for some $a$ in the domain.

1. Is $\exists x\in\mathbb N\,(x^2<x)$ true? - No natural number satisfies it. **Answer:** False.
2. Is $\exists x\in\mathbb Z\,(x^2=4)$ true? - $x=2$ works. **Answer:** True; witness $x=2$.

**Quantifier negation.** $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ and $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$: flip the quantifier and negate the matrix.

1. Negate "every student passed the exam." - "Some student did not pass the exam." **Answer:** $\exists s\,\neg Passed(s)$.
2. Negate "there is a prime greater than 100." - "Every prime is at most 100." **Answer:** $\forall x\,(Prime(x)\to x\le100)$ — exam trap: do not merely move the negation inside without also flipping $\forall\leftrightarrow\exists$.

**Negation of a quantified implication.** $\neg\forall x\,(P(x)\to Q(x))\equiv\exists x\,(P(x)\land\neg Q(x))$.

1. Negate "every even number is divisible by 4." - "Some even number is not divisible by 4," e.g. 6. **Answer:** $\exists n\,(Even(n)\land\neg(4\mid n))$; the original statement is false.
2. Why $\exists x\,P(x)\land\exists x\,\neg Q(x)$ is not the negation of $\forall x\,(P(x)\to Q(x))$. - The two existential witnesses may be different objects; the negation needs one and the same $x$ with $P(x)$ and $\neg Q(x)$. **Answer:** One shared $x$ is required — exam trap.

**Predicate syntax.** Predicate symbols apply to terms, not to formulas: $P(P(x,y),f(x,y))$ is ill-formed because $P(x,y)$ is a formula, not a term.

1. Is $\forall x\,\exists y\,P(P(x,y),f(x,y))$ syntactically correct for binary predicate $P$ and binary function $f$? - No: $P(x,y)$ is a formula and cannot be an argument of $P$. **Answer:** Ill-formed — exam trap.
2. Is $\forall x\,(P(x)\to Q(f(x)))$ syntactically correct? - Yes: $f(x)$ is a term, so $Q(f(x))$ is a formula. **Answer:** Yes.

**Distribution limits for quantifiers.** $\forall x\,(P(x)\land Q(x))\equiv(\forall x\,P(x))\land(\forall x\,Q(x))$ and $\exists x\,(P(x)\lor Q(x))\equiv(\exists x\,P(x))\lor(\exists x\,Q(x))$, but $\forall x\,(P(x)\to Q(x))\not\equiv(\forall x\,P(x))\to(\forall x\,Q(x))$.

1. Is $\forall x\,(P(x)\land Q(x))\equiv(\forall x\,P(x))\land(\forall x\,Q(x))$ valid? - Yes: conjunction distributes over $\forall$, and similarly $\exists$ distributes over disjunction. **Answer:** Valid equivalence.
2. Is $\forall x\,(P(x)\to Q(x))\equiv(\forall x\,P(x))\to(\forall x\,Q(x))$ valid? - No: on domain $\{a,b\}$ with $P(a)=T,Q(a)=F,P(b)=F,Q(b)=T$, the left side is false but the right side is $(F\to F)=T$. **Answer:** Not equivalent — exam trap: do not distribute $\forall$ over $\to$.

### Proof methods

**Direct proof.** To prove $p\to q$, assume $p$ and derive $q$.

1. Prove: if $n$ is even then $n^2$ is even. - Write $n=2k$; then $n^2=4k^2=2(2k^2)$, which is even. **Answer:** Direct proof complete.
2. Prove: if $x>0$ and $y>0$ then $x+y>0$. - The sum of two positive numbers is positive. **Answer:** Direct proof complete.

**Proof by contraposition.** To prove $p\to q$, instead prove $\neg q\to\neg p$; the two are equivalent by the contrapositive law.

1. Prove: if $n^2$ is divisible by 4 then $n$ is even. - Contrapositive: $n$ odd $\Rightarrow n=2k+1\Rightarrow n^2=4k^2+4k+1$ odd, hence not divisible by 4. **Answer:** Proven by contraposition.
2. Prove: if $3\mid n^2$ then $3\mid n$. - Contrapositive: $3\nmid n\Rightarrow n=3k\pm1\Rightarrow n^2=9k^2\pm6k+1=3(3k^2\pm2k)+1$, so $3\nmid n^2$. **Answer:** Proven by contraposition.

**Proof by contradiction.** To prove $P$, assume $\neg P$ and derive a contradiction $\bot$; to prove $p\to q$, assume $p\land\neg q$ and derive $\bot$.

1. Prove $\sqrt2$ is irrational. - Assume $\sqrt2=\frac ab$ in lowest terms; then $a^2=2b^2$, so $a$ is even, $a=2k$, then $b^2=2k^2$ makes $b$ even too, contradicting lowest terms. **Answer:** $\sqrt2$ is irrational — proof by contradiction.
2. Prove "if $n^2$ is even then $n$ is even" by contradiction. - Assume $n$ odd while $n^2$ is even; $n$ odd gives $n^2=4k^2+4k+1$ odd, contradicting $n^2$ even. **Answer:** Contradiction completes the proof.

**Proof by cases.** Split on a disjunction such as $r\lor\neg r$ (law of excluded middle) or on cases of a variable, and prove the claim in each case.

1. Prove $n^2+n$ is even for every integer $n$. - Case $n=2k$: $n^2+n=2k(2k+1)$ even. Case $n=2k+1$: $n^2+n=(2k+1)(2k+2)=2(2k+1)(k+1)$ even. **Answer:** Even in both cases.
2. Prove $|x|\ge x$ for every real $x$. - Case $x\ge0$: $|x|=x$. Case $x<0$: $|x|=-x>x$. **Answer:** Proven in both cases.

**Counterexample and witness.** To disprove $\forall x\,P(x)$, one counterexample suffices; to prove $\exists x\,P(x)$, exhibit one witness.

1. Disprove "every prime is odd." - 2 is prime and even. **Answer:** Counterexample $n=2$.
2. Prove "there is an even prime." - Exhibit 2. **Answer:** Witness $n=2$.

### Signed tableau rules

**Tableau $\alpha$-rules (non-branching).** From $A\land B:T$ add both $A:T$ and $B:T$ ($\land$T); from $A\lor B:F$ add both $A:F$ and $B:F$ ($\lor$F). Signed formulas $A:T$/$A:F$ mean "A is true/false on this branch."

1. Apply $\land$T to $(p\land q):T$ on a branch. - Add $p:T$ and $q:T$ to the same branch. **Answer:** Branch extends with $p:T,q:T$.
2. Apply $\lor$F to $(p\lor q):F$. - Add $p:F$ and $q:F$ to the same branch. **Answer:** Branch extends with $p:F,q:F$.

**Tableau $\beta$-rules (branching).** From $A\lor B:T$ split into two branches carrying $A:T$ and $B:T$ ($\lor$T); from $A\land B:F$ split into branches carrying $A:F$ and $B:F$ ($\land$F).

1. Apply $\lor$T to $(p\lor q):T$. - Two branches: one with $p:T$, one with $q:T$. **Answer:** Branches $p:T\mid q:T$.
2. Apply $\land$F to $(p\land q):F$. - Two branches: one with $p:F$, one with $q:F$. **Answer:** Branches $p:F\mid q:F$.

**Tableau quantifier rules and freshness conditions.** $\forall$T: from $\forall x\,A(x):T$ add $A(t):T$ for any term $t$. $\forall$F: from $\forall x\,A(x):F$ add $A(c):F$ for a fresh constant $c$ (new to the branch). $\exists$T: from $\exists x\,A(x):T$ add $A(c):T$ for a fresh constant $c$ (freshness condition!). $\exists$F: from $\exists x\,A(x):F$ add $A(t):F$ for any term $t$.

1. From $\exists x\,P(x):T$ on a branch already containing constant $d$, add $P(d):T$? - No: the constant for $\exists$T must be fresh; introduce a new constant $e$ and add $P(e):T$. **Answer:** Freshness condition violated — exam trap.
2. From $\forall x\,P(x):F$ on a branch containing $d$, add $P(d):F$? - No: $\forall$F also requires a fresh constant $e$, giving $P(e):F$. By contrast, $\exists$F allows any term $t$: add $P(t):F$. **Answer:** $\forall$F fresh; $\exists$F any term — exam trap distinction.

### Negating quantified statements

$\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ and $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$: flip the quantifier and negate the matrix.

1. Negate "every student passed the exam." - $\exists s\,\neg Passed(s)$: "some student did not pass." **Answer:** $\exists s\,\neg Passed(s)$ — exam trap: do not say "every student did not pass."
2. Negate "there is a prime greater than 100." - $\forall x\,(Prime(x)\to x\le100)$: every prime is at most 100. **Answer:** $\forall x\,(Prime(x)\to x\le100)$.

### Proof by cases

Split on $r\lor\neg r$ (excluded middle) or on cases of a variable; prove the claim in each branch.

1. Prove $n^2+n$ is even for every integer $n$. - Case $n=2k$: $2k(2k+1)$ even. Case $n=2k+1$: $(2k+1)(2k+2)$ even. **Answer:** Even in both cases.
2. Prove $|x|\ge x$ for every real $x$. - Case $x\ge0$: $|x|=x$. Case $x<0$: $|x|=-x>x$. **Answer:** True in both cases.

### Proof by contradiction

To prove $P$, assume $\neg P$ and derive $\bot$; to prove $p\to q$, assume $p\land\neg q$ and derive $\bot$.

1. Prove $\sqrt2$ is irrational. - Assume $\sqrt2=a/b$ in lowest terms; derive that both $a$ and $b$ are even, a contradiction. **Answer:** $\sqrt2$ is irrational by contradiction.
2. Prove "if $n^2$ is even then $n$ is even" by contradiction. - Assume $n$ odd and $n^2$ even; an odd square is odd, a contradiction. **Answer:** Proven by contradiction.

### Direct proof

To prove $p\to q$, assume $p$ and derive $q$ through logical steps.

1. Prove: if $n$ is even then $n^2$ is even. - $n=2k\Rightarrow n^2=4k^2=2(2k^2)$, which is even. **Answer:** Direct proof complete.
2. Prove: if $x>0$ and $y>0$ then $x+y>0$. - The sum of two positive numbers is positive. **Answer:** Direct proof complete.

### Counterexample and witness

To disprove $\forall x\,P(x)$, exhibit one counterexample; to prove $\exists x\,P(x)$, exhibit one witness.

1. Disprove "every prime is odd." - 2 is prime and even. **Answer:** Counterexample $n=2$.
2. Prove "there is an even prime." - Exhibit 2. **Answer:** Witness $n=2$.

## Formulas

| Formula | When to use |
|---|---|
| $p\to q\equiv \neg p\lor q$ | Rewrite an implication as a disjunction; this is useful in truth tables and proofs by contradiction. |
| $\neg(p\to q)\equiv p\land\neg q$ | Negate an implication and simplify. |
| $p\to q\equiv \neg q\to\neg p$ | Prove an implication by contraposition. |
| $(p\to q)\equiv(q\to p)$ | Test whether an implication also works in reverse, i.e. whether it is a biconditional. |
| $p\leftrightarrow q\equiv(p\to q)\land(q\to p)$ | Expand a biconditional when a truth table or logical argument is required. |
| $p\oplus q\equiv(p\land\neg q)\lor(\neg p\land q)$ | Translate “exactly one of $p,q$” (præcis én af). |
| $\neg(p\land q)\equiv\neg p\lor\neg q$ | Negate a conjunction (De Morgan’s law). |
| $\neg(p\lor q)\equiv\neg p\land\neg q$ | Negate a disjunction (De Morgan’s law). |
| $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$ | Negate a universal quantifier (kvantifikator). |
| $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$ | Negate an existential quantifier. |
| $p,\ p\to q\ \Rightarrow q$ | Apply modus ponens: from a premise and an implication, infer the conclusion. |
| $p\to q,\ \neg q\ \Rightarrow\neg p$ | Apply modus tollens: negate the conclusion and infer the negation of the hypothesis. |

## Worked example

**Problem.** Let $n$ be an integer. Which argument correctly proves

$$
\text{If }n^2\text{ is even, then }n\text{ is even?}
$$

1. Assume $n$ is even. Then $n^2$ is even.
2. Assume $n$ is odd, so $n=2k+1$. Then
   $n^2=4k^2+4k+1=2(2k^2+2k)+1$ is odd. This is exactly the contrapositive: we start from the negation of the desired conclusion and derive the negation of the hypothesis.
3. Assume $n$ is odd. Then $n^2$ is even.
4. Base case: $n=0$ is even. Inductive step: if $n$ is even, then $n+1$ is even.

**Solution.**

- Option 1 proves the **converse**: “if $n$ is even, then $n^2$ is even.” It does not establish the stated direction.
- Option 2 is a valid **proof by contraposition**. The negation of the conclusion “$n$ is even” is “$n$ is odd.” The calculation shows that this leads to the negation of the hypothesis, namely, $n^2$ is odd.
- Option 3 contains the false step “odd $n$ implies even $n^2$.” Indeed, $3^2=9$ is odd.
- Option 4 is not even the right induction statement: $n$ even does not imply $n+1$ even. For example, $2$ is even but $3$ is not.

Therefore the correct choice is **option 2**.

**Second check — quantifiers.** The negation of

$$
\forall x\,(P(x)\to Q(x))
$$

is

$$
\exists x\,\neg(P(x)\to Q(x))
\equiv \exists x\,(P(x)\land\neg Q(x)).
$$

Thus “every $x$ that satisfies $P$ also satisfies $Q$” is false exactly when **one and the same** $x$ satisfies $P$ but not $Q$. Do not use two separate existential quantifiers: $\exists x\,P(x)\land\exists x\,\neg Q(x)$ may be witnessed by different objects.

## Calculator

```python
from discrete_tools import tautology_checker

result = tautology_checker("(p => q) <=> (not q => not p)")
print(result["is_tautology"])       # True
print(len(result["truth_table"]))    # 4: two variables have 2^2 rows
```

## Common exam traps

- Reading $p\to q$ as “$p$ and $q$.” The conditional is false only for $T\to F$.
- Treating ordinary “or” as exclusive-or. Unless the text says “but not both,” use inclusive-or.
- Claiming that $p\to q$, $q\to p$, $\neg p\to\neg q$, and $\neg q\to\neg p$ are all equivalent. Only the statement and its contrapositive are always equivalent.
- Negating “for every” as “for every ... not.” The correct negation begins with “there exists.”
- Moving the negation only past the connective and forgetting to change $\forall$ to $\exists$ or $\exists$ to $\forall$.
- Concluding a universal statement is true after checking several cases. This proves nothing unless a valid induction or general argument is supplied.
- Treating a statement with a free variable, such as “$x+1>0$,” as a proposition before the domain and quantifiers are specified.
- Selecting the converse or inverse as a proof method. Reverse the implication only after checking that the converse is true.
- The converse $q\to p$ and inverse $\neg p\to\neg q$ are not equivalent to $p\to q$; only the contrapositive is always equivalent.
- Ordinary "or" is inclusive unless the text says "but not both"; do not read it as exclusive-or.
- A sentence with a free variable, e.g. "$x+1>0$," is not a proposition until its domain and quantifiers are fixed.
- Checking several cases never proves a universal statement; a general argument or induction is required.
- Affirming the consequent ($p\to q$ and $q$, therefore $p$) is invalid — that is the converse error.

## Quick self-check

1. Is $p\to q$ equivalent to $q\to p$? - No: the converse need not hold. **Answer:** No.
2. Negate "every student passed." - $\exists s\,\neg Passed(s)$: some student did not pass. **Answer:** $\exists s\,\neg Passed(s)$.
3. Is $p\land\neg p$ a tautology? - It is false for both values of $p$. **Answer:** No, it is a contradiction.
4. Contrapositive of "if it rains, the street is wet"? - "If the street is not wet, it did not rain." **Answer:** $\neg q\to\neg p$.
5. Is $\forall x\in\mathbb N\,(x\ge0)$ true? - Every natural number is at least 0. **Answer:** Yes.

## Worked examples

**Example 1 — validity of the inverse.** Is $(p\to q)\to(\neg p\to\neg q)$ a tautology?

**Statement.** Decide whether the formula is valid (true under every valuation).

**Method.** Evaluate the formula under every valuation of $p,q$, or find one falsifying valuation.

**Steps.**

1. The formula is an implication $A\to B$ with $A=p\to q$ and $B=\neg p\to\neg q$ (the inverse).
2. An implication is false exactly when $A=T$ and $B=F$.
3. $B=\neg p\to\neg q$ is false exactly when $\neg p=T$ and $\neg q=F$, i.e. $p=F,q=T$.
4. For $p=F,q=T$: $A=p\to q$ is $F\to T=T$, while $B=\neg p\to\neg q$ is $T\to F=F$. Hence $A\to B$ is $T\to F=F$.

**Answer.** Not a tautology; falsified by $p=F,q=T$ — exam trap: the inverse is not equivalent to the original implication.

**Example 2 — negation of a quantified statement.** Negate $\forall x\in\mathbb N\,(x^2\ge x)$.

**Statement.** Write the negation and decide its truth value.

**Method.** Apply quantifier negation: $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$, then $\neg(x^2\ge x)\equiv x^2<x$.

**Steps.**

1. $\neg\forall x\in\mathbb N\,(x^2\ge x)\equiv\exists x\in\mathbb N\,(x^2<x)$.
2. For $x=0$ and $x=1$ we have $x^2=x$; for every $x\ge2$ we have $x^2>x$. So no natural number satisfies $x^2<x$.
3. Hence the negation is false, and the original statement is true.

**Answer.** $\exists x\in\mathbb N\,(x^2<x)$ — false; the original $\forall x\in\mathbb N\,(x^2\ge x)$ is true.

**Example 3 — tableau satisfiability vs equivalence.** A tableau for $A\leftrightarrow B:F$ yields an open, saturated branch. Does $A\equiv B$ follow?

**Statement.** Decide whether an open saturated branch for $A\leftrightarrow B:F$ proves logical equivalence of $A$ and $B$.

**Method.** Recall what a signed formula means: $X:F$ asserts $X$ is false in the valuation described by an open branch. A saturated branch has had all applicable rules applied.

**Steps.**

1. The root $A\leftrightarrow B:F$ means $A\leftrightarrow B$ is false under the branch's valuation.
2. $A\leftrightarrow B$ is false exactly when $A$ and $B$ have different truth values.
3. An open branch means no contradiction was derived, so the branch describes a genuine valuation (a model) in which $A\leftrightarrow B$ is false.
4. Therefore $A$ and $B$ differ in that valuation, so they are not logically equivalent.

**Answer.** No — $A\not\equiv B$; the open branch exhibits a counterexample to equivalence — exam trap: an open branch shows satisfiability, not validity.

**Example 4 — one shared witness.** Negate "every even number is divisible by 4" and show why two separate existentials fail.

**Statement.** Write the negation of $\forall n\,(Even(n)\to 4\mid n)$.

**Method.** Apply the negation of a quantified implication: $\neg\forall x\,(P(x)\to Q(x))\equiv\exists x\,(P(x)\land\neg Q(x))$.

**Steps.**

1. The negation is $\exists n\,(Even(n)\land\neg(4\mid n))$: one and the same $n$ must be even and not divisible by 4.
2. Exhibit $n=6$: even, and $4\nmid 6$. So the negation is true and the original statement false.
3. Writing $\exists n\,Even(n)\land\exists n\,\neg(4\mid n)$ would be wrong: its witnesses may be different numbers, and it does not express "an even number not divisible by 4."

**Answer.** $\exists n\,(Even(n)\land\neg(4\mid n))$; witness $n=6$ — exam trap: one shared $x$, not two independent quantifiers.

**Example 5 — contrapositive MCQ.** Which method proves "if $n^2$ is even then $n$ is even"?

**Statement.** Select the correct proof approach among: (1) assume $n$ even, show $n^2$ even; (2) assume $n$ odd, show $n^2$ odd; (3) assume $n$ odd, show $n^2$ even; (4) base case $n=0$.

**Method.** The statement is $p\to q$ with $p$="$n^2$ even," $q$="$n$ even." A proof by contraposition proves $\neg q\to\neg p$.

**Steps.**

1. $\neg q$ is "$n$ is odd"; $\neg p$ is "$n^2$ is odd." So we assume $n=2k+1$ and derive $n^2$ odd.
2. Option 2 does exactly this: $n=2k+1\Rightarrow n^2=4k^2+4k+1=2(2k^2+2k)+1$, odd.
3. Option 1 proves the converse ($q\to p$), option 3 contains a false step ($3^2=9$ is odd), option 4 is not a valid induction statement here.

**Answer.** Option 2 — proof by contraposition using $p\to q\equiv\neg q\to\neg p$.

## Related

- Cheatsheet: `../cheatsheets/logic-and-proofs.md`
- Exams: `../exams/e21.md`, `../exams/e23.md`, `../exams/e25.md`, `../exams/e20.md`, `../exams/e19.md`, `../exams/e16.md`, `../exams/sample2011.md`
- Guides: no topic-specific guide exists yet in `../guides/`; see the cheatsheet's glossary and key theorems instead.
