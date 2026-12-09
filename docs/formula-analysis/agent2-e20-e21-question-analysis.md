# Formula & Procedure Analysis — Exams E20 and E21 (01017 Discrete Mathematics)

**Source:** `content/exams/e20.json` (51 questions) and `content/exams/e21.json` (50 questions) — 101 questions total.
**Workthroughs:** `content/workthroughs/e20-qN.md` / `e21-qN.md`; published at `pages/workthrough-e20-qN.html` / `pages/workthrough-e21-qN.html`.
**Topic guides:** `pages/topic-<slug>.html`.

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

Questions are grouped by topic. Within each topic, E20 questions come first, then E21 questions. Where several questions share an identical underlying formula/procedure (e.g. all the tableau rule-checks), the first entry gives the full procedure and later entries note the specific variation.

---

## Topic index

| Topic | E20 questions | E21 questions | Total |
|---|---|---|---:|
| logic-and-proofs (tableau rule-checks) | q1–q14 | q17–q25 | 23 |
| logic-and-proofs (formalization T/F) | q15–q20, q27 | q1–q6, q8–q10 | 13 |
| sets (proof ordering) | q21–q26 | q11–q16 | 12 |
| counting | q28–q29 | q29–q30 | 4 |
| number-theory (f(n)=2^v2(n)) | q30–q35 | — | 6 |
| number-theory (extended Euclid table) | q36–q39 | — | 4 |
| congruences (system + modular inverse) | q40–q46 | q39–q41, q45–q48 | 11 |
| polynomials (Euclid gcd) | q47–q51 | q49–q50 | 7 |
| induction-and-recursion (proof fragments) | — | q34–q38 | 5 |
| sets (cardinality D) | — | q26–q28 | 3 |
| number-theory (Omega) | — | q31–q33 | 3 |
| number-theory (divisibility T/F) | — | q42–q44 | 3 |
| **Total** | **51** | **50** | **101** |

---

## Master reference: the recurring formulas

These are the formulas that appear across many questions. Individual entries reference them by short name.

**M1. Implication rewrite.** `p → q ≡ ¬p ∨ q`. Condition: none (propositional equivalence).
**M2. Negation of implication.** `¬(p → q) ≡ p ∧ ¬q`.
**M3. Biconditional.** `p ↔ q ≡ (p → q) ∧ (q → p)`.
**M4. De Morgan.** `¬(p ∧ q) ≡ ¬p ∨ ¬q`; `¬(p ∨ q) ≡ ¬p ∧ ¬q`.
**M5. Quantifier negation.** `¬∀x P(x) ≡ ∃x ¬P(x)`; `¬∃x P(x) ≡ ∀x ¬P(x)`.
**M6. "All P are Q".** `∀x (P(x) → Q(x)) ≡ ¬∃x (P(x) ∧ ¬Q(x))`.
**M7. Logical consequence.** `B` is a consequence of `A₁ ∧ A₂` iff `A₁ ∧ A₂ → B` is valid (true in every model).
**M8. Tableau closure.** A branch closes (⊗) when it contains `φ : ⊤` and `φ : ⊥` for the same formula φ; a proof succeeds when all branches close.
**M9. Product rule.** If independent choices have `n₁, n₂, …, nₘ` options, total = `n₁·n₂·…·nₘ`.
**M10. k-permutation.** `P(n,k) = n!/(n−k)!` — ordered selection of k distinct items from n (no repetition).
**M11. Combination.** `C(n,k) = n!/(k!(n−k)!)` — unordered selection of k distinct items from n (no repetition).
**M12. Inclusion–exclusion (2 sets).** `|A ∪ B| = |A| + |B| − |A ∩ B|`.
**M13. Restricted onto-count (E20 q28).** Fill a row of length 4 with {1,2,3,4}, no repeat in a row: `4!` per row; 4 independent rows → `(4!)⁴`.
**M14. f(n)=2^v2(n) (E20 q30–q35).** For `n≥1`, write `n = 2^v2(n)·m` with m odd; then `f(n) = 2^v2(n)` = largest power of 2 dividing n.
**M15. Euclid step.** `a = bq + r`, `0 ≤ r < b`; `gcd(a,b) = gcd(b,r)`; repeat until `r = 0`; last non-zero remainder is `gcd`.
**M16. Extended Euclid (Bézout).** Track `s_i, t_i` with `r_i = s_i·a + t_i·b`; recurrences `s_i = s_{i−2} − q_i s_{i−1}`, `t_i = t_{i−2} − q_i t_{i−1}`; `gcd = s·a + t·b`.
**M17. Linear congruence.** `a x ≡ b (mod m)` solvable iff `d = gcd(a,m)` divides `b`. If so, reduce to `(a/d)x ≡ (b/d) (mod m/d)`; unique solution mod `m/d`; `d` solutions mod `m`.
**M18. Modular inverse.** `a⁻¹ (mod m)` exists iff `gcd(a,m) = 1`. Found by extended Euclid (`s·a + t·m = 1` → `a⁻¹ ≡ s (mod m)`).
**M19. Polynomial division.** `N = Q·M + R`, `deg R < deg M`; last non-zero remainder = `gcd(N,M)` (up to non-zero scalar); `x − x₀ | P(x) ⇔ P(x₀) = 0`.
**M20. Cardinality of D.** `D = { C : A ⊆ C ⊆ B }` ↔ subsets of `B − A`; `|D| = 2^{|B−A|}`.
**M21. Ω(n).** Total number of prime factors of n counted with multiplicity; completely additive: `Ω(ab) = Ω(a) + Ω(b)`.

---

## Logic & Proofs — Tableau rule-checks (E20 q1–q14; E21 q17–q25)

These questions all show the same signed tableau and ask whether one marked rule/branch-marking is correctly executed. The tableau (E20 q1–q14; E21 q17–q25 uses a different tableau with the same style of checks):

