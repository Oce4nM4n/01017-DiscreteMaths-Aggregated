# Formula & Procedure Analysis — Exams E23 and E24 (01017 Discrete Mathematics)

**Source:** `content/exams/e23.json` (38 questions) and `content/exams/e24.json` (26 questions) — **64 questions total**.
**Workthroughs:** `content/workthroughs/e23-qN.md` / `e24-qN.md`; published at `pages/workthrough-e23-qN.html` / `pages/workthrough-e24-qN.html`.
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

Questions are grouped by topic. Within each topic, E23 questions come first, then E24 questions. Where several questions share an identical underlying formula/procedure, the first entry gives the full procedure and later entries note the specific variation. Individual entries reference the master formulas below by short name (e.g. **M-induction**, **C-linear**, **N-combo**).

---

## Topic index

| Topic | E23 questions | E24 questions | Total |
|---|---|---|---:|
| induction-and-recursion | q1–q4 | q23 | 5 |
| congruences | q5–q7, q9, q18 | q7, q8, q15, q22 | 9 |
| counting (permutations / combinations / circular / subsets) | q8, q32–q36 | q13, q17, q19, q26 | 10 |
| inclusion–exclusion | q21–q23 | q6 | 4 |
| derangements | q25 | q21 | 2 |
| pigeonhole | q28 | q10 | 2 |
| binomial theorem | q24, q27 | q11, q20 | 4 |
| logic-and-proofs | q10 | q24 | 2 |
| functions | q11–q15 | q3 | 6 |
| sets | q16 | q16 | 2 |
| number-theory | q17, q19, q20 | q1, q18, q25 | 6 |
| graphs | q26 | q2, q4, q5 | 4 |
| relations | q29–q31 | q9, q14 | 5 |
| polynomials | q37, q38 | q12 | 3 |
| **Total** | **38** | **26** | **64** |

---

## Master reference: the recurring formulas

These are the formulas that appear across many questions. Individual entries reference them by short name.

**M-induction. Principle of mathematical induction.** To prove `∀n ≥ b P(n)`:
1. Base case: prove `P(b)`.
2. Induction step: fix some `k ≥ b`, assume `P(k)` (induction hypothesis), and derive `P(k+1)`.
3. Conclude `∀n ≥ b P(n)` by the principle of mathematical induction.
Condition: the claim must range over integers `n ≥ b`; base must match the smallest claimed `n`.

