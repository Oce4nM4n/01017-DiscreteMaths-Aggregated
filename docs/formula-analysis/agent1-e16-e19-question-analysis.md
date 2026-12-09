# Formula & Procedure Analysis — Exams E16 and E19 (01017 Discrete Mathematics)

**Source:** `content/exams/e16.json` (20 questions) and `content/exams/e19.json` (26 questions, numbered q1, q2, q4–q27; q3 does not exist) — **46 questions total**.
**Workthroughs:** `content/workthroughs/e16-qN.md` / `e19-qN.md`; published at `pages/workthrough-e16-qN.html` / `pages/workthrough-e19-qN.html`.
**Topic guides:** `pages/topic-<slug>.html` (slugs: `logic-and-proofs`, `counting`, `induction-and-recursion`, `number-theory`, `congruences`, `polynomials`).

---

## How to read this document

For every exam question there is one entry containing:

1. **Identity** — question id, exam, number, topic(s), difficulty.
2. **Paraphrased statement** — plain-English restatement of what is asked.
3. **Formula(s) used** — each formula with name, exact mathematical statement, and the conditions/assumptions under which it applies.
4. **Procedure / algorithm** — a numbered, repeatable recipe to solve this question type.
5. **Case variants & permutations** — every sub-case of the formula with its own formula.
6. **Simple derivation / why it works** — plain-terms explanation a student could re-derive in the exam.
7. **How to recognize this question type** — keywords and structural cues.
8. **Common mistakes / traps** — typical wrong turns.
9. **Links** — workthrough page and topic guide.

Questions are grouped by topic. Within each topic, E16 questions come first, then E19 questions. Where several questions share an identical underlying formula/procedure, the first entry gives the full procedure and later entries note the specific variation. Individual entries reference the master formulas below by short name (e.g. **L-imp**, **C-linear**, **N-combo**).

---

## Topic index

| Topic | E16 questions | E19 questions | Total |
|---|---|---|---:|
| logic-and-proofs | q1–q14 | q1, q2, q4–q13, q27 | 27 |
| counting | — | q14, q15 | 2 |
| induction-and-recursion | q15, q16 | q16–q18 | 5 |
| number-theory | q17 | — | 1 |
| congruences | q18 | q19, q20 | 3 |
| polynomials | q19, q20 | q21–q26 | 8 |
| **Total** | **20** | **26** | **46** |

---

## Master reference: the recurring formulas

These are the formulas that appear across many questions. Individual entries reference them by short name.

**L-imp. Implication.** $p \to q$ is false only in the case $p = \top, q = \bot$; in all other cases it is true. Equivalently $p \to q \equiv \neg p \lor q$. Condition: truth-functional (propositional) connectives.

**L-iff. Biconditional.** $p \leftrightarrow q$ is true exactly when $p$ and $q$ have the same truth value. Equivalently $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$.

**L-quant. Quantifier order / commutation.** For a binary predicate $P(x,y)$ over a fixed domain:

| Form | Meaning | Commutes with swapped order? |
|---|---|---|
| $\forall x \forall y P(x,y) \leftrightarrow \forall y \forall x P(x,y)$ | both range over all pairs | Yes (universals commute) |
| $\exists x \exists y P(x,y) \leftrightarrow \exists y \exists x P(x,y)$ | both assert some pair | Yes (existentials commute) |
| $\forall x \exists y P(x,y) \leftrightarrow \exists y \forall x P(x,y)$ | “every x has a y” vs “one y for all x” | **No** — only $\exists y\forall x \to \forall x\exists y$ is valid |
| $\forall x \exists y P(x,y) \leftrightarrow \forall y \exists x P(x,y)$ | “every x hits some y” vs “every y is hit by some x” | **No** (neither direction in general) |

Valid implications that always hold: $\exists y \forall x P(x,y) \to \forall x \exists y P(x,y)$. Invalid in general: $\forall x \exists y P(x,y) \to \exists y \forall x P(x,y)$.

**L-wff. Well-formed formula.** Predicate symbols apply to *terms* (variables, constants, function applications), not to formulas. If $P$ is $n$-ary, $P(t_1,\dots,t_n)$ is a formula iff each $t_i$ is a term. Quantifiers bind variables; $\forall x\,\phi$ binds free occurrences of $x$ in $\phi$.

**L-free. Free vs bound / closed vs open.** A variable is free if it is not bound by a quantifier. A formula is closed (a sentence) iff it has no free variables; otherwise it is open.

**L-subst. Substitution “free for”.** $t$ is free for $x$ in $\phi$ if no free occurrence of $x$ lies in the scope of a quantifier that binds a variable occurring in $t$. Substituting then causes no “capture”. $A[y/x]$ and $A[x/y]$ differ whenever $x$ and $y$ occur differently in $A$.

**L-tableau. Tableau and consequence.** A tableau rooted at $A \to B : T$ closes iff $A \to B$ is valid iff $A \models B$ (B is a logical consequence of A). Saying “B is not a consequence iff the tableau closes” is the reverse and is false.

**N-combo. Combination.** $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$ — unordered selection of $k$ distinct items from $n$, no repetition. Condition: order does not matter; no repetition; $0 \le k \le n$.

**N-product. Product rule.** If a task splits into independent choices with $n_1,\dots,n_m$ options, total outcomes $= n_1 \cdots n_m$. Condition: the option counts do not depend on earlier choices.

**N-IE2. Inclusion–exclusion (2 sets).** $|A \cup B| = |A| + |B| - |A \cap B|$. Condition: finite sets; subtract the double-counted intersection. Multiples count: $\#\{n \in \{1,\dots,N\} : d \mid n\} = \lfloor N/d \rfloor$.

**I-induction. Principle of mathematical induction.** To prove $\forall n \ge b\, P(n)$: (1) base case prove $P(b)$; (2) induction step: fix $k \ge b$, assume $P(k)$, derive $P(k+1)$; (3) conclude $\forall n \ge b\, P(n)$. Condition: the claim ranges over integers from a base $b$ upward.

**I-telescope. Recurrence from a sum.** If $f(n) = \sum_{k=1}^{n} g(k)$, then $f(n+1) = f(n) + g(n+1)$ (peel off the last summand), and the sum unfolds by adding terms one at a time.

**N-euclid. Euclid’s division algorithm.** $a = bq + r$ with $0 \le r < |b|$. Repeat $(a,b) \gets (b,r)$ until $r = 0$; the last non-zero remainder is $\gcd(a,b)$. Condition: integers, $b \ne 0$; works identically for polynomials with degree in place of absolute value.

**N-bezout. Bézout’s identity.** $d = \gcd(a,b) \implies \exists s,t \in \mathbb Z : d = s\cdot a + t\cdot b$. Found by back-substituting the Euclidean-algorithm equations. Condition: $a,b$ not both zero.

**C-def. Congruence definition.** $a \equiv b \pmod m \iff m \mid (a-b) \iff a = b + km$ for some $k \in \mathbb Z$. Condition: $m$ a positive integer.

**C-linear. Linear congruence.** $a x \equiv b \pmod m$ is solvable iff $d = \gcd(a,m)$ divides $b$. Then divide through by $d$: $(a/d)x \equiv (b/d) \pmod{m/d}$, which has a unique solution mod $m/d$, hence $d$ solutions mod $m$. Condition: $a,b,m$ integers, $m > 0$.

**C-inverse. Modular inverse.** $a^{-1} \pmod m$ exists iff $\gcd(a,m) = 1$. From Bézout $s\cdot a + t\cdot m = 1$ we get $a^{-1} \equiv s \pmod m$. For prime modulus $p$, every $a \not\equiv 0$ has inverse $a^{p-2} \pmod m$ (Fermat).

**C-CRT2. Two-modulus system (substitution form).** Solve $x \equiv a_1 \pmod{m_1}$, $x \equiv a_2 \pmod{m_2}$ by writing $x = a_1 + m_1 k$ and solving the linear congruence in $k$ modulo $m_2$. If $\gcd(m_1,m_2) = 1$, the solution is unique modulo $m_1 m_2$ (Chinese remainder theorem).

**P-div. Polynomial division.** $N = QM + R$ with $\deg R < \deg M$ (or $R = 0$). Repeat until remainder 0; last non-zero remainder is a gcd. Condition: polynomials over a field (e.g. $\mathbb Q[x]$); division always possible.

**P-factor. Root-factor theorem.** $x - x_0 \mid P(x) \iff P(x_0) = 0$. A root $x_0$ has multiplicity $k$ if $(x-x_0)^k \mid P$ but $(x-x_0)^{k+1} \nmid P$.

**P-gcd. Polynomial gcd facts.** gcd is unique up to multiplication by a non-zero constant (unit); the monic gcd is the canonical choice. Two polynomials have a common root iff their gcd is non-constant. $P \mid Q$ iff division $Q = P \cdot S + R$ gives $R = 0$.

---

## Topic: logic-and-proofs

### e16-q1 — Formalizing an implication whose consequent is a biconditional

**Identity.** Exam: E16 (Autumn 2016) | Number: 1 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Let $s$ = “Peter is angry” and $r$ = “Peter is wearing a red sweater”. Formalize: “If Peter is angry and is wearing a red sweater, then he is angry if and only if he is wearing a red sweater.”

**Formula(s) used.**

- Conjunction: $s \land r$ — true iff both $s$ and $r$ are true.
- Biconditional (**L-iff**): $s \leftrightarrow r$ — true iff $s$ and $r$ have the same truth value; $s \leftrightarrow r \equiv (s \to r) \land (r \to s)$.
- Implication (**L-imp**): $A \to B$ — false only when $A = \top, B = \bot$.
- Combined: $(s \land r) \to (s \leftrightarrow r)$.

Conditions: propositional logic; all connectives are truth-functional; $s,r$ atomic propositions.

**Procedure / algorithm.**

1. Identify the atomic propositions and fix symbols ($s$, $r$).
2. Translate the antecedent “Peter er sur og har en rød sweater på” $\to s \land r$.
3. Translate the consequent “han er sur hvis og kun hvis han har en rød sweater på” $\to s \leftrightarrow r$.
4. Combine: whole sentence is an implication $\to (s \land r) \to (s \leftrightarrow r)$.

**Case variants & permutations.** Implication truth table over (antecedent, consequent): $(\top,\top)\to\top$, $(\top,\bot)\to\bot$, $(\bot,\top)\to\top$, $(\bot,\bot)\to\top$. Here, whenever $s\land r$ is true, both $s$ and $r$ are true so $s\leftrightarrow r$ is true; whenever $s\land r$ is false the implication is true vacuously. Hence the formula is a tautology (see e16-q2). Swapping antecedent/consequent gives $(s\leftrightarrow r)\to(s\land r)$, which is NOT equivalent (it fails when $s=r=\bot$).

**Simple derivation / why it works.** “Hvis … så” = implication ($\to$). “Hvis og kun hvis” = biconditional ($\leftrightarrow$). “Og” = conjunction ($\land$). Build from the inside out: antecedent first, then consequent, then wrap in implication. A student can re-derive by checking that the only way to falsify the whole formula would be $s\land r = \top$ and $s\leftrightarrow r = \bot$, which cannot happen together.

**How to recognize this question type.** Keywords: “hvis … så” (if…then $\to$), “hvis og kun hvis” (iff $\leftrightarrow$), “og” (and $\land$), “eller” (or $\lor$), “ikke” (not $\neg$). Asked to “formaliser” (formalize) a Danish sentence using given proposition symbols.

**Common mistakes / traps.** Writing $\leftrightarrow$ where only $\to$ is meant (one-way vs two-way); swapping antecedent and consequent; confusing “hvis og kun hvis” with “hvis” alone.