```
1  ∀x ∀y (P(x,y) → Q(y,x)) : ⊤
2  ∃x ∃y (P(x,y) ↔ P(y,x)) : ⊥
3  ∀y   (P(c₀,y) ↔ P(y,c₀)) : ⊥
4  P(c₀,c₁) ↔ P(c₁,c₀)       : ⊥
```

### Master procedure — signed-tableau decomposition rules
For a line `φ : σ` (σ ∈ {⊤, ⊥}):

| Connective | Line signed ⊤ → decomposes to | Line signed ⊥ → decomposes to |
|---|---|---|
| `¬` | `¬φ : ⊤` → `φ : ⊥` | `¬φ : ⊥` → `φ : ⊤` |
| `∧` | `φ ∧ ψ : ⊤` → `φ : ⊤`, `ψ : ⊤` (same branch) | `φ ∧ ψ : ⊥` → branch `φ : ⊥` | branch `ψ : ⊥` |
| `∨` | `φ ∨ ψ : ⊤` → branch `φ : ⊤` | branch `ψ : ⊤` | `φ ∨ ψ : ⊥` → `φ : ⊥`, `ψ : ⊥` (same branch) |
| `→` | `φ → ψ : ⊤` → branch `φ : ⊥` | branch `ψ : ⊤` | `φ → ψ : ⊥` → `φ : ⊤`, `ψ : ⊥` (same branch) |
| `↔` | `φ ↔ ψ : ⊤` → branch `φ:⊤,ψ:⊤` | branch `φ:⊥,ψ:⊥` | `φ ↔ ψ : ⊥` → branch `φ:⊤,ψ:⊥` | branch `φ:⊥,ψ:⊤` |
| `∀` | `∀x φ : ⊤` → `φ[x:=t] : ⊤` for **any** term `t` (reusable) | `∀x φ : ⊥` → counterexample `φ[x:=c] : ⊥` with **fresh** `c` |
| `∃` | `∃x φ : ⊤` → witness `φ[x:=c] : ⊤` with **fresh** `c` | `∃x φ : ⊥` → ≡ `∀x ¬φ : ⊤`; instantiate any term |

**Correctness checks the exam performs:**
1. **Connective match:** the named rule's connective must be the line's main connective.
2. **Sign match:** the rule must be the one that operates on the line's sign (⊤ vs ⊥).
3. **Freshness:** a newly introduced constant for an ∃-witness (⊤) or ∀-counterexample (⊥) must NOT already occur on that branch; a ⊤-signed universal may be instantiated with any term already on the branch.
4. **Closure:** a cross (⊗) is correct iff the branch contains `α : ⊤` and `α : ⊥` for the same formula α (complementary pair). A branch with no complementary pair stays open (open circle correct).

**Simple derivation / why it works:** A signed formula `φ : ⊤` asserts φ is true in the current branch-world; `φ : ⊥` asserts φ is false. Each rule rewrites a compound assertion into simpler assertions whose truth-values are forced by the truth-table of its main connective. For quantifiers, `∀x φ : ⊤` means every instance is true (pick any term), while `∃x φ : ⊤` means at least one instance is true, so we must name a fresh witness we have not committed to before. Closing a branch records a contradiction (something both true and false), which means that branch's assumptions are unsatisfiable.

**How to recognize:** A 4-line signed tableau with letters in circles marking rules/branches; question asks "is rule/marking X correct?" (Ja/Nej).

**Common mistakes/traps:**
- Applying a rule whose connective is not the line's main connective (e.g. ↔F on a ∀-signed line).
- Applying a rule to the wrong sign (e.g. ∀F on a ⊥-signed line).
- Reusing a constant that must be fresh, or demanding freshness where reuse is allowed.
- Closing a branch that has no complementary pair, or leaving open one that does.

---

