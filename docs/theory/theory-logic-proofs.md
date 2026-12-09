# Theory — Logic & proofs

## Purpose

Logic is the study of how to reason correctly and precisely. In everyday conversation we argue from intuition, examples, and "it seems obvious." In mathematics we need airtight rules: given some starting facts (premises), what follows *for certain*?

Logic gives you:

- **A precise language for statements** — propositions, connectives (and, or, not, implies), and quantifiers (for all, there exists).
- **Rules for combining statements without losing truth** — so if your premises are true, your conclusion is guaranteed true.
- **Methods to prove a conclusion must hold** — or to show it does not, by exhibiting a counterexample.

**Why it matters.** Every proof in this course — sets, functions, number theory, congruences, counting, induction — is built out of logic. If you can write a clean implication, negate a statement correctly, and notice when the order of quantifiers changes the meaning, the rest of the course becomes far easier. Logic is also the language of computer science (circuits, programs, algorithms) and of clear thinking generally.

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `p`, `q`, `r` | Propositional variables: statements that are either true or false | "It is raining" |
| `¬p` | **not** p: the opposite truth value of p | "It is not raining" |
| `p ∧ q` | **p and q**: true only when both are true | "It is raining and I am indoors" |
| `p ∨ q` | **p or q** (inclusive): true when at least one is true | "It is raining or I am indoors (or both)" |
| `p → q` | **if p then q** / p **implies** q: false only when p is true and q is false | "If it rains, I bring an umbrella" |
| `p ↔ q` | **p if and only if q**: p and q have the same truth value | "It is raining iff the ground is wet" |
| `⊤` / `T` | **true** | — |
| `⊥` / `F` | **false** | — |
| `∀x` | **for all** x (in the chosen domain) | "Every natural number..." |
| `∃x` | **there exists** an x (in the chosen domain) | "Some natural number is even" |
| `P(x)` | A **predicate**: a statement involving variable x | "x is even" |
| `≡` | **logically equivalent**: same truth value in every possible case | `p → q ≡ ¬p ∨ q` |
| `⊨` | **valid / logically entails**: the conclusion is true in every case where the premises are | `p ∧ q ⊨ p` |
| `↛` | **does not imply / not valid**: there is a case where premises hold but conclusion fails | `∀x∃y P ↛ ∃y∀x P` |
| `domain` | The set of values that variables range over | `ℕ`, `ℤ`, the students in a class |

**Truth values:** every proposition is either true (`T`) or false (`F`) — never both, never neither. This is the *law of excluded middle*, and it is what makes truth tables work.

## Core syllabus

Below is the core syllabus, explained simply with the conditions under which each rule applies.

### 1. Propositions

A **proposition** is a declarative sentence that is either true or false, but not both.

- "2 + 2 = 4" is a proposition (true).
- "2 + 2 = 5" is a proposition (false).
- "Is it raining?" is NOT a proposition (it is a question).
- "Please close the door" is NOT a proposition (it is a command).
- "x is even" is NOT a proposition by itself — its truth depends on x. It is a **predicate**; it becomes a proposition once x is given a value or quantified (`∀x, x is even`).

### 2. Connectives and truth tables

Connectives combine propositions into compound propositions. Their meaning is fixed by a **truth table** listing the result for every combination of truth values.

**Negation `¬p`**

| p | ¬p |
|---|---|
| T | F |
| F | T |

**Conjunction `p ∧ q`** ("and"): true only when both are true.

| p | q | p ∧ q |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | F |

**Disjunction `p ∨ q`** ("or", *inclusive*): true when at least one is true.

| p | q | p ∨ q |
|---|---|---|
| T | T | T |
| T | F | T |
| F | T | T |
| F | F | F |

In mathematics, "or" is inclusive unless "but not both" is explicitly stated. So "I will take tea or coffee" normally allows taking both unless the context rules it out.

**Implication `p → q`** ("if p then q"): false **only** when p is true and q is false; otherwise true.

| p | q | p → q |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

**Biconditional `p ↔ q`** ("if and only if"): true when p and q have the same truth value.

| p | q | p ↔ q |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | T |

`p ↔ q` is true exactly when both `p → q` and `q → p` are true, so `p ↔ q ≡ (p → q) ∧ (q → p)`.

### 3. Implication — why the odd truth table?

The row that surprises beginners is `F → anything = T`. Think of `p → q` as a **promise**: "If it rains (`p`), I will bring an umbrella (`q`)."

- It rains and I bring an umbrella: promise kept → **true**.
- It rains and I do not bring an umbrella: promise broken → **false**.
- It does not rain: I made no promise about dry days. Whether I bring an umbrella or not, I have not broken my promise → **true** both times.