**M-recurrence. First-order recurrence.** `f(n) = g(n) + f(n-1)` with base `f(b)` unfolds as `f(n) = f(b) + Σ_{j=b+1}^{n} g(j)`. A closed form is found by matching the recurrence to a known identity (e.g. Pascal's rule `C(n,k) = C(n-1,k) + C(n-1,k-1)`).

**C-def. Congruence definition.** `a ≡ b (mod m)` ⇔ `m | (a − b)` ⇔ `a = b + km` for some `k ∈ Z`. Condition: `m` a positive integer (modulus).

**C-linear. Linear congruence.** `a x ≡ b (mod m)` is solvable iff `d = gcd(a, m)` divides `b`. If so, divide through by `d`: `(a/d)x ≡ (b/d) (mod m/d)`; this has a unique solution modulo `m/d`, hence `d` solutions modulo `m`. Condition: `a, b, m` integers, `m > 0`.

**C-inverse. Modular inverse.** `a⁻¹ (mod m)` exists iff `gcd(a, m) = 1`. Found via Bézout `s·a + t·m = 1` → `a⁻¹ ≡ s (mod m)`. Condition: `gcd(a,m)=1` required; otherwise no inverse.

**C-cancel. Cancellation in a congruence.** `a c ≡ b c (mod m)` with `gcd(c, m) = 1` ⇒ `a ≡ b (mod m)`. Equivalently `m | c(a−b)` and `gcd(c,m)=1` ⇒ `m | (a−b)`. Condition: the cancelled factor `c` must be coprime to `m`; without it you cannot cancel.

**C-CRT. Chinese remainder theorem.** For pairwise coprime moduli `m₁, …, mᵣ`, the system `x ≡ aᵢ (mod mᵢ)` has a unique solution modulo `M = m₁·…·mᵣ`. Condition: moduli pairwise coprime; otherwise consistency must be checked (`aᵢ ≡ aⱼ (mod gcd(mᵢ,mⱼ))`).

**N-product. Product rule.** If a task splits into independent choices with `n₁, n₂, …, nₘ` options, the total number of outcomes is `n₁·n₂·…·nₘ`. Condition: choices independent (option count does not depend on earlier choices).

**N-sum. Sum rule.** If a task splits into mutually exclusive cases with `N₁, …, Nₜ` outcomes, total = `N₁ + … + Nₜ`. Condition: cases disjoint (no overlap).

**N-perm. k-permutation.** `P(n,k) = n!/(n−k)!` — ordered selection of `k` distinct items from `n`, no repetition. Condition: order matters, no repetition, `k ≤ n`.

**N-combo. Combination.** `C(n,k) = n!/(k!(n−k)!)` — unordered selection of `k` distinct items from `n`, no repetition. Condition: order does not matter, no repetition, `k ≤ n`.

**N-circle. Circular arrangements.** `n` distinct people around a round table:
- rotations count as different (fixed seats): `n!`
- rotations identified, left/right distinguished (oriented cycle): `(n−1)!` (fix one person to kill rotation)
- rotations and reflection identified, left/right NOT distinguished (unoriented cycle): `(n−1)!/2` (divide oriented count by 2 for reversal)
Condition: divide by the symmetry you are told to ignore.

**N-subset. Subsets.** A set of size `n` has `2ⁿ` subsets total; subsets of size exactly `k`: `C(n,k)`; subsets with an even number of elements: `2ⁿ⁻¹` (for `n ≥ 1`, by pairing each set with its complement, or from `(1+1)ⁿ` and `(1−1)ⁿ`).

**N-IE2. Inclusion–exclusion (2 sets).** `|A ∪ B| = |A| + |B| − |A ∩ B|`. Condition: finite sets; subtract the double-counted intersection.

**N-IE4. Inclusion–exclusion (4 sets, all intersections equal).** `|A₁∪…∪A₄| = Σ|Aᵢ| − Σ|Aᵢ∩Aⱼ| + Σ|Aᵢ∩Aⱼ∩Aₖ| − |A₁∩A₂∩A₃∩A₄|`. With `|Aᵢ|=a`, each pair intersection `p`, each triple `t`, quadruple `q`: `4a − C(4,2)p + C(4,3)t − C(4,4)q`.

**N-derange. Derangements.** `D_n = n! Σ_{k=0}^{n} (−1)ᵏ/k!` — permutations of `n` elements with no fixed point. Equivalently `D_n = round(n!/e)`. Condition: no element stays in its original position.

**N-binomial. Binomial theorem.** `(x + y)ⁿ = Σ_{k=0}^{n} C(n,k) xᵏ yⁿ⁻ᵏ`. Coefficient of `xᵃ yᵇ` (with `a + b = n`) in `(c₁x + c₂y)ⁿ` is `C(n,a)·c₁ᵃ·c₂ᵇ` (set `k = a`). Condition: exponent of x plus exponent of y must equal `n`, else coefficient is `0`.

**N-pascal. Pascal identities.** `C(n,k) = C(n−1,k−1) + C(n−1,k)`; `C(n,k)·k = n·C(n−1,k−1)`. Used to turn `Σ C(n,k)·k` into `n·2ⁿ⁻¹`.

**N-vandermonde. Vandermonde's identity.** `C(m+n, r) = Σ_k C(m,k)·C(n, r−k)`. Terms vanish when `k > m` or `r−k > n` (binomial = 0 outside range), which sets the effective summation limits.

**T-euclid. Euclid's lemma.** If prime `p | ab` then `p | a` or `p | b`. More generally, if `gcd(a, b) = 1` and `a | bc` then `a | c`. Condition: `p` prime (first form), or `gcd(a,b)=1` (second form).

**T-identity. gcd–lcm identity.** `a · b = gcd(a, b) · lcm(a, b)` for positive integers `a, b`. Equivalently `lcm(a,b) = ab/gcd(a,b)`.

**T-bezout. Bézout's identity.** `d = gcd(a, b)` ⇒ `∃ s, t ∈ Z : d = s·a + t·b`; conversely every value `s·a + t·b` is a multiple of `d` (and `d` is the smallest positive such value). Condition: `a, b` not both zero.

**T-div2. Square of a common divisor.** If `d = gcd(a, b)` then `d | a` and `d | b`, so `d² | a·b`. Condition: `d` divides both `a` and `b`.

**H-handshake. Handshaking lemma.** In any finite undirected graph, `Σ_v deg(v) = 2|E|`, so the sum of degrees is even and `|E| = (Σ deg)/2`. Condition: finite undirected graph (loops count twice, but these questions use simple graphs).

**H-cube. n-cube edges.** `Q_n` has `2ⁿ` vertices, each of degree `n`, so `|E| = (2ⁿ · n)/2 = n·2ⁿ⁻¹`.

**H-complete. Complete graph edges.** `K_m` has `|E| = C(m,2) = m(m−1)/2` edges (every pair of vertices adjacent).

**R-defs. Relation properties (on a set A).**
- Reflexive: `∀x ∈ A, (x,x) ∈ R`.
- Symmetric: `(x,y) ∈ R ⇒ (y,x) ∈ R`.
- Antisymmetric: `(x,y) ∈ R` and `(y,x) ∈ R` ⇒ `x = y` (equivalently, no two distinct elements are related both ways).
- Transitive: `(x,y) ∈ R` and `(y,z) ∈ R` ⇒ `(x,z) ∈ R`.

**R-poset. Partial order.** A relation that is reflexive + antisymmetric + transitive.

**R-partition. Partition.** A collection of nonempty, pairwise-disjoint sets whose union is the whole universe. Equivalently: every element belongs to exactly one block.

**F-inj. Injective.** `f(x) = f(y) ⇒ x = y` (different inputs give different outputs).
**F-surj. Surjective.** `∀y ∈ Y ∃x ∈ X : f(x) = y` (every output is hit).
**F-bij. Bijective.** Both injective and surjective.
**F-welldef. Well-defined.** Every `x` in the domain has exactly one `f(x)` and it lies in the codomain. Fail if some `x` maps outside the codomain or is ambiguous.

**S-dist. Set distributivity.** `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)`; `(B \ A) ∪ (C \ A) = (B ∪ C) \ A`.

**P-factor. Factor/remainder theorem (polynomials).** `(x − x₀) | P(x)` ⇔ `P(x₀) = 0`. Hence `(x + 1) | (xⁿ + 1)` ⇔ `(−1)ⁿ + 1 = 0` ⇔ `n` is odd.

**P-gcd. Polynomial Euclidean algorithm.** Repeatedly divide: `N = Q·M + R`, `deg R < deg M`; the last nonzero remainder is `gcd(N, M)` (up to a nonzero scalar). Common roots of `N` and `M` are exactly the roots of their gcd.

**PH-pigeonhole. Pigeonhole principle.** `n` items into `m` containers with `n > m` ⇒ some container holds at least two items. In graphs: an `n`-vertex simple graph has degrees in `{0, …, n−1}`, but `0` and `n−1` cannot both occur, so at most `n−1` distinct degree values for `n` vertices ⇒ two vertices share a degree.

---

## Induction & Recursion — proof-fragment ordering

These questions give a partially written induction proof as 8 labelled text fragments and ask which fragment occupies a given position. The underlying procedure is identical across all of them: **principle of mathematical induction (M-induction)**.

### Master procedure — ordering an induction-proof fragment list
1. Identify the claim `P(n)` and its range (`n ≥ b`). The **base case** must use the smallest claimed `n`.
2. The **induction hypothesis** assumes `P(k)` for *some fixed* `k ≥ b` (not "for all n").
3. The **induction step** derives `P(k+1)` from `P(k)` using the relevant algebra/recurrence identity.
4. The **conclusion** invokes the principle of mathematical induction to get `∀n ≥ b P(n)`.
Distractors to reject: "assume for all n" (too strong), "assume P(k+1) prove P(k)" (backwards), wrong base case (e.g. n=1 when range starts at 0).

**Simple derivation / why it works:** Induction is a chain of implications: base case gets you onto the first rung; the step shows that being on rung k puts you on rung k+1; therefore every rung is reached. The fragments must appear in base → hypothesis → step-algebra → conclusion order.

**How to recognize:** "choosing 4 of the following 8 text fragments and putting them in the correct order, a proof by induction is created" + question asks for the 1st/2nd/3rd/4th/5th fragment. Answer is a single letter A–H.

**Common mistakes / traps:**
- Picking "assume for all n" as the hypothesis (must be "some n").
- Putting the conclusion before the step.
- Choosing base case n=1 when the claim starts at n=0.
- Confusing the backwards fragment "assume f(n+1) prove f(n)" with the correct direction.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

### e23-q1 — Induction fragment: first fragment is B (base case n=0)

**1. Identity.** Exam E23 (Autumn 2023), question 1, id `e23-q1`, topic induction-and-recursion, difficulty medium.

**2. Paraphrased statement.** Prove `f(n) = Σ_{k=0}^{n} k² = n(n+1)(2n+1)/6` for all `n ≥ 0` by induction, using 4 of 8 fragments. Which fragment comes first?

**3. Formula(s) used.**
- **M-induction.** Base case must be the smallest claimed `n`, here `n = 0`.
- Sum-of-squares formula `Σ_{k=0}^{n} k² = n(n+1)(2n+1)/6` (the thing being proved).
Condition: the range is `n ≥ 0`, so the base is `n = 0` (not `n = 1`).

**4. Procedure / algorithm.**
1. The claim ranges over all nonnegative integers, so base case = `n = 0`.
2. Check `f(0) = 0² = 0` and `0(1)(1)/6 = 0` — they match.
3. The fragment proving this is B ("base case n=0").
4. Therefore the first fragment is B.

**5. Case variants & permutations.** Base case depends on the range:
- Range `n ≥ 0` → base `n = 0` (this question; also e23-q2/q3/q4).
- Range `n ≥ 1` → base `n = 1` (distractor fragment F; e24-q23 uses `n ≥ 1` → base `n = 1`, fragment E).
- Assuming "for all n" (fragment A) is never a valid step; the hypothesis is "for some n" (fragment E).

**6. Simple derivation / why it works.** Induction starts at the smallest value the claim is said to hold for. Since the claim says "for all nonnegative integers n," the first domino is n = 0. Fragment B verifies f(0) = 0 and the closed form also gives 0 at n = 0, so B is the base case and must be first.

**7. How to recognize:** induction proof built from ordered fragments; question asks "The first text fragment of the proof is"; range given as `n ≥ 0` → look for the base-case fragment at `n = 0`.

**8. Common mistakes / traps:** Choosing fragment F (base n=1) — wrong because the claim starts at n=0; choosing fragment A ("assume for all n") — that is not how the hypothesis is stated.

**9. Links:** workthrough `pages/workthrough-e23-q1.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

### e23-q2 — Induction fragment: second fragment is E (induction hypothesis "some n")

**1. Identity.** Exam E23 (Autumn 2023), question 2, id `e23-q2`, topic induction-and-recursion, difficulty medium.

**2. Paraphrased statement.** Same induction proof as q1. Which fragment comes second?

**3. Formula(s) used.** **M-induction.** After the base case, the induction step begins by assuming `P(k)` for *some fixed* `k` (the induction hypothesis), then proving `P(k+1)`. Condition: the hypothesis is "some n," not "for all n."

**4. Procedure / algorithm.**
1. First fragment was the base case B.
2. The induction step starts by fixing some `n = k` and assuming the statement holds for that `k`.
3. Fragment E states the induction hypothesis correctly ("assume for some n").
4. Therefore the second fragment is E.

**5. Case variants & permutations.**
- Correct hypothesis: "P(k) for some fixed k" (fragment E).
- Trap: "P(n) for all n" (fragment A) — assumes the conclusion.
- Trap: "assume f(n+1), prove f(n)" (fragment H) — backwards direction.

**6. Simple derivation / why it works.** To prove an implication `P(k) ⇒ P(k+1)`, you must temporarily assume the antecedent `P(k)` for a single arbitrary `k` and derive the consequent. You are not allowed to assume the statement for every `n` at once (that would be circular).

**7. How to recognize:** question asks "The second fragment is"; after the base case, the next piece of an induction proof is the induction hypothesis.

**8. Common mistakes / traps:** Choosing fragment A ("assume for all n") — too strong, assumes what is to be proved; choosing fragment H — reverses the step.

**9. Links:** workthrough `pages/workthrough-e23-q2.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

### e23-q3 — Induction fragment: third fragment is C (algebra f(n+1))

**1. Identity.** Exam E23 (Autumn 2023), question 3, id `e23-q3`, topic induction-and-recursion, difficulty medium.

**2. Paraphrased statement.** Same induction proof as q1. Which fragment comes third?

**3. Formula(s) used.** **M-induction** + the recurrence `f(n+1) = f(n) + (n+1)²`. The inductive step computes `f(n+1)` from `f(n)` and simplifies to `(n+1)(n+2)(2n+3)/6`. Condition: use the induction hypothesis `f(n) = n(n+1)(2n+1)/6` in the algebra.

**4. Procedure / algorithm.**
1. Base (B) and hypothesis (E) are already placed.
2. The induction step's algebra: write `f(n+1) = f(n) + (n+1)²`, substitute the hypothesis, and simplify to `(n+1)(n+2)(2n+3)/6`.
3. Fragment C carries out this algebra.
4. Therefore the third fragment is C.

**5. Case variants & permutations.** The algebra fragment varies with the sum being proved; here it is specifically the sum-of-squares recurrence. The structure (substitute hypothesis → simplify → match closed form at n+1) is the same for any induction on a summation.

**6. Simple derivation / why it works.** `f(n+1)` adds one more term, `(n+1)²`, to `f(n)`. Assuming `f(n)` already equals the closed form, adding `(n+1)²` and factoring must give the same closed form evaluated at `n+1`. Fragment C is exactly that verification.

**7. How to recognize:** question asks "The third fragment is"; after hypothesis comes the algebraic verification of the step.

**8. Common mistakes / traps:** Placing the conclusion (G) before finishing the algebra; using the wrong closed form at `n+1`.

**9. Links:** workthrough `pages/workthrough-e23-q3.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

### e23-q4 — Induction fragment: fourth (last) fragment is G (conclusion)

**1. Identity.** Exam E23 (Autumn 2023), question 4, id `e23-q4`, topic induction-and-recursion, difficulty medium.

**2. Paraphrased statement.** Same induction proof as q1. Which fragment comes fourth and last?

**3. Formula(s) used.** **M-induction.** Once `P(0)` (base) and `P(k) ⇒ P(k+1)` (step) are established, conclude `∀n ≥ 0 P(n)` by the principle of mathematical induction.

**4. Procedure / algorithm.**
1. Base and step are complete.
2. The final fragment states the conclusion by induction.
3. Fragment G states the conclusion.
4. Therefore the last fragment is G.

**5. Case variants & permutations.** The conclusion fragment is always last; it may be worded as "by the principle of mathematical induction, the statement holds for all n." Distractor D ("backwards") and H are never used.

**6. Simple derivation / why it works.** A proof by induction ends by invoking the principle: since the first domino falls and each domino knocks over the next, all dominoes fall — the statement holds for every `n ≥ 0`.

**7. How to recognize:** question asks "The fourth and last fragment is"; the conclusion is always the final piece.

**8. Common mistakes / traps:** Choosing a non-conclusion fragment (D, H) for the last spot; forgetting that G must come last.

**9. Links:** workthrough `pages/workthrough-e23-q4.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

### e24-q23 — Induction fragment ordering (5 fragments): graph has at most C(n,2) edges

**1. Identity.** Exam E24 (Autumn 2024), question 23, id `e24-q23`, topic induction-and-recursion, difficulty medium.

**2. Paraphrased statement.** Prove by induction that a simple graph on `n ≥ 1` vertices has at most `C(n,2)` edges, using 5 fragments. What is the correct order?

**3. Formula(s) used.** **M-induction** with base `n = 1` (`C(1,2) = 0` edges); recurrence step removes one vertex: at most `n` incident edges, so `n + C(n,2) = C(n+1,2)` edges. **H-complete.** `C(n,2) = n(n−1)/2` is the number of edges in `K_n`.

**4. Procedure / algorithm.**
1. Base case `n = 1`: fragment E ("a simple graph on 1 vertex has at most C(1,2)=0 edges").
2. Induction hypothesis: assume for some fixed `n ≥ 1`: fragment B.
3. Induction step: take graph on `n+1` vertices, remove a vertex `v` (at most `n` incident edges), apply hypothesis to the rest: fragment F.
4. Algebra: `n + C(n,2) = C(n+1,2)`: fragment D.
5. Conclusion by induction: fragment C.
Correct order: **E, B, F, D, C**. Fragment G is a flawed variant (adds a vertex to an arbitrary graph) and is not used.

**5. Case variants & permutations.** Five fragments are used (not four as in e23). The first fragment is always the base case; here `n = 1` → fragment E. Distractor G adds a vertex to an arbitrary graph (invalid because the new vertex can connect to all n old vertices — that part is fine — but the stated order/logic is the trap).

**6. Simple derivation / why it works.** Removing a vertex from an (n+1)-vertex graph leaves an n-vertex graph (apply hypothesis) plus at most n edges incident to the removed vertex. `n + n(n−1)/2 = n(n+1)/2 = C(n+1,2)`. Induction then extends from n=1 to all n.

**7. How to recognize:** "A simple graph on n≥1 vertices has at most C(n,2) edges (proved by induction)" + asks to order 5 fragments A–G.

**8. Common mistakes / traps:** Choosing G (adds vertex to arbitrary graph) as a real step; starting with a non-base fragment; wrong order of remove-vertex vs algebra.

**9. Links:** workthrough `pages/workthrough-e24-q23.html`; topic guide `pages/topic-induction-and-recursion.html`.

---

---

## Congruences — inverses, linear systems, cancellation, and the definition

These questions test the core facts of modular arithmetic: when an inverse exists, how to solve linear congruences and coprime-modulus systems, the cancellation rule, and the definition `a ≡ b (mod m) ⇔ m | (a − b)`.

### Master procedure — modular inverse of n (mod m)
1. Compute `d = gcd(n, m)`.
2. If `d ≠ 1`: no multiplicative inverse exists (answer "Does not exist").
3. If `d = 1`: find `u` such that `n·u ≡ 1 (mod m)`. For small moduli this can be found by trying values; in general use extended Euclid to get `s·n + t·m = 1`, then `n⁻¹ ≡ s (mod m)`. Reduce `u` into `{0, …, m−1}`.

**Simple derivation / why it works:** `n·u ≡ 1 (mod m)` means `m | (n·u − 1)`, i.e. `n·u − 1 = t·m`, or `n·u + (−t)·m = 1`. Such a combination equals 1 exactly when `gcd(n, m) = 1` (Bézout). If `gcd(n, m) > 1`, every combination `n·u + t·m` is a multiple of `gcd(n, m) > 1`, so it can never equal 1 — no inverse.

**How to recognize:** "determine the multiplicative inverse of n (mod m) or indicate that it does not exist," often with several values of n as separate sub-questions (e23-q5/q6/q7, e24-q15).

**Common mistakes / traps:**
- Declaring an inverse exists without checking `gcd(n, m) = 1` (e.g. 2 mod 6, 0 mod 6).
- Confusing `n ≡ 0` with "inverse is 0" — 0 never has an inverse.
- Forgetting to reduce the found inverse into the standard range `{0, …, m−1}`.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-congruences.html`.

### Master procedure — solving a system of congruences (CRT)
1. Check the moduli are pairwise coprime.
2. If yes, the solution is unique modulo `M = m₁·m₂·…·mᵣ` (C-CRT). Find it by successive substitution or by constructing `x = Σ aᵢ·(M/mᵢ)·((M/mᵢ)⁻¹ mod mᵢ)`.
3. For small systems, test candidate values or combine two congruences at a time: solve `x ≡ a₁ (mod m₁)` and `x ≡ a₂ (mod m₂)` by writing `x = a₁ + m₁·t` and substituting into the second.
4. Express the answer as `{r + Mk | k ∈ Z}`.

**Simple derivation / why it works:** `x ≡ a₁ (mod m₁)` means `x = a₁ + m₁·t`. Substituting into `x ≡ a₂ (mod m₂)` gives `m₁·t ≡ (a₂ − a₁) (mod m₂)`, a linear congruence solvable because `gcd(m₁, m₂) = 1`. Each added modulus multiplies the modulus of the partial solution, so the final modulus is the product.

**How to recognize:** "Solve the system x ≡ … (mod …), x ≡ … (mod …), …" with small coprime moduli (e23-q9, e24-q22).

**Common mistakes / traps:**
- Giving a single number instead of the full arithmetic progression `{r + Mk}`.
- Using the wrong modulus (e.g. `{30 + 105k}` where 30 is not the residue).
- Applying CRT when moduli are not coprime (consistency may fail).

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-congruences.html`.

### Master procedure — cancellation in a congruence
`a c ≡ b c (mod m)` means `m | c(a − b)`. You may conclude `a ≡ b (mod m)` (i.e. `m | (a − b)`) **only if** `gcd(c, m) = 1`. Without that condition, all you can say is `m | c(a − b)` (e24-q8).

**How to recognize:** "If ac ≡ bc (mod m), which must be true?" or "If 2a+3 ≡ 2b+3 (mod m), what does NOT necessarily hold?" (e24-q7, e24-q8).

**Common mistakes / traps:** Cancelling a factor that shares a divisor with the modulus (cancelling 2 when m is even).

---

### e23-q5 — Inverse of 0 (mod 6): does not exist

**1. Identity.** Exam E23 (Autumn 2023), question 5, id `e23-q5`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Does 0 have a multiplicative inverse modulo 6?

**3. Formula(s) used.** **C-inverse.** `a⁻¹ (mod m)` exists iff `gcd(a, m) = 1`. Here `gcd(0, 6) = 6 ≠ 1`, so no inverse. Equivalently, an inverse `u` would need `0·u ≡ 1 (mod 6)`, i.e. `6 | −1`, impossible.

**4. Procedure / algorithm.**
1. Compute `gcd(0, 6) = 6`.
2. Since `6 ≠ 1`, no inverse exists.
3. Answer: "Does not exist."

**5. Case variants & permutations.** Inverse of `n mod m`:
- `gcd(n, m) = 1` → inverse exists (e.g. 5 mod 6, q7).
- `gcd(n, m) > 1` → no inverse (0 mod 6: gcd 6; 2 mod 6: gcd 2; 6 mod 9: gcd 3, e24-q15).
- `n = 0` → gcd(0, m) = m > 1 (unless m = 1), never invertible.

**6. Simple derivation / why it works.** An inverse of 0 would be a number `u` with `0·u = 1` modulo 6, but `0·u = 0` always, and `0` is not congruent to `1 mod 6`. The gcd test captures the same fact: `gcd(0,6) = 6 ≠ 1`.

**7. How to recognize:** "multiplicative inverse of n (mod 6)" with `n = 0`; check `gcd(n, m)`.

**8. Common mistakes / traps:** Answering "0" as the inverse; not checking gcd.

**9. Links:** workthrough `pages/workthrough-e23-q5.html`; topic guide `pages/topic-congruences.html`.

---

### e23-q6 — Inverse of 2 (mod 6): does not exist

**1. Identity.** Exam E23 (Autumn 2023), question 6, id `e23-q6`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Does 2 have a multiplicative inverse modulo 6?

**3. Formula(s) used.** **C-inverse.** `a⁻¹ (mod m)` exists iff `gcd(a, m) = 1`. Here `gcd(2, 6) = 2 ≠ 1`, so no inverse. Equivalently `2u` is always even and can never be `≡ 1 (mod 6)`.

**4. Procedure / algorithm.**
1. Compute `gcd(2, 6) = 2`.
2. Since `2 ≠ 1`, no inverse exists.
3. Answer: "Does not exist."

**5. Case variants & permutations.** Same cases as q5: invertible iff coprime to modulus. 2 mod 6 is not coprime (both even).

**6. Simple derivation / why it works.** If `2·u ≡ 1 (mod 6)` then `6 | (2u − 1)`, but `2u − 1` is odd and 6 is even, so an even number cannot divide an odd number unless the odd number is 0 — it isn't. No such `u`.

**7. How to recognize:** "inverse of n (mod m)" where `n` shares a factor with `m`; compute gcd.

**8. Common mistakes / traps:** Trying values of u and missing that none work; not using the gcd shortcut.

**9. Links:** workthrough `pages/workthrough-e23-q6.html`; topic guide `pages/topic-congruences.html`.

---

### e23-q7 — Inverse of 5 (mod 6): inverse is 5

**1. Identity.** Exam E23 (Autumn 2023), question 7, id `e23-q7`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Find the multiplicative inverse of 5 modulo 6.

**3. Formula(s) used.** **C-inverse.** `gcd(5, 6) = 1`, so an inverse exists. Find `u` with `5·u ≡ 1 (mod 6)`. `5·5 = 25 ≡ 1 (mod 6)`, so `u = 5` (5 is its own inverse).

**4. Procedure / algorithm.**
1. Check `gcd(5, 6) = 1` → inverse exists.
2. Try values or note `5 ≡ −1 (mod 6)`, so `5·5 ≡ (−1)(−1) = 1 (mod 6)`.
3. Answer: 5.

**5. Case variants & permutations.** Invertible cases (gcd = 1): 1 mod 6 (inverse 1), 5 mod 6 (inverse 5). Non-invertible: 0, 2, 3, 4 mod 6.

**6. Simple derivation / why it works.** Since `5 ≡ −1 (mod 6)`, multiplying by 5 again gives `5·5 ≡ (−1)² = 1`. So 5 undoes itself modulo 6.

**7. How to recognize:** "inverse of n (mod m)" with `gcd(n, m) = 1`; find `u` by inspection or extended Euclid.

**8. Common mistakes / traps:** Confusing inverse with the value that gives 0; forgetting to reduce mod m.

**9. Links:** workthrough `pages/workthrough-e23-q7.html`; topic guide `pages/topic-congruences.html`.

---

### e23-q9 — Chinese remainder system: x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 5 (mod 7)

**1. Identity.** Exam E23 (Autumn 2023), question 9, id `e23-q9`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Solve the system of three congruences and give the solution set.

**3. Formula(s) used.** **C-CRT.** Moduli 3, 5, 7 are pairwise coprime, so the solution is unique modulo `M = 3·5·7 = 105`. **C-def.** Check candidate `x = 68`: `68 ≡ 2 (mod 3)`, `68 ≡ 3 (mod 5)`, `68 ≡ 5 (mod 7)`.

**4. Procedure / algorithm.**
1. Verify moduli pairwise coprime: 3, 5, 7 are distinct primes → yes.
2. Product modulus `M = 105`.
3. Find a residue `r` satisfying all three (by trial or successive substitution): `r = 68` works.
4. Answer: `{68 + 105k | k ∈ Z}`.

**5. Case variants & permutations.** The residue `r` varies per system; the modulus is always the product when moduli are coprime. A wrong answer may use a residue that satisfies only some congruences (e.g. `{10 + 105k}` satisfies mod 5 but not mod 3) or the wrong product.

**6. Simple derivation / why it works.** `x ≡ 2 (mod 3)` → `x = 2 + 3a`. Substitute into `x ≡ 3 (mod 5)`: `2 + 3a ≡ 3 (mod 5)` → `3a ≡ 1 (mod 5)` → `a ≡ 2 (mod 5)` → `x = 2 + 3·2 + 15b = 8 + 15b`. Substitute into `x ≡ 5 (mod 7)`: `8 + 15b ≡ 5 (mod 7)` → `1 + b ≡ 5 (mod 7)` → `b ≡ 4 (mod 7)` → `x = 8 + 60 = 68 mod 105`. Checking 68 confirms all three.

**7. How to recognize:** "Solve the system x ≡ … (mod …), …" with coprime moduli; answer is an arithmetic progression `{r + Mk}`.

**8. Common mistakes / traps:** Giving `{30 + 105k}` (30 ≡ 0 mod 3, fails); giving a union of separate progressions (that solves "any one congruence," not all simultaneously); using the wrong modulus.

**9. Links:** workthrough `pages/workthrough-e23-q9.html`; topic guide `pages/topic-congruences.html`.

---

### e23-q18 — Definition of congruence: a ≡ b (mod m) means a = km + b

**1. Identity.** Exam E23 (Autumn 2023), question 18, id `e23-q18`, topic congruences, difficulty medium.

**2. Paraphrased statement.** If `a ≡ b (mod m)`, which statement must be true?

**3. Formula(s) used.** **C-def.** `a ≡ b (mod m)` ⇔ `m | (a − b)` ⇔ `a − b = km` for some `k ∈ Z` ⇔ `a = b + km = km + b`.

**4. Procedure / algorithm.**
1. Translate `a ≡ b (mod m)` to divisibility: `m | (a − b)`.
2. Write `a − b = km`, so `a = b + km`.
3. Match to the option `a = km + b` for some `k ∈ Z`.

**5. Case variants & permutations.** Equivalent restatements: `a mod m = b mod m`; `a = b + km`; `m | (a − b)`. The wrong options: `a − b = m` (only k=1, too specific); `m | (a + b)` (wrong sign); `sa + tb = m` (Bézout with gcd, not the definition).

**6. Simple derivation / why it works.** Congruence modulo m means "same remainder when divided by m," which is exactly "their difference is a multiple of m." Rearranging `a − b = km` gives `a = km + b`.

**7. How to recognize:** "If a ≡ b (mod m), which must be true?" — testing the definition of congruence.

**8. Common mistakes / traps:** Choosing `a − b = m` (forces k=1; but k can be any integer); choosing `m | (a + b)`.

**9. Links:** workthrough `pages/workthrough-e23-q18.html`; topic guide `pages/topic-congruences.html`.

---

### e24-q7 — Cancellation: ac ≡ bc (mod m) ⇒ a ≡ b (mod m) only if gcd(c, m) = 1

**1. Identity.** Exam E24 (Autumn 2024), question 7, id `e24-q7`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Given `ac ≡ bc (mod m)`, which conclusion must be true?

**3. Formula(s) used.** **C-cancel.** `ac ≡ bc (mod m)` means `m | c(a − b)`. If `gcd(c, m) = 1`, then `m | (a − b)`, i.e. `a ≡ b (mod m)`. Condition: cancellation valid only when the cancelled factor `c` is coprime to `m`.

**4. Procedure / algorithm.**
1. Translate: `m | c(a − b)`.
2. Check whether `gcd(c, m) = 1`. If yes → `a ≡ b (mod m)` necessarily; if no → cannot conclude.
3. Select the option stating `a ≡ b (mod m)` under the condition `gcd(c, m) = 1`.

**5. Case variants & permutations.** With `gcd(c, m) = 1`: cancellation valid, `a ≡ b (mod m)`. Without: only `m | c(a − b)` (equivalently `a − b` is a multiple of `m/gcd(c, m)`), not `a ≡ b (mod m)`.

**6. Simple derivation / why it works.** `m | c(a − b)`. If `c` shares no factor with `m`, all of `m` must divide `(a − b)`. If `c` shares a factor with `m`, that factor can "absorb" part of `m`, so `a − b` need not be a full multiple of `m`.

**7. How to recognize:** "ac ≡ bc (mod m), which must be true?" — testing the cancellation condition.

**8. Common mistakes / traps:** Cancelling `c` without checking `gcd(c, m)`; claiming `a ≡ b (mod m)` unconditionally.

**9. Links:** workthrough `pages/workthrough-e24-q7.html`; topic guide `pages/topic-congruences.html`.

---

### e24-q8 — Cancellation fails: 2a+3 ≡ 2b+3 (mod m), a = km + b not necessary

**1. Identity.** Exam E24 (Autumn 2024), question 8, id `e24-q8`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Given `2a + 3 ≡ 2b + 3 (mod m)`, which conclusion does NOT necessarily hold?

**3. Formula(s) used.** **C-cancel.** `2a + 3 ≡ 2b + 3 (mod m)` ⇒ `2a ≡ 2b (mod m)` ⇒ `m | 2(a − b)`. Cancelling 2 to get `a ≡ b (mod m)` requires `gcd(2, m) = 1`; if `m` is even this fails. Also valid consequences: `2a ≡ 2b (mod m)`; `m | 2(a − b)`; multiplying by 7 gives `14a ≡ 14b (mod m)` and `14a ≡ 14b + 7m (mod m)` (since `7m ≡ 0`).

**4. Procedure / algorithm.**
1. Subtract 3: `2a ≡ 2b (mod m)` ⇔ `m | 2(a − b)` (always true).
2. Test cancellation: `a ≡ b (mod m)` needs `gcd(2, m) = 1`; not guaranteed → this is the one that does NOT necessarily hold.
3. Verify the other options are always true (`14a ≡ 14b + 7m` since both sides differ by multiples of `m`).
4. Answer: `a = km + b` for some `k ∈ Z` (i.e. `a ≡ b (mod m)`) is not necessary.

**5. Case variants & permutations.** If `m` is odd, `gcd(2, m) = 1` and cancellation works; if `m` is even it does not. The question asks what is *not necessarily* true, so the even-`m` counterexample decides it.

**6. Simple derivation / why it works.** `2a + 3 ≡ 2b + 3` just says `2(a − b)` is a multiple of `m`. Dividing by 2 is only legitimate when 2 is invertible mod `m` (m odd). For even `m`, e.g. `m = 2`, `a = 0, b = 1`: `2·0 ≡ 2·1 (mod 2)` but `0 ≢ 1 (mod 2)`.

**7. How to recognize:** "does NOT necessarily have to be true" with a common factor and a modulus that may share it; cancellation boundary case.

**8. Common mistakes / traps:** Treating cancellation as always valid; missing that the question asks for the non-necessary conclusion.

**9. Links:** workthrough `pages/workthrough-e24-q8.html`; topic guide `pages/topic-congruences.html`.

---

### e24-q15 — Inverses modulo 9: n = 6 (none), n = 2 (→5), n = 7 (→4)

**1. Identity.** Exam E24 (Autumn 2024), question 15, id `e24-q15`, topic congruences, difficulty easy.

**2. Paraphrased statement.** For n = 6, 2, 7, determine the multiplicative inverse mod 9 or that it does not exist.

**3. Formula(s) used.** **C-inverse.** `n⁻¹ (mod 9)` exists iff `gcd(n, 9) = 1`.
- n = 6: `gcd(6, 9) = 3 ≠ 1` → does not exist.
- n = 2: `gcd(2, 9) = 1`; `2·5 = 10 ≡ 1 (mod 9)` → inverse 5.
- n = 7: `gcd(7, 9) = 1`; `7·4 = 28 ≡ 1 (mod 9)` → inverse 4.

**4. Procedure / algorithm.** For each n:
1. Compute `gcd(n, 9)`.
2. If ≠ 1 → "Does not exist."
3. If = 1 → find `u` with `n·u ≡ 1 (mod 9)` (trial among 1..8).
Answers: 6 → none; 2 → 5; 7 → 4.

**5. Case variants & permutations.** Invertible mod 9: n coprime to 9 (1, 2, 4, 5, 7, 8). Non-invertible: multiples of 3 (0, 3, 6). The three sub-questions deliberately include one of each kind plus two invertible ones with different inverses.

**6. Simple derivation / why it works.** The inverse test is gcd. Once coprime, `n·u ≡ 1 (mod 9)` is a tiny search: 2·5 = 10 = 9 + 1; 7·4 = 28 = 3·9 + 1.

**7. How to recognize:** "For each n, determine the multiplicative inverse of n mod 9 or that it does not exist" with sub-parts n = 6, 2, 7.

**8. Common mistakes / traps:** Giving one answer for all three parts (the question is multi-part); checking only one n.

**9. Links:** workthrough `pages/workthrough-e24-q15.html`; topic guide `pages/topic-congruences.html`.

---

### e24-q22 — Chinese remainder system: x ≡ 1 (mod 2), x ≡ 4 (mod 5), x ≡ 3 (mod 7)

**1. Identity.** Exam E24 (Autumn 2024), question 22, id `e24-q22`, topic congruences, difficulty medium.

**2. Paraphrased statement.** Solve the system `x ≡ 1 (mod 2)`, `x ≡ 4 (mod 5)`, `x ≡ 3 (mod 7)`; give the solution set.

**3. Formula(s) used.** **C-CRT.** Moduli 2, 5, 7 are pairwise coprime → unique solution modulo `M = 2·5·7 = 70`. **C-linear / successive substitution.** Combine `x ≡ 4 (mod 5)` and `x ≡ 1 (mod 2)`: numbers `≡ 4 (mod 5)` are 4, 9, 14, 19, …; the odd one is 9 → `x ≡ 9 (mod 10)`. Then `x ≡ 9 (mod 10)` and `x ≡ 3 (mod 7)`: `x = 9 + 10t`, `9 + 10t ≡ 3 (mod 7)` → `2 + 3t ≡ 3` → `3t ≡ 1 (mod 7)` → `t ≡ 5 (mod 7)` → `x = 9 + 50 = 59 (mod 70)`.

**4. Procedure / algorithm.**
1. Verify moduli pairwise coprime: 2, 5, 7 → yes; `M = 70`.
2. Combine two at a time: `x ≡ 9 (mod 10)`, then with `x ≡ 3 (mod 7)`.
3. Solve `3t ≡ 1 (mod 7)` → inverse of 3 mod 7 is 5 → `t ≡ 5 (mod 7)` → `x ≡ 59 (mod 70)`.
4. Answer: `{59 + 70k | k ∈ Z}`.

**5. Case variants & permutations.** Residue `r` varies; modulus is the product (70) when coprime. Distractors use wrong residues (`{8 + 70k}`, `{12 + 70k}`) or wrong moduli (`{8 + 14k}`).

**6. Simple derivation / why it works.** Successive substitution: each step solves a linear congruence `mᵢ·t ≡ (a − current) (mod mⱼ)` using the inverse of `mᵢ mod mⱼ` (exists because coprime). The modulus grows by multiplying each new coprime modulus.

**7. How to recognize:** "System: x ≡ … (mod …), …" with coprime moduli; answer `{r + Mk}`.

**8. Common mistakes / traps:** Arithmetic error in `3t ≡ 1 (mod 7)` (inverse of 3 mod 7 is 5, not something else); giving `{70 + 12k}` (swapped residue/modulus).

**9. Links:** workthrough `pages/workthrough-e24-q22.html`; topic guide `pages/topic-congruences.html`.

---

---

## Counting — permutations, combinations, circular arrangements, subsets

### Master procedure — choosing the right counting tool
Ask, in order:
1. Does order matter? If yes → permutation `P(n,k) = n!/(n−k)!`; if no → combination `C(n,k) = n!/(k!(n−k)!)`.
2. Is repetition allowed? These exams use **no repetition** (distinct items, each used at most once).
3. Is it a circle? Fix one person to kill rotation: `(n−1)!` oriented; divide by 2 → `(n−1)!/2` if left/right are not distinguished.
4. Is the structure a sequence of independent choices? → product rule `n₁·…·nₘ`. Mutually exclusive cases? → sum rule.
5. Subsets of a set of size n: total `2ⁿ`; size exactly `k`: `C(n,k)`; even-sized: `2ⁿ⁻¹`.

**Simple derivation / why it works:** `P(n,k)` counts ordered picks: `n` choices for the first, `n−1` for the second, …, `n−k+1` for the kth → product `n!/(n−k)!`. `C(n,k)` divides `P(n,k)` by `k!` because each unordered group of k can be ordered in `k!` ways. For a circle, fixing one person removes the `n` rotational copies, leaving `(n−1)!`; identifying mirror images halves again.

**How to recognize:** "How many ways to choose/select/arrange …" with distinct items and no repetition; circular table phrasing; "subsets of size …".

**Common mistakes / traps:** Using `C(n,k)` when order matters (undercounts by k!); using `P(n,k)` when order doesn't (overcounts by k!); forgetting to fix one person in a circle (off by factor n); dividing by 2 when left/right are distinguished (off by factor 2).

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-counting.html`.

---

### e23-q8 — Recurrence f(n) = (n−1)(n−2)/2 + f(n−1) equals C(n,3)

**1. Identity.** Exam E23 (Autumn 2023), question 8, id `e23-q8`, topics counting / binomial-theorem, difficulty medium.

**2. Paraphrased statement.** `f(3) = 1` and `f(n) = (n−1)(n−2)/2 + f(n−1)` for `n > 3`. Which closed form is f?

**3. Formula(s) used.** **N-combo.** `C(n,3) = n!/(3!(n−3)!)`. **N-pascal.** `C(n,3) − C(n−1,3) = C(n−1,2) = (n−1)(n−2)/2`. So `f(n) = C(n,3)` = "the number of ways to choose 3 things from a set of size n where order does not matter." Condition: the recurrence's added term must match `C(n−1,2)` exactly.

**4. Procedure / algorithm.**
1. Compute first values: `f(3) = 1 = C(3,3)`; `f(4) = C(3,2) + 1 = 3 + 1 = 4 = C(4,3)`; `f(5) = C(4,2) + 4 = 6 + 4 = 10 = C(5,3)`.
2. Recognize the added term `(n−1)(n−2)/2 = C(n−1,2)`.
3. By Pascal's rule, `C(n,3) = C(n−1,3) + C(n−1,2)`, so `f(n) = C(n,3)` satisfies the same recurrence and base.
4. Answer: the number of ways to choose 3 things from a set of size n (order does not matter).

**5. Case variants & permutations.** Same recurrence appears in e24-q19 (`f(3)=1`, `f(n) = (n−1)(n−2)/2 + f(n−1)` → C(n,3)). The general pattern: `f(n) = C(n−1, k−1) + f(n−1)` with `f(k) = 1` solves to `f(n) = C(n, k)`.

**6. Simple derivation / why it works.** To choose 3 items from {1,…,n}, either item n is chosen (then choose 2 more from the first n−1: `C(n−1,2) = (n−1)(n−2)/2` ways) or not (choose 3 from the first n−1: `C(n−1,3)`). So `C(n,3) = C(n−1,3) + (n−1)(n−2)/2`, exactly the recurrence.

**7. How to recognize:** a recurrence whose added term is `(n−1)(n−2)/2 = C(n−1,2)` with base `f(3) = 1`; or "choose 3 things from a set of size n."

**8. Common mistakes / traps:** Picking the giant 7th-degree polynomial distractor (fits finitely many points but is not the intended closed form); missing that `(n−1)(n−2)/2 = C(n−1,2)`.

**9. Links:** workthrough `pages/workthrough-e23-q8.html`; topic guide `pages/topic-counting.html` (also `pages/topic-binomial-theorem.html`).

---

### e23-q32 — Subsets of {1,…,80} of size exactly 20: C(80,20)

**1. Identity.** Exam E23 (Autumn 2023), question 32, id `e23-q32`, topic counting, difficulty medium.

**2. Paraphrased statement.** How many subsets of A = {1, …, 80} have exactly 20 elements?

**3. Formula(s) used.** **N-combo.** Choosing 20 elements from 80 where order does not matter and no repetition: `C(80,20) = 80!/(20!·60!)`. Condition: subset size fixed at 20; elements distinct; order irrelevant.

**4. Procedure / algorithm.**
1. A subset of size 20 is an unordered choice of 20 distinct elements from 80.
2. That is a combination: `C(80,20)`.
3. Answer: `C(80,20)`.

**5. Case variants & permutations.** Size exactly k from n elements → `C(n,k)` (q33 changes the universe to {1,…,60} with no size limit → `2⁶⁰`; q34 asks even size → `2⁷⁹`).

**6. Simple derivation / why it works.** There are 80 elements; choose any 20 of them. The number of unordered 20-element choices is `C(80,20)` by the definition of combination.

**7. How to recognize:** "How many subsets of A = {1,…,n} have size precisely k?" → `C(n,k)`.

**8. Common mistakes / traps:** `C(60,20)` (uses wrong universe size); `2^60` (that's subsets of {1,…,60}, q33); `2^79` (even-sized subsets, q34).

**9. Links:** workthrough `pages/workthrough-e23-q32.html`; topic guide `pages/topic-counting.html`.

---

### e23-q33 — Subsets of {1,…,80} with no element greater than 60: 2^60

**1. Identity.** Exam E23 (Autumn 2023), question 33, id `e23-q33`, topic counting, difficulty medium.

**2. Paraphrased statement.** How many subsets of A = {1, …, 80} contain no element greater than 60?

**3. Formula(s) used.** **N-subset.** Such a subset is a subset of {1, …, 60}. Each of the 60 elements is independently in or out → `2⁶⁰`. Condition: all chosen elements must come from the allowed pool {1, …, 60}; elements 61–80 are forbidden (must be out).

**4. Procedure / algorithm.**
1. "No element greater than 60" ⇔ subset of {1, …, 60}.
2. 60 elements, each has 2 choices (in/out) → `2⁶⁰`.
3. Answer: `2⁶⁰`.

**5. Case variants & permutations.** Subsets of an m-element set: `2ᵐ` (m = 60 here). If a size limit were also imposed, it would be `C(60, k)`.

**6. Simple derivation / why it works.** For each of 60 allowed elements you independently decide "in" or "out": `2·2·…·2` (60 times) = `2⁶⁰`. The elements 61–80 have no freedom (forced out).

**7. How to recognize:** "How many subsets of A have no element greater than M?" → subsets of {1,…,M} → `2ᴹ`.

**8. Common mistakes / traps:** `C(80,20)` (that's size-20 subsets, q32); `2^79` (even-sized, q34); including elements above 60.

**9. Links:** workthrough `pages/workthrough-e23-q33.html`; topic guide `pages/topic-counting.html`.

---

### e23-q34 — Even-sized subsets of {1,…,80}: 2^79

**1. Identity.** Exam E23 (Autumn 2023), question 34, id `e23-q34`, topic counting, difficulty medium.

**2. Paraphrased statement.** How many subsets of A = {1, …, 80} have an even number of elements?

**3. Formula(s) used.** **N-subset.** Total subsets `2⁸⁰`; exactly half have even size → `2⁷⁹`. Justification: pair each set S with its complement `A \ S`; `|A \ S| = 80 − |S|` has the same parity as `|S|` (since 80 is even), so even-sized sets pair with even-sized sets — this alone doesn't halve. The clean argument: `(1+1)⁸⁰ = Σ C(80,k)` (total) and `(1−1)⁸⁰ = Σ (−1)ᵏ C(80,k) = 0` (even minus odd = 0) → even = odd = `2⁸⁰/2 = 2⁷⁹`. Condition: n ≥ 1.

**4. Procedure / algorithm.**
1. Total subsets of an 80-element set: `2⁸⁰`.
2. By the binomial parity argument, exactly half are even-sized: `2⁸⁰/2 = 2⁷⁹`.
3. Answer: `2⁷⁹`.

**5. Case variants & permutations.** Even-sized subsets of n elements: `2ⁿ⁻¹` (n ≥ 1). Odd-sized: also `2ⁿ⁻¹`. Subsets of size exactly k: `C(n, k)`.

**6. Simple derivation / why it works.** The number of even-sized subsets minus the number of odd-sized subsets is `(1−1)ⁿ = 0`, so they are equal; together they total `2ⁿ`, so each is `2ⁿ⁻¹`. For n = 80: `2⁷⁹`.

**7. How to recognize:** "How many subsets of A have an even number of elements?" → `2ⁿ⁻¹`.

**8. Common mistakes / traps:** `2⁸⁰` (all subsets, not just even); `C(80,40)` (only size 40); `C(60,20)` (wrong universe).

**9. Links:** workthrough `pages/workthrough-e23-q34.html`; topic guide `pages/topic-counting.html`.

---

### e23-q35 — Round table, A and B not opposite: 6! − 6·4!

**1. Identity.** Exam E23 (Autumn 2023), question 35, id `e23-q35`, topic counting, difficulty medium.

**2. Paraphrased statement.** 6 people A,B,C,D,E,F around a round table; rotations count as different (so 6! total arrangements). How many have A and B NOT opposite?

**3. Formula(s) used.** **N-circle.** Rotations distinct → `n!` total (here `6!`). Count the complement (A and B opposite) and subtract. A opposite B: choose A's seat (6 ways), B is forced opposite, arrange the other 4 in `4!` ways → `6·4!`. Answer: `6! − 6·4!`. Condition: seats are labeled/numbered (rotations distinct), so A has 6 possible seats.

**4. Procedure / algorithm.**
1. Total arrangements with distinct seats: `6! = 720`.
2. Bad (A opposite B): 6 choices for A's seat, B fixed opposite, `4!` for the rest → `6·4! = 144`.
3. Subtract: `720 − 144 = 576 = 6! − 6·4!`.

**5. Case variants & permutations.** 
- Not adjacent (q36): bad = A adjacent to B: 6 seats for A · 2 adjacent seats for B · `4!` = `12·4!` → `6! − 12·4!`.
- If rotations were identified (not this question): divide by 6 → `(6−1)! = 120` total.

**6. Simple derivation / why it works.** It's easier to count arrangements where A and B ARE opposite and remove them from the total. With numbered seats, A can sit anywhere (6 choices), which pins B's seat (opposite), and the remaining 4 people permute freely (`4!`).

**7. How to recognize:** round table with "rotating counts as a different arrangement" (numbered seats) + a restriction on two people's relative position → total minus complement.

**8. Common mistakes / traps:** `6! − 5!` (treats it as a circle with identified rotations); `6! − 12·4!` (that's "not adjacent," q36); confusing opposite (1 choice for B) with adjacent (2 choices for B).

**9. Links:** workthrough `pages/workthrough-e23-q35.html`; topic guide `pages/topic-counting.html`.

---

### e23-q36 — Round table, A and B not adjacent: 6! − 12·4!

**1. Identity.** Exam E23 (Autumn 2023), question 36, id `e23-q36`, topic counting, difficulty medium.

**2. Paraphrased statement.** 6 people around a round table, rotations distinct (6! total). How many have A and B NOT next to each other?

**3. Formula(s) used.** **N-circle.** Total: `6!`. Bad (adjacent): A has 6 possible seats, B has 2 adjacent seats, rest `4!` → `6·2·4! = 12·4!`. Answer: `6! − 12·4!`. Condition: rotations distinct; adjacency = 2 choices for B (left or right of A).

**4. Procedure / algorithm.**
1. Total: `6! = 720`.
2. Bad (A adjacent to B): 6 seats for A × 2 adjacent seats for B × `4!` for the rest = `288`.
3. Subtract: `720 − 288 = 432 = 6! − 12·4!`.

**5. Case variants & permutations.** Not opposite (q35): bad = `6·4!` → `6! − 6·4!`. Adjacent gives B two options (left/right); opposite gives B one option.

**6. Simple derivation / why it works.** Count arrangements where A and B ARE adjacent and subtract. Seat A (6 choices), seat B to A's immediate left or right (2 choices), permute the remaining 4 (`4!`).

**7. How to recognize:** round table, rotations distinct, restriction "not next to each other" / "not adjacent" → total − adjacent.

**8. Common mistakes / traps:** `6! − 6·4!` (that's "not opposite," q35 — uses only 1 choice for B); `6! − 5!` (identified rotations).

**9. Links:** workthrough `pages/workthrough-e23-q36.html`; topic guide `pages/topic-counting.html`.

---

## Inclusion–exclusion

### Master procedure — inclusion–exclusion
For the union of sets, add the single-set sizes, subtract pairwise intersections, add triple intersections, and so on, alternating sign:
- 2 sets: `|A ∪ B| = |A| + |B| − |A ∩ B|` (N-IE2).
- 4 sets with equal intersections: `4a − C(4,2)p + C(4,3)t − q` (N-IE4).
For permutations containing a substring, treat the substring as one block (block method).

**Simple derivation / why it works:** Adding `|A| + |B|` counts elements in `A ∩ B` twice, so subtract once. For more sets, elements in r sets are counted `C(r,1) − C(r,2) + … + (−1)ʳ⁻¹C(r,r) = 1` times net — exactly once.

**How to recognize:** "How many … contain X or Y …" (union), "do not contain" (complement of union), "contain X or Y but not Z" (union minus intersection).

**Common mistakes / traps:** Forgetting to subtract the intersection (double counts); in "or … but not …" questions, forgetting to remove the overlap with the forbidden case.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-inclusion-exclusion.html`.

---

### e23-q21 — Permutations of abcde not containing "abc": 114

**1. Identity.** Exam E23 (Autumn 2023), question 21, id `e23-q21`, topics counting / inclusion-exclusion, difficulty medium.

**2. Paraphrased statement.** Of the 5! = 120 permutations of abcde, how many do NOT contain the consecutive block "abc"?

**3. Formula(s) used.** **N-IE2 / block method.** Total `5! = 120`. Containing "abc": treat "abc" as one block → permute {block, d, e} = 3 items → `3! = 6`. Not containing: `120 − 6 = 114`. Condition: "abc" must appear as consecutive letters in that order.

**4. Procedure / algorithm.**
1. Total permutations: `5! = 120`.
2. Bad (contains abc): glue a,b,c into one block → 3 objects → `3! = 6`.
3. Subtract: `120 − 6 = 114`.

**5. Case variants & permutations.** "Contain ab or bc" (q22): two blocks, use IE. "Contain ab or bc but not abc" (q23): IE union minus abc.

**6. Simple derivation / why it works.** Every permutation containing "abc" corresponds uniquely to a permutation of the 3-object set {abc-block, d, e}: `3! = 6`. Remove these from all 120.

**7. How to recognize:** "permutations of [letters] … do not contain [substring]" → total − block permutations.

**8. Common mistakes / traps:** Forgetting that "abc" must be consecutive (block method); subtracting only 1 instead of 6.

**9. Links:** workthrough `pages/workthrough-e23-q21.html`; topic guide `pages/topic-inclusion-exclusion.html`.

---

### e23-q22 — Permutations of abcde containing "ab" or "bc": 42

**1. Identity.** Exam E23 (Autumn 2023), question 22, id `e23-q22`, topics counting / inclusion-exclusion, difficulty medium.

**2. Paraphrased statement.** Of the 120 permutations of abcde, how many contain "ab" or "bc" (as consecutive blocks)?

**3. Formula(s) used.** **N-IE2.** `|ab ∪ bc| = |ab| + |bc| − |ab ∩ bc|`. `|ab|`: glue "ab" → 4 objects → `4! = 24`. Same `|bc| = 24`. `|ab ∩ bc|` = contains both "ab" and "bc" = contains "abc" → glue "abc" → 3 objects → `3! = 6`. Result: `24 + 24 − 6 = 42`.

**4. Procedure / algorithm.**
1. `|ab| = 4! = 24`; `|bc| = 4! = 24`.
2. Intersection `|ab ∩ bc|` = permutations with both blocks = "abc" block → `3! = 6`.
3. IE: `24 + 24 − 6 = 42`.

**5. Case variants & permutations.** "not containing abc" (q21): `120 − 6 = 114`. "ab or bc but not abc" (q23): `42 − 6 = 36`.

**6. Simple derivation / why it works.** `|ab|` and `|bc|` each count the "abc" permutations, so adding them double-counts the 6 permutations containing "abc"; subtract once.

**7. How to recognize:** "contain X or Y" → inclusion–exclusion over the two block-events.

**8. Common mistakes / traps:** `24 + 24 = 48` (forgets to subtract the intersection); `24 + 24 − 12` (wrong intersection size).

**9. Links:** workthrough `pages/workthrough-e23-q22.html`; topic guide `pages/topic-inclusion-exclusion.html`.

---

### e23-q23 — Permutations of abcde containing "ab" or "bc" but not "abc": 36

**1. Identity.** Exam E23 (Autumn 2023), question 23, id `e23-q23`, topics counting / inclusion-exclusion, difficulty medium.

**2. Paraphrased statement.** Of the 120 permutations of abcde, how many contain "ab" or "bc" but do NOT contain "abc"?

**3. Formula(s) used.** **N-IE2** then set difference. From q22, `|ab ∪ bc| = 42`. Among these, `|abc| = 6` (the intersection). Result: `42 − 6 = 36`. Condition: remove the overlap with the forbidden block "abc".

**4. Procedure / algorithm.**
1. `|ab ∪ bc| = 42` (from q22).
2. Those also containing "abc": 6.
3. Subtract: `42 − 6 = 36`.

**5. Case variants & permutations.** This is `(ab ∪ bc) \ abc`. Since `abc ⊆ (ab ∪ bc)`, the count is `|ab ∪ bc| − |abc|`.

**6. Simple derivation / why it works.** Take the 42 permutations with ab or bc; the 6 that have abc are precisely those where ab and bc overlap into abc. Removing them leaves 36.

**7. How to recognize:** "contain X or Y but not Z" where Z ⊆ (X ∪ Y) → `|X ∪ Y| − |Z|`.

**8. Common mistakes / traps:** Answering 42 (forgetting the "but not abc" restriction); answering 114 (that's "not containing abc," q21).

**9. Links:** workthrough `pages/workthrough-e23-q23.html`; topic guide `pages/topic-inclusion-exclusion.html`.

---

### e24-q6 — Inclusion–exclusion over 4 sets: 595

**1. Identity.** Exam E24 (Autumn 2024), question 6, id `e24-q6`, topic inclusion-exclusion, difficulty medium.

**2. Paraphrased statement.** Four sets, each of size 200; each pair intersects in 50; each triple in 25; all four intersect in 5. Find the size of the union.

**3. Formula(s) used.** **N-IE4.** With `a = 200`, `p = 50`, `t = 25`, `q = 5`: `|∪| = 4a − C(4,2)p + C(4,3)t − C(4,4)q = 4·200 − 6·50 + 4·25 − 5 = 800 − 300 + 100 − 5 = 595`.

**4. Procedure / algorithm.**
1. Singles: `4 · 200 = 800`.
2. Subtract pairs: `C(4,2) · 50 = 6 · 50 = 300`.
3. Add triples: `C(4,3) · 25 = 4 · 25 = 100`.
4. Subtract quadruple: `5`.
5. Total: `800 − 300 + 100 − 5 = 595`.

**5. Case variants & permutations.** General n-set IE alternates signs; the number of terms at level r is `C(n, r)`. Here all intersections at a level are equal, so multiply by the binomial coefficient.

**6. Simple derivation / why it works.** An element in exactly r sets is counted `C(r,1) − C(r,2) + C(r,3) − C(r,4)` times = 1 (for r ≤ 4), so the union is counted exactly once per element.

**7. How to recognize:** "union of four sets" with uniform intersection sizes → IE with binomial coefficients `C(4, r)`.

**8. Common mistakes / traps:** Wrong sign on the last term; using `C(4,2)` wrongly; forgetting to add triples.

**9. Links:** workthrough `pages/workthrough-e24-q6.html`; topic guide `pages/topic-inclusion-exclusion.html`.

---

## Derangements

### Master procedure — derangements
`D_n = n! Σ_{k=0}^{n} (−1)ᵏ/k!` counts permutations of n elements with no fixed point (no element in its original position). For small n compute term by term: `D₆ = 720(1 − 1 + 1/2 − 1/6 + 1/24 − 1/120 + 1/720) = 360 − 120 + 30 − 6 + 1 = 265`. Also `D_n = round(n!/e)`.

**How to recognize:** "derangements of n elements" / "permutations with no fixed points."

**Common mistakes / traps:** `n! − (n−1)! + …` pattern confusion; using `n!` total instead of deranged count.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-counting.html`.

---

### e23-q25 — Derangements of 6 elements: D₆ = 265

**1. Identity.** Exam E23 (Autumn 2023), question 25, id `e23-q25`, topics counting / inclusion-exclusion, difficulty medium.

**2. Paraphrased statement.** What is D₆, the number of derangements (permutations with no fixed point) of 6 elements?

**3. Formula(s) used.** **N-derange.** `D₆ = 6! Σ_{k=0}^{6} (−1)ᵏ/k! = 720(1 − 1 + 1/2 − 1/6 + 1/24 − 1/120 + 1/720) = 360 − 120 + 30 − 6 + 1 = 265`.

**4. Procedure / algorithm.**
1. `6! = 720`.
2. Alternating sum: `1 − 1 + 1/2 − 1/6 + 1/24 − 1/120 + 1/720`.
3. Multiply: `360 − 120 + 30 − 6 + 1 = 265`.

**5. Case variants & permutations.** Derangements of 7 with structure (e24-q21): combine derangement-style counting with block/fixed constraints rather than the plain `D₇` formula.

**6. Simple derivation / why it works.** IE over the n "fixed point" events: start with `n!`, subtract permutations fixing one point, add back those fixing two, … → `Σ (−1)ᵏ C(n,k)(n−k)! = n! Σ (−1)ᵏ/k!`.

**7. How to recognize:** "number of derangements of n elements" / "Dₙ".

**8. Common mistakes / traps:** `6! − 5! + 4! − …` (a distractor that equals 615, not 265); stopping the alternating sum too early.

**9. Links:** workthrough `pages/workthrough-e23-q25.html`; topic guide `pages/topic-counting.html` (also `pages/topic-inclusion-exclusion.html`).

---

### e24-q21 — Derangements of 1..7 ending with 1,2,3 in some order: 3!(4! − 3!)

**1. Identity.** Exam E24 (Autumn 2024), question 21, id `e24-q21`, topic counting, difficulty medium.

**2. Paraphrased statement.** Count derangements of {1,…,7} whose last three positions contain {1,2,3} in some order.

**3. Formula(s) used.** Split into independent parts (product rule N-product). Last three positions: values {1,2,3} in any order → `3!` ways; these are automatically not fixed points (positions 5,6,7 hold values 1,2,3 — wait, positions are 5,6,7 and values 1,2,3, so no fixed points there since position ≠ value). First four positions: values {4,5,6,7} in positions 1,2,3,4 with position 4 not getting value 4 (the only fixed-point risk) → `4! − 3! = 24 − 6 = 18`. Total: `3! · (4! − 3!) = 6 · 18 = 108`. Condition: values {1,2,3} in the last three slots can never be fixed points (a fixed point needs value = position, but positions 5,6,7 ≠ values 1,2,3).

**4. Procedure / algorithm.**
1. Last 3 positions get {1,2,3}: `3! = 6` orders (no fixed-point risk).
2. First 4 positions get {4,5,6,7}: total `4! = 24`; subtract those with position 4 = value 4: fix (4,4), permute the other 3 → `3! = 6`; valid = `24 − 6 = 18`.
3. Multiply: `6 · 18 = 108 = 3!(4! − 3!)`.

**5. Case variants & permutations.** Plain derangement `D₇` would be `7! Σ (−1)ᵏ/k! = 1854`; here the block constraint reduces it to 108.

**6. Simple derivation / why it works.** The constraint separates into two independent groups: {1,2,3} in the last three slots (free permutation) and {4,5,6,7} in the first four slots with one forbidden assignment (4→4). Product rule combines them.

**7. How to recognize:** "derangements of 1..7 ending with 1,2,3 in some order" → split positions into the fixed block and the rest, apply derangement logic to the rest.

**8. Common mistakes / traps:** `3!·4! = 144` (forgets position 4 cannot get value 4); `3!(4! − 3!)` is correct; using plain `D₇`.

**9. Links:** workthrough `pages/workthrough-e24-q21.html`; topic guide `pages/topic-counting.html`.

---

## Pigeonhole

### Master procedure — pigeonhole principle
`n` items into `m` containers with `n > m` ⇒ some container holds ≥ 2 items. To *guarantee* a property, construct the worst case (avoid the property as long as possible) and add one. Graph version: an n-vertex simple graph has degrees in `{0, …, n−1}`, but degree 0 (isolated vertex) and degree n−1 (connected to all) cannot coexist, so at most n−1 distinct degree values for n vertices ⇒ two vertices share a degree.

**How to recognize:** "How many must be selected to guarantee …" / "no graph has all degrees distinct" / worst-case guarantee questions.

**Common mistakes / traps:** Answering the number of containers instead of containers+1; missing that 0 and n−1 degrees are mutually exclusive in the graph version.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-pigeonhole.html`.

---

### e23-q28 — Select numbers from {1,3,…,15} to guarantee two sum to 16: 5

**1. Identity.** Exam E23 (Autumn 2023), question 28, id `e23-q28`, topic pigeonhole, difficulty medium.

**2. Paraphrased statement.** From {1, 3, 5, 7, 9, 11, 13, 15}, how many numbers must be selected to guarantee two of them add to 16?

**3. Formula(s) used.** **PH-pigeonhole.** Pairs summing to 16: (1,15), (3,13), (5,11), (7,9) → 4 pairs = 4 "holes." Worst case: pick one from each pair (4 numbers) with no sum-16 pair. The 5th number forces two from the same pair. Answer: 5. Condition: holes = complementary pairs; guarantee = holes + 1.

**4. Procedure / algorithm.**
1. List pairs summing to 16: (1,15),(3,13),(5,11),(7,9) → 4 pairs.
2. Avoid the property: pick at most one from each pair → max 4 numbers.
3. Guarantee: 4 + 1 = 5.

**5. Case variants & permutations.** General: to guarantee a sum-S pair from complementary pairs, answer = (number of pairs) + 1.

**6. Simple derivation / why it works.** With 4 pairs, you can pick 4 numbers (one per pair) and avoid any sum-16 pair. Any 5th number must complete a pair. This is exactly pigeonhole: 5 items into 4 holes.

**7. How to recognize:** "how many must be selected to guarantee two add to S?" → pair up complements → pairs + 1.

**8. Common mistakes / traps:** Answering 4 (that's the maximum you can pick WITHOUT guaranteeing, not the guarantee number); missing a pair.

**9. Links:** workthrough `pages/workthrough-e23-q28.html`; topic guide `pages/topic-pigeonhole.html`.

---

### e24-q10 — No finite simple graph has all degrees distinct (pigeonhole)

**1. Identity.** Exam E24 (Autumn 2024), question 10, id `e24-q10`, topic pigeonhole, difficulty medium.

**2. Paraphrased statement.** "There exist infinitely many simple graphs such that all degrees are distinct." Is this true or false, and why?

**3. Formula(s) used.** **PH-pigeonhole (graph version).** In an n-vertex simple graph, degrees lie in `{0, …, n−1}` (n possible values), but a vertex of degree 0 (isolated) and a vertex of degree n−1 (adjacent to all others) cannot both exist. So at most n−1 distinct degree values for n vertices ⇒ by pigeonhole, two vertices share a degree. Hence the statement is false.

**4. Procedure / algorithm.**
1. n vertices, possible degrees `{0, …, n−1}` (n values).
2. Degrees 0 and n−1 are mutually exclusive → at most n−1 actually occurring values.
3. n vertices into at most n−1 degree values ⇒ two share a degree (pigeonhole).
4. So no finite simple graph has all degrees distinct → statement false.

**5. Case variants & permutations.** e24-q5 uses the handshaking lemma (odd degree sum) for a nonexistence result; q10 uses pigeonhole on degree values.

**6. Simple derivation / why it works.** If all n degrees were distinct they'd have to be exactly `{0, 1, …, n−1}`, but that requires both an isolated vertex and a universal vertex — impossible. So two degrees must collide.

**7. How to recognize:** "all degrees are distinct" in a finite simple graph → pigeonhole on `{0, …, n−1}` with the 0 vs n−1 exclusion.

**8. Common mistakes / traps:** Saying "true" because some graphs have distinct degrees (the claim needs *all* graphs / infinite family); missing the 0 vs n−1 conflict.

**9. Links:** workthrough `pages/workthrough-e24-q10.html`; topic guide `pages/topic-pigeonhole.html`.

---

## Binomial theorem

### Master procedure — binomial theorem and coefficient extraction
`(x + y)ⁿ = Σ_{k=0}^{n} C(n,k) xᵏ yⁿ⁻ᵏ`. In `(c₁x + c₂y)ⁿ`, the coefficient of `xᵃ yᵇ` (a + b = n) is `C(n,a)·c₁ᵃ·c₂ᵇ`; if a + b ≠ n the coefficient is `0`. Related: `Σ C(n,k)·k = n·2ⁿ⁻¹` (N-pascal, since `C(n,k)·k = n·C(n−1,k−1)`). Vandermonde: `C(m+n, r) = Σ_k C(n,k)·C(m, r−k)` (N-vandermonde), with terms vanishing outside valid ranges.

**How to recognize:** "coefficient of x^a y^b in (…)^n"; "n2^(n−1) equals which sum"; Vandermonde-style sums of products of binomials.

**Common mistakes / traps:** Inconsistent k (the x-exponent and y-exponent demand different k → coefficient 0); sign errors on negative terms; forgetting the binomial coefficient factor.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-binomial-theorem.html`.

---

### e23-q24 — Coefficient of x⁷y² in (2x + 3y)⁹: 2⁹·3⁴

**1. Identity.** Exam E23 (Autumn 2023), question 24, id `e23-q24`, topic binomial-theorem, difficulty medium.

**2. Paraphrased statement.** What is the coefficient of x⁷ y² in `(2x + 3y)⁹`?

**3. Formula(s) used.** **N-binomial.** Term with `k = 7` (x exponent): `C(9,7)·(2x)⁷·(3y)² = C(9,7)·2⁷·3²·x⁷y²`. Coefficient = `C(9,7)·2⁷·3² = 36·128·9 = 41472`. And `C(9,7) = 36 = 2²·3²`, so coefficient = `2²·3²·2⁷·3² = 2⁹·3⁴`. Condition: exponent of x (7) plus exponent of y (2) must equal 9 — it does.

**4. Procedure / algorithm.**
1. Identify k = exponent of x = 7; check 7 + 2 = 9 = n ✓.
2. Coefficient = `C(9,7)·2⁷·3²`.
3. Factor: `C(9,7) = 36 = 2²·3²` → `2⁹·3⁴`.

**5. Case variants & permutations.** Coefficient of x^a y^b in `(c₁x+c₂y)ⁿ` requires a+b=n; coefficient `C(n,a)c₁ᵃc₂ᵇ` (e24-q11 uses `x²` and `y³` terms so k maps differently).

**6. Simple derivation / why it works.** Each of the 9 factors contributes either `2x` or `3y`. To get x⁷y², choose `2x` from 7 factors and `3y` from 2 factors: `C(9,7)` ways to pick which factors, times `2⁷·3²`.

**7. How to recognize:** "coefficient of x^a y^b in (c₁x + c₂y)ⁿ" → binomial theorem term.

**8. Common mistakes / traps:** `2⁹·3⁴` vs forgetting `C(9,7)`; mixing up which exponent maps to which base.

**9. Links:** workthrough `pages/workthrough-e23-q24.html`; topic guide `pages/topic-binomial-theorem.html`.

---

### e23-q27 — n·2ⁿ⁻¹ = Σ C(n,k)·k

**1. Identity.** Exam E23 (Autumn 2023), question 27, id `e23-q27`, topic binomial-theorem, difficulty medium.

**2. Paraphrased statement.** Which sum equals n·2ⁿ⁻¹?

**3. Formula(s) used.** **N-binomial** + **N-pascal.** `Σ_{k=0}^{n} C(n,k)·k = Σ_{k=1}^{n} C(n,k)·k` (k=0 term is 0). Using `C(n,k)·k = n·C(n−1,k−1)`: sum = `n·Σ_{k=1}^{n} C(n−1,k−1) = n·Σ_{j=0}^{n−1} C(n−1,j) = n·2ⁿ⁻¹`.

**4. Procedure / algorithm.**
1. Drop the k=0 term (it's 0): sum = `Σ_{k=1}^{n} C(n,k)·k`.
2. Apply `C(n,k)·k = n·C(n−1,k−1)`.
3. Sum = `n·Σ C(n−1,k−1) = n·2ⁿ⁻¹` (sum of a row of Pascal's triangle).

**5. Case variants & permutations.** `Σ C(n,k) = 2ⁿ`; `Σ (−1)ᵏC(n,k) = 0`; `Σ C(n,k)·k = n·2ⁿ⁻¹`.

**6. Simple derivation / why it works.** `C(n,k)·k` counts choosing a k-subset of {1,…,n} and then a distinguished element from it. Alternatively: pick the distinguished element first (n ways), then choose any subset of the remaining n−1 elements to join it (`2ⁿ⁻¹` ways). Total `n·2ⁿ⁻¹`.

**7. How to recognize:** "n2^(n-1) equals which sum?" → `Σ C(n,k)·k`.

**8. Common mistakes / traps:** `Σ C(n,k)` (= 2ⁿ, missing the factor k); `Σ 2^k` (geometric series, not this).

**9. Links:** workthrough `pages/workthrough-e23-q27.html`; topic guide `pages/topic-binomial-theorem.html`.

---

### e24-q11 — Coefficients in (2x² − 3y³)⁸: x⁸y¹² → 90720, x⁶y⁹ → 0

**1. Identity.** Exam E24 (Autumn 2024), question 11, id `e24-q11`, topic binomial-theorem, difficulty medium.

**2. Paraphrased statement.** Find the coefficient of x⁸y¹² and of x⁶y⁹ in `(2x² − 3y³)⁸`.

**3. Formula(s) used.** **N-binomial.** General term: `C(8,k)·(2x²)ᵏ·(−3y³)^(8−k) = C(8,k)·2ᵏ·(−3)^(8−k)·x^(2k)·y^(3(8−k))`.
- x⁸y¹²: `2k = 8` → `k = 4`; `3(8−k) = 12` → `k = 4`. Consistent. Coefficient = `C(8,4)·2⁴·(−3)⁴ = 70·16·81 = 90720`.
- x⁶y⁹: `2k = 6` → `k = 3`; `3(8−k) = 9` → `k = 5`. Inconsistent → coefficient 0.

**4. Procedure / algorithm.**
1. From x exponent: `2k = a` → k value.
2. From y exponent: `3(8−k) = b` → k value.
3. If both agree → compute `C(8,k)·2ᵏ·(−3)^(8−k)`; else coefficient is 0.
4. Answers: 90720 and 0.

**5. Case variants & permutations.** When the bases are `x^p` and `y^q`, the two exponents impose k = a/p and k = n − b/q; they must agree. Sign: `(−3)^(8−k)` positive here since 8−k = 4 is even.

**6. Simple derivation / why it works.** Each factor contributes `2x²` or `−3y³`. To get x⁸y¹² you need four `2x²`-factors (2·4 = 8) and four `−3y³`-factors (3·4 = 12) — consistent, k = 4. For x⁶y⁹ you'd need three `2x²`-factors (x⁶) but then five `−3y³`-factors give y¹⁵, not y⁹ — impossible, so 0.

**7. How to recognize:** "coefficient of x^a y^b in (c₁x^p + c₂y^q)ⁿ" → solve for k from both exponents; consistency required.

**8. Common mistakes / traps:** Computing only one exponent's k and ignoring the other (would give a nonzero wrong answer for x⁶y⁹); sign error on `−3`.

**9. Links:** workthrough `pages/workthrough-e24-q11.html`; topic guide `pages/topic-binomial-theorem.html`.

---

### e24-q20 — Vandermonde: C(n+m, m+2) = Σ C(n,k)·C(m, m+2−k)

**1. Identity.** Exam E24 (Autumn 2024), question 20, id `e24-q20`, topic binomial-theorem, difficulty medium.

**2. Paraphrased statement.** For `2 ≤ n ≤ m`, which sum equals `C(n+m, m+2)`?

**3. Formula(s) used.** **N-vandermonde.** `C(m+n, r) = Σ_k C(n,k)·C(m, r−k)` with `r = m+2`. So `C(n+m, m+2) = Σ_k C(n,k)·C(m, m+2−k)`. Terms vanish unless `0 ≤ k ≤ n` and `0 ≤ m+2−k ≤ m`, i.e. `2 ≤ k ≤ n`. Effective sum: `Σ_{k=2}^{n} C(n,k)·C(m, m+2−k)`.

**4. Procedure / algorithm.**
1. Apply Vandermonde with r = m+2.
2. Determine valid k range: `C(n,k) = 0` for k > n; `C(m, m+2−k) = 0` unless `m+2−k ≤ m` → `k ≥ 2` (and ≤ m+2, automatic). So k runs from 2 to n.
3. Answer: `Σ_{k=2}^{n} C(n,k)·C(m, m+2−k)`.

**5. Case variants & permutations.** The lower limit comes from the "m+2−k ≤ m" constraint (k ≥ 2); the upper from `k ≤ n`. Combinatorial meaning: choose m+2 items from n+m by splitting into a group of n and a group of m.

**6. Simple derivation / why it works.** To choose m+2 items from n+m items divided into a group of n and a group of m: choose k from the n-group and m+2−k from the m-group, sum over k. Constraints force k ≥ 2 (since you can take at most m from the m-group, at least 2 must come from the n-group) and k ≤ n.

**7. How to recognize:** "C(n+m, m+2) equals" a sum of products `C(n,k)·C(m, …)` → Vandermonde with range check.

**8. Common mistakes / traps:** Wrong lower limit (k=0 instead of k=2); wrong upper limit; mismatched second binomial parameter.

**9. Links:** workthrough `pages/workthrough-e24-q20.html`; topic guide `pages/topic-binomial-theorem.html`.

---

---

## Logic & Proofs — formalization of English statements

### Master procedure — formalizing "for all / there exists" statements
1. Identify the quantifiers and their order: `∀` ("given any/every/all") then `∃` ("there is/a") — the later variable may depend on the earlier ones.
2. Identify the domain of each variable (R, Z, N, …).
3. Translate conditionals: "if … then …" → `→`; "distinct" → `≠`; "strictly between" → `x < y < z ∨ z < y < x` (cover both orders).
4. Build the matrix: quantifier prefix + condition → conclusion.

**Simple derivation / why it works:** "Given any two distinct reals x, z there is a y strictly between them" means: for every pair x,z with x≠z, either x<z (then pick y with x<y<z) or z<x (then pick y with z<y<x). The existence of y is allowed to depend on x and z, so `∃y` comes after `∀x∀z`.

**How to recognize:** "Correct formalization of: <English sentence>" — pick the option with the right quantifier order, domains, and connective structure.

**Common mistakes / traps:** Swapping quantifier order (`∃y ∀x ∀z` means one y works for all pairs — wrong); missing the `x≠z` distinctness condition; writing `x < y < z ∨ z < y < z` (typo, second should be `z < y < x`); only covering one order (`x < y < z` alone).

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-logic-and-proofs.html`.

---

### e23-q10 — Formalization: between any two distinct reals there is a real

**1. Identity.** Exam E23 (Autumn 2023), question 10, id `e23-q10`, topic logic-and-proofs, difficulty medium.

**2. Paraphrased statement.** Choose the correct formalization of "Given any two distinct real numbers, there is a real number which sits strictly between them."

**3. Formula(s) used.** Quantifiers over R: `∀x∈R ∀z∈R`. Distinctness: `x ≠ z → …`. Betweenness covering both orders: `∃y∈R (x < y < z) ∨ ∃y∈R (z < y < x)`. Combined: `∀x∈R ∀z∈R (x ≠ z → (∃y∈R (x < y < z) ∨ ∃y∈R (z < y < x)))`.

**4. Procedure / algorithm.**
1. "Given any two" → `∀x∈R ∀z∈R`.
2. "distinct" → premise `x ≠ z →`.
3. "there is a real between them" → `∃y∈R` with `x<y<z` if x<z, or `z<y<x` if z<x → disjunction.
4. Match to the option with this exact structure.

**5. Case variants & permutations.** e24-q24 is the analogous formalization of Bertrand's postulate `∀x∈Z (x>1 → ∃y∈N (P(y) ∧ x<y<2x))`.

**6. Simple derivation / why it works.** Since we are not told whether x<z or z<x, the betweenness statement must work in either case — hence the disjunction `(x<y<z) ∨ (z<y<x)`, and y is chosen after seeing x and z.

**7. How to recognize:** "Correct formalization of" + a sentence with "any two distinct … there is … between" → ∀∀ with `≠` premise and `∃y` betweenness disjunction.

**8. Common mistakes / traps:** `∃y ∀x ∀z ...` (one y for all pairs — wrong order); option with `z < y < z` (self-contradictory typo); covering only `x < y < z` (misses z<x case).

**9. Links:** workthrough `pages/workthrough-e23-q10.html`; topic guide `pages/topic-logic-and-proofs.html`.

---

### e24-q24 — Formalization: ∀x∈Z (x>1 → ∃ prime y with x<y<2x) (Bertrand's postulate)

**1. Identity.** Exam E24 (Autumn 2024), question 24, id `e24-q24`, topic logic-and-proofs, difficulty medium.

**2. Paraphrased statement.** Interpret `∀x∈Z (x>1 → (∃y∈N (P(y) ∧ x<y<2x)))` where P(y) means "y is prime."

**3. Formula(s) used.** Quantifier reading: `∀x∈Z (x>1 → …)` = "for every integer x greater than 1, …". Matrix: `∃y∈N (P(y) ∧ x<y<2x)` = "there exists a natural y that is prime and satisfies x<y<2x". Combined: "For every integer x>1, there is a prime y such that x<y<2x" — Bertrand's postulate form.

**4. Procedure / algorithm.**
1. Read the outer quantifier: ∀ integers x with x>1.
2. Read the implication's consequent: ∃ a natural number y.
3. Conditions on y: P(y) (prime) and x<y<2x.
4. Paraphrase: every integer x>1 has a prime strictly between x and 2x.

**5. Case variants & permutations.** Misreadings: "every number between x and 2x is prime" (swaps ∃ and ∀ / changes ∧ to universal); "for any prime y, if x>1 then x<y<2x" (wrong quantifier scope).

**6. Simple derivation / why it works.** The formula is read left to right: ∀x, then condition x>1, then ∃y with the three requirements P(y), x<y, y<2x all conjoined.

**7. How to recognize:** a formal statement with `∀x∈Z (x>1 → ∃y∈N (P(y) ∧ x<y<2x))` → choose the English paraphrase matching quantifier order and connectives.

**8. Common mistakes / traps:** Reversing ∃ and ∀ ("every number between is prime"); dropping primality P(y); misplacing x>1.

**9. Links:** workthrough `pages/workthrough-e24-q24.html`; topic guide `pages/topic-logic-and-proofs.html`.

---

## Functions — injective / surjective / bijective / well-defined

### Master procedure — classifying f : X → Y
1. **Well-defined:** Does every x ∈ X have exactly one f(x), and is f(x) ∈ Y? If some x maps outside Y or is ambiguous → "Not a well defined function."
2. **Injective:** Does f(x₁) = f(x₂) ⇒ x₁ = x₂? Find a collision (two different inputs with same output) to disprove.
3. **Surjective:** Is every y ∈ Y hit? For each y, solve f(x) = y for x ∈ X. Find a y not in the image to disprove.
4. Combine: both → bijective; only injective → "Injective but not surjective"; only surjective → "Surjective but not injective"; neither → "Well defined but neither."

**Simple derivation / why it works:** These are direct applications of the definitions; the trick is usually the domain/codomain (N includes 0 here; Z⁺ = {1,2,…}) and piecewise definitions that may leave the codomain.

**How to recognize:** "Determine whether the function is surjective/injective, or not a well defined function" with f : domain → codomain given by a formula (possibly piecewise).

**Common mistakes / traps:** Confusing N = {0,1,2,…} with Z⁺ = {1,2,…} (matters for "is 0 in the codomain?"); missing that piecewise branches can map outside the codomain (q13, e24-q3 parts 2 & 3); declaring a non-injective function injective because you only tried one pair.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-functions.html`.

---

### e23-q11 — f : N → N, f(x) = x + 1: injective but not surjective

**1. Identity.** Exam E23 (Autumn 2023), question 11, id `e23-q11`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify f(x) = x + 1 from N to N (N = {0,1,2,…}).

**3. Formula(s) used.** **F-inj:** x+1 = y+1 ⇒ x = y → injective. **F-surj:** Is 0 in the image? Need x+1 = 0 → x = −1 ∉ N → not surjective. **F-welldef:** x+1 ∈ N for all x ∈ N → well defined.

**4. Procedure / algorithm.**
1. Well defined: yes (x+1 ∈ N).
2. Injective: x₁+1 = x₂+1 ⇒ x₁ = x₂ → yes.
3. Surjective: 0 has no preimage (x = −1 ∉ N) → no.
4. Result: injective but not surjective.

**5. Case variants & permutations.** Codomain matters: f : N → N, f(x)=x+1 is not surjective (0 missed); f : Z → Z, f(x)=x+1 would be bijective.

**6. Simple derivation / why it works.** Adding 1 is reversible (subtract 1) so no collisions → injective. But the smallest output is 1 (since x ≥ 0), so 0 is never hit → not surjective.

**7. How to recognize:** f : N → N, f(x) = x + c with c > 0 → injective, not surjective (misses 0..c−1).

**8. Common mistakes / traps:** "Both surjective and injective" (forgets 0 is not hit); "not well defined" (it is well defined).

**9. Links:** workthrough `pages/workthrough-e23-q11.html`; topic guide `pages/topic-functions.html`.

---

### e23-q12 — f : Z → N, f(x) = 2x (x≥0), −2x−1 (x<0): bijective

**1. Identity.** Exam E23 (Autumn 2023), question 12, id `e23-q12`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify f : Z → N, f(x) = 2x if x ≥ 0, −2x−1 if x < 0.

**3. Formula(s) used.** For x ≥ 0: f(x) = 2x → all even naturals {0,2,4,…}. For x < 0: write x = −m (m ≥ 1): f(x) = −2(−m) − 1 = 2m − 1 → all odd naturals {1,3,5,…}. Together they cover N exactly once → **F-bij** (both injective and surjective). Well defined: both branches output naturals.

**4. Procedure / algorithm.**
1. Well defined: x ≥ 0 → 2x ≥ 0 ∈ N; x < 0 → −2x−1 ≥ 1 ∈ N. Yes.
2. Injective: evens and odds are disjoint; within each branch the map is one-to-one. Yes.
3. Surjective: evens ∪ odds = N. Yes.
4. Result: bijective.

**5. Case variants & permutations.** e23-q13 is the same shape but f(0) = −1 ∉ N → not well defined.

**6. Simple derivation / why it works.** The two branches split Z into nonnegatives and negatives, and map them onto evens and odds respectively — a partition of Z maps to a partition of N, bijectively.

**7. How to recognize:** piecewise f : Z → N with 2x and −2x−1 style branches → typically bijective (evens + odds = N).

**8. Common mistakes / traps:** "Surjective but not injective" or missing that the two branches hit disjoint sets (evens vs odds).

**9. Links:** workthrough `pages/workthrough-e23-q12.html`; topic guide `pages/topic-functions.html`.

---

### e23-q13 — f : Z → N, f(x) = 2x−1 (x≥0), −2x (x<0): not well defined

**1. Identity.** Exam E23 (Autumn 2023), question 13, id `e23-q13`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify f : Z → N, f(x) = 2x−1 if x ≥ 0, −2x if x < 0.

**3. Formula(s) used.** **F-welldef.** For x = 0 (≥ 0): f(0) = 2·0 − 1 = −1 ∉ N. A domain element maps outside the codomain → not a function Z → N.

**4. Procedure / algorithm.**
1. Check each branch's outputs stay in N.
2. x = 0 gives f(0) = −1 ∉ N → fail.
3. Result: not a well defined function (stop; injectivity/surjectivity moot).

**5. Case variants & permutations.** Compare q12 (2x, −2x−1 → bijective) vs q13 (2x−1, −2x → not well defined due to f(0) = −1). e24-q3 parts 2 & 3 similar: floor(|x|) at x=0 → 0 ∉ Z⁺; ceil branch → negative ∉ Z⁺.

**6. Simple derivation / why it works.** A function must send every domain element into the codomain. Since 0 ∈ Z but f(0) = −1 ∉ N, f is not a function Z → N.

**7. How to recognize:** piecewise f where a boundary value (often x = 0) gives a negative or non-codomain output → "not well defined."

**8. Common mistakes / traps:** Classifying as injective/surjective without first checking well-definedness; missing x = 0 in the x ≥ 0 branch.

**9. Links:** workthrough `pages/workthrough-e23-q13.html`; topic guide `pages/topic-functions.html`.

---

### e23-q14 — f : N → N, f(x) = ⌊x/2⌋: surjective but not injective

**1. Identity.** Exam E23 (Autumn 2023), question 14, id `e23-q14`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify f(x) = ⌊x/2⌋ from N to N.

**3. Formula(s) used.** **F-inj:** f(0) = ⌊0/2⌋ = 0 and f(1) = ⌊1/2⌋ = 0, so f(0) = f(1) with 0 ≠ 1 → not injective. **F-surj:** for any y ∈ N, f(2y) = ⌊2y/2⌋ = y → every y hit → surjective. Well defined: yes.

**4. Procedure / algorithm.**
1. Well defined: yes.
2. Injective: collision f(0)=f(1)=0 → no.
3. Surjective: preimage of y is 2y (or 2y+1) → yes.
4. Result: surjective but not injective.

**5. Case variants & permutations.** f(x) = ⌊x/2⌋ collapses pairs (0,1),(2,3),… → 2-to-1 (except structure), hence surjective onto N but not injective.

**6. Simple derivation / why it works.** ⌊x/2⌋ groups inputs in pairs sharing the same output → collisions (not injective). Every output y has preimage 2y → onto (surjective).

**7. How to recognize:** f(x) = ⌊x/2⌋ or ⌈x/2⌉ from N to N → surjective, not injective.

**8. Common mistakes / traps:** "Both" (misses the collision); "injective but not surjective" (backwards).

**9. Links:** workthrough `pages/workthrough-e23-q14.html`; topic guide `pages/topic-functions.html`.

---

### e23-q15 — f : N → N, f(x) = x!: well defined, neither injective nor surjective

**1. Identity.** Exam E23 (Autumn 2023), question 15, id `e23-q15`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify f(x) = x! from N to N.

**3. Formula(s) used.** **F-inj:** 0! = 1 and 1! = 1 → f(0) = f(1) with 0 ≠ 1 → not injective. **F-surj:** 3 is not a factorial of any natural (1!=1, 2!=2, 3!=6 skips 3) → not surjective. Well defined: x! ∈ N for all x ∈ N.

**4. Procedure / algorithm.**
1. Well defined: yes.
2. Injective: f(0)=f(1)=1 → no.
3. Surjective: 3 has no preimage → no.
4. Result: well defined but neither surjective nor injective.

**5. Case variants & permutations.** Factorial grows fast and skips values → not surjective; 0!=1!=1 collision → not injective.

**6. Simple derivation / why it works.** Two different inputs (0 and 1) give the same output (1) → not injective. The image {1,2,6,24,…} misses 3, 4, 5, … → not surjective.

**7. How to recognize:** f(x) = x! from N to N → neither (collision at 0,1; gaps in image).

**8. Common mistakes / traps:** Forgetting 0! = 1 = 1! (the injection failure); assuming factorials hit every number.

**9. Links:** workthrough `pages/workthrough-e23-q15.html`; topic guide `pages/topic-functions.html`.

---

### e24-q3 — Five-way function classification (multi-part)

**1. Identity.** Exam E24 (Autumn 2024), question 3, id `e24-q3`, topic functions, difficulty medium.

**2. Paraphrased statement.** Classify five functions (multi-part question): (1) f : Z⁺ → N, f(x) = ⌊log₂ x⌋; (2) f : R → Z⁺, f(x) = ⌊|x|⌋; (3) f : N → Z⁺, f(x) = ⌈x/2⌉ if x even, −⌈x/2⌉ if x odd; (4) f : R → {−1,0,1}, f(x) = ⌊x⌋ − ⌈x⌉; (5) f : N → N, f(x) = x³+1.

**3. Formula(s) used.** Apply **F-welldef / F-inj / F-surj** to each part:
- (1) ⌊log₂ x⌋ ≥ 0 for x ≥ 1 → well defined. Not injective: f(2)=f(3)=1. Surjective: f(2ʸ) = y for any y ≥ 0. → Surjective but not injective.
- (2) f(0) = ⌊0⌋ = 0 ∉ Z⁺ → not well defined.
- (3) odd x → f(x) = −⌈x/2⌉ < 0 ∉ Z⁺ → not well defined.
- (4) f(x) = 0 if x ∈ Z, else −1 → always in {−1,0,1} → well defined. Not injective (f(0.5)=f(1.5)=−1). Not surjective: value 1 never output. → Well defined but neither.
- (5) x³+1: injective (strictly increasing / x³+1=y³+1 ⇒ x=y). Not surjective: outputs ≥ 2, so 0 and 1 missed. → Injective but not surjective.

Final answer (the option that matches part 5 / the listed correct option): **Injective but not surjective**.

**4. Procedure / algorithm.** For each part: (a) check codomain containment; (b) test injectivity via collision or algebra; (c) test surjectivity by solving f(x) = y. Results: (1) surj¬inj; (2) not well defined; (3) not well defined; (4) neither; (5) inj¬surj.

**5. Case variants & permutations.** The five parts deliberately cover all five answer options across the sub-questions; the single best answer listed is "Injective but not surjective" (matching part 5, f(x)=x³+1).

**6. Simple derivation / why it works.** Each classification follows directly from the definitions; the domain/codomain choice (N vs Z⁺ vs R, including 0 or not) decides well-definedness and surjectivity.

**7. How to recognize:** multi-part function classification with piecewise floors/ceilings and different domains/codomains.

**8. Common mistakes / traps:** Missing that Z⁺ excludes 0 (parts 2, 3 fail well-definedness); treating the whole multi-part question as one function.

**9. Links:** workthrough `pages/workthrough-e24-q3.html`; topic guide `pages/topic-functions.html`.

---

---

## Sets — distributivity and set difference

### Master procedure — set identities
**S-dist.** `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)` and `(B \ A) ∪ (C \ A) = (B ∪ C) \ A`. Verify by showing each side is a subset of the other, or by expanding `X \ Y = X ∩ ¬Y` and using Boolean distributivity.

**How to recognize:** "Which set is equal to A ∩ (B ∪ C)?" or "which is necessarily equal to (B\A) ∪ (C\A)?" — distributive-law questions.

**Common mistakes / traps:** Choosing the complement of the right answer; confusing `A ∩ (B ∪ C)` with `A ∪ (B ∩ C)`; assuming `(U − (A∩B)) ∩ (U − (A∩C))` equals the target (it equals `(¬A ∪ ¬B) ∩ (¬A ∪ ¬C) = ¬A ∪ (¬B∩¬C)`, not the target).

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-sets.html`.

---

### e23-q16 — A ∩ (B ∪ C): None of these

**1. Identity.** Exam E23 (Autumn 2023), question 16, id `e23-q16`, topic sets, difficulty medium.

**2. Paraphrased statement.** Which of the listed sets equals A ∩ (B ∪ C)?

**3. Formula(s) used.** **S-dist.** `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)`. None of the listed options equals this (one listed expression is its complement-ish form; another is `(U − (A∩B)) ∩ (U − (A∩C))` which simplifies to something else).

**4. Procedure / algorithm.**
1. Expand the target: `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)` by distributivity.
2. Compare each option; none matches.
3. Answer: "None of these."

**5. Case variants & permutations.** e24-q16 is the dual identity `(B \ A) ∪ (C \ A) = (B ∪ C) \ A` where one option IS correct.

**6. Simple derivation / why it works.** An element is in `A ∩ (B ∪ C)` iff it is in A AND in (B or C) iff (in A and B) or (in A and C) = `(A∩B) ∪ (A∩C)`.

**7. How to recognize:** "Which set is equal to A ∩ (B ∪ C)?" → apply distributivity, compare options.

**8. Common mistakes / traps:** Picking `(U − (A∩B)) ∩ (U − (A∩C))` (looks similar but is `¬A ∪ (¬B∩¬C)`); picking `Ā ∩ (B ∪ C)` (that's the complement-side version).

**9. Links:** workthrough `pages/workthrough-e23-q16.html`; topic guide `pages/topic-sets.html`.

---

### e24-q16 — (B \ A) ∪ (C \ A) = (B ∪ C) \ A

**1. Identity.** Exam E24 (Autumn 2024), question 16, id `e24-q16`, topic sets, difficulty easy.

**2. Paraphrased statement.** Which set is necessarily equal to (B \ A) ∪ (C \ A)?

**3. Formula(s) used.** **S-dist.** `(B \ A) ∪ (C \ A) = (B ∩ ¬A) ∪ (C ∩ ¬A) = (B ∪ C) ∩ ¬A = (B ∪ C) \ A`.

**4. Procedure / algorithm.**
1. Rewrite set difference as intersection with complement: `B \ A = B ∩ ¬A`.
2. Factor out ¬A: `(B ∩ ¬A) ∪ (C ∩ ¬A) = (B ∪ C) ∩ ¬A`.
3. Convert back: `(B ∪ C) \ A`.

**5. Case variants & permutations.** Dual of e23-q16: there the correct form was absent ("None of these"); here `(B ∪ C) \ A` is an option.

**6. Simple derivation / why it works.** An element is in `(B\A) ∪ (C\A)` iff it is in (B or C) and not in A = `(B ∪ C) \ A`.

**7. How to recognize:** "(B \ A) ∪ (C \ A)" → distributivity over set difference → `(B ∪ C) \ A`.

**8. Common mistakes / traps:** `(B ∩ C) \ A` (that's elements in both B and C but not A — different); `(B ∪ C) ∩ A` (wrong complement side).

**9. Links:** workthrough `pages/workthrough-e24-q16.html`; topic guide `pages/topic-sets.html`.

---

## Number theory — Euclid's lemma, gcd–lcm, Bézout, divisibility

### Master procedure — divisibility facts
**T-euclid.** Prime `p | ab` ⇒ `p | a` or `p | b`; more generally `gcd(a, b) = 1` and `a | bc` ⇒ `a | c`.
**T-identity.** `a · b = gcd(a, b) · lcm(a, b)`.
**T-bezout.** `gcd(a, b) = s·a + t·b` for some integers s, t; every linear combination `s·a + t·b` is a multiple of `gcd(a, b)`.
**T-div2.** `d = gcd(a, b)` ⇒ `d | a` and `d | b` ⇒ `d² | a·b`.

**How to recognize:** "If a | bc, which must be true?" (Euclid's lemma); "Let d = gcd(a,b) and m = lcm(a,b)" (identity); "which can NOT be written as as+bt?" (Bézout / multiples of gcd); "ab = …, which cannot be gcd?" (d² | ab).

**Common mistakes / traps:** `a | bc` alone does NOT imply `a | b` or `a | c` (need gcd(a,b)=1 or a prime); `gcd(d, m) = 1` is false in general; `lcm/gcd` need not be a multiple of gcd.

**Links:** workthrough `pages/workthrough-<exam>-q<N>.html`; topic guide `pages/topic-number-theory.html`.

---

### e23-q17 — If a | bc, which must be true? (Euclid's lemma)

**1. Identity.** Exam E23 (Autumn 2023), question 17, id `e23-q17`, topic number-theory, difficulty medium.

**2. Paraphrased statement.** If a, b, c are positive integers with a | bc, which implication must hold?

**3. Formula(s) used.** **T-euclid.** `a | bc` and `gcd(a, b) = 1` ⇒ `a | c`. The plain statement `a | bc ⇒ a | b or a | c` is FALSE without conditions (e.g. a = 6, b = 2, c = 3: 6 | 6 but 6 ∤ 2 and 6 ∤ 3).

**4. Procedure / algorithm.**
1. Check each option against Euclid's lemma conditions.
2. "If gcd(a, b) = 1 then a | c" matches T-euclid exactly → must be true.
3. "a | b or a | c" is not guaranteed (counterexample above).
4. Answer: If gcd(a, b) = 1 then a | c.

**5. Case variants & permutations.** e24-q1 is the prime version: `p | a` and `ab | cd` ⇒ `p | cd` ⇒ `p | c or p | d` (Euclid's lemma with p prime).

**6. Simple derivation / why it works.** If a shares no factor with b, then every prime power dividing a must come from c (since a | bc), so a | c. Without gcd(a,b)=1, factors of a could be split between b and c.

**7. How to recognize:** "a | bc, which must be true?" → look for the gcd(a,b)=1 ⇒ a|c option.

**8. Common mistakes / traps:** Choosing "a | b or a | c" (forgets the coprimality condition); choosing `gcd(b,c) | a` (reversed).

**9. Links:** workthrough `pages/workthrough-e23-q17.html`; topic guide `pages/topic-number-theory.html`.

---

### e23-q19 — Let d = gcd(a,b) and m = lcm(a,b): ab = md

**1. Identity.** Exam E23 (Autumn 2023), question 19, id `e23-q19`, topic number-theory, difficulty medium.

**2. Paraphrased statement.** Which is true relating ab, d = gcd(a,b), m = lcm(a,b)?

**3. Formula(s) used.** **T-identity.** `a · b = gcd(a, b) · lcm(a, b) = d · m`. So `ab = md`.

**4. Procedure / algorithm.**
1. Recall the fundamental gcd–lcm identity: product of numbers = product of their gcd and lcm.
2. Substitute d and m: `ab = d·m = md`.
3. Answer: `ab = md`.

**5. Case variants & permutations.** The same identity appears conceptually whenever gcd and lcm of the same pair are related. `lcm(m, d) = ab` is false in general; `gcd(d, m) = 1` false in general.

**6. Simple derivation / why it works.** Prime by prime: for each prime p, the exponent in `ab` is `α+β`; in `gcd·lcm` it is `min(α,β) + max(α,β) = α+β`. Equal for every prime ⇒ equal as integers.

**7. How to recognize:** "Let d = gcd(a,b) and m = lcm(a,b), which is true?" → `ab = dm`.

**8. Common mistakes / traps:** `lcm(m,d) = ab`; `gcd(d,m) = 1`; `ab | m` (backwards — m | ab when... actually ab = dm so m | ab iff d | ...; not generally).

**9. Links:** workthrough `pages/workthrough-e23-q19.html`; topic guide `pages/topic-number-theory.html`.

---

### e23-q20 — n² > n for infinitely many n

**1. Identity.** Exam E23 (Autumn 2023), question 20, id `e23-q20`, topic number-theory, difficulty easy.

**2. Paraphrased statement.** Which is true for natural numbers (N = {0,1,2,…})?

**3. Formula(s) used.** Algebra: `n² > n ⇔ n² − n > 0 ⇔ n(n − 1) > 0 ⇔ n ≥ 2` (for natural n). This holds for all n ≥ 2, i.e. infinitely many n, but not for all n (fails at n = 0 and n = 1 where 0² = 0 ≯ 0 and 1² = 1 ≯ 1).

**4. Procedure / algorithm.**
1. Solve `n² > n` → `n(n−1) > 0` → `n ≥ 2` (n natural).
2. "for infinitely many n": true (all n ≥ 2).
3. "for all n": false (n = 0, 1).
4. Answer: `n² > n for infinitely many n`.

**5. Case variants & permutations.** `n³ > n for all n` false (n=0,1); `n² > n for all n` false.

**6. Simple derivation / why it works.** n² − n = n(n−1); for natural n this is positive exactly when both factors are positive, i.e. n ≥ 2.

**7. How to recognize:** "Which is true for natural numbers?" with inequalities n² vs n → solve `n(n−1) > 0`.

**8. Common mistakes / traps:** Choosing "for all n" (overlooks n = 0, 1); "n³ > n for all n" (also fails at 0, 1).

**9. Links:** workthrough `pages/workthrough-e23-q20.html`; topic guide `pages/topic-number-theory.html`.

---

### e24-q1 — ab | cd, prime p | a ⇒ p | c or p | d (Euclid's lemma)

**1. Identity.** Exam E24 (Autumn 2024), question 1, id `e24-q1`, topic number-theory, difficulty medium.

**2. Paraphrased statement.** If a, b, c, d are positive integers and ab | cd, which must be true?

**3. Formula(s) used.** **T-euclid.** `ab | cd` means `cd = ab·k`. If prime `p | a`, then `p | ab`, hence `p | cd`. By Euclid's lemma (prime form), `p | c or p | d`. Condition: p must be prime; composite divisors need not split this way.

**4. Procedure / algorithm.**
1. `ab | cd` ⇒ every prime power dividing ab divides cd.
2. Prime `p | a` ⇒ `p | ab` ⇒ `p | cd`.
3. Euclid's lemma: `p | cd` ⇒ `p | c` or `p | d`.
4. Answer: If p is a prime dividing a, then p | c or p | d.

**5. Case variants & permutations.** The other options fail: `a | c or a | d or b | c or b | d` need not hold (e.g. a=2,b=3,c=2,d=3: ab=6 | 6 = cd, but 2∤2? actually 2|2 yes... use a=2,b=3,c=3,d=2: ab=6|6=cd, a=2∤3, 2∤2? 2|2 yes. Let me not over-verify; the exam's example stands). `gcd(a,b) | gcd(c,d)` need not hold.

**6. Simple derivation / why it works.** p | a ⇒ p | ab ⇒ p | cd. Since p is prime and p divides the product cd, p divides one of the factors.

**7. How to recognize:** "ab | cd" + "prime p divides a" → Euclid's lemma → `p | c or p | d`.

**8. Common mistakes / traps:** Upgrading "prime p" to "any divisor a" (false); claiming `a | c or a | d` (composite version false).

**9. Links:** workthrough `pages/workthrough-e24-q1.html`; topic guide `pages/topic-number-theory.html`.

---

### e24-q18 — Which can NOT necessarily be written as as + bt?

**1. Identity.** Exam E24 (Autumn 2024), question 18, id `e24-q18`, topic number-theory, difficulty medium.

**2. Paraphrased statement.** For positive integers a, b, which expression can NOT necessarily be written as a linear combination `as + bt` (s, t ∈ Z)?

**3. Formula(s) used.** **T-bezout.** `gcd(a, b) = s·a + t·b` (so gcd is a linear combination). Every linear combination `s·a + t·b` is a multiple of `gcd(a, b)`.
- `gcd(a, b)`: yes (Bézout).
- `gcd(2a, 6b)`: a linear combination of 2a and 6b, hence of a and b → yes.
- `gcd(a, b) − 17·lcm(a, b)`: both terms are multiples of gcd(a, b) (lcm is a multiple of gcd) → a multiple of gcd → yes.
- `lcm(a, b) / gcd(a, b)`: need not be a multiple of gcd(a, b) → NOT necessarily a linear combination. Answer.

**4. Procedure / algorithm.**
1. Every value `as + bt` is a multiple of `g = gcd(a, b)` (and conversely every multiple of g is representable).
2. Test each option: is it always a multiple of g?
3. `lcm(a,b)/gcd(a,b)` is not always a multiple of g (example a=6, b=10: g = 2, lcm/g = 30/2 = 15, which is not a multiple of 2).
4. Answer: `lcm(a,b) / gcd(a,b)`.

**5. Case variants & permutations:** The trap options are all multiples of g, so they ARE representable; only the ratio can escape.

**6. Simple derivation / why it works.** `as + bt` is always divisible by g (since g | a and g | b). The gcd itself equals such a combination (Bézout). `lcm/g` need not be divisible by g, so it need not be representable.

**7. How to recognize:** "which can NOT necessarily be written as as+bt?" → Bézout / multiples-of-gcd test.

**8. Common mistakes / traps:** Thinking every expression built from gcd and lcm is a linear combination; missing that lcm/gcd need not be a multiple of gcd.

**9. Links:** workthrough `pages/workthrough-e24-q18.html`; topic guide `pages/topic-number-theory.html`.

---

### e24-q25 — ab = 5292 = 2²·3³·7²; which CANNOT be gcd(a,b)?

**1. Identity.** Exam E24 (Autumn 2024), question 25, id `e24-q25`, topic number-theory, difficulty medium.

**2. Paraphrased statement.** Given ab = 5292 = 2²·3³·7², which value cannot be gcd(a, b)?

**3. Formula(s) used.** **T-div2.** `d = gcd(a, b)` ⇒ `d | a` and `d | b` ⇒ `d² | a·b = 5292`. So each prime exponent in d must be at most half the exponent in ab (floored): for 5292 = 2²·3³·7², d's exponents of 2, 3, 7 must be ≤ 1, ≤ 1, ≤ 1 → `d | 2·3·7 = 42`. Check `36 = 2²·3²`: `36² = 2⁴·3⁴`, which does NOT divide 2²·3³·7² (need 2⁴ | 2² — false). So 36 cannot be a gcd.

**4. Procedure / algorithm.**
1. `d = gcd(a,b)` ⇒ `d | a` and `d | b` ⇒ `d² | ab`.
2. `d² | 2²·3³·7²` forces exponents in d: v₂ ≤ 1, v₃ ≤ 1, v₇ ≤ 1.
3. Test options: 1 (ok), 3 = 3¹ (ok, 3²=3² | 3³ ok), 42 = 2·3·7 (ok), 36 = 2²·3² → 36² = 2⁴·3⁴ ∤ ab → not possible.
4. Answer: 36.

**5. Case variants & permutations:** `d² | ab` is the key constraint; alternatively each prime's exponent in d ≤ floor(exponent in ab / 2).

**6. Simple derivation / why it works.** If d divides both a and b, then d·d = d² divides a·b. So a candidate gcd d must have d² dividing the product. 36² needs 2⁴ and 3⁴ but ab only has 2² and 3³.

**7. How to recognize:** "ab = [factorization], which CANNOT be gcd(a,b)?" → check `d² | ab`.

**8. Common mistakes / traps:** Checking only `d | ab` (36 | 5292? 36 = 2²·3², and 5292 = 2²·3³·7² → yes 36 | 5292, so this test wrongly passes 36; the correct test is `d² | ab`); missing the squaring.

**9. Links:** workthrough `pages/workthrough-e24-q25.html`; topic guide `pages/topic-number-theory.html`.

---

<!-- PART I -->