### e20-q1 — Tableau: ∃F on line 2 (rule A)
**1. Identity.** Exam E20 (Autumn 2020), question 1, id `e20-q1`, topic logic-and-proofs / tableau, difficulty medium.
**2. Paraphrased statement.** In the tableau above, circle A marks an application of the ∃F-rule to line 2 (`∃x ∃y (P(x,y) ↔ P(y,x)) : ⊥`). Decide whether the rule is correctly executed. Answer: **Nej**.
**3. Formula(s) used.** ∃F (existential rule). Per the master procedure, an ∃-rule on a ⊤-signed formula introduces a **fresh** witness constant; on a ⊥-signed formula the applicable rule is ∃O (equivalently ∃T on the negated form `∀x ¬(...)`). Condition: ∃F/∃T requires a ⊤-signed existential and a fresh constant not already on the branch.
**4. Procedure.** (1) Locate line 2: main connective is ∃, sign is ⊥. (2) ∃F may only be applied to a ⊤-signed formula; line 2 is ⊥. (3) The correct treatment of a ⊥-signed existential is ∃O / ∃T on `¬∃x∃y(...) ≡ ∀x∀y ¬(...)`. (4) Therefore the marked ∃F application is not correctly executed.
**5. Case variants & permutations.** Same line signed ⊤: ∃T with fresh constant is valid. Same line signed ⊥: must use negation-normal form first (no direct ∃F). Different connective on the same line: rule must match main connective.
**6. Simple derivation / why it works.** `∃x φ` being false means `φ` is false for every x — you cannot just "pick a witness" and call it false; you must negate the quantifier (¬∃ ≡ ∀¬) before instantiating.
**7. How to recognize:** Circle/letter marking a rule on a specific tableau line; asks Ja/Nej whether the rule application is legal.
**8. Common mistakes/traps:** Applying ∃F to a ⊥-signed existential; failing to negate the quantifier when moving from ⊥ to a usable rule.
**9. Links.** Workthrough: pages/workthrough-e20-q1.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q2 — Tableau: ↔F on line 3 (rule B)
**1. Identity.** E20, q2, id `e20-q2`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle B marks a ↔F-application on line 3 (`∀y (P(c₀,y) ↔ P(y,c₀)) : ⊥`). Decide correctness. Answer: **Nej**.
**3. Formula(s) used.** ↔F (biconditional rule). Operates on a formula whose main connective is ↔. Condition: the line's main connective must be ↔, with the appropriate sign.
**4. Procedure.** (1) Line 3's main connective is ∀ (a universal quantifier), not ↔. (2) ↔F cannot be applied directly to line 3; first decompose the ∀ (or apply the matching quantifier rule). (3) Rule is incorrect.
**5. Case variants & permutations.** Line 4 (`P(c₀,c₁)↔P(c₁,c₀)`) has main connective ↔, so ↔F is valid there (q3). Line 3's main connective is ∀, so ↔F is invalid.
**6. Simple derivation / why it works.** A rule named after a connective only "fires" on that connective. You must decompose connectives in an order that exposes the one the rule targets; you cannot skip the outer ∀ to reach the inner ↔.
**7. How to recognize:** Check the line's main connective against the claimed rule's connective.
**8. Common mistakes/traps:** Matching the rule to a connective nested inside a quantifier rather than the main connective.
**9. Links.** Workthrough: pages/workthrough-e20-q2.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q3 — Tableau: ↔F on line 4 (rule C)
**1. Identity.** E20, q3, id `e20-q3`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle C marks a ↔F-application on line 4 (`P(c₀,c₁) ↔ P(c₁,c₀) : ⊤`). Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** ↔F on a ⊤-signed biconditional: `φ ↔ ψ : ⊤` → branch `φ:⊤,ψ:⊤` | branch `φ:⊥,ψ:⊥`. Condition: main connective is ↔; sign ⊤.
**4. Procedure.** (1) Line 4's main connective is ↔, sign ⊤. (2) ↔F applies and correctly produces the two branches. (3) Rule is correct.
**5. Case variants & permutations.** ⊤-signed ↔ branches into (both true) / (both false); ⊥-signed ↔ branches into (true,false) / (false,true). Same connective, different sign gives different branch contents.
**6. Simple derivation / why it works.** A biconditional is true exactly when both sides agree (both true or both false); those two agreeing possibilities are the two branches.
**7. How to recognize:** Line whose outermost symbol is ↔; rule named ↔F/↔T.
**8. Common mistakes/traps:** Confusing ↔F (sign ⊥) with ↔T (sign ⊤) and producing the wrong branch pair.
**9. Links.** Workthrough: pages/workthrough-e20-q3.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q4 — Tableau: ∀F on line 1 with x=c₀ (rule D)
**1. Identity.** E20, q4, id `e20-q4`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle D marks a ∀F-application on line 1 (`∀x ∀y (P(x,y) → Q(y,x)) : ⊤`) instantiating x=c₀. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** ∀F on a ⊤-signed universal: `∀x φ : ⊤` → `φ[x:=t] : ⊤` for any term t. Condition: sign ⊤; any term (including one already on the branch) may be used.
**4. Procedure.** (1) Line 1 is `∀x ∀y (...) : ⊤`. (2) Instantiate x:=c₀ → `∀y (P(c₀,y) → Q(y,c₀)) : ⊤`, which matches line 9. (3) Correct.
**5. Case variants & permutations.** Instantiating with a fresh vs. already-present constant both valid for ⊤-signed ∀. ⊥-signed ∀ requires a fresh counterexample constant (different rule).
**6. Simple derivation / why it works.** If a statement holds for every x, it holds for x=c₀ in particular. Universal instantiation preserves truth.
**7. How to recognize:** Line `∀x ... : ⊤`; rule ∀F with a chosen term.
**8. Common mistakes/traps:** Applying ∀F to a ⊥-signed universal (q12) or to a line whose main connective is not ∀ (q5).
**9. Links.** Workthrough: pages/workthrough-e20-q4.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q5 — Tableau: ∀F on line 2 (rule E)
**1. Identity.** E20, q5, id `e20-q5`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle E claims ∀F applied to line 2 (`∃x ∃y (P(x,y) ↔ P(y,x)) : ⊥`). Decide correctness. Answer: **Nej**.
**3. Formula(s) used.** ∀F operates on a universal (∀) formula. Condition: line's main connective must be ∀.
**4. Procedure.** (1) Line 2's main connective is ∃, not ∀, and its sign is ⊥. (2) ∀F cannot be applied to line 2. (3) Rule is incorrect.
**5. Case variants & permutations.** Line 1 (`∀x∀y... : ⊤`) is a valid ∀F target; line 2 (`∃... : ⊥`) is not.
**6. Simple derivation / why it works.** The quantifier symbol on the line must match the quantifier in the rule name; ∃ and ∀ are different rules.
**7. How to recognize:** Compare the rule's quantifier (∀ vs ∃) with the line's outermost quantifier.
**8. Common mistakes/traps:** Applying a ∀-rule to an ∃-line (or vice versa).
**9. Links.** Workthrough: pages/workthrough-e20-q5.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q6 — Tableau: ∀F on line 9 with y=c₁ (rule F)
**1. Identity.** E20, q6, id `e20-q6`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle F marks ∀F applied to line 9 (`∀y (P(c₀,y) → Q(y,c₀)) : ⊤`) instantiating y=c₁, obtaining line 11. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** ∀F on a ⊤-signed universal: instantiate with any term t. Condition: sign ⊤; any term allowed.
**4. Procedure.** (1) Line 9 is `∀y (...) : ⊤`. (2) Instantiate y:=c₁ → `P(c₀,c₁) → Q(c₁,c₀) : ⊤`, matching line 11. (3) c₁ already occurs on the branch, which is allowed for ⊤-signed ∀. (4) Correct.
**5. Case variants & permutations.** Instantiating ⊤-signed ∀ with any term (fresh or not) is valid. ⊥-signed ∀ needs a fresh constant.
**6. Simple derivation / why it works.** Universal truth is closed under substitution of any particular term for the bound variable.
**7. How to recognize:** ⊤-signed `∀y ...`; rule ∀F with an instantiated term.
**8. Common mistakes/traps:** Insisting the constant be fresh (only needed for ⊥-signed ∀ / ⊤-signed ∃ witnesses).
**9. Links.** Workthrough: pages/workthrough-e20-q6.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q7 — Tableau: →T on line 11 (rule G)
**1. Identity.** E20, q7, id `e20-q7`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle G marks a →T-application on line 11 (`P(c₀,c₁) → Q(c₁,c₀) : ⊤`), producing lines 12 (`P(c₀,c₁) : ⊥`) and 13 (`Q(c₁,c₀) : ⊤`). Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** →T on ⊤: `φ → ψ : ⊤` → branch `φ : ⊥` | branch `ψ : ⊤`. Condition: main connective →, sign ⊤.
**4. Procedure.** (1) Line 11's main connective is →, sign ⊤. (2) →T splits into `P:⊥` and `Q:⊤`. (3) Matches lines 12, 13. Correct.
**5. Case variants & permutations.** →T (⊤) branches into antecedent-false / consequent-true. →F (⊥) is `φ : ⊤`, `ψ : ⊥` on the same branch.
**6. Simple derivation / why it works.** `φ → ψ` is false only when φ true and ψ false; so if it's true, either φ is false or ψ is true — two cases.
**7. How to recognize:** Line `φ → ψ : ⊤`; rule →T producing two branches.
**8. Common mistakes/traps:** Putting both results on one branch (they must be separate branches); confusing →T with →F.
**9. Links.** Workthrough: pages/workthrough-e20-q7.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q8 — Tableau: cross on line 12 (marking H)
**1. Identity.** E20, q8, id `e20-q8`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle H marks a cross (closed branch) on line 12 (`P(c₀,c₁) : ⊥`). Line 5 on the same branch is `P(c₀,c₁) : ⊤`. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** Tableau closure: a branch closes when it contains `α : ⊤` and `α : ⊥` for the same formula α. Condition: complementary pair on the same branch.
**4. Procedure.** (1) Line 12 is `P(c₀,c₁) : ⊥`; line 5 on the branch is `P(c₀,c₁) : ⊤`. (2) Same formula, opposite signs → contradiction. (3) Cross is correct.
**5. Case variants & permutations.** Any atomic formula α appearing with both signs on a branch closes it. Same sign on both (`α:⊤`,`α:⊤`) does not close.
**6. Simple derivation / why it works.** A branch represents a conjunction of assertions; asserting both α and ¬α makes it unsatisfiable, so the branch is closed (contradictory).
**7. How to recognize:** A circle marking a cross; check for `α:⊤` and `α:⊥` co-occurring on the branch.
**8. Common mistakes/traps:** Crossing a branch with no complementary pair; missing a complementary pair because the formulas look different but are identical.
**9. Links.** Workthrough: pages/workthrough-e20-q8.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q9 — Tableau: cross on line 13 (marking I)
**1. Identity.** E20, q9, id `e20-q9`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle I marks a cross on line 13 (`Q(c₁,c₀) : ⊤`). Line 6 on the same branch is `Q(c₁,c₀) : ⊥`. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** Closure: complementary pair `α : ⊤` and `α : ⊥` on one branch.
**4. Procedure.** (1) Line 13 `Q(c₁,c₀) : ⊤`; line 6 `Q(c₁,c₀) : ⊥` on same branch. (2) Contradiction → cross correct.
**5. Case variants & permutations.** Same as q8 with a different formula (Q instead of P) and different line numbers.
**6. Simple derivation / why it works.** A formula cannot be both true and false in the same branch-world.
**7. How to recognize:** Cross marking; scan the branch for the same formula with both signs.
**8. Common mistakes/traps:** Overlooking the complementary pair on the branch.
**9. Links.** Workthrough: pages/workthrough-e20-q9.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q10 — Tableau: ∀F on line 1 with x=c₁ (rule J)
**1. Identity.** E20, q10, id `e20-q10`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Rule J applies ∀F to line 1 (`∀x ∀y (P(x,y) → Q(y,x)) : ⊤`) instantiating x=c₁, obtaining line 14 `∀y (P(c₁,y) → Q(y,c₁)) : ⊤`. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** ∀F on ⊤-signed universal: instantiate with any term t. Condition: sign ⊤; term c₁ already on the branch is allowed.
**4. Procedure.** (1) Line 1 is `∀x∀y(...) : ⊤`. (2) Instantiate x:=c₁ → `∀y(P(c₁,y)→Q(y,c₁)) : ⊤`, matching line 14. (3) Correct.
**5. Case variants & permutations.** Same as q4 but instantiating x=c₁ instead of x=c₀; both valid.
**6. Simple derivation / why it works.** Universal instantiation works for any term already available on the branch.
**7. How to recognize:** ⊤-signed `∀x ...`; rule ∀F with a term already present on the branch.
**8. Common mistakes/traps:** Requiring freshness (not needed for ⊤-signed ∀).
**9. Links.** Workthrough: pages/workthrough-e20-q10.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q11 — Tableau: →F on line 14 (rule K)
**1. Identity.** E20, q11, id `e20-q11`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle K claims a →F-application on line 14 (`∀y (P(c₁,y) → Q(y,c₁)) : ⊤`). Decide correctness. Answer: **Nej**.
**3. Formula(s) used.** →F operates on a formula whose main connective is →. Condition: main connective →.
**4. Procedure.** (1) Line 14's main connective is ∀, not →. (2) →F cannot be applied directly to line 14. (3) Rule incorrect.
**5. Case variants & permutations.** A ⊤-signed `φ → ψ` is a valid →F target; a ⊤-signed `∀y ...` is not.
**6. Simple derivation / why it works.** The rule name must match the line's outermost connective.
**7. How to recognize:** Compare rule connective with line's main connective.
**8. Common mistakes/traps:** Applying a propositional rule to a line whose main connective is a quantifier.
**9. Links.** Workthrough: pages/workthrough-e20-q11.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q12 — Tableau: ∀F on line 15 (rule L)
**1. Identity.** E20, q12, id `e20-q12`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Rule L claims ∀F applied to line 15 (`∀y Q(c₁,y) : ⊥`). Decide correctness. Answer: **Nej**.
**3. Formula(s) used.** Per the workthrough convention, ∀F decomposes a universal only when signed ⊤. Line 15 is signed ⊥.
**4. Procedure.** (1) Line 15 is `∀y Q(c₁,y) : ⊥`, sign ⊥. (2) ∀F requires ⊤ sign. (3) Rule incorrect.
**5. Case variants & permutations.** ⊤-signed `∀y Q(c₁,y) : ⊤` would be a valid ∀F target; ⊤-signed is required here.
**6. Simple derivation / why it works.** The rule's sign precondition is not met.
**7. How to recognize:** Check both the connective (∀) and the sign (⊤ vs ⊥) of the line.
**8. Common mistakes/traps:** Ignoring the sign; treating ∀F as applicable to any universal regardless of ⊤/⊥.
**9. Links.** Workthrough: pages/workthrough-e20-q12.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q13 — Tableau: open circle on right branch (marking M)
**1. Identity.** E20, q13, id `e20-q13`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Circle M marks the right-hand branch as open. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** Openness: a branch is open if it contains no complementary pair (`α:⊤` and `α:⊥`). Condition: absence of contradiction on the branch.
**4. Procedure.** (1) Inspect the right branch. (2) It contains no complementary pair of signed formulas. (3) Branch remains open → open circle correct.
**5. Case variants & permutations.** Closed branch = complementary pair present; open branch = none.
**6. Simple derivation / why it works.** No contradiction means the branch's assertions are jointly satisfiable, so it stays open.
**7. How to recognize:** Circle marking a branch as open/closed; check for complementary pairs.
**8. Common mistakes/traps:** Declaring a branch open when it actually contains a complementary pair (or vice versa).
**9. Links.** Workthrough: pages/workthrough-e20-q13.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q14 — Tableau: ∀F on line 16 with y=c₂ (rule N)
**1. Identity.** E20, q14, id `e20-q14`, logic-and-proofs / tableau, medium.
**2. Paraphrased statement.** Rule N applies ∀F to line 16 (`∀y Q(y,c₁) : ⊤`) instantiating y=c₂, obtaining line 18 `Q(c₂,c₁) : ⊤`. Decide correctness. Answer: **Ja**.
**3. Formula(s) used.** ∀F on ⊤-signed universal: instantiate with any term t.
**4. Procedure.** (1) Line 16 is `∀y Q(y,c₁) : ⊤`. (2) Instantiate y:=c₂ → `Q(c₂,c₁) : ⊤`, matching line 18. (3) Correct.
**5. Case variants & permutations.** Same rule as q4/q6/q10 with a different term (c₂) and formula (Q).
**6. Simple derivation / why it works.** Universal instantiation: true for all y ⇒ true for y=c₂.
**7. How to recognize:** ⊤-signed `∀y ...`; rule ∀F with instantiated term.
**8. Common mistakes/traps:** None specific; straightforward valid instantiation.
**9. Links.** Workthrough: pages/workthrough-e20-q14.html · Topic guide: pages/topic-logic-and-proofs.html