**Links.** Workthrough: [pages/workthrough-e16-q1.html](pages/workthrough-e16-q1.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q2 — Validity of a formula by truth table (tautology check)

**Identity.** Exam: E16 | Number: 2 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Use a truth table to decide whether the formula from e16-q1, $(s \land r) \to (s \leftrightarrow r)$, is valid (true under every valuation of $s,r$).

**Formula(s) used.**

- Implication (**L-imp**) and biconditional (**L-iff**) truth tables.
- Validity: a formula is valid (a tautology) iff its final column is $\top$ for all $2^n$ valuations of its $n$ propositional variables.

**Procedure / algorithm.**

1. List all valuations of the variables ($2^2 = 4$ rows for $s,r$).
2. Evaluate sub-formulas column by column: $s\land r$, then $s\leftrightarrow r$.
3. Evaluate the main connective: $(s\land r) \to (s\leftrightarrow r)$.
4. If the final column is $\top$ in every row, the formula is valid.

Truth table:

| $s$ | $r$ | $s\land r$ | $s\leftrightarrow r$ | $(s\land r)\to(s\leftrightarrow r)$ |
|---|---|---|---|---|
| T | T | T | T | T |
| T | F | F | F | T |
| F | T | F | F | T |
| F | F | F | T | T |

**Case variants & permutations.** With $n$ variables there are $2^n$ rows; validity requires all rows true, satisfiability requires at least one true row, unsatisfiability requires all rows false. Replacing $\to$ by $\leftrightarrow$ gives $(s\land r)\leftrightarrow(s\leftrightarrow r)$, which is false for $(s,r)=(F,F)$ (F $\leftrightarrow$ T), so it is not valid.

**Simple derivation / why it works.** A truth table checks every possible world. The implication can only fail if the antecedent is true and the consequent false; here the antecedent $s\land r$ being true forces $s=r=\top$, which makes the consequent true, so failure is impossible.

**How to recognize this question type.** “Brug en sandhedstabel til at afgøre om formlen … er gyldig” — truth table, validity/tautology question over propositional formulas.

**Common mistakes / traps.** Forgetting a row (missing valuation); evaluating columns in the wrong order; declaring “valid” when only some rows are true (that is satisfiability, not validity).

**Links.** Workthrough: [pages/workthrough-e16-q2.html](pages/workthrough-e16-q2.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q3 — Invalid quantifier swap: $\forall x\exists y \to \exists y\forall x$

**Identity.** Exam: E16 | Number: 3 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Use the tableau method to decide whether $\forall x\,\exists y\,P(x,y) \to \exists y\,\forall x\,P(x,y)$ is valid, and argue for your answer.

**Formula(s) used.**

- The formula itself: $\forall x\,\exists y\,P(x,y) \to \exists y\,\forall x\,P(x,y)$ — the “classic invalid quantifier swap”.
- **L-quant**: only $\exists y\forall x\,P \to \forall x\exists y\,P$ is valid; the converse direction is not.
- Counterexample method: exhibit a model (domain + interpretation of $P$) where the premise is true and the conclusion false; then the implication is false in that model, hence not valid.

Conditions: fixed non-empty domain; $P$ a binary predicate interpreted as a relation on the domain.

**Procedure / algorithm.**

1. To prove invalidity, look for a counterexample model rather than closing a tableau.
2. Choose a domain and relation $P$ such that every $x$ has some related $y$ ($\forall x\exists y$ true) but no single $y$ is related to every $x$ ($\exists y\forall x$ false).
3. Classic choice: domain $\mathbb N$, $P(x,y) \equiv x < y$.
   - $\forall x\exists y\,(x<y)$ is true: for any $x$, take $y = x+1$.
   - $\exists y\forall x\,(x<y)$ is false: no natural number is larger than every natural.
4. Premise true, conclusion false $\implies$ the implication is false in this model $\implies$ formula is not valid.

**Case variants & permutations.** All four quantifier orderings over a binary predicate (see **L-quant** table): universals commute, existentials commute, mixed quantifiers do not. Of the two mixed directions, only $\exists y\forall x \to \forall x\exists y$ is valid; $\forall x\exists y \to \exists y\forall x$ is not.

**Simple derivation / why it works.** “Every $x$ has some $y$” lets $y$ depend on $x$; “some $y$ works for all $x$” requires one fixed $y$. Dependence on $x$ cannot be removed in general. The relation “is less than” over $\mathbb N$ makes this concrete: every number has a larger number, but there is no largest number.

**How to recognize this question type.** Formulas mixing $\forall$ and $\exists$ in different orders; “brug tableaumetoden til at afgøre om den er gyldig eller ej” (tableau method, valid or not).

**Common mistakes / traps.** Assuming quantifiers of different kinds commute; giving a counterexample where the premise is false (a counterexample to an implication needs premise true and conclusion false); confusing this with the valid direction.

**Links.** Workthrough: [pages/workthrough-e16-q3.html](pages/workthrough-e16-q3.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q4 — Valid quantifier implication: $\exists y\forall x \to \forall x\exists y$

**Identity.** Exam: E16 | Number: 4 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Show whether $\exists y\,\forall x\,P(x,y) \to \forall x\,\exists y\,P(x,y)$ is valid by finding a suitable model, and argue whether the model is indeed a model of the formula. (The exam text says “show it is not valid”, but as worked, the formula is in fact valid — only its converse, e16-q3, is invalid.)

**Formula(s) used.**

- The formula: $\exists y\,\forall x\,P(x,y) \to \forall x\,\exists y\,P(x,y)$.
- **L-quant**: this direction IS valid — one fixed witness $y_0$ for all $x$ also serves as a witness for each individual $x$.

**Procedure / algorithm.**

1. Assume the premise: there is a single $y_0$ such that $P(x,y_0)$ holds for every $x$.
2. To prove the conclusion $\forall x\exists y\,P(x,y)$: take any $x$; the same $y_0$ works, since $P(x,y_0)$ holds for all $x$.
3. Premise true $\implies$ conclusion true in every model, so the implication is valid; no countermodel exists.

**Case variants & permutations.** See **L-quant**: this is the one valid mixed direction. The reverse ($\forall x\exists y \to \exists y\forall x$, e16-q3) is invalid, shown by domain $\mathbb N$, $P(x,y)\equiv x<y$.

**Simple derivation / why it works.** If there is one $y_0$ that is related to every $x$, then for any particular $x$ you already have a witness, namely that same $y_0$. So “one for all” implies “for each one (possibly the same)”.

**How to recognize this question type.** Quantifier-swap implication $\exists y\forall x \to \forall x\exists y$; tableau/model question asking for validity or a countermodel.

**Common mistakes / traps.** Accepting the exam’s instruction “show it is not valid” without checking — the formula is valid; only the converse is invalid. Trying to build a model where premise is true and conclusion true (that proves nothing about validity).

**Links.** Workthrough: [pages/workthrough-e16-q4.html](pages/workthrough-e16-q4.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q5 — Universal quantifiers commute: $\forall x\forall y \leftrightarrow \forall y\forall x$

**Identity.** Exam: E16 | Number: 5 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,\forall y\,P(x,y) \Leftrightarrow \forall y\,\forall x\,P(x,y)$.

**Formula(s) used.**

- $\forall x\,\forall y\,P(x,y) \Leftrightarrow \forall y\,\forall x\,P(x,y)$ (**L-quant**, first row).
- Meaning of $\forall x\forall y\,P$: $P$ holds for every ordered pair $(x,y)$ in the domain.

Conditions: same domain for both quantifiers; $P$ a binary predicate.

**Procedure / algorithm.**

1. Both sides range over exactly the same set of pairs $(x,y)$.
2. Therefore they are true in exactly the same models $\implies$ logically equivalent.
3. Answer: True.

**Case variants & permutations.** Existential analogue: $\exists x\exists y \leftrightarrow \exists y\exists x$ (e16-q6, also True). Mixed orderings do not commute (e16-q7, q8).

**Simple derivation / why it works.** $\forall x\forall y$ says “pick any $x$, then any $y$”; $\forall y\forall x$ says “pick any $y$, then any $x$”. Both end up checking every pair, so order is irrelevant.

**How to recognize this question type.** Two quantifiers of the same kind in a row, swapped; true/false decision.

**Common mistakes / traps.** Treating $\forall\forall$ like mixed quantifiers (which do not commute); assuming order matters when it does not.

**Links.** Workthrough: [pages/workthrough-e16-q5.html](pages/workthrough-e16-q5.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q6 — Existential quantifiers commute: $\exists x\exists y \leftrightarrow \exists y\exists x$

**Identity.** Exam: E16 | Number: 6 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\exists x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\exists x\,P(x,y)$.

**Formula(s) used.**

- $\exists x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\exists x\,P(x,y)$ (**L-quant**, second row).
- Meaning: there exists a pair $(x,y)$ satisfying $P$.

**Procedure / algorithm.**

1. Both sides assert that some pair $(x,y)$ satisfies $P$, regardless of which variable is named first.
2. Logically equivalent $\implies$ True.

**Case variants & permutations.** Universal analogue (e16-q5): also True. Mixed orderings (e16-q7, q8): not equivalent.

**Simple derivation / why it works.** “There is an $x$ and there is a $y$” is symmetric: witnessing pair $(x_0,y_0)$ works for either order.

**How to recognize this question type.** Two existential quantifiers swapped; true/false decision.

**Common mistakes / traps.** Confusing with mixed $\forall/\exists$ orderings, which do not commute.

**Links.** Workthrough: [pages/workthrough-e16-q6.html](pages/workthrough-e16-q6.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q7 — Mixed quantifiers are not equivalent: $\forall x\exists y \not\leftrightarrow \exists y\forall x$

**Identity.** Exam: E16 | Number: 7 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false: $\forall x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\forall x\,P(x,y)$.

**Formula(s) used.**

- $\forall x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\forall x\,P(x,y)$ — not equivalent (**L-quant**, third row).
- Counterexample: domain $\mathbb N$, $P(x,y) \equiv x < y$.
  - $\forall x\exists y\,(x<y)$ true (take $y=x+1$).
  - $\exists y\forall x\,(x<y)$ false (no natural is larger than all naturals).
- True $\Leftrightarrow$ False is false.

**Procedure / algorithm.**

1. Recognize mixed quantifier order — do not assume equivalence.
2. Produce a counterexample making one side true and the other false.
3. Answer: False.

**Case variants & permutations.** Reverse direction $\exists y\forall x \to \forall x\exists y$ is valid (e16-q4); the forward direction $\forall x\exists y \to \exists y\forall x$ is invalid (e16-q3).

**Simple derivation / why it works.** The left side lets $y$ depend on $x$; the right side demands one $y$ for every $x$. “Everybody has a mother” does not imply “there is one woman who is everybody’s mother”.

**How to recognize this question type.** $\forall x\exists y$ vs $\exists y\forall x$, equivalence or implication; true/false with counterexample.

**Common mistakes / traps.** Marking True because the formulas “look similar”; giving an example where both sides are true (does not disprove equivalence).

**Links.** Workthrough: [pages/workthrough-e16-q7.html](pages/workthrough-e16-q7.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q8 — $\forall x\exists y \not\leftrightarrow \forall y\exists x$

**Identity.** Exam: E16 | Number: 8 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false: $\forall x\,\exists y\,P(x,y) \Leftrightarrow \forall y\,\exists x\,P(x,y)$.

**Formula(s) used.**

- Not equivalent (**L-quant**, fourth row): the first says every $x$ is $P$-related to some $y$; the second says every $y$ has some $x$ $P$-related to it.
- Counterexample: domain $\mathbb N$, $P(x,y) \equiv x < y$.
  - Left $\forall x\exists y\,(x<y)$ true ($y=x+1$).
  - Right $\forall y\exists x\,(x<y)$ false for $y=0$ (no natural $x<0$).
- True $\Leftrightarrow$ False is false.

**Procedure / algorithm.**

1. Read each side in words: “every $x$ hits some $y$” vs “every $y$ is hit by some $x$”.
2. Find a relation where one holds and the other fails (strict order on $\mathbb N$ is the standard example).
3. Answer: False.

**Case variants & permutations.** The two directions $\forall x\exists y \to \forall y\exists x$ and $\forall y\exists x \to \forall x\exists y$ are both invalid in general.

**Simple derivation / why it works.** The two statements talk about different roles of $x$ and $y$ in the relation; swapping which variable is universally quantified changes the meaning unless the relation is symmetric/total in a special way.

**How to recognize this question type.** $\forall x\exists y \leftrightarrow \forall y\exists x$; true/false with counterexample.

**Common mistakes / traps.** Assuming the two are the same “just with names swapped”; forgetting that $y=0$ (or $y=1$) breaks the right-hand side for $x<y$.

**Links.** Workthrough: [pages/workthrough-e16-q8.html](pages/workthrough-e16-q8.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q9 — Valid direction: $\exists y\forall x \to \forall x\exists y$

**Identity.** Exam: E16 | Number: 9 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false: $\exists y\,\forall x\,P(x,y) \to \forall x\,\exists y\,P(x,y)$. (Hint: see answer to e16-q4 / e16-q2.)

**Formula(s) used.**

- Valid implication $\exists y\,\forall x\,P(x,y) \to \forall x\,\exists y\,P(x,y)$ (**L-quant**).
- Proof: fixed $y_0$ witnessing the premise also witnesses the conclusion for each $x$.

**Procedure / algorithm.**

1. Assume premise: one $y_0$ with $P(x,y_0)$ for all $x$.
2. For arbitrary $x$, exhibit witness $y = y_0$ for $\exists y\,P(x,y)$.
3. Implication holds in every model $\implies$ True.

**Case variants & permutations.** Converse $\forall x\exists y \to \exists y\forall x$ is invalid (e16-q3, q7).

**Simple derivation / why it works.** “One size fits all” implies “for each item, some size fits (namely that one)”.

**How to recognize this question type.** Implication from $\exists y\forall x$ to $\forall x\exists y$; true/false.

**Common mistakes / traps.** Confusing direction with e16-q3 (the invalid one); trying to build a counterexample where none exists.

**Links.** Workthrough: [pages/workthrough-e16-q9.html](pages/workthrough-e16-q9.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q10 — Invalid: $\forall x\exists y \to \forall y\exists x$

**Identity.** Exam: E16 | Number: 10 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false: $\forall x\,\exists y\,P(x,y) \to \forall y\,\exists x\,P(x,y)$.

**Formula(s) used.**

- Not valid (**L-quant**, fourth row).
- Counterexample: domain $\mathbb N$, $P(x,y) \equiv x < y$.
  - $\forall x\exists y\,(x<y)$ true.
  - $\forall y\exists x\,(x<y)$ false for $y=0$.

**Procedure / algorithm.**

1. Evaluate left side: true ($y=x+1$).
2. Evaluate right side: fails for the smallest $y$.
3. True $\to$ False is false $\implies$ the implication is not valid $\implies$ False.

**Case variants & permutations.** Equivalence version is e16-q8 (False); this one-question direction is also False.

**Simple derivation / why it works.** Every natural has a larger natural, but 0 is not larger than any natural — so “every $x$ has a larger $y$” does not imply “every $y$ has a smaller $x$”.

**How to recognize this question type.** One-way implication between the two mixed orderings; true/false.

**Common mistakes / traps.** Assuming validity from the similar-looking valid direction $\exists y\forall x \to \forall x\exists y$; direction matters.

**Links.** Workthrough: [pages/workthrough-e16-q10.html](pages/workthrough-e16-q10.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q11 — Universals commute (repeat of e16-q5)

**Identity.** Exam: E16 | Number: 11 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,\forall y\,P(x,y)$ is logically equivalent to $\forall y\,\forall x\,P(x,y)$.

**Formula(s) used.** Same as e16-q5 (**L-quant**, first row): universal quantifiers commute.

**Procedure / algorithm.** Same as e16-q5: both range over the same pairs $\implies$ equivalent $\implies$ True. This is a duplicate of e16-q5 phrased as a statement rather than a formula.

**Case variants & permutations.** See e16-q5; existentials commute too (e16-q6).

**Simple derivation / why it works.** Identical to e16-q5 — order of two same-kind quantifiers is irrelevant.

**How to recognize this question type.** Statement form of e16-q5; true/false on logical equivalence of commuted universals.

**Common mistakes / traps.** Overthinking a repeated concept; treat it exactly like e16-q5.

**Links.** Workthrough: [pages/workthrough-e16-q11.html](pages/workthrough-e16-q11.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q12 — Mixed quantifiers not equivalent (repeat of e16-q7)

**Identity.** Exam: E16 | Number: 12 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false: $\forall x\,\exists y\,P(x,y)$ is logically equivalent to $\exists y\,\forall x\,P(x,y)$.

**Formula(s) used.** Same as e16-q7 (**L-quant**, third row): not equivalent; counterexample $\mathbb N$, $P(x,y)\equiv x<y$.

**Procedure / algorithm.** Same as e16-q7 $\implies$ False.

**Case variants & permutations.** See e16-q7.

**Simple derivation / why it works.** Identical to e16-q7 — “everybody has a mother” $\not\Rightarrow$ “one mother for everybody”.

**How to recognize this question type.** Statement form of e16-q7; true/false on logical equivalence.

**Common mistakes / traps.** Same as e16-q7; do not mark True by pattern-matching to e16-q5/q6.

**Links.** Workthrough: [pages/workthrough-e16-q12.html](pages/workthrough-e16-q12.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q13 — Interpretation over $\mathbb R$ with $\ge$: mixed equivalence is false

**Identity.** Exam: E16 | Number: 13 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Let the interpretation $F$ have domain $\dom(F) = \mathbb R$ and $P_F$ = “is greater than or equal to”, i.e. $P(x,y) \equiv x \ge y$. Decide: does $F \models \forall x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\forall x\,P(x,y)$ hold?

**Formula(s) used.**

- $P(x,y) \equiv x \ge y$ over $\mathbb R$.
- Left: $\forall x\exists y\,(x \ge y)$ — true (take $y = x$).
- Right: $\exists y\forall x\,(x \ge y)$ — false over $\mathbb R$ (no real number is a lower bound of all reals).
- True $\Leftrightarrow$ False is false $\implies$ the equivalence does not hold in $F$.

Conditions: domain must be unbounded below for the right side to fail; over $\mathbb R$ it is.

**Procedure / algorithm.**

1. Evaluate left side under $F$: true, witness $y=x$ for each $x$.
2. Evaluate right side under $F$: false — for any candidate $y$, take $x = y-1$, then $x \not\ge y$.
3. Equivalence is true $\Leftrightarrow$ false $=$ false $\implies$ answer: False.

**Case variants & permutations.** Same formula over $\mathbb N$ (e16-q14) gives True because $\mathbb N$ has a least element (0), which witnesses both sides.

**Simple derivation / why it works.** Over the reals, every number is $\ge$ itself, but there is no number $\le$ all reals. One-sided quantifier order matters here: left true, right false.

**How to recognize this question type.** Interpretation $F$ with explicit domain and predicate; truth of a quantified equivalence in that model.

**Common mistakes / traps.** Assuming the equivalence holds generally (it does not — see e16-q7); forgetting $\mathbb R$ is unbounded below.

**Links.** Workthrough: [pages/workthrough-e16-q13.html](pages/workthrough-e16-q13.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e16-q14 — Interpretation over $\mathbb N$ with $\ge$: mixed equivalence is true

**Identity.** Exam: E16 | Number: 14 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Let $F$ have domain $\dom(F) = \mathbb N$ and $P(x,y) \equiv x \ge y$. Decide: does $F \models \forall x\,\exists y\,P(x,y) \Leftrightarrow \exists y\,\forall x\,P(x,y)$ hold?

**Formula(s) used.**

- $P(x,y) \equiv x \ge y$ over $\mathbb N$.
- Left: $\forall x\exists y\,(x \ge y)$ — true (take $y = 0$, since $x \ge 0$ for all $x \in \mathbb N$).
- Right: $\exists y\forall x\,(x \ge y)$ — true (take $y = 0$, every natural $x \ge 0$).
- True $\Leftrightarrow$ True is true $\implies$ answer: True.

Conditions: $\mathbb N$ has a least element (here 0); over a domain without a least element (e.g. $\mathbb R$) the right side fails (e16-q13).

**Procedure / algorithm.**

1. Left side: exhibit $y = 0$ for every $x$ $\implies$ true.
2. Right side: same $y = 0$ works for all $x$ $\implies$ true.
3. True $\Leftrightarrow$ True $\implies$ the equivalence holds in $F$ $\implies$ answer: True.

**Case variants & permutations.** Contrast with e16-q13 (domain $\mathbb R$): same formula, different truth value because the domain changes.

**Simple derivation / why it works.** A least element of the domain is a universal witness: every $x \ge 0$, so both “for each $x$ some $y$” and “one $y$ for all $x$” are satisfied by $y=0$.

**How to recognize this question type.** Interpretation over $\mathbb N$ with $\ge$; truth of quantified equivalence in the model.

**Common mistakes / traps.** Copying the e16-q13 answer (False) without noticing the domain changed from $\mathbb R$ to $\mathbb N$.

**Links.** Workthrough: [pages/workthrough-e16-q14.html](pages/workthrough-e16-q14.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q1 — Well-formedness: predicate applied to formulas is not a formula

**Identity.** Exam: E19 (Autumn 2019) | Number: 1 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,(P(L(x), Y(x)))$ is a formula in predicate logic, where $L$ and $Y$ are unary predicate symbols and $P$ is a binary predicate symbol.

**Formula(s) used.**

- **L-wff**: an $n$-ary predicate symbol applies to *terms*, not to formulas. Since $L$ and $Y$ are unary predicates, $L(x)$ and $Y(x)$ are formulas, not terms; $P$ needs terms as arguments, so $P(L(x),Y(x))$ is ill-formed.
- Result: the whole expression is not a formula $\implies$ False.

Conditions: signature with unary predicates $L,Y$ and binary predicate $P$.

**Procedure / algorithm.**

1. Check the syntactic category of each argument of $P$: terms only.
2. $L(x)$ and $Y(x)$ are formulas (predicate applied to variable), not terms.
3. Therefore $P(L(x),Y(x))$ is not well-formed; the quantified expression is not a formula.
4. Answer: False.

**Case variants & permutations.** Contrast with e19-q2: $P(x,y,f(x,y))$ where $x,y,f(x,y)$ are all terms — well-formed (True). The difference is predicate-vs-term position.

**Simple derivation / why it works.** Formulas are built bottom-up: terms first, then atomic formulas, then quantifiers/connectives. A formula cannot be plugged into a predicate argument slot — that is a category error, like writing “is red (is tall)”.

**How to recognize this question type.** “Er en formel i prædikatlogik når …” — well-formedness check; given arity of predicate/function symbols.

**Common mistakes / traps.** Treating $L(x)$ as a term; checking only the outermost quantifier and ignoring inner syntax.

**Links.** Workthrough: [pages/workthrough-e19-q1.html](pages/workthrough-e19-q1.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q2 — Well-formedness: ternary predicate over terms is a formula

**Identity.** Exam: E19 | Number: 2 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,(P(x, y, f(x, y)))$ is a formula, where $P$ is a ternary (3-ary) predicate symbol and $f$ is a binary function symbol.

**Formula(s) used.**

- **L-wff**: $x$, $y$ are terms (variables); $f$ binary $\implies f(x,y)$ is a term; $P$ ternary applied to three terms $\implies$ atomic formula; $\forall x$ binds $x$ (y may stay free) $\implies$ well-formed formula.
- Answer: True.

**Procedure / algorithm.**

1. Verify each argument of $P$ is a term: $x$ yes, $y$ yes, $f(x,y)$ yes (function of terms).
2. Arity matches: $P$ takes 3 arguments, 3 given.
3. Quantifier application is well-formed.
4. Answer: True.

**Case variants & permutations.** Contrast with e19-q1 where predicate arguments were formulas, not terms. Free variables are allowed — the formula is open but still well-formed.

**Simple derivation / why it works.** Build bottom-up: variables are terms; function symbol $f$ applied to terms yields a term; predicate $P$ applied to terms yields a formula; quantifier yields a formula. No rule is violated.

**How to recognize this question type.** Well-formedness with mixed predicate and function symbols; check arities and term positions.

**Common mistakes / traps.** Thinking a free variable $y$ makes it “not a formula” (it makes it open, not ill-formed); miscounting arity of $P$.

**Links.** Workthrough: [pages/workthrough-e19-q2.html](pages/workthrough-e19-q2.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q4 — Set identity: $(A-B)\cap(C-D)\cap(D-A) = \emptyset$

**Identity.** Exam: E19 | Number: 4 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $(A - B) \cap (C - D) \cap (D - A) = \emptyset$.

**Formula(s) used.**

- Set difference: $x \in X - Y \iff x \in X \land x \notin Y$.
- $(A - B) \subseteq A$ and $(D - A) \subseteq A^c$ (complement of A).
- $(A-B) \cap (D-A) = \emptyset$: an element would need to be in $A$ and not in $A$ simultaneously — impossible.
- Hence the triple intersection is $\emptyset$. Answer: True.

Conditions: arbitrary sets; no further assumptions needed.

**Procedure / algorithm.**

1. Note that membership in $(A-B)$ requires membership in $A$.
2. Membership in $(D-A)$ requires non-membership in $A$.
3. No element can satisfy both, so that pairwise intersection is empty; intersecting further with $(C-D)$ stays empty.
4. Answer: True.

**Case variants & permutations.** Any intersection containing both a “subset of A” term and a “subset of A-complement” term is empty. $(A-B)\cap(D-A)$ is the decisive pair; $(C-D)$ is irrelevant.

**Simple derivation / why it works.** $D-A$ means “in D but not in A”, so everything there lies outside A; $A-B$ lies inside A. Inside and outside cannot overlap.

**How to recognize this question type.** Set identity true/false involving differences and intersections; look for a set and its complement appearing together.

**Common mistakes / traps.** Trying to expand all three differences instead of spotting the disjoint pair; assuming $C-D$ matters.

**Links.** Workthrough: [pages/workthrough-e19-q4.html](pages/workthrough-e19-q4.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q5 — Set union identity is not valid

**Identity.** Exam: E19 | Number: 5 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $(A - B) \cup (B - C) \cup (C - D) = A - D$.

**Formula(s) used.**

- Set difference and union; the identity is NOT valid.
- Counterexample: $A=\{1\}$, $B=\emptyset$, $C=\emptyset$, $D=\{1\}$.
  - LHS: $1 \in A-B$ so $1$ is in the union.
  - RHS: $A-D = \emptyset$ since $1 \in D$, so $1$ is not on the right.
- LHS $\ne$ RHS $\implies$ False.

Conditions: no assumptions on the sets; a single counterexample suffices to refute an identity.

**Procedure / algorithm.**

1. Test whether every element of the LHS is in $A-D$ and vice versa.
2. Spot an element in $A-B$ that is also in $D$: choose $A=D=\{1\}$, $B=C=\emptyset$.
3. LHS contains 1, RHS does not $\implies$ identity false.
4. Answer: False.

**Case variants & permutations.** The chain structure “telescopes” only if intermediate sets cancel, which they do not here. Adding the assumption $B \subseteq C \subseteq \dots$ could change the answer, but none is given.

**Simple derivation / why it works.** $(A-B)$ can contain elements of $D$ (nothing excludes them), while $A-D$ excludes all of $D$. So the LHS can have elements the RHS cannot.

**How to recognize this question type.** Set identity true/false with unions of differences; disprove by counterexample.

**Common mistakes / traps.** Assuming the chain “cancels” like a telescoping sum; not checking whether LHS elements can lie in $D$.

**Links.** Workthrough: [pages/workthrough-e19-q5.html](pages/workthrough-e19-q5.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q6 — Validity: $((p\lor r)\land(r\to q)\land\neg p)\to q$

**Identity.** Exam: E19 | Number: 6 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: the formula $((p \lor r) \land (r \to q) \land \neg p) \to q$ is valid.

**Formula(s) used.**

- Implication rewrite: $r \to q \equiv \neg r \lor q$.
- With $\neg p$ true: $(p\lor r) = r$, so the antecedent becomes $r \land (r \to q) \equiv r \land q$.
- Then $(r \land q) \to q$ is a tautology (**L-imp**: antecedent stronger than conclusion).
- Answer: True.

**Procedure / algorithm.**

1. Use $\neg p$ to simplify: $p=\bot$, so $p\lor r$ reduces to $r$.
2. Antecedent becomes $r \land (r \to q) \equiv r \land (\neg r \lor q) \equiv r \land q$.
3. Formula becomes $(r \land q) \to q$, true for all valuations $\implies$ valid $\implies$ True.

**Case variants & permutations.** Without $\neg p$ the formula would not be valid (take $p=\top,q=\bot,r=\top$: antecedent true, conclusion false). The assumption $\neg p$ is essential.

**Simple derivation / why it works.** If $r$ is true and $r\to q$, then $q$ — that is just modus ponens packaged inside an implication; adding $\neg p$ makes the first conjunct $p\lor r$ collapse to $r$.

**How to recognize this question type.** “Formlen … er gyldig” — validity of a propositional implication; simplify under a negated conjunct.

**Common mistakes / traps.** Forgetting to use $\neg p$; building the full 8-row truth table when one simplification suffices (both fine, but simplification is faster).

**Links.** Workthrough: [pages/workthrough-e19-q6.html](pages/workthrough-e19-q6.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q7 — Closed formula?: $\forall x\,P(x,y)$ is closed?

**Identity.** Exam: E19 | Number: 7 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,P(x,y)$ is a closed formula.

**Formula(s) used.**

- **L-free**: $x$ is bound by $\forall x$; $y$ has no quantifier, so $y$ is free.
- Closed formula = no free variables. Since $y$ is free, the formula is not closed.
- Answer: False.

**Procedure / algorithm.**

1. Scan for quantifiers and the variables they bind: $\forall x$ binds $x$.
2. List remaining variables with no binding: $y$ is free.
3. Free variable exists $\implies$ not closed $\implies$ False.

**Case variants & permutations.** e19-q8 is the same formula judged “open” (True). A version $\forall x\forall y\,P(x,y)$ would be closed (True).

**Simple derivation / why it works.** Closed means “no dangling variables”. $y$ dangles, so the formula expresses a property with a placeholder — not a complete statement.

**How to recognize this question type.** “Er en lukket formel” — closed-formula check; count free variables.

**Common mistakes / traps.** Thinking $\forall x$ binds everything; missing that $y$ is never quantified.

**Links.** Workthrough: [pages/workthrough-e19-q7.html](pages/workthrough-e19-q7.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q8 — Open formula?: $\forall x\,P(x,y)$ is open

**Identity.** Exam: E19 | Number: 8 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $\forall x\,P(x,y)$ is an open formula.

**Formula(s) used.**

- **L-free**: $y$ is free (see e19-q7); open formula = has at least one free variable.
- Answer: True.

**Procedure / algorithm.** Same as e19-q7 but opposite polarity: free variable exists $\implies$ open $\implies$ True.

**Case variants & permutations.** Paired with e19-q7: same formula, one says closed (False), the other says open (True) — both consistent.

**Simple derivation / why it works.** Open = not closed = at least one free variable. $y$ is free, so open.

**How to recognize this question type.** “Er en åben formel” — open-formula check.

**Common mistakes / traps.** Answering based on the quantifier rather than on the presence of free variables.

**Links.** Workthrough: [pages/workthrough-e19-q8.html](pages/workthrough-e19-q8.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q9 — Substitution: is $y$ free for $x$?

**Identity.** Exam: E19 | Number: 9 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: $x$ is substitutable for (free for) $y$ — the statement actually says “x er erstattelig med y” — in the formula $\forall y\,(Q(y) \to \forall x\,P(x,y)) \to R(f(x), g(y))$. (Reading the convention $A[y/x]$: is $y$ free for $x$?)

**Formula(s) used.**

- **L-subst**: $y$ is free for $x$ in $\phi$ iff no free occurrence of $x$ lies in the scope of a quantifier binding a variable occurring in $y$ (here $\forall y$).
- The only free occurrence of $x$ is in $R(f(x),g(y))$, which is outside the scope of $\forall y$ (that quantifier binds occurrences only inside the antecedent).
- Substituting $y$ for $x$ causes no capture $\implies$ True.

**Procedure / algorithm.**

1. Find all free occurrences of $x$: only inside $R(f(x),g(y))$ at the end.
2. Check whether that position is in the scope of $\forall y$: it is not.
3. No capture possible $\implies$ $y$ is free for $x$ $\implies$ True.

**Case variants & permutations.** If the free $x$ were inside the scope of $\forall y$, substitution of $y$ would capture it and the answer would be False. See e19-q10 for substitution outcomes.

**Simple derivation / why it works.** Capture happens only when the substituted variable lands under a quantifier binding it. Here the $\forall y$ is too far away (inside the antecedent only), so replacing $x$ by $y$ elsewhere is safe.

**How to recognize this question type.** “x er erstattelig med y i formlen” — substitutability / “free for” check.

**Common mistakes / traps.** Checking only whether $y$ occurs bound somewhere, rather than whether the *free* $x$ being replaced lies under that binder.

**Links.** Workthrough: [pages/workthrough-e19-q9.html](pages/workthrough-e19-q9.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q10 — Substitution outcomes differ: $A[y/x] \ne A[x/y]$

**Identity.** Exam: E19 | Number: 10 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Let $A$ be $P(x,y)$. Decide true or false: $A[y/x] = A[x/y]$.

**Formula(s) used.**

- $A[y/x] = P(y,y)$ (replace free $x$ by $y$).
- $A[x/y] = P(x,x)$ (replace free $y$ by $x$).
- $P(y,y)$ and $P(x,x)$ are not the same formula (different free variables) $\implies$ False.

**Procedure / algorithm.**

1. Apply each substitution to the atomic formula $P(x,y)$.
2. Compare the results syntactically: $P(y,y)$ vs $P(x,x)$ — not equal.
3. Answer: False.

**Case variants & permutations.** They would be equal only if $x$ and $y$ occurred symmetrically and the result was compared up to renaming — not the case here.

**Simple derivation / why it works.** Substitution is a syntactic replacement on specific variables; swapping which variable is replaced produces different leftover free variables.

**How to recognize this question type.** “Da gælder $A[y/x] = A[x/y]$” — compare two substitution results on an atomic formula.

**Common mistakes / traps.** Assuming substitution is symmetric in $x$ and $y$; confusing “equal results” with “both substitute something”.

**Links.** Workthrough: [pages/workthrough-e19-q10.html](pages/workthrough-e19-q10.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q11 — Tableau: closes iff consequence (statement is reversed)

**Identity.** Exam: E19 | Number: 11 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: given a tableau with root $A \to B : T$, $B$ is not a logical consequence of $A$ iff the tableau can be closed.

**Formula(s) used.**

- **L-tableau**: tableau closes $\iff A \to B$ is valid $\iff A \models B$ (B *is* a logical consequence of A).
- The statement says the reverse (“not a consequence iff closes”) $\implies$ False.

**Procedure / algorithm.**

1. Closed tableau at root $A\to B:T$ means no valuation makes $A\to B$ false, i.e. $A\to B$ valid, i.e. $A\models B$.
2. The statement claims closure corresponds to “B is not a consequence” — exactly backwards.
3. Answer: False.

**Case variants & permutations.** Open tableau $\iff A\not\models B$ (there is a counterexample valuation).

**Simple derivation / why it works.** Tableau rooting $A\to B:T$ and closing proves the implication is a tautology, which by definition means every $A$-world is a $B$-world — consequence holds, not fails.

**How to recognize this question type.** Tableau/consequence relationship; true/false on validity vs consequence direction.

**Common mistakes / traps.** Flipping consequence and non-consequence; this question tests precisely that direction.

**Links.** Workthrough: [pages/workthrough-e19-q11.html](pages/workthrough-e19-q11.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q12 — Knights and knaves: Paul and Susan

**Identity.** Exam: E19 | Number: 12 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Paul says: “Either we are both truth-tellers or both liars.” It follows that Susan is a truth-teller. Decide true or false.

**Formula(s) used.**

- Let $P$ = Paul is a truth-teller, $S$ = Susan is a truth-teller.
- Paul’s statement: $P \leftrightarrow S$ (same type).
- Truth-teller constraint: a truth-teller’s utterance is true, so $P \equiv (P \leftrightarrow S)$.
- Check cases: if $P=\top$ then $\top \leftrightarrow S$ must be $\top \implies S=\top$. If $P=\bot$ then Paul lies, so $P\leftrightarrow S$ is false: $\bot \leftrightarrow S$ false $\implies S=\top$.
- In every consistent case $S=\top$ $\implies$ Susan is a truth-teller $\implies$ True.

Conditions: standard knights/knaves assumptions (truth-tellers always tell the truth, liars always lie; each person is one of the two).

**Procedure / algorithm.**

1. Translate the utterance into a biconditional between the two type variables.
2. Impose “speaker is truth-teller iff utterance is true”.
3. Check both possible values of the speaker’s type; see whether the conclusion is forced.
4. Here $S=\top$ in both cases $\implies$ True.

**Case variants & permutations.** If Paul had said “we are of different types” ($P \leftrightarrow \neg S$), the deduction would differ; the “both or both” structure makes $P\leftrightarrow S$.

**Simple derivation / why it works.** Paul’s sentence claims $P$ and $S$ agree. If Paul tells the truth, they agree and Paul is a truth-teller, so Susan is too. If Paul lies, they disagree, but since Paul is a liar, Susan must be a truth-teller. Either way Susan tells the truth.

**How to recognize this question type.** Knights/knaves puzzle with a statement about the speakers’ types; “Det følger heraf at …” (it follows that …).

**Common mistakes / traps.** Considering only the case where Paul is truthful; forgetting the liar case also forces Susan to be truthful.

**Links.** Workthrough: [pages/workthrough-e19-q12.html](pages/workthrough-e19-q12.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q13 — Formalization: “all who love someone love themselves”

**Identity.** Exam: E19 | Number: 13 | Topic(s): logic-and-proofs | Difficulty: easy

**Paraphrased statement.** Decide true or false: “Alle, som elsker nogen, elsker sig selv” (all who love someone love themselves) can be formalized as $\forall x\,\exists y\,(E(x,y) \to E(x,x))$.

**Formula(s) used.**

- Correct formalization: $\forall x\,(\exists y\,E(x,y) \to E(x,x))$: if $x$ loves somebody, then $x$ loves themself.
- Given: $\forall x\,\exists y\,(E(x,y) \to E(x,x))$: for each $x$ there exists *some* $y$ such that if $x$ loves $y$ then $x$ loves themself — weaker, since one can pick a $y$ not loved by $x$ to make the implication vacuously true.
- Not equivalent $\implies$ False.

**Procedure / algorithm.**

1. Paraphrase the English: “for every person, if they love anyone, they love themselves” $\implies$ the quantifier $\exists y$ must be inside the antecedent of the implication.
2. Compare with the given formula, where $\exists y$ scopes over the whole implication.
3. Exhibit the difference: a person who loves no one makes the given formula true (pick any $y$, $E(x,y)$ false $\implies$ implication true) but is not a counterexample to the English statement; conversely the scoping changes truth conditions.
4. Answer: False.

**Case variants & permutations.** The correct scope $\forall x(\exists y E(x,y) \to E(x,x))$ vs the given $\forall x\exists y(E(x,y) \to E(x,x))$ — quantifier scope is the entire issue.

**Simple derivation / why it works.** “All who love someone” restricts to people who do love someone; that restriction must be the antecedent. With $\exists y$ outside, you get to choose a non-loved $y$ and evade the claim.

**How to recognize this question type.** “Vi kan formalisere … som …” — proposed formalization of an English sentence with quantifiers and implication; check quantifier scope.

**Common mistakes / traps.** Moving $\exists y$ outside the implication; thinking the two are the same because both mention $\forall,\exists,\to$.

**Links.** Workthrough: [pages/workthrough-e19-q13.html](pages/workthrough-e19-q13.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

### e19-q27 — Sequent validity: $\neg p\to\neg q,\ \neg(p\land\neg r),\ \neg r \models q$

**Identity.** Exam: E19 | Number: 27 | Topic(s): logic-and-proofs | Difficulty: medium

**Paraphrased statement.** Decide true or false (valid or not): $\neg p \to \neg q,\ \neg(p \land \neg r),\ \neg r \models q$.

**Formula(s) used.**

- Semantic consequence: premises $\models$ conclusion fails iff a valuation makes all premises true and the conclusion false.
- From $\neg r$: $r=\bot$. Then $\neg(p\land\neg r) = \neg(p\land\top) = \neg p$, so the second premise forces $p=\bot$. Then $\neg p \to \neg q$ is $\top \to \neg q$, forcing $q=\bot$.
- Valuation $p=\bot,q=\bot,r=\bot$: all premises true, conclusion $q$ false $\implies$ counterexample $\implies$ not valid.

**Procedure / algorithm.**

1. Use the simplest premise first: $\neg r$ fixes $r=\bot$.
2. Simplify the remaining premises under that assignment; derive forced values: $\neg(p\land\neg r)\implies p=\bot$; $\neg p\to\neg q$ with $p=\bot$ forces $q=\bot$.
3. Check the conclusion under the forced valuation: $q=\bot$ while all premises are $\top$ $\implies$ counterexample.
4. Answer: not valid (False as a validity claim).

**Case variants & permutations.** If the conclusion were $\neg q$ instead of $q$, the sequent would be valid. Validity hinges on the conclusion matching what the premises force.

**Simple derivation / why it works.** Chain the premises: not-$r$, then not-$p$, then not-$q$. Everything is forced false, so concluding $q$ (true) is exactly wrong.

**How to recognize this question type.** Sequent validity with propositional premises and a conclusion; find a counterexample valuation or derive forced values.

**Common mistakes / traps.** Deriving $\neg q$ correctly and then missing that the conclusion claims $q$; declaring valid because the premises are consistent.

**Links.** Workthrough: [pages/workthrough-e19-q27.html](pages/workthrough-e19-q27.html) · Topic guide: [pages/topic-logic-and-proofs.html](pages/topic-logic-and-proofs.html)

---

## Topic: counting

### e19-q14 — 3-card hand with 2 hearts and 1 club

**Identity.** Exam: E19 | Number: 14 | Topic(s): counting | Difficulty: easy

**Paraphrased statement.** How many different 3-card hands contain 2 hearts and 1 club? Order of the three cards does not matter. Give the answer as a formula and briefly justify it.

**Formula(s) used.**

- Combination (**N-combo**): $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$ — unordered selection of $k$ distinct items from $n$, no repetition.
- Product rule (**N-product**): independent choices multiply: $\binom{13}{2}\cdot\binom{13}{1}$.
- Computation: $\binom{13}{2} = 78$, $\binom{13}{1} = 13$, total $= 78 \cdot 13 = 1014$.

Conditions: standard 52-card deck, 13 hearts and 13 clubs; hand is a set (order irrelevant); suits are disjoint categories so choices are independent.

**Procedure / algorithm.**

1. Identify the independent choices: choose 2 hearts from 13; choose 1 club from 13.
2. Order does not matter $\implies$ use combinations, not permutations.
3. Multiply the independent counts: $\binom{13}{2} \cdot \binom{13}{1}$.
4. Compute: $78 \cdot 13 = 1014$.

**Case variants & permutations.** If order mattered (a sequence of 3 cards), it would be $P(13,2)\cdot P(13,1)\cdot 3!$ placements or, more directly, count ordered triples; if the question asked “2 hearts and 1 club or 2 clubs and 1 heart”, add the two disjoint cases (sum rule). With replacement allowed, hearts: $\binom{13+2-1}{2}$ (multiset) — not this exam.

**Simple derivation / why it works.** A hand is fully determined by *which* 2 hearts and *which* 1 club it contains; there is no ordering to account for. The heart choice and club choice are independent, so multiply. No hand is counted twice because a hand’s hearts and clubs are uniquely determined.

**How to recognize this question type.** “Hvor mange forskellige hænder med … kort” / “Der skelnes ikke mellem rækkefølge” — counting a hand, order irrelevant, suits specified $\implies$ combinations times product rule.

**Common mistakes / traps.** Using permutations $P(13,2)$ (extra factor $2!$ overcounts unordered heart pairs); forgetting to multiply (adding instead); treating suits as overlapping.

**Links.** Workthrough: [pages/workthrough-e19-q14.html](pages/workthrough-e19-q14.html) · Topic guide: [pages/topic-counting.html](pages/topic-counting.html)

---

### e19-q15 — Multiples of 6 or 9 in $\{1,\dots,180\}$

**Identity.** Exam: E19 | Number: 15 | Topic(s): counting | Difficulty: easy

**Paraphrased statement.** Let $M=\{1,2,\dots,180\}$. How many elements are divisible by 6 or 9 (or both)? Justify your answer.

**Formula(s) used.**

- Multiples count: $\#\{n \in \{1,\dots,N\} : d \mid n\} = \lfloor N/d \rfloor$.
- Inclusion–exclusion 2 sets (**N-IE2**): $|A\cup B| = |A| + |B| - |A\cap B|$.
- $A\cap B$ = multiples of $\operatorname{lcm}(6,9)=18$.
- Computation: $|A|=\lfloor180/6\rfloor=30$; $|B|=\lfloor180/9\rfloor=20$; $|A\cap B|=\lfloor180/18\rfloor=10$; total $30+20-10=40$.

Conditions: finite range starting at 1; “or” is inclusive (“eller begge dele”).

**Procedure / algorithm.**

1. Define $A$ = multiples of 6 in $M$, $B$ = multiples of 9 in $M$.
2. Count each with floor division: $|A|=30$, $|B|=20$.
3. Count the overlap: multiples of both 6 and 9 = multiples of $\operatorname{lcm}(6,9)=18$: $|A\cap B|=10$.
4. Apply inclusion–exclusion: $30+20-10=40$.

**Case variants & permutations.** Three or more divisors use the full inclusion–exclusion pattern with all pairwise/triple intersections (“N-IE4” style generalization). “Divisible by 6 and 9” (without “or”) would be just $|A\cap B|=10$. “Divisible by 6 but not 9” would be $|A|-|A\cap B|=20$.

**Simple derivation / why it works.** Counting multiples of 6 and multiples of 9 counts multiples of 18 twice (once in each list), so subtract them once. Every number divisible by 6 or 9 is counted exactly once after the correction.

**How to recognize this question type.** “delelige med a eller b (eller begge dele)” in a finite range $\implies$ inclusion–exclusion with floor counts and lcm for the overlap.

**Common mistakes / traps.** Forgetting to subtract the overlap (would get 50); using gcd instead of lcm for the intersection; miscounting floor boundaries.

**Links.** Workthrough: [pages/workthrough-e19-q15.html](pages/workthrough-e19-q15.html) · Topic guide: [pages/topic-counting.html](pages/topic-counting.html)

---

## Topic: induction-and-recursion

### e16-q15 — Recursive function evaluation: find f(4)

**Identity.** Exam: E16 | Number: 15 | Topic(s): induction-and-recursion | Difficulty: medium

**Paraphrased statement.** $f$ is defined recursively for $n\in\mathbb N$ by $f(0)=1$ and $f(n)=2\sum_{k=0}^{n-1} f(k)$ for $n\ge 1$. Determine $f(4)$.

**Formula(s) used.**

- Recurrence: $f(n) = 2\bigl(f(0)+\dots+f(n-1)\bigr)$ with base $f(0)=1$.
- Bottom-up evaluation: compute $f(0),f(1),\dots$ in order; each new value uses only earlier values.
- Closed-form observation (derivation below): for $n\ge 1$, $f(n) = 3 f(n-1)$, hence $f(n) = 2\cdot 3^{\,n-1}$ for $n\ge 1$; check $f(4)=2\cdot 3^3=54$.

**Procedure / algorithm.**

1. Write down $f(0)=1$.
2. For $n=1,2,3,4$: compute the sum of all previous values and multiply by 2.
   - $f(1)=2\cdot f(0)=2$.
   - $f(2)=2\cdot(f(0)+f(1))=2\cdot(1+2)=6$.
   - $f(3)=2\cdot(1+2+6)=18$.
   - $f(4)=2\cdot(1+2+6+18)=2\cdot 27=54$.
3. Answer: $f(4)=54$.

**Case variants & permutations.** Derive the shortcut: let $S_{n-1}=\sum_{k=0}^{n-1}f(k)$. Then $f(n)=2S_{n-1}$ and $f(n-1)=2S_{n-2}$, so for $n\ge2$, $f(n)-f(n-1)=2f(n-1)$, i.e. $f(n)=3f(n-1)$. Thus after $f(1)=2$ the sequence triples each step: $2,6,18,54,\dots$ — a geometric recurrence, faster than re-summing for large $n$.

**Simple derivation / why it works.** Each step doubles the running total of all previous values. Once two consecutive values are known, the difference $f(n)-f(n-1)=2f(n-1)$ shows the tripling pattern; either direct evaluation or the triple-recurrence gives 54.

**How to recognize this question type.** “Funktionen f(n) er … rekursivt defineret … Bestem f(N)” — recursive definition with a sum over previous values; compute by iterating upward.

**Common mistakes / traps.** Recomputing the sum from scratch each time and making an arithmetic slip; using the wrong index ($f(n)=2\sum_{k=0}^{n}f(k)$ would be self-referential); off-by-one in the sum limit.

**Links.** Workthrough: [pages/workthrough-e16-q15.html](pages/workthrough-e16-q15.html) · Topic guide: [pages/topic-induction-and-recursion.html](pages/topic-induction-and-recursion.html)

---

### e16-q16 — Induction proof of closed form: $f(n)=1+5\cdot 4^n$

**Identity.** Exam: E16 | Number: 16 | Topic(s): induction-and-recursion | Difficulty: medium

**Paraphrased statement.** $f(0)=6$, $f(n)=4f(n-1)-3$ for $n\ge1$. Prove by induction that $f(n)=1+5\cdot 4^n$ for all $n\in\mathbb N$.

**Formula(s) used.**

- **I-induction**: base case $P(0)$; step: assume $P(k)$, prove $P(k+1)$.
- Recurrence: $f(n+1)=4f(n)-3$.
- Closed form: $f(n)=1+5\cdot 4^n$.
- Verification of the fixed-point derivation (why this closed form): fixed point of $x=4x-3$ is $x=1$; set $g(n)=f(n)-1$, then $g(n)=4g(n-1)$, $g(0)=5$, so $g(n)=5\cdot 4^n$ and $f(n)=1+5\cdot4^n$.

Conditions: claim for all $n\ge 0$; base matches smallest claimed $n$.

**Procedure / algorithm.**

1. Base case $n=0$: $f(0)=6$ and $1+5\cdot4^0=6$ $\implies$ holds.
2. Induction hypothesis: assume $f(n)=1+5\cdot4^n$.
3. Step: $f(n+1)=4f(n)-3 = 4(1+5\cdot4^n)-3 = 4+20\cdot4^n-3 = 1+20\cdot4^n = 1+5\cdot4^{n+1}$.
4. Conclude by induction: $f(n)=1+5\cdot4^n$ for all $n$.

**Case variants & permutations.** Any first-order affine recurrence $f(n)=a f(n-1)+b$ with $a\ne1$ has closed form $f(n)=a^n(f(0)-\tfrac b{1-a})+\tfrac b{1-a}$ (fixed-point shift). Here $a=4,b=-3$: fixed point $1$, so $f(n)=4^n(6-1)+1=1+5\cdot4^n$.

**Simple derivation / why it works.** The recurrence multiplies by 4 and subtracts 3 each step. The number 1 is unchanged by this operation ($4\cdot1-3=1$), so measure everything relative to 1: $g(n)=f(n)-1$ gets multiplied by 4 each step, starting at 5, giving $5\cdot4^n$; add 1 back.

**How to recognize this question type.** “Bevis ved induktion at der gælder … for alle n” — induction proof of a closed form for a recursively defined function.

**Common mistakes / traps.** Assuming $P(n+1)$ instead of deriving it; algebra slip in $4(1+5\cdot4^n)-3$; wrong base case (must match the smallest $n$ claimed).

**Links.** Workthrough: [pages/workthrough-e16-q16.html](pages/workthrough-e16-q16.html) · Topic guide: [pages/topic-induction-and-recursion.html](pages/topic-induction-and-recursion.html)

---

### e19-q16 — Direct evaluation of a telescoping sum: f(1), f(2), f(3)

**Identity.** Exam: E19 | Number: 16 | Topic(s): induction-and-recursion | Difficulty: easy

**Paraphrased statement.** $f(n)=\sum_{k=1}^{n}\dfrac{1}{k(k+1)}$. Compute $f(1)$, $f(2)$, $f(3)$.

**Formula(s) used.**

- Direct evaluation of a finite sum (no induction needed for these values).
- Telescoping identity (derivation below): $\dfrac{1}{k(k+1)} = \dfrac1k - \dfrac1{k+1}$, so $f(n) = 1 - \dfrac1{n+1} = \dfrac{n}{n+1}$.
- Values: $f(1)=\tfrac12$, $f(2)=\tfrac23$, $f(3)=\tfrac34$.

**Procedure / algorithm.**

1. $f(1)=\frac{1}{1\cdot2}=\frac12$.
2. $f(2)=\frac12+\frac{1}{2\cdot3}=\frac12+\frac16=\frac23$.
3. $f(3)=\frac23+\frac{1}{3\cdot4}=\frac23+\frac1{12}=\frac34$.

**Case variants & permutations.** With the telescoping identity, any $f(n)$ is immediate: $f(n)=n/(n+1)$ (this is exactly what e19-q18 asks to prove by induction). Partial sums telescope because adjacent terms cancel: $-1/(k+1)$ from term $k$ cancels $+1/(k+1)$ from term $k+1$.

**Simple derivation / why it works.** Split each summand: $\frac{1}{k(k+1)}=\frac{1}{k}-\frac{1}{k+1}$. Writing out the sum, everything cancels except the first $1$ and the last $-\frac1{n+1}$.

**How to recognize this question type.** “Udregn værdierne af f(1), f(2) og f(3)” — direct computation of a sum with summand $\frac{1}{k(k+1)}$.

**Common mistakes / traps.** Adding fractions incorrectly; not noticing the pattern $\frac12,\frac23,\frac34$ (which suggests $n/(n+1)$).

**Links.** Workthrough: [pages/workthrough-e19-q16.html](pages/workthrough-e19-q16.html) · Topic guide: [pages/topic-induction-and-recursion.html](pages/topic-induction-and-recursion.html)

---

### e19-q17 — Recurrence from a sum: peel off the last summand

**Identity.** Exam: E19 | Number: 17 | Topic(s): induction-and-recursion | Difficulty: easy

**Paraphrased statement.** Show that for $n=1,2,3,\dots$, $f(n+1) = \dfrac{1}{(n+1)(n+2)} + f(n)$, where $f(n)=\sum_{k=1}^{n}\frac{1}{k(k+1)}$.

**Formula(s) used.**

- **I-telescope**: $f(n+1) = \sum_{k=1}^{n+1} g(k) = \bigl(\sum_{k=1}^{n} g(k)\bigr) + g(n+1) = f(n) + g(n+1)$ with $g(k)=\frac{1}{k(k+1)}$.
- Result: $f(n+1) = f(n) + \frac{1}{(n+1)(n+2)}$.

**Procedure / algorithm.**

1. Write $f(n+1)$ as a sum to $n+1$.
2. Split off the final term $k=n+1$: $\sum_{k=1}^{n+1} = \sum_{k=1}^{n} + \text{term}_{n+1}$.
3. Recognize $\sum_{k=1}^{n}$ as $f(n)$.
4. Conclude $f(n+1) = f(n) + \frac{1}{(n+1)(n+2)}$.

**Case variants & permutations.** This is the recurrence step used in the induction proof of e19-q18. Any sum-defined function satisfies $f(n+1)=f(n)+g(n+1)$.

**Simple derivation / why it works.** The sum to $n+1$ is just the sum to $n$ plus one more term — that single extra term is exactly the difference between consecutive values.

**How to recognize this question type.** “Vis at … gælder f(n+1) = … + f(n)” — derive a recurrence by peeling off the last summand.

**Common mistakes / traps.** Off-by-one in the last term (it is $\frac{1}{(n+1)(n+2)}$, not $\frac{1}{n(n+1)}$); trying to prove by induction when a direct split suffices.

**Links.** Workthrough: [pages/workthrough-e19-q17.html](pages/workthrough-e19-q17.html) · Topic guide: [pages/topic-induction-and-recursion.html](pages/topic-induction-and-recursion.html)

---

### e19-q18 — Induction proof: $f(n) = \frac{n}{n+1}$

**Identity.** Exam: E19 | Number: 18 | Topic(s): induction-and-recursion | Difficulty: medium

**Paraphrased statement.** Give an induction proof that $f(n)=\frac{n}{n+1}$ for $n=1,2,3,\dots$, where $f(n)=\sum_{k=1}^{n}\frac{1}{k(k+1)}$.

**Formula(s) used.**

- **I-induction**: base $P(1)$; step assume $P(k)$, prove $P(k+1)$.
- Recurrence from e19-q17: $f(n+1)=f(n)+\frac{1}{(n+1)(n+2)}$.
- Algebra: $\frac{n}{n+1}+\frac{1}{(n+1)(n+2)} = \frac{n(n+2)+1}{(n+1)(n+2)} = \frac{(n+1)^2}{(n+1)(n+2)} = \frac{n+1}{n+2}$.

**Procedure / algorithm.**

1. Base $n=1$: $f(1)=\frac{1}{1\cdot2}=\frac12=\frac{1}{1+1}$ $\implies$ holds.
2. Hypothesis: assume $f(n)=\frac{n}{n+1}$.
3. Step: $f(n+1)=f(n)+\frac{1}{(n+1)(n+2)} = \frac{n}{n+1}+\frac{1}{(n+1)(n+2)} = \frac{n(n+2)+1}{(n+1)(n+2)} = \frac{(n+1)^2}{(n+1)(n+2)} = \frac{n+1}{n+2}$.
4. Conclude by induction: $f(n)=\frac{n}{n+1}$ for all $n\ge1$.

**Case variants & permutations.** Equivalent closed form $1-\frac{1}{n+1}$. The telescoping derivation (e19-q16) gives the same result without induction.

**Simple derivation / why it works.** Each added term $\frac{1}{(n+1)(n+2)}$ closes the gap to 1 by exactly the right amount: $1-\frac{n}{n+1}=\frac1{n+1}$, and the new term plus the induction hypothesis absorbs into $\frac{n+1}{n+2}=1-\frac1{n+2}$.

**How to recognize this question type.** “Før et induktionsbevis for at f(n) = …” — induction proof of a closed form for a sum-defined function.

**Common mistakes / traps.** Algebra error combining fractions; forgetting the base case; not simplifying $n(n+2)+1=(n+1)^2$.

**Links.** Workthrough: [pages/workthrough-e19-q18.html](pages/workthrough-e19-q18.html) · Topic guide: [pages/topic-induction-and-recursion.html](pages/topic-induction-and-recursion.html)

---

## Topic: number-theory

### e16-q17 — Euclid’s algorithm and Bézout coefficients for 343 and 105

**Identity.** Exam: E16 | Number: 17 | Topic(s): number-theory | Difficulty: medium

**Paraphrased statement.** Run Euclid’s algorithm and find $\gcd(343,105)$ (“sfd”), plus integers $s,t$ such that $s\cdot343 + t\cdot105 = \gcd(343,105)$. State sfd, $s$, and $t$ clearly.

**Formula(s) used.**

- **N-euclid**: $a = bq + r$, $0\le r < |b|$; iterate until remainder 0; last non-zero remainder is $\gcd$.
  - $343 = 3\cdot105 + 28$
  - $105 = 3\cdot28 + 21$
  - $28 = 1\cdot21 + 7$
  - $21 = 3\cdot7 + 0 \implies \gcd = 7$.
- **N-bezout**: back-substitute to express 7 as $s\cdot343 + t\cdot105$:
  - $7 = 28 - 1\cdot21 = 28 - (105 - 3\cdot28) = 4\cdot28 - 105$
  - $7 = 4(343 - 3\cdot105) - 105 = 4\cdot343 - 13\cdot105$
  - So $s=4,\ t=-13$. Check: $4\cdot343 + (-13)\cdot105 = 1372 - 1365 = 7$.

Conditions: positive integers; Bézout coefficients are not unique (adding $(k\cdot105/7, -k\cdot343/7)$ gives others), but $s=4,t=-13$ is the one from direct back-substitution.

**Procedure / algorithm.**

1. Run the division algorithm repeatedly, recording quotient and remainder.
2. Stop when the remainder is 0; the previous remainder is the gcd.
3. Back-substitute from the last equation upward to express the gcd as a combination of the original numbers.
4. Read off $s$ and $t$ and verify by plugging in.

**Case variants & permutations.** For larger numbers, track coefficients in a table ($r_i = s_i a + t_i b$) instead of back-substituting by hand. Coefficients are unique only up to the homogeneous solutions noted above.

**Simple derivation / why it works.** Each Euclidean step replaces $\gcd(a,b)$ by $\gcd(b,r)$ because any common divisor of $a,b$ divides $r=a-bq$ and vice versa. Back-substitution unwinds those replacements to write the gcd using the original inputs.

**How to recognize this question type.** “Håndkør Euklids algoritme og find sfd(a,b), samt tal s,t …” — extended Euclidean algorithm by hand.

**Common mistakes / traps.** Remainder sign errors (must satisfy $0\le r<|b|$); arithmetic slips in back-substitution; not checking $s\cdot a + t\cdot b = \gcd$.

**Links.** Workthrough: [pages/workthrough-e16-q17.html](pages/workthrough-e16-q17.html) · Topic guide: [pages/topic-number-theory.html](pages/topic-number-theory.html)

---

## Topic: congruences

### e16-q18 — System of two congruences: $x\equiv4\pmod{14}$, $x\equiv2\pmod{3}$

**Identity.** Exam: E16 | Number: 18 | Topic(s): congruences | Difficulty: medium

**Paraphrased statement.** Solve the system $x\equiv4\pmod{14}$, $x\equiv2\pmod{3}$. Give the solution set with intermediate steps.

**Formula(s) used.**

- **C-def**: $x\equiv a\pmod m \iff x = a + km$.
- **C-CRT2** (substitution form): write $x = 4 + 14k$ from the first congruence, substitute into the second, solve the linear congruence in $k$.
  - $4 + 14k \equiv 2 \pmod 3$; since $4\equiv1$, $14\equiv2 \pmod 3$: $1 + 2k \equiv 2 \pmod 3$.
  - $2k \equiv 1 \pmod 3 \implies k \equiv 2 \pmod 3$ (because $2\cdot2=4\equiv1$).
  - $k = 2 + 3m \implies x = 4 + 14(2+3m) = 32 + 42m$.
- Solution set: $x\equiv32\pmod{42}$, i.e. $\{32+42k : k\in\mathbb Z\}$. Unique modulo $14\cdot3=42$ since $\gcd(14,3)=1$.

Conditions: moduli coprime here; if not coprime, consistency $a_1\equiv a_2\pmod{\gcd(m_1,m_2)}$ must be checked and solutions (if any) are unique modulo $\operatorname{lcm}(m_1,m_2)$.

**Procedure / algorithm.**

1. From the congruence with the larger modulus, write $x = a_1 + m_1 k$.
2. Substitute into the second congruence; reduce coefficients modulo $m_2$.
3. Solve the resulting linear congruence for $k$ (**C-linear**).
4. Substitute back to get $x$ modulo $m_1m_2$; check against both original congruences.

**Case variants & permutations.** Non-coprime moduli: solvable iff $a_1\equiv a_2\pmod{\gcd(m_1,m_2)}$, then unique mod $\operatorname{lcm}$. Three or more congruences: apply pairwise (full CRT). Here substitution is simpler than the general CRT construction because one modulus is tiny (3).

**Simple derivation / why it works.** Every number $\equiv4\pmod{14}$ is $4,18,32,46,\dots$; checking which is $\equiv2\pmod3$ gives 32. Because the moduli share no factor, the pattern repeats every $14\cdot3=42$, so $32+42m$ is the complete set.

**How to recognize this question type.** “System af kongruensligninger” — simultaneous congruences; “Find løsningsmængden” (find the solution set).

**Common mistakes / traps.** Solving each congruence separately and not combining; forgetting to reduce modulo the product (giving $x=32$ only, missing the $+42m$ family); cancelling a factor without checking coprimality.

**Links.** Workthrough: [pages/workthrough-e16-q18.html](pages/workthrough-e16-q18.html) · Topic guide: [pages/topic-congruences.html](pages/topic-congruences.html)

---

### e19-q19 — Multiplicative inverses modulo 5

**Identity.** Exam: E19 | Number: 19 | Topic(s): congruences | Difficulty: easy

**Paraphrased statement.** Match each number in the left column (1,2,3,4) with its multiplicative inverse modulo 5 in the right column (1,2,3,4).

**Formula(s) used.**

- **C-inverse**: $a^{-1}\pmod m$ exists iff $\gcd(a,m)=1$; here $m=5$ is prime, so every nonzero residue has an inverse.
- Direct multiplication: $1\cdot1=1$; $2\cdot3=6\equiv1$; $3\cdot2=6\equiv1$; $4\cdot4=16\equiv1\pmod5$.
- Result: $1\leftrightarrow1,\ 2\leftrightarrow3,\ 3\leftrightarrow2,\ 4\leftrightarrow4$.
- Fermat shortcut: $a^{-1}\equiv a^{5-2}=a^3\pmod5$ (e.g. $2^3=8\equiv3$).

Conditions: modulus 5 prime; 0 has no inverse (not in the columns anyway).

**Procedure / algorithm.**

1. For each $a\in\{1,2,3,4\}$, find $b\in\{1,2,3,4\}$ with $ab\equiv1\pmod5$ — try products or use $a^3\bmod5$.
2. Record the matching pairs; note the inverse relation is symmetric ($2\leftrightarrow3$ appears once as a pair).

**Case variants & permutations.** Composite modulus: some residues lack inverses ($\gcd(a,m)>1$). Larger prime modulus: use extended Euclid or Fermat rather than trying all pairs.

**Simple derivation / why it works.** An inverse of $a$ is a number that “undoes” multiplication by $a$ modulo 5. Since 5 is prime, the nonzero residues form a group under multiplication, so every element has exactly one inverse; $1$ and $4=-1$ are self-inverse, while $2$ and $3$ swap.

**How to recognize this question type.** “Multiplikativ invers (mod 5)” — matching inverses; small modulus invites direct multiplication.

**Common mistakes / traps.** Matching 4 with 2 ($4\cdot2=8\equiv3$, not 1); forgetting $4\equiv-1$ is its own inverse; thinking inverses are unique only when modulus is prime.

**Links.** Workthrough: [pages/workthrough-e19-q19.html](pages/workthrough-e19-q19.html) · Topic guide: [pages/topic-congruences.html](pages/topic-congruences.html)

---

### e19-q20 — Linear congruence: $34x\equiv4\pmod{44}$

**Identity.** Exam: E19 | Number: 20 | Topic(s): congruences | Difficulty: medium

**Paraphrased statement.** Give the solution set of $34x\equiv4\pmod{44}$.

**Formula(s) used.**

- **C-linear**: solvable iff $d=\gcd(34,44)=2$ divides $b=4$ — yes. Then $d=2$ solutions modulo 44.
- Divide through by 2: $17x\equiv2\pmod{22}$; unique solution modulo 22.
- Inverse of 17 mod 22: $17\cdot13=221\equiv1\pmod{22}$, so $17^{-1}\equiv13$.
- $x\equiv2\cdot13=26\equiv4\pmod{22}$.
- Solutions mod 44: $x=4$ and $x=4+22=26$. Set $\{4,26\}$, i.e. $x\equiv4\pmod{22}$.
- Check: $34\cdot4=136\equiv4$; $34\cdot26=884\equiv4\pmod{44}$.

Conditions: $a,b,m$ integers, $m>0$; number of solutions mod $m$ equals $d=\gcd(a,m)$ when $d\mid b$.

**Procedure / algorithm.**

1. Compute $d=\gcd(a,m)$; if $d\nmid b$, no solution — stop.
2. Divide the whole congruence by $d$ to get coprime coefficient and modulus.
3. Find the inverse of the reduced coefficient modulo the reduced modulus (extended Euclid or trial).
4. Multiply to get the unique solution mod $m/d$, then lift to the $d$ solutions mod $m$: $x_0,\ x_0+m/d,\ \dots,\ x_0+(d-1)m/d$.

**Case variants & permutations.** $d\nmid b$: no solutions (e.g. $34x\equiv3\pmod{44}$). $d=1$: exactly one solution mod $m$ (inverse case, e19-q19 style). $d>1$ with $d\mid b$: $d$ solutions spaced by $m/d$.

**Simple derivation / why it works.** $34x\equiv4\pmod{44}$ means $44\mid(34x-4)$, i.e. $34x-4=44k$. Dividing by common factor 2 preserves equivalence: $17x-2=22k$, i.e. $17x\equiv2\pmod{22}$. Since 17 is invertible mod 22 there is one class mod 22, which splits into two classes mod 44.

**How to recognize this question type.** “Angiv løsningsmængden til ax ≡ b (mod m)” — linear congruence; check $\gcd$, divide, invert, list all solutions mod $m$.

**Common mistakes / traps.** Inverting 34 mod 44 directly (not invertible, $\gcd=2$); giving only one solution (4) and missing 26; forgetting that there are $d$ solutions modulo the original modulus.

**Links.** Workthrough: [pages/workthrough-e19-q20.html](pages/workthrough-e19-q20.html) · Topic guide: [pages/topic-congruences.html](pages/topic-congruences.html)

---

## Topic: polynomials

### e16-q19 — Polynomial gcd via Euclid’s algorithm

**Identity.** Exam: E16 | Number: 19 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Euclid’s algorithm is run on $N(x)=8x^3+20x+8$ and $M(x)=4x^3+8x+4$ as shown in a table. Give $\gcd(N,M)$ (“sfd”).

**Formula(s) used.**

- **P-div**: polynomial division $N = QM + R$, $\deg R < \deg M$.
  - $8x^3+20x+8 = 2(4x^3+8x+4) + 4x$
  - $4x^3+8x+4 = (x^2+2)(4x) + 4$
  - $4x = x\cdot4 + 0$
- Last non-zero remainder is $4$, so $\gcd(N,M)=4$ (a non-zero constant).
- Since 4 is a unit in $\mathbb Q[x]$, the monic gcd is $1$; equivalently $N$ and $M$ are coprime.

Conditions: polynomials over a field ($\mathbb Q[x]$); gcd defined up to non-zero constant multiples (**P-gcd**).

**Procedure / algorithm.**

1. Divide the higher-degree (or first) polynomial by the second; record quotient and remainder.
2. Divide the previous divisor by the remainder; repeat until remainder 0.
3. The last non-zero remainder is a gcd; if it is a non-zero constant, the monic gcd is 1 (polynomials coprime).

**Case variants & permutations.** Non-constant gcd: common factors and common roots exist (see e19-q21–q26). Constant gcd: coprime, no common roots over the field. Remainder 0 at the first step: one polynomial divides the other.

**Simple derivation / why it works.** Each division step replaces $\gcd(N,M)$ by $\gcd(M,R)$ because any common divisor of $N,M$ divides $R=N-QM$ and conversely. The process ends at the last non-zero remainder, which divides everything before it. A constant remainder means no non-constant common factor.

**How to recognize this question type.** “forløbet af Euklids algoritme, brugt på polynomier” / “Angiv sfd(N(x), M(x))” — polynomial Euclid table; read off the last non-zero remainder.

**Common mistakes / traps.** Declaring gcd = 4 vs monic gcd = 1 without noting they are associates (both correct up to units — state both); stopping one step too early/late; confusing polynomial degree with integer absolute value.

**Links.** Workthrough: [pages/workthrough-e16-q19.html](pages/workthrough-e16-q19.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e16-q20 — Common roots of N and M

**Identity.** Exam: E16 | Number: 20 | Topic(s): polynomials | Difficulty: easy

**Paraphrased statement.** Decide whether $N(x)$ and $M(x)$ (from e16-q19) have common roots.

**Formula(s) used.**

- **P-gcd**: two polynomials have a common root iff their gcd is non-constant.
- From e16-q19, $\gcd(N,M)=4$, a non-zero constant $\implies$ no common roots.
- Answer: No, they have no common roots.

**Procedure / algorithm.**

1. Compute $\gcd(N,M)$ (already done in e16-q19: constant 4).
2. Apply the criterion: constant gcd $\iff$ coprime $\iff$ no common root; non-constant gcd $\iff$ common root(s) exist.
3. Answer: no common roots.

**Case variants & permutations.** If $\gcd$ were e.g. $x-2$, then $x=2$ would be a common root; multiplicity of common roots relates to multiplicity in the gcd.

**Simple derivation / why it works.** A common root $\alpha$ means $x-\alpha$ divides both polynomials, hence divides their gcd, so the gcd has degree at least 1. Contrapositive: constant gcd means no linear factor $x-\alpha$ is shared.

**How to recognize this question type.** “Har N(x) og M(x) fælles rødder” — common-root question; use the gcd criterion rather than finding roots.

**Common mistakes / traps.** Trying to compute the roots of the cubics directly; missing that a non-zero constant gcd still means coprime.

**Links.** Workthrough: [pages/workthrough-e16-q20.html](pages/workthrough-e16-q20.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q21 — N and M have no common roots? (False)

**Identity.** Exam: E19 | Number: 21 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $N(x)$ and $M(x)$ have no common roots.

**Formula(s) used.**

- Factorizations: $N(x) = (x-2)^2(x+2)$, $M(x) = (3x+2)(x-2)$.
- **P-factor**: root $x_0$ iff $x-x_0\mid P$.
- Both share the factor $(x-2)$, hence share root $x=2$ $\implies$ the statement “no common roots” is False.

Conditions: over $\mathbb Q$ (or $\mathbb R$); root 2 is rational/real.

**Procedure / algorithm.**

1. Factor both polynomials (given/known from the Euclid run for this exam: $N=(x-2)^2(x+2)$, $M=(3x+2)(x-2)$).
2. Compare factors: common factor $(x-2)$ $\implies$ common root 2.
3. Answer: False.

**Case variants & permutations.** No shared factor $\implies$ no common roots (e16-q20 situation). Shared factor of degree $>1$ $\implies$ multiple common roots; multiplicity in each polynomial may differ (here 2 has multiplicity 2 in N, 1 in M).

**Simple derivation / why it works.** A common root appears as the same linear factor in both factorizations. $(x-2)$ occurs in both, so 2 is a common root.

**How to recognize this question type.** “N(x) og M(x) har ingen fælles rødder” — true/false on common roots; use factorizations/gcd.

**Common mistakes / traps.** Answering based on gcd being non-monic (4 vs x−2 are associates — same divisibility); missing that $(x-2)$ is common even though the remaining factors differ.

**Links.** Workthrough: [pages/workthrough-e19-q21.html](pages/workthrough-e19-q21.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q22 — M divides N? (False)

**Identity.** Exam: E19 | Number: 22 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $M(x)$ divides $N(x)$ (“M(x) går op i N(x)”).

**Formula(s) used.**

- **P-div**/**P-gcd**: $P\mid Q$ iff division leaves remainder 0, equivalently every irreducible factor of $P$ occurs in $Q$ with at least the same multiplicity.
- $M(x)=(3x+2)(x-2)$ has factor $(3x+2)$, which is not a factor of $N(x)=(x-2)^2(x+2)$ $\implies$ $M\nmid N$.
- Answer: False.

**Procedure / algorithm.**

1. Factor both polynomials.
2. Check each factor of the would-be divisor $M$ against $N$: $(3x+2)$ is absent from $N$.
3. Conclude $M$ does not divide $N$ $\implies$ False.

**Case variants & permutations.** $M\mid N$ would require all factors of $M$ present in $N$; here only $(x-2)$ is shared. $(x-2)\mid N$ is true but insufficient.

**Simple derivation / why it works.** Divisibility means the divisor is “built from” the dividend’s factors only. Since $M$ carries a factor $(3x+2)$ that $N$ lacks, no polynomial multiplier can turn $M$ into $N$.

**How to recognize this question type.** “M(x) går op i N(x)” — polynomial divisibility true/false; factor comparison or long division.

**Common mistakes / traps.** Seeing shared factor $(x-2)$ and concluding divisibility; ignoring the $(3x+2)$ factor.

**Links.** Workthrough: [pages/workthrough-e19-q22.html](pages/workthrough-e19-q22.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q23 — R2 divides R1? (True)

**Identity.** Exam: E19 | Number: 23 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $R2(x)$ divides $R1(x)$, where (from the Euclid run for this exam) $R1=M=(x-2)(3x+2)$ and $R2=-\frac{32}{9}(x-2)$.

**Formula(s) used.**

- **P-div**: $P\mid Q$ iff remainder is 0 on division.
- $R2 = c(x-2)$ with $c=-32/9\ne0$; $R1=(x-2)(3x+2) = R2\cdot\bigl(-\frac{9}{32}(3x+2)\bigr)$, so remainder 0.
- $R2\mid R1$ $\implies$ True.

Conditions: $c$ a non-zero constant (unit), so it does not affect divisibility.

**Procedure / algorithm.**

1. Identify the common factor $(x-2)$ in both $R1$ and $R2$.
2. Note the non-zero constant factor of $R2$ is irrelevant for divisibility.
3. Conclude $R2\mid R1$ $\implies$ True.

**Case variants & permutations.** If $R2$ had a factor not in $R1$ (e.g. $(x-2)(x+2)$), divisibility would fail. Constant multiples never matter.

**Simple derivation / why it works.** Both remainders share the linear factor $(x-2)$; everything else in $R2$ is a non-zero number, which divides everything. So division is exact.

**How to recognize this question type.** “R2(x) går op i R1(x)” — divisibility between two remainders from the polynomial Euclid table.

**Common mistakes / traps.** Being put off by the fraction $-32/9$; forgetting constants are units (divisible by everything non-zero).

**Links.** Workthrough: [pages/workthrough-e19-q23.html](pages/workthrough-e19-q23.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q24 — R2 is a gcd of N and M? (True)

**Identity.** Exam: E19 | Number: 24 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $R2(x)$ is a greatest common divisor of $N(x)$, $M(x)$.

**Formula(s) used.**

- **P-gcd**: a gcd is unique up to multiplication by a non-zero constant; any non-zero constant multiple of the monic gcd is also a gcd.
- Monic gcd is $x-2$; $R2=-\frac{32}{9}(x-2)$ is a non-zero constant multiple of it $\implies$ $R2$ is a gcd $\implies$ True.

**Procedure / algorithm.**

1. Determine the monic gcd of $N,M$: $x-2$.
2. Check whether $R2$ differs from it only by a non-zero constant factor: yes, $-32/9$.
3. Conclude $R2$ is a gcd $\implies$ True.

**Case variants & permutations.** $2x-4$, $-7(x-2)$, etc. are also gcds; $x+1$ is not. Only the constant multiple matters.

**Simple derivation / why it works.** “Greatest” for polynomials means divisibility-maximal, and all associates (constant multiples) are equally maximal. So any non-zero constant scaling of the monic gcd is still a gcd.

**How to recognize this question type.** “R2(x) er en største fælles divisor for N(x), M(x)” — gcd identification up to units.

**Common mistakes / traps.** Requiring the gcd to be exactly monic $x-2$ and marking “True only if equal”; not realizing gcds are defined up to units.

**Links.** Workthrough: [pages/workthrough-e19-q24.html](pages/workthrough-e19-q24.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q25 — D(x) = x−2 is a gcd of N and M? (True)

**Identity.** Exam: E19 | Number: 25 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $D(x)=x-2$ is a greatest common divisor of $N(x)$, $M(x)$.

**Formula(s) used.**

- $N(x)=(x-2)^2(x+2)$, $M(x)=(3x+2)(x-2)$ share exactly the factor $(x-2)$ (the remaining factors $x+2$ and $3x+2$ are non-proportional linears).
- Monic gcd $= x-2 = D(x)$ $\implies$ True.

**Procedure / algorithm.**

1. Factor both polynomials.
2. Collect common factors with their minimum multiplicities: $(x-2)^{\min(2,1)} = x-2$.
3. Compare with $D(x)=x-2$ $\implies$ equal $\implies$ True.

**Case variants & permutations.** $D(x)=2x-2$ would also be a gcd (associate); $D(x)=(x-2)^2$ would not (too large — not a divisor of M).

**Simple derivation / why it works.** The gcd takes each shared irreducible factor to the lowest power in which it appears in both polynomials. Only $(x-2)$ is shared, to power 1.

**How to recognize this question type.** “D(x) = x − 2 er en største fælles divisor” — check a proposed gcd against factorizations.

**Common mistakes / traps.** Taking the highest power $(x-2)^2$ instead of the minimum; missing that $3x+2$ and $x+2$ are not shared.

**Links.** Workthrough: [pages/workthrough-e19-q25.html](pages/workthrough-e19-q25.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

### e19-q26 — N has a double root? (True)

**Identity.** Exam: E19 | Number: 26 | Topic(s): polynomials | Difficulty: medium

**Paraphrased statement.** Decide true or false: $N(x)$ has a double root.

**Formula(s) used.**

- **P-factor/multiplicity**: root $x_0$ has multiplicity $k$ if $(x-x_0)^k\mid P$ but $(x-x_0)^{k+1}\nmid P$.
- $N(x)=(x-2)^2(x+2)$: root $2$ has multiplicity 2 $\implies$ double root $\implies$ True.

**Procedure / algorithm.**

1. Factor $N$.
2. Read off the exponent of each linear factor.
3. Exponent 2 on $(x-2)$ $\implies$ double root at $x=2$ $\implies$ True.

**Case variants & permutations.** Exponent 1 = simple root; exponent 3 = triple root. Root $-2$ here is simple.

**Simple derivation / why it works.** Multiplicity counts how many times the same linear factor repeats; $(x-2)^2$ means $x=2$ is a root twice over.

**How to recognize this question type.** “N(x) har en dobbeltrod” — double/multiple root question; factor and inspect exponents.

**Common mistakes / traps.** Confusing “double root” with “two distinct roots”; checking the wrong polynomial (M has only simple roots).

**Links.** Workthrough: [pages/workthrough-e19-q26.html](pages/workthrough-e19-q26.html) · Topic guide: [pages/topic-polynomials.html](pages/topic-polynomials.html)

---

## Summary checklist

| # | Question | Core formula / procedure | Answer |
|---|---|---|---|
| e16-q1 | Formalize implication with biconditional consequent | $(s\land r)\to(s\leftrightarrow r)$ | $(s\land r)\to(s\leftrightarrow r)$ |
| e16-q2 | Truth-table validity | all $2^2$ rows true | valid (tautology) |
| e16-q3 | $\forall x\exists y\to\exists y\forall x$ valid? | counterexample $\mathbb N,\ x<y$ | invalid |
| e16-q4 | $\exists y\forall x\to\forall x\exists y$ valid? | fixed witness $y_0$ | valid |
| e16-q5 | $\forall x\forall y\leftrightarrow\forall y\forall x$ | universals commute | True |
| e16-q6 | $\exists x\exists y\leftrightarrow\exists y\exists x$ | existentials commute | True |
| e16-q7 | $\forall x\exists y\leftrightarrow\exists y\forall x$ | not equivalent | False |
| e16-q8 | $\forall x\exists y\leftrightarrow\forall y\exists x$ | not equivalent | False |
| e16-q9 | $\exists y\forall x\to\forall x\exists y$ | valid direction | True |
| e16-q10 | $\forall x\exists y\to\forall y\exists x$ | not valid | False |
| e16-q11 | universals commute (statement) | as e16-q5 | True |
| e16-q12 | mixed not equivalent (statement) | as e16-q7 | False |
| e16-q13 | model over $\mathbb R,\ \ge$ | left true, right false | False |
| e16-q14 | model over $\mathbb N,\ \ge$ | both true via $y=0$ | True |
| e16-q15 | recurrence $f(n)=2\sum_{k<n}f(k)$, find $f(4)$ | iterate $f(0)\dots f(4)$ | 54 |
| e16-q16 | induction $f(n)=1+5\cdot4^n$ | base + step | proved |
| e16-q17 | Euclid + Bézout for 343, 105 | back-substitution | $7,\ s=4,\ t=-13$ |
| e16-q18 | system $x\equiv4(14),\ x\equiv2(3)$ | substitution, mod 42 | $x\equiv32\pmod{42}$ |
| e16-q19 | polynomial Euclid, gcd of cubics | last non-zero remainder | 4 (monic 1, coprime) |
| e16-q20 | common roots of N, M | constant gcd $\iff$ none | no common roots |
| e19-q1 | wff? $P(L(x),Y(x))$ | predicate needs terms, not formulas | False |
| e19-q2 | wff? $\forall x\,P(x,y,f(x,y))$ | all arguments terms | True |
| e19-q4 | $(A-B)\cap(C-D)\cap(D-A)=\emptyset$ | disjoint pair $A$ vs $A^c$ | True |
| e19-q5 | union identity | counterexample $A=D=\{1\}$ | False |
| e19-q6 | $((p\lor r)\land(r\to q)\land\neg p)\to q$ valid? | $\neg p$ collapses antecedent | True |
| e19-q7 | $\forall x\,P(x,y)$ closed? | $y$ free | False |
| e19-q8 | $\forall x\,P(x,y)$ open? | $y$ free | True |
| e19-q9 | $y$ free for $x$? | free $x$ outside scope of $\forall y$ | True |
| e19-q10 | $A[y/x]=A[x/y]$? | $P(y,y)\ne P(x,x)$ | False |
| e19-q11 | tableau closes iff not-consequence? | direction reversed | False |
| e19-q12 | Paul/Susan knights & knaves | $P\equiv(P\leftrightarrow S)$ forces $S$ | True |
| e19-q13 | “all who love someone love themselves” | quantifier scope error | False |
| e19-q14 | 2 hearts + 1 club hand | $\binom{13}{2}\binom{13}{1}$ | 1014 |
| e19-q15 | multiples of 6 or 9 in 1..180 | inclusion–exclusion | 40 |
| e19-q16 | $f(1),f(2),f(3)$ of telescoping sum | direct evaluation | $1/2, 2/3, 3/4$ |
| e19-q17 | recurrence $f(n+1)=f(n)+\frac1{(n+1)(n+2)}$ | peel off last summand | shown |
| e19-q18 | induction $f(n)=n/(n+1)$ | base + step | proved |
| e19-q19 | inverses mod 5 | $2\leftrightarrow3,\ 4\leftrightarrow4,\dots$ | listed |
| e19-q20 | $34x\equiv4\pmod{44}$ | $\gcd=2$, two solutions | $\{4,26\}$ |
| e19-q21 | N, M no common roots? | share root 2 | False |
| e19-q22 | $M\mid N$? | factor $3x+2$ missing | False |
| e19-q23 | $R2\mid R1$? | share factor $x-2$ | True |
| e19-q24 | $R2$ is a gcd? | constant multiple of monic gcd | True |
| e19-q25 | $x-2$ is a gcd? | monic gcd exactly | True |
| e19-q26 | N has double root? | $(x-2)^2\mid N$ | True |
| e19-q27 | $\neg p\to\neg q,\dots\vDash q$ valid? | counterexample $p=q=r=\bot$ | invalid |

---

**End of analysis.** All 46 questions from e16.json (q1–q20) and e19.json (q1, q2, q4–q27) are covered. Each entry links to its workthrough at `pages/workthrough-<id>.html` and its topic guide at `pages/topic-<slug>.html`.

---
