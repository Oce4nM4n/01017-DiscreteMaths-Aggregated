# Guided workthrough: 01017 Discrete Mathematics Sample Exam 1 - question 5

**Question id:** sample2011-q5
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics Sample Exam 1
**Worked solution in one line:** Gyldig (konklusionen er en logisk konsekvens af præmisserne).

## Search keywords

logic, propositional logic, predicate logic, validity, logical consequence, argument, implication, modus ponens, modus tollens, contrapositive, De Morgan, valid, gyldig, premises, conclusion, quantifier, counterexample

## The question

**Danish (original):**

Formalisér slutningen i udsagnslogik og afgør om den er logisk korrekt:

Hvis Peter studerer hårdt og er klog vil han gå på universitetet.
Hvis Peter ikke studerer hårdt vil han ikke få et godt job.
Hvis Peter er klog, så vil han gå på universitetet eller han vil ikke få et godt job.

**English restatement:**

Formalize the argument in propositional logic and decide whether it is logically correct:

If Peter studies hard and is clever, he will go to university.
If Peter does not study hard, he will not get a good job.
If Peter is clever, then he will go to university or he will not get a good job.

**Answer:** Gyldig — the conclusion is a logical consequence of the premises; the argument is valid.

## Recognise this type

This is a propositional-logic argument-validity question. The giveaways are:

- an ordinary-language argument with premises and a conclusion,
- connectives: "hvis … så" (if … then →), "og" (and ∧), "eller" (or ∨), "ikke" (not ¬),
- a request to formalise and judge logical correctness ("logisk korrekt", gyldig/valid, logical consequence).

The method family: translate into symbols, then prove validity by showing no truth assignment makes all premises true and the conclusion false — equivalently, assume premises true and conclusion false and hunt for a contradiction (this is also what a closed tableau shows).

## Why this method

Propositional logic is truth-functional: the truth of a compound formula depends only on the truth values of its atomic parts. An argument is valid exactly when there is no counterexample — no assignment of truth values making every premise true and the conclusion false.

Here we test validity by assuming the conclusion false: k → (u ∨ ¬j) is false only when k = T, u = F, and j = T (an implication is false only for T → F). Propagating the premises under that assumption forces s = F (from premise 1) and then j = F (from premise 2), contradicting j = T. So no counterexample exists and the argument is valid. In tableau terms: every branch closes, so the premises plus negated conclusion are unsatisfiable, hence the conclusion follows.

Topic-specific points that apply here: the implication truth table (false only T → F, true otherwise, including vacuously when the antecedent is false), and only the contrapositive (¬q → ¬p) is equivalent to p → q — the converse and inverse are not.

## Step-by-step solution

1. **Define symbols:**

   s = "Peter studies hard",   k = "Peter is clever",
   u = "Peter goes to university",   j = "Peter gets a good job"

2. **Translate the premises and conclusion:**

   Premise 1: s ∧ k → u
   Premise 2: ¬s → ¬j
   Conclusion: k → (u ∨ ¬j)

3. **Test validity:** assume all premises are true and the conclusion is false, and look for a contradiction.

4. The conclusion k → (u ∨ ¬j) is false only when k = T and (u ∨ ¬j) = F, i.e. u = F and ¬j = F, so j = T.

5. With k = T and u = F, premise 1 becomes (s ∧ T) → F, i.e. s → F. For this to be true we must have s = F (since T → F is false).

6. With s = F, we have ¬s = T, so premise 2 (¬s → ¬j) requires ¬j = T, i.e. j = F.

7. **Contradiction:** step 4 gave j = T, but step 6 gives j = F.

8. Hence the premises cannot all be true while the conclusion is false — no counterexample exists — so the argument is **valid (Gyldig)**: the conclusion is a logical consequence of the premises.

## Formula sheet

Every formula used, with meaning, conditions, and when to use it.

- **Implication rewrite:** p → q ≡ ¬p ∨ q
  - When to use: eliminating implications when simplifying or negating.
  - Link: [Logic and Proofs topic guide](../topics/logic-and-proofs.md), [Logic and Proofs cheatsheet](../cheatsheets/logic-and-proofs.md)

- **Negation of implication:** ¬(p → q) ≡ p ∧ ¬q
  - When to use: assuming an implication is false (as in step 4).
  - Link: same as above

- **Contrapositive:** p → q ≡ ¬q → ¬p
  - Condition: only the contrapositive is equivalent; the converse (q → p) and inverse (¬p → ¬q) are not.
  - Link: same as above

- **Biconditional:** p ↔ q ≡ (p → q) ∧ (q → p)
  - Link: same as above

- **De Morgan's laws:** ¬(p ∧ q) ≡ ¬p ∨ ¬q;   ¬(p ∨ q) ≡ ¬p ∧ ¬q
  - When to use: pushing negations through connectives.
  - Link: same as above

- **Quantifier negation:** ¬∀x P(x) ≡ ∃x ¬P(x);   ¬∃x P(x) ≡ ∀x ¬P(x)
  - Condition: predicate logic (not needed in this question, which has no quantifiers, but standard in this topic).
  - Link: same as above

- **Inference rules:** p, p → q ⇒ q (modus ponens);   p → q, ¬q ⇒ ¬p (modus tollens)
  - Link: same as above

### Formulae used

Implication rewrite p → q ≡ ¬p ∨ q; negation of implication ¬(p → q) ≡ p ∧ ¬q; contrapositive; De Morgan's laws; validity = no truth assignment with true premises and false conclusion.

## Common traps

- **Reading p → q as "p and q":** a conditional is false only for T → F; it is true whenever the antecedent is false (vacuous truth).
- **Treating "or" as exclusive-or:** unless the text says "but not both," "eller" / "or" is inclusive-or (u ∨ ¬j is true if either or both hold).
- **Confusing converse/inverse with contrapositive:** only ¬q → ¬p is equivalent to p → q; q → p and ¬p → ¬q are not.
- **Judging plausibility instead of structure:** an argument can sound plausible yet be invalid — validity is about all truth assignments, checked via truth table, contradiction proof, or tableau.
- **Negating quantifiers wrongly** (in this topic generally): ¬∀x P means "there exists an x with ¬P", not "for all x, ¬P".

## If the condition changed

- **Weakened premise 2:** if premise 2 were "If Peter studies hard, he gets a good job" (s → j), the argument becomes invalid: counterexample s = F, k = T, u = F, j = T makes both premises true (s → j is F → T = true) and the conclusion false (k → (u ∨ ¬j) = T → F = false).
- **Stronger conclusion:** if the conclusion were just k → u (dropping "or not j"), the argument becomes invalid: counterexample k = T, u = F, j = F, s = F — premise 2: ¬s → ¬j is T → T = true; conclusion T → F = false.
- **No quantifiers here**, but the topic's key lesson carries over: quantifier order matters (∀x∃y ≠ ∃y∀x) — relevant in questions 6–8.

## Related

- Topic guide: [Logic and Proofs](../topics/logic-and-proofs.md)
- Cheatsheet: [Logic and Proofs](../cheatsheets/logic-and-proofs.md)
- Next: [Sample Exam 1, question 6](sample2011-q6.md) — quantifier order and vacuous truth
- Question on the site: 01017 Discrete Mathematics Sample Exam 1, question 5