---

## Logic & Proofs — Formalization true/false (E20 q15–q20, q27; E21 q1–q6, q8–q10)

### Master procedure — formalizing "All who P are Q"
The recurring English sentence is: **"Everyone who follows/enrolled in course N is studying at DTU"**, with
- `P(x)` = "x follows/is enrolled in course N"
- `Q(x)` = "x is studying at DTU"
- domain = all people

**Correct formalization:** `∀x (P(x) → Q(x))`. Read: "for every person x, if x follows the course then x studies at DTU."

**Equivalent forms (all correct):**
- `∀x (¬P(x) ∨ Q(x))` — implication rewrite (M1).
- `¬∃x (P(x) ∧ ¬Q(x))` — quantifier negation: "there is no one who follows the course and does not study at DTU" (M5, M6).
- `∀x ∀y (P(x) → Q(x))` — correct but vacuous in y; y is not free in the scope (M7-style equivalence).

**Procedure for judging a candidate formula:**
1. Identify the quantifier: "everyone/all" → `∀`; "someone/exists" → `∃`.
2. Identify the connective inside: "if ... then ..." → `→`; the antecedent is the course-following condition, the consequent is studying at DTU.
3. Check the variables refer to the **same** person x (P(x) and Q(x), not P(x) and Q(y)).
4. Check the direction: it must be P(x) → Q(x), not Q(x) → P(x) (the converse) and not P(x) ↔ Q(x) (too strong).
5. Check strength: `∀x (P ∧ Q)` claims everybody does both (too strong); `∃x (P → Q)` only requires it for one person (too weak).