So `p → q` is only false when the premise happens but the conclusion fails. Equivalently:

$$p \to q \equiv \neg p \lor q$$

("either p does not happen, or q happens") — this lets you eliminate `→` and work only with `¬`, `∧`, `∨`.

**Related forms of `p → q`:**

| Form | Statement | Equivalent to `p → q`? |
|---|---|---|
| Contrapositive | `¬q → ¬p` ("if not q then not p") | **Yes** — identical truth table |
| Converse | `q → p` ("if q then p") | No |
| Inverse | `¬p → ¬q` ("if not p then not q") | No |

The converse and inverse are equivalent to *each other* but not to the original. Only the contrapositive may be freely swapped in.

*Intuition for contrapositive:* "If it rains then the ground is wet" means every rainy day is a wet day. Equivalently, every non-wet day is a non-rainy day — that's `¬q → ¬p`. Same claim, stated from the other end.

*Intuition for converse failing:* "If it is a dog, it is a mammal" is true. The converse "If it is a mammal, it is a dog" is false (cats are mammals but not dogs). Truth of the original tells you nothing about the converse.

### 4. Logical equivalence

Two compound propositions are **logically equivalent** (`≡`) when they have the same truth value for every assignment of truth values to their variables. You can check equivalence with a truth table or by rewriting using known laws.

Key laws:

- `p → q ≡ ¬p ∨ q` (implication law)
- `p ↔ q ≡ (p → q) ∧ (q → p)`
- `¬(¬p) ≡ p` (double negation)
- `p ∧ q ≡ q ∧ p`, `p ∨ q ≡ p ∨ q` (commutativity)
- `(p ∧ q) ∧ r ≡ p ∧ (q ∧ r)`, similarly for `∨` (associativity)
- `p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)` (distributivity of `∧` over `∨`)
- `p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r)` (distributivity of `∨` over `∧`)
- **De Morgan:** `¬(p ∧ q) ≡ ¬p ∨ ¬q`; `¬(p ∨ q) ≡ ¬p ∧ ¬q`
- `¬(p → q) ≡ p ∧ ¬q` (the negation of an implication is "p happens and q does not")

**Tautology:** always true (e.g., `p ∨ ¬p`).
**Contradiction:** always false (e.g., `p ∧ ¬p`).
**Contingency:** sometimes true, sometimes false.

### 5. Quantifiers

Quantifiers let you talk about *all* or *some* members of a domain. The **domain** must be fixed and stated — `∀x` means "for every x in the domain," never "for everything in the universe."

- `∀x P(x)`: "for every x, P(x) is true." To prove it, take an arbitrary x and show P(x). To disprove it, find one x with P(x) false (a counterexample).
- `∃x P(x)`: "there exists an x such that P(x) is true." To prove it, exhibit one witness x and check P(x). To disprove it, show P(x) is false for every x.

**Order matters.** These are different:

- `∀x ∃y P(x, y)` — for every x there is a y (y may depend on x). Example: every natural number x has a larger natural number y = x + 1. True.
- `∃y ∀x P(x, y)` — there is a single y that works for every x at once. Example: one natural number y larger than every natural number x. False.

So `∀x ∃y P(x, y) ↛ ∃y ∀x P(x, y)` (the first does not imply the second). However, `∃y ∀x P(x, y) → ∀x ∃y P(x, y)` IS valid: if one fixed y₀ works for every x, then for each x you can just choose y = y₀.

**Same quantifiers commute:** `∀x ∀y P ≡ ∀y ∀x P` and `∃x ∃y P ≡ ∃y ∃x P`. Mixed quantifiers do not.

### 6. Negation rules (De Morgan for quantifiers and connectives)

Negating a statement flips quantifiers and connectives:

| Original | Negation |
|---|---|
| `¬(p ∧ q)` | `¬p ∨ ¬q` |
| `¬(p ∨ q)` | `¬p ∧ ¬q` |
| `¬(p → q)` | `p ∧ ¬q` |
| `¬∀x P(x)` | `∃x ¬P(x)` |
| `¬∃x P(x)` | `∀x ¬P(x)` |

Plain English examples:
- Negation of "Every student passed" is **not** "Every student failed." It is "Some student failed" (`∃x ¬P(x)`).
- Negation of "Some student failed" is "Every student passed" (`∀x ¬P(x)`).
- Negation of "If it rains then I bring an umbrella" is "It rains and I do not bring an umbrella" — not "If it doesn't rain then..."

### 7. Validity and counterexamples

An argument form is **valid** (`⊨`) when the conclusion is true in every case (model/valuation) where all the premises are true. Equivalently, there is no case with true premises and a false conclusion.

To show an argument is **invalid**, give a **counterexample**: a specific domain and interpretation where the premises are true but the conclusion is false.

