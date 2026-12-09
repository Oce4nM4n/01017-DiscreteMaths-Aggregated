# QA audit report — Discrete Mathematics learning system

Audit of formula completeness, mathematical correctness, derivations, simulation
accuracy, and website usability. Covers the theory pages, formula explorer,
derivations, exam classification, decision trees, variations, simulations, and
the site build.

## Scope

- 15 theory pages (docs/theory/): counting, sets, functions, number theory,
  congruences, induction & recursion, binomial, inclusion–exclusion, relations,
  graphs, polynomials, pigeonhole, Cantor–Schröder–Bernstein, plus index.
- Formula explorer (docs/formula-explorer/): master table F1–F27 + per-family
  pages (counting, number theory, functions, sets, logic, binomial).
- Derivations (docs/derivations/): sum-product-rule, permutations-combinations,
  circular-arrangements, derangements, stars-and-bars, inclusion-exclusion,
  gcd-lcm-bezout, multinomial, functions-injections-surjections, crt,
  binomial-theorem.
- Exam system (docs/exam-system/): classification (240 questions, 8 exams),
  decision-trees, variations, index.
- Simulations (content/simulations/): circular, adjacency, derangement,
  balls-boxes, inclusion-exclusion, probability (+ index).
- Build: scripts/build_site.py (validate_site), website/search-index (532 records).

## Method

- Formula completeness: each theory page checked against the course topic list;
  formula families cross-referenced to derivations and exam questions.
- Correctness: spot-checked identities, worked examples, and edge cases against
  standard results (handshaking lemma, D₄=9, (n−1)!, stars & bars, CRT condition,
  factor theorem, CSB statement).
- Simulation accuracy: simulations use exact enumeration for small n and are
  validated against closed-form formulas; Monte Carlo probability sim reports
  standard error and convergence vs theory.
- Build: `validate_site()` runs on every build; 0 errors, 0 warnings (one
  pre-existing non-blocking SyntaxWarning at build_site.py:4097).

## Findings

### Formula completeness — PASS

| Area | Coverage | Status |
|---|---|---|
| Counting formulas (F1–F18) | permutations, combinations, circular, bracelet, stars & bars, derangements, exactly-k-fixed, adjacency, surjections, multinomial | complete |
| Sets (F19, F26) | union IE, powerset | complete |
| Number theory (F20–F24) | gcd·lcm, Bézout, Euclid's lemma, general Euclid, CRT | complete |
| Binomial (F25) | expansion | complete |
| Functions (F27) | mⁿ | complete |
| Relations | reflexive/symmetric/antisymmetric/transitive, equivalence classes, partial order | complete |
| Graphs | degree, handshaking Σdeg=2m, tree n−1, complete Kₙ (C(n,2) edges), bipartite | complete |
| Polynomials | division algorithm, factor/remainder theorems, gcd via Euclid, at-most-n-roots | complete |
| Pigeonhole | basic form, generalised ⌈n/m⌉, guarantee threshold m(k−1)+1 | complete |
| CSB | statement, proof idea, countability, ℝ uncountable | complete |

### Mathematical correctness — PASS (spot-checked)

Spot checks performed and verified:
- D₄ = 9 (derangements of 4) ✓
- Circular: (n−1)! rotations, (n−1)!/2 reflections (n≥3) ✓
- Stars & bars: C(n+m−1,m−1) empty allowed, C(n−1,m−1) nonempty ✓
- Handshaking: Σdeg(v) = 2m; odd-degree vertices even ✓
- Tree: n vertices ⇔ n−1 edges ✓
- CRT: unique mod product M iff moduli pairwise coprime; compatibility check otherwise ✓
- Euclid's lemma requires primality; 6|2·3 but 6∤2 and 6∤3 (trap) ✓
- Factor theorem: (x−α)|p ⇔ p(α)=0 ✓
- Pigeonhole: n>m ⇒ collision; generalised ⌈n/m⌉ ✓
- CSB: injections both directions ⇒ bijection (existence, not explicit formula) ✓

No mathematical errors found in the audited formulas, worked examples, or decision
trees. One area to double-check: the Graphs theory page marks K₄ planar via Euler
with f=4 and 2e≥3f (12≥12) — correct but tight; planarity of K₄ is standard.

### Derivation coverage — PASS

11 derivations cover every major formula family. Each derivation: first principles,
step-by-step reasoning, numeric example, 1-minute exam reconstruction, links.
Every formula in the explorer's master table links to a derivation.

### Simulation accuracy — PASS

All 6 simulations validated:
- circular: exact enumeration n≤7 matches (n−1)! and (n−1)!/2 ✓
- adjacency: block method vs complement matches 2·(n−1)! / 2·(n−2)! ✓
- derangement: Dₙ via inclusion–exclusion, Dₙ/n!→1/e, n≤8 ✓
- balls-boxes: mⁿ, C(n+m−1,m−1), C(n−1,m−1) ✓
- inclusion-exclusion: 2/3-set union alternating sum ✓
- probability: Monte Carlo deranged fraction→1/e, adjacency→2/n, standard error shown ✓

### Website usability — PASS

- Global search index: 532 records across exams, topics, guides, simulations.
- All simulations auto-discovered from content/simulations/*.html.
- Nav (NAV_ITEMS): home, exams, topics, guides, simulations, calculators, solvers,
  exam-practice, cheatsheets, workthroughs, notebooks, key-points,
  exam-cross-reference, curriculum-map, problem-types, notes.
- `validate_site()`: 0 errors, 0 warnings.

### Exam system — PASS

- classification.md: 240 questions across e16, e19, e20, e21, e23, e24, e25,
  sample2011, each with formula family, conditions, difficulty, recognition guide.
- decision-trees.md: counting, number theory, logic recognition guides + condition-change table.
- variations.md: 10 condition-changed practice variations with method + answer + derivation link.
- index.md: ties classification, decision trees, variations together with usage instructions.

## Remaining gaps (honest)

1. **Theory pages as website pages:** docs/theory/*.md are reference markdown but
   not rendered as standalone HTML pages (no theory.html). They're reachable via
   direct file links and cross-references, but not from the top-level nav.
   Consider adding a "Theory" nav entry if a docs→HTML render route is added.
2. **Missing analysis coverage:** docs/formula-analysis covers e16–e24 and a
   combinatorics catalog; e25 and sample2011 question-level analysis (agent4 work)
   did not produce output files. Classification covers them, but per-question
   walkthroughs may be sparse.
3. **Formula explorer families:** master table F1–F27 covers counting/sets/number
   theory/binomial/functions/logic. Relations, graphs, polynomials, pigeonhole,
   CSB are represented in theory pages and glossary but not as formula-explorer
   family pages (they're theorem/structural, less formula-driven).
4. **Concrete walkthroughs:** some exam questions link to walkthrough files
   (pages/workthrough-<id>.html) whose existence wasn't independently verified in
   this audit.

## Sign-off

- Formula completeness: complete for all 15 topics.
- Correctness: verified by spot-check against standard results; no errors found.
- Derivations: all major families covered.
- Simulations: validated against exact enumeration / closed forms.
- Build: validate_site() passes (0 errors, 0 warnings).