**Simple derivation / why it works.** "All P are Q" means there is no counterexample: no person who is P but not Q. `¬∃x (P(x) ∧ ¬Q(x))` says exactly that. By implication rewrite `P → Q ≡ ¬P ∨ Q`, this equals `∀x (P(x) → Q(x))`. The converse `Q → P` would mean "everyone who studies at DTU follows the course," a different claim.

**How to recognize:** English sentence of form "All/every [P] [Q]" with candidate formulas; asks "Korrekt formalisering / Ikke korrekt formalisering" or "Correct formalization / Incorrect formalization."

**Common mistakes/traps:**
- Converse error: `∀x (Q(x) → P(x))`.
- Biconditional: `∀x (P(x) ↔ Q(x))` (adds the unstated reverse direction).
- Conjunction: `∀x (P(x) ∧ Q(x))` (claims everybody does both).
- Wrong quantifier: `∃x (P(x) → Q(x))` (far too weak).
- Wrong connective pairing: `¬∃x (P(x) ∧ Q(x))` (says nobody does both — different).

---

### e20-q15 — Formalization: ∀x(P→Q)
**1. Identity.** E20, q15, id `e20-q15`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Given P(x)="x follows course 01017", Q(x)="x studies at DTU", domain all people. Is `∀x (P(x) → Q(x))` a correct formalization of "Alle som følger kursus 01017 studerer på DTU"? Answer: **Korrekt formalisering**.
**3. Formula(s) used.** `∀x (P(x) → Q(x))` = "all P are Q" (M6). Equivalent: `∀x (¬P(x) ∨ Q(x))` (M1).
**4. Procedure.** (1) Sentence = "for every person, if follows 01017 then studies at DTU." (2) That's `∀x (P(x) → Q(x))`. (3) Matches candidate exactly → correct.
**5. Case variants & permutations.** Correct: `∀x(P→Q)`, `∀x(¬P∨Q)`, `¬∃x(P∧¬Q)`. Incorrect: converse `∀x(Q→P)`, biconditional, conjunction, existential.
**6. Simple derivation / why it works.** "All who P are Q" = no P-is-not-Q = `¬∃x(P∧¬Q)` ≡ `∀x(P→Q)`.
**7. How to recognize:** "Everyone who ... ..." sentence + candidate `∀x(P→Q)`.
**8. Common mistakes/traps:** Seeing `∀x(P→Q)` and doubting; it's the canonical form.
**9. Links.** Workthrough: pages/workthrough-e20-q15.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q16 — Formalization: ∀x(Q→P) (converse)
**1. Identity.** E20, q16, id `e20-q16`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Is `∀x (Q(x) → P(x))` a correct formalization? Answer: **Ikke korrekt formalisering**.
**3. Formula(s) used.** Candidate `∀x (Q(x) → P(x))` = converse of the correct `∀x (P(x) → Q(x))`. Not equivalent.
**4. Procedure.** (1) Correct form is P(x) → Q(x). (2) Candidate swaps antecedent/consequent → "everyone who studies at DTU follows 01017," a different statement. (3) Incorrect.
**5. Case variants & permutations.** Converse vs. original; not equivalent unless P and Q are co-extensive (not given).
**6. Simple derivation / why it works.** `P→Q` and `Q→P` differ when Q true and P false (someone studies at DTU but doesn't follow 01017).
**7. How to recognize:** Candidate with Q in antecedent and P in consequent.
**8. Common mistakes/traps:** Confusing a statement with its converse; only the contrapositive is equivalent.
**9. Links.** Workthrough: pages/workthrough-e20-q16.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q17 — Formalization: ∀x(P↔Q)
**1. Identity.** E20, q17, id `e20-q17`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Is `∀x (P(x) ↔ Q(x))` correct? Answer: **Ikke korrekt formalisering**.
**3. Formula(s) used.** `∀x (P(x) ↔ Q(x))` = `∀x ((P→Q) ∧ (Q→P))`. Adds `∀x(Q→P)` which the sentence does not state (too strong).
**4. Procedure.** (1) Correct is one-directional `P→Q`. (2) Candidate requires both directions. (3) Too strong → incorrect.
**5. Case variants & permutations.** Biconditional asserts equivalence; implication asserts only one direction.
**6. Simple derivation / why it works.** `↔` is stronger than `→`; the sentence only promises course-followers study at DTU, not that all DTU students follow the course.
**7. How to recognize:** Candidate uses `↔` instead of `→`.
**8. Common mistakes/traps:** Treating "all P are Q" as "P iff Q."
**9. Links.** Workthrough: pages/workthrough-e20-q17.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q18 — Formalization: ∀x(P∧Q)
**1. Identity.** E20, q18, id `e20-q18`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Is `∀x (P(x) ∧ Q(x))` correct? Answer: **Ikke korrekt formalisering**.
**3. Formula(s) used.** `∀x (P(x) ∧ Q(x))` = "every person both follows 01017 and studies at DTU." Much stronger than the conditional.
**4. Procedure.** (1) Correct is `P→Q` (conditional). (2) Candidate is a conjunction claiming everybody does both. (3) Incorrect.
**5. Case variants & permutations.** `∀x(P∧Q)` vs `∀x(P→Q)`: conjunction requires both for everyone; implication only requires Q of those with P.
**6. Simple derivation / why it works.** The sentence does not say everyone follows the course; it only constrains those who do.
**7. How to recognize:** Candidate uses `∧` inside the `∀`.
**8. Common mistakes/traps:** Replacing `→` with `∧`.
**9. Links.** Workthrough: pages/workthrough-e20-q18.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q19 — Formalization: ∃x(P→Q)
**1. Identity.** E20, q19, id `e20-q19`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Is `∃x (P(x) → Q(x))` correct? Answer: **Ikke korrekt formalisering**.
**3. Formula(s) used.** `∃x (P(x) → Q(x))` requires the implication for only one person — far too weak for "all."
**4. Procedure.** (1) Correct quantifier is `∀`, not `∃`. (2) Existential only needs one witness. (3) Incorrect.
**5. Case variants & permutations.** `∀` (everyone) vs `∃` (someone): different strength.
**6. Simple derivation / why it works.** "All" means every person, so the universal quantifier is required; one witness doesn't establish a general rule.
**7. How to recognize:** Candidate uses `∃` instead of `∀`.
**8. Common mistakes/traps:** Using existential for a universal statement.
**9. Links.** Workthrough: pages/workthrough-e20-q19.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q20 — Formalization: ¬∃x(P∧¬Q)
**1. Identity.** E20, q20, id `e20-q20`, logic-and-proofs / formalization, medium.
**2. Paraphrased statement.** Is `¬∃x (P(x) ∧ ¬Q(x))` correct? Answer: **Korrekt formalisering**.
**3. Formula(s) used.** `¬∃x (P(x) ∧ ¬Q(x))` ≡ `∀x (P(x) → Q(x))` by quantifier negation (M5) and implication rewrite (M1). Condition: none.
**4. Procedure.** (1) Correct form `∀x(P→Q)`. (2) By equivalence, `¬∃x(P∧¬Q)` ≡ `∀x¬(P∧¬Q)` ≡ `∀x(¬P∨Q)` ≡ `∀x(P→Q)`. (3) Matches → correct.
**5. Case variants & permutations.** The "there is no counterexample" form is logically identical to the universal conditional.
**6. Simple derivation / why it works.** "All P are Q" = no one is P-and-not-Q = `¬∃x(P∧¬Q)`.
**7. How to recognize:** Negated existential with `P ∧ ¬Q` inside.
**8. Common mistakes/traps:** Not recognizing the equivalence; thinking a negated existential is a different claim.
**9. Links.** Workthrough: pages/workthrough-e20-q20.html · Topic guide: pages/topic-logic-and-proofs.html

### e20-q27 — Formalization: translation of ∀y(Q→K) → ∀y(P→K)
**1. Identity.** E20, q27, id `e20-q27`, logic-and-proofs / formalization (translation), medium.
**2. Paraphrased statement.** Given dom = all people, P⁽ᶠ⁾ = follows 01017, Q⁽ᶠ⁾ = DTU student, K⁽ᶠ⁾ = x knows y. Translate `∀y (Q(y) → K(x,y)) → ∀y (P(y) → K(x,y))`. Answer: **"Enhver som kender alle studerende på DTU, kender alle som følger kursus 01017"** ("Anyone who knows all DTU students knows everyone following course 01017").
**3. Formula(s) used.** `∀y (Q(y) → K(x,y))` = "x knows every DTU student"; `∀y (P(y) → K(x,y))` = "x knows everyone following 01017"; outer `→` = "if ... then ...". No quantifier negation needed; direct reading.
**4. Procedure.** (1) Left antecedent: `∀y(Q(y)→K(x,y))` = x knows all DTU students. (2) Right consequent: `∀y(P(y)→K(x,y))` = x knows all course-01017 students. (3) Whole: if left then right.
**5. Case variants & permutations.** Same formula read under a different interpretation swaps P and Q roles; direction of outer `→` matters (antecedent ⇒ consequent).
**6. Simple derivation / why it works.** Read each quantified piece as "every y satisfying condition has property K with x," then join with "if ... then."
**7. How to recognize:** A formula with two universal conditionals joined by `→`; asks which Danish sentence it translates to.
**8. Common mistakes/traps:** Reversing the antecedent/consequent of the outer implication; misassigning P and Q.
**9. Links.** Workthrough: pages/workthrough-e20-q27.html · Topic guide: pages/topic-logic-and-proofs.html

---

## Sets — Proof ordering (E20 q21–q26; E21 q11–q16)

### Master procedure — proving a subset inclusion `LHS ⊆ RHS`
A linguistic proof of `X ⊆ Y` has six standard sentences in this order:

1. **Fix an arbitrary element.** "Let `x ∈ X` be chosen arbitrarily."
2. **Unfold LHS definitions.** From `x ∈ X`, unfold `∩`, `−`, etc. to get the constituent membership facts (e.g. `x ∈ A` and `x ∈ B − C`).
3. **Unfold further definitions.** From set difference etc. derive `x ∈ A`, `x ∈ B`, `x ∉ C`.
4. **Re-assemble toward RHS.** Show `x ∈ A ∩ B` and `x ∉ A ∩ C` (for the E20 statement).
5. **State RHS membership.** Conclude `x ∈ (A ∩ B) − (A ∩ C)` by definition of set difference.
6. **Generalize.** Since `x` was arbitrary, every element of LHS is in RHS, so `LHS ⊆ RHS`.

**Key definitions (M-style):**
- `x ∈ A ∩ B ⇔ x ∈ A ∧ x ∈ B`
- `x ∈ A − B ⇔ x ∈ A ∧ x ∉ B`
- `X ⊆ Y ⇔ ∀x (x ∈ X → x ∈ Y)`

**Simple derivation / why it works.** To show every LHS element is an RHS element, take an arbitrary LHS element and chain the definitions until it matches the RHS definition. Arbitrariness makes the conclusion universal.

**How to recognize:** Six sentences to order; statement of form `A ∩ (B − C) ⊆ (A ∩ B) − (A ∩ C)` or `(B − A) ∩ C ⊆ B ∩ (C − A)`; asks "which number in the order?" for each sentence.

**Common mistakes/traps:**
- Reordering so a conclusion appears before its premise.
- Confusing `x ∉ C` with `x ∉ A ∩ C`.
- Forgetting the final arbitrary-element generalization step.
- Placing the "let x be arbitrary" step anywhere but first.

---

### e20-q21 — Sets: sentence 1 (start of proof)
**1. Identity.** E20, q21, id `e20-q21`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Order the proof of `A ∩ (B − C) ⊆ (A ∩ B) − (A ∩ C)`. Sentence: "Lad `x ∈ A ∩ (B − C)` være valgt vilkårligt." (Let x ∈ LHS be chosen arbitrarily.) Which number? Answer: **1**.
**3. Formula(s) used.** Subset proof opening: fix arbitrary `x ∈ LHS`. Definition of subset `X ⊆ Y ≡ ∀x (x∈X → x∈Y)`.
**4. Procedure.** (1) Every subset-inclusion proof begins by fixing an arbitrary element of the left side. (2) This sentence does exactly that. (3) It is sentence 1.
**5. Case variants & permutations.** Same six-sentence skeleton reused for q21–q26 (E20) and q11–q16 (E21) with different statements.
**6. Simple derivation / why it works.** To prove a universal conditional "if x∈LHS then x∈RHS," assume an arbitrary LHS element and derive RHS membership; the first step is fixing that arbitrary element.
**7. How to recognize:** Sentence beginning "Let x ∈ [LHS] be chosen arbitrarily" → always sentence 1.
**8. Common mistakes/traps:** Putting a derived fact before the arbitrary-element assumption.
**9. Links.** Workthrough: pages/workthrough-e20-q21.html · Topic guide: pages/topic-sets.html

### e20-q22 — Sets: sentence 2
**1. Identity.** E20, q22, id `e20-q22`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Sentence: "Da gælder `x ∈ A` og `x ∈ B − C`." Which number? Answer: **2**.
**3. Formula(s) used.** Unfold `x ∈ A ∩ (B − C)` → `x ∈ A ∧ x ∈ B − C` (definition of ∩).
**4. Procedure.** (1) From sentence 1's assumption, unfold intersection: `x ∈ A` and `x ∈ B − C`. (2) This directly follows → sentence 2.
**5. Case variants & permutations.** Same unfold step; appears right after sentence 1.
**6. Simple derivation / why it works.** Intersection membership means both conjuncts hold.
**7. How to recognize:** Sentence giving `x ∈ A` and `x ∈ B − C` (conjuncts of LHS) → sentence 2.
**8. Common mistakes/traps:** Skipping straight to `x ∈ A`, `x ∈ B`, `x ∉ C` without the intermediate ∩ unfold.
**9. Links.** Workthrough: pages/workthrough-e20-q22.html · Topic guide: pages/topic-sets.html

### e20-q23 — Sets: sentence 3
**1. Identity.** E20, q23, id `e20-q23`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Sentence: "Så fås `x ∈ A`, `x ∈ B` og `x ∉ C`." Which number? Answer: **3**.
**3. Formula(s) used.** From `x ∈ B − C` → `x ∈ B` and `x ∉ C` (definition of set difference). Combined with `x ∈ A`.
**4. Procedure.** (1) Unfold `x ∈ B − C` into `x ∈ B` and `x ∉ C`. (2) Together with `x ∈ A` gives all three facts. (3) Sentence 3.
**5. Case variants & permutations.** Set-difference unfold step.
**6. Simple derivation / why it works.** `x ∈ B − C` means x is in B and not in C, by definition.
**7. How to recognize:** Sentence listing `x ∈ A`, `x ∈ B`, `x ∉ C` → sentence 3.
**8. Common mistakes/traps:** Ordering this before sentence 2 (need `x ∈ A` first, which comes from sentence 2).
**9. Links.** Workthrough: pages/workthrough-e20-q23.html · Topic guide: pages/topic-sets.html

### e20-q24 — Sets: sentence 4
**1. Identity.** E20, q24, id `e20-q24`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Sentence: "Så gælder `x ∈ A ∩ B` og `x ∉ A ∩ C`." Which number? Answer: **4**.
**3. Formula(s) used.** `x ∈ A ∧ x ∈ B` → `x ∈ A ∩ B` (∩). `x ∈ A` and `x ∉ C` → `x ∉ A ∩ C` (if x were in A∩C then x∈C, contradiction).
**4. Procedure.** (1) From `x ∈ A` and `x ∈ B`, get `x ∈ A ∩ B`. (2) Since `x ∉ C` and `x ∈ A`, `x ∉ A ∩ C` (else x ∈ C). (3) Sentence 4.
**5. Case variants & permutations.** Re-assembly toward RHS: form `A ∩ B` and negate `A ∩ C`.
**6. Simple derivation / why it works.** Build the two pieces of the RHS set-difference definition: membership in `A ∩ B`, non-membership in `A ∩ C`.
**7. How to recognize:** Sentence stating `x ∈ A ∩ B` and `x ∉ A ∩ C` → sentence 4.
**8. Common mistakes/traps:** Claiming `x ∉ A ∩ C` without using `x ∉ C`.
**9. Links.** Workthrough: pages/workthrough-e20-q24.html · Topic guide: pages/topic-sets.html

### e20-q25 — Sets: sentence 5
**1. Identity.** E20, q25, id `e20-q25`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Sentence: "Det betyder at `x ∈ (A ∩ B) − (A ∩ C)`." Which number? Answer: **5**.
**3. Formula(s) used.** Definition of set difference: `x ∈ X − Y ⇔ x ∈ X ∧ x ∉ Y`, with X=`A∩B`, Y=`A∩C`.
**4. Procedure.** (1) Having `x ∈ A ∩ B` and `x ∉ A ∩ C`, this is exactly `x ∈ (A ∩ B) − (A ∩ C)`. (2) Sentence 5.
**5. Case variants & permutations.** Final RHS membership statement.
**6. Simple derivation / why it works.** Matches the RHS definition of set difference directly.
**7. How to recognize:** Sentence concluding `x ∈ (A ∩ B) − (A ∩ C)` → sentence 5.
**8. Common mistakes/traps:** Ordering after sentence 6 (the generalization must come last).
**9. Links.** Workthrough: pages/workthrough-e20-q25.html · Topic guide: pages/topic-sets.html

### e20-q26 — Sets: sentence 6 (conclusion)
**1. Identity.** E20, q26, id `e20-q26`, sets / proof-ordering, medium.
**2. Paraphrased statement.** Sentence: "Da `x ∈ A ∩ (B − C)` var valgt vilkårligt, viser dette at mængden på venstresiden er en delmængde af mængden på højre." Which number? Answer: **6**.
**3. Formula(s) used.** Arbitrariness → universal: `∀x (x ∈ LHS → x ∈ RHS)`, i.e. `LHS ⊆ RHS`.
**4. Procedure.** (1) Since x was arbitrary, the derivation applies to all LHS elements. (2) Conclude subset inclusion. (3) Sentence 6 (last).
**5. Case variants & permutations.** Always the final sentence of a subset proof.
**6. Simple derivation / why it works.** Proving an arbitrary element has a property proves the property for all elements (universal generalization).
**7. How to recognize:** Sentence beginning "Since x was chosen arbitrarily ... this shows ... subset" → sentence 6 (last).
**8. Common mistakes/traps:** Placing the generalization before deriving RHS membership.
**9. Links.** Workthrough: pages/workthrough-e20-q26.html · Topic guide: pages/topic-sets.html