Classic example: domain `ℕ`, `P(x, y) ≡ x < y`.

- `∀x ∃y (x < y)` is true: for any x, take y = x + 1.
- `∃y ∀x (x < y)` is false: no natural number is larger than every natural number.

So `∀x ∃y P → ∃y ∀x P` is **invalid** — this single model is a counterexample.

### 8. Basic proof shapes (core level)

A **proof** is a chain of valid implications from premises (or axioms) to a conclusion.

- **Direct proof:** to show `p → q`, assume p and derive q using definitions and known facts.
- **Contrapositive proof:** to show `p → q`, prove `¬q → ¬p` instead (same thing). Useful when the conclusion's negation is easier to work with.
- **Proof by contradiction:** to show p, assume `¬p` and derive a contradiction (something false, like `r ∧ ¬r` or `1 = 0`). Then `¬p` was impossible, so p holds.

All three rest on logic: direct on `p → q`, contrapositive on `p → q ≡ ¬q → ¬p`, contradiction on `¬p → ⊥` meaning `p`.

## Intuition & why — building from fundamentals

**Where does `∨` come from?** Counting cases. "p or q" covers everything where at least one holds. We make it inclusive because in math we rarely mean "exactly one"; when we do (exclusive or), we write it explicitly as `(p ∨ q) ∧ ¬(p ∧ q)`.

**Where does `→` come from?** We want `p → q` to mean "whenever p holds, q holds." The only way to falsify "whenever p holds, q holds" is to exhibit a p-case where q fails. Hence false only at `T → F`. Everything else is "no counterexample found," hence true. This is why vacuous truth (`F → anything = T`) is not a bug — it is the feature that makes "every element of the empty set has property P" true, which in turn makes empty-set arguments work.

**Where does multiplication/subtraction/symmetry appear?** Logic itself is mostly about truth combination, but its sibling set algebra (next page) uses these heavily: union is like `∨`, intersection like `∧`, complement like `¬`, and set difference `A \ B` is exactly `A ∩ ¬B` — the logic of "and not."

**Why double inclusion for set/proof equality:** To prove two sets (or two truth conditions) are equal, show each is contained in the other: `X ⊆ Y` and `Y ⊆ X`. Each inclusion is an implication `x ∈ X → x ∈ Y`, proved directly. This "two implications" pattern is the set-theory analogue of `p ↔ q ≡ (p → q) ∧ (q → p)`.

## Worked examples

### Example 1 — Showing an equivalence with a truth table

Show that `p ↔ q ≡ (p → q) ∧ (q → p)`.

Build a truth table over p and q:

| p | q | p → q | q → p | (p → q) ∧ (q → p) | p ↔ q |
|---|---|---|---|---|---|
| T | T | T | T | T | T |
| T | F | F | T | F | F |
| F | T | T | F | F | F |
| F | F | T | T | T | T |

The last two columns match in every row, so the two sides are logically equivalent. That is why "if and only if" is naturally defined as "both directions of implication."

### Example 2 — The converse is not equivalent

Statement: "If x > 2, then x² > 4." (For real x.)

This is true: any number bigger than 2 has a square bigger than 4.

Converse: "If x² > 4, then x > 2." Counterexample: x = −3. Then x² = 9 > 4, but x = −3 is not greater than 2. So the converse is **false**. The original being true does not make the converse true.

Inverse: "If x ≤ 2, then x² ≤ 4." Also false (x = −3: x ≤ 2 is true, but x² = 9 ≰ 4). Notice the inverse and converse share the same truth value here — they are equivalent to each other.

Contrapositive: "If x² ≤ 4, then x ≤ 2." This is true and equivalent to the original: −2 ≤ x ≤ 2 implies x ≤ 2... wait, more carefully: x² ≤ 4 means −2 ≤ x ≤ 2, which does imply x ≤ 2. True. ✓

### Example 3 — Negating a quantified statement

Statement: "Every student in the class passed the exam."

Formal: `∀x P(x)` where P(x) = "student x passed."

Incorrect negation: "Every student failed" (`∀x ¬P(x)`). That is far stronger than needed.

Correct negation (flip `∀` to `∃` and negate inside): "Some student did not pass" — `∃x ¬P(x)`. One counterexample is enough to destroy "every."

Statement: "There exists a largest prime number."

Formal: `∃x P(x)`.

Correct negation: "For every prime x, there is a larger prime" — `∀x ¬P(x)` (no prime is largest). This is Euclid's idea that primes go on forever.

### Example 4 — Quantifier order matters (counterexample)

Domain: `ℕ`. Predicate `P(x, y) ≡ x < y`.

Premise: `∀x ∃y (x < y)`. True — for any x choose y = x + 1.
Conclusion: `∃y ∀x (x < y)`. False — no single y exceeds all naturals.

Since the premise is true and the conclusion is false in this model, `∀x ∃y P → ∃y ∀x P` is **invalid**. The order of `∀` and `∃` changes the meaning: the first lets y depend on x; the second demands one y for all x.

By contrast, `∃y ∀x P → ∀x ∃y P` is valid: if one fixed y₀ satisfies P(x, y₀) for every x, then for each x you may simply pick y = y₀.

### Example 5 — Contrapositive proof

Claim: If n² is even, then n is even (n an integer).

Directly, "n² even → n even" is awkward. Use the contrapositive: "If n is odd, then n² is odd."

Assume n is odd. Then n = 2k + 1 for some integer k. So
$$n^2 = (2k+1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,$$
which is 2 times an integer plus 1, hence odd. Therefore n² is odd.

We proved the contrapositive, so the original claim follows: **if n² is even then n is even.**

### Example 6 — Direct proof in number theory (flavor of later topics)

Claim: If a | b and b | c, then a | c (integers, a ≠ 0).

a | b means b = a·k for some integer k. b | c means c = b·m for some integer m. Substitute: c = (a·k)·m = a·(km), and km is an integer, so a | c. ✓

This is a direct proof: assume the premises, apply definitions, derive the conclusion.

## Connections — how logic links to other topics

- **Sets:** Membership `x ∈ A` is a proposition. Set-builder notation `{x : P(x)}` collects exactly those x for which proposition P(x) holds. Proving two sets equal (`A = B`) means proving `x ∈ A ↔ x ∈ B`, i.e. both directions of an implication — the double-inclusion pattern. Set operations mirror connectives: ∪ ↔ `∨`, ∩ ↔ `∧`, complement ↔ `¬`, difference ↔ `∧ ¬`.
- **Functions:** Injective means `∀x₁∀x₂ (f(x₁)=f(x₂) → x₁=x₂)`; surjective means `∀y ∃x f(x)=y`. Both are statements you must prove with quantifier logic.
- **Number theory:** Divisibility `a | b` and Euclid's lemma (`p | ab → p | a or p | b`) are implications whose proofs use logical structure.
- **Congruences:** `a ≡ b (mod m)` is defined via `m | (a − b)` — again an implication between statements.
- **Induction:** An induction proof is itself a logical argument: base case plus `P(n) → P(n+1)` for all n yields `∀n P(n)`.
- **Counting:** Bijection proofs and inclusion–exclusion rely on reasoning about elements satisfying properties — logic underpins the counting arguments.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Reading `p → q` as "p and q" or "p causes q" | Everyday "if" suggests causation | Remember: `p → q ≡ ¬p ∨ q`. It is false only at `T → F`. |
| Treating the converse `q → p` as equivalent | It sounds similar | Only the contrapositive `¬q → ¬p` is equivalent. Test converse with an example. |
| Treating "or" as exclusive | Everyday "tea or coffee" often means one | In math, `∨` is inclusive unless "but not both" is stated. |
| Negating "all" as "all … not" | Feels symmetric | `¬∀x P(x) ≡ ∃x ¬P(x)`. One counterexample kills "all." |
| Confusing `∀x ∃y` with `∃y ∀x` | Both look like "for all, there exists" | First: y may depend on x. Second: one y for every x. They differ. |
| Forgetting the domain | Quantifiers range over a set | Always state the domain (ℕ, ℝ, students, …). Truth can change with domain. |
| Vacuous truth confusion | `F → T` being true feels wrong | No counterexample exists when the premise never happens, so the implication holds. |
| Assuming `¬(p → q)` is `¬p → ¬q` | Pattern-matching to implication | `¬(p → q) ≡ p ∧ ¬q` — the premise true AND conclusion false. |

## Core vs extension

**Core (examined):** propositions; connectives and truth tables; inclusive or; implication and its truth table; `p → q ≡ ¬p ∨ q`; converse/inverse/contrapositive (only contrapositive equivalent); logical equivalence and key laws; De Morgan; quantifiers `∀`, `∃` with a stated domain; quantifier order (`∀x∃y` vs `∃y∀x`); negation of quantified statements; validity, tautology, contradiction, counterexample; direct, contrapositive, and contradiction proofs.

**Extension (useful, not core):** full natural deduction systems; soundness and completeness theorems; predicate logic with equality; tableaux in depth; modal logic; proof assistants/formal verification.

## Links

- Formula explorer: `../formula-explorer/logic.md`
- Topic guide: `../../content/topics/logic-and-proofs.md`
- Exams: logic-and-proofs questions in e16 (q1–q14).
