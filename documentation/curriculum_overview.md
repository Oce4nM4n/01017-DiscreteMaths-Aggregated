# Curriculum Overview — 01017 Discrete Mathematics

**Course:** 01017 Discrete Mathematics, DTU, term 2026
**Official course page:** <https://www2.imm.dtu.dk/courses/01017/2026/#weekplan>
**Machine-readable version:** [`data/curriculum_mapping/curriculum.json`](../data/curriculum_mapping/curriculum.json)

This document is the map between the course's 13 teaching weeks and the study
material in this repository. Every topic slug listed here has a matching cheatsheet
at `content/topics/<slug>.md` and a rendered page on the website.

---

## Exam format — what this shapes

| Property | Value |
|---|---|
| Format | 3-hour digital **multiple-choice** exam |
| Scoring | Exactly **one correct answer** per question; **no negative marking** |
| Multi-part questions | Worth one point per part, all-or-nothing |
| Exam weighting | 84% of the final grade |
| Mandatory homeworks | 16% (4 × 4%) |
| Pensum rule | Everything covered in **lectures, weekly exercises and mandatory homeworks** may appear |
| Permitted aids | No internet, no AI; other aids per DTU's exam-aids policy |

**What this means for how to revise.** Because there is no negative marking, you
should *answer every question* — a guess costs nothing. But because there is exactly
one correct answer, the exam rewards *recognising the problem type quickly* and
*eliminating the plausible wrong option*, not just producing a number. The most
common loss is not "could not compute the answer" but "computed the right thing for
the wrong model" — counting permutations where the question wanted combinations,
or using a formula whose hypotheses were not checked.

That is why this repository is organised around **problem types** rather than
around chapters: see [`documentation/problem_types.md`](problem_types.md) and
`data/problem_database/problem_types.json`.

---

## Week-by-week map

| Week | Date | Course topic | Rosen sections | Cheatsheet slug | Priority |
|---|---|---|---|---|---|
| 1 | Sep 3 | Propositional and predicate logic | 1.1, 1.4 | `logic-and-proofs` | **high** |
| 2 | Sep 10 | Introduction to proofs; introduction to sets | 1.7, 2.1 | `logic-and-proofs`, `sets` | **high** |
| 3 | Sep 17 | Sets and functions | 2.2, 2.3 | `sets`, `functions` | **high** |
| 4 | Sep 24 | Modular arithmetic | 4.1, 4.3 | `congruences` | **high** |
| 5 | Oct 1 | Primes and the Euclidean algorithm | 4.3 | `number-theory` | **high** |
| 6 | Oct 8 | Chinese remainder theorem; mathematical induction | 4.4, 5.1 | `congruences`, `induction-and-recursion` | **high** |
| 7 | Oct 22 | Induction and recursion | 5.1, 5.2, 5.3 | `induction-and-recursion` | **high** |
| 8 | Oct 29 | Counting (incl. pigeonhole, permutations, combinations) | 6.1, 6.2, 6.3 | `counting`, `pigeonhole` | **high** |
| 9 | Nov 5 | Binomial formula | 6.4 | `binomial-theorem` | **high** |
| 10 | Nov 12 | Inclusion–exclusion | 8.5, 8.6 | `inclusion-exclusion` | **high** |
| 11 | Nov 19 | Relations | 9.5, 9.6 | `relations` | **high** |
| 12 | Nov 26 | Graphs and the Cantor–Schröder–Bernstein theorem | 10.1–10.5 | `graphs`, `cantor-schroeder-bernstein` | **high** |
| 13 | Dec 3 | Polynomials and the extended Euclidean algorithm | Beelen et al. Ch. 6 | `polynomials` | **high** |

Every topic is high-priority: the pensum rule means the full 13 weeks are
examinable, and no week has been identified as materially less exam-weighted than
any other. Where time is short, prioritise the weeks with the most distinct
mechanical procedures — 5 (Euclid), 6 (CRT), 8 (counting), 10 (inclusion–exclusion)
and 13 (polynomial Euclid) — because those are the ones where a misstep is silent
and self-checking is hard.

---

## Weekly exercises — the in-scope problem set

These are the exercises the course designates as in scope. They are also the best
predictor of the exam, since the pensum rule names them explicitly.

| Week | Section | Exercises |
|---|---|---|
| 1 | 1.1 | 1, 3, **11**, 37, 53 |
| 1 | 1.4 | 1, 31, 35, 37, 41, **55** |
| 2 | 1.7 | 3, **11**, 37, 41 |
| 2 | 2.1 | **15**, 25, **31**, **41** (8th ed.: **11**, 21, **27**, **37**) |
| 3 | 2.2 | 27, 29, 35, 47 |
| 3 | 2.3 | 9g, 21, 27, 73a |
| 4 | 4.1 | 1, **5**, **9**, 17, 21, **29**, **41**, **43**, **44**, **45**, **47**, 51 |
| 5 | 4.3 | 3, **11**, 15, **17**, 31, **33**, 41, 43, **49**, 51, 55 |
| 6 | 4.4 | **5**, 7, **9**, **11**, 19, **21**, 24, 29, 35, **39**, 43, **47**, 53 |
| 6 | 5.1 | 1, **3**, **5**, 7 |
| 7 | 5.1 | **19**, **51**, 65, 75 |
| 7 | 5.2 | 5, **27** (8th ed.: 3, **25**) |
| 7 | 5.3 | 1, **5**, **7**, 13, 17, **31**, **45** |
| 8 | 6.1 | 1, **21**, **25**, **47**, 57, 69 (67 in 8th ed.) |
| 8 | 6.2 | **7**, 13, **17**, 31, **37** |
| 8 | 6.3 | **7**, **23**, 31, **43**, 47 |
| 9 | 6.4 | 7, **9**, **11**, 17, **21**, 23, **29**, **33**, **35**, **37**, **39** |
| 10 | 8.5 | 1, **5**, 9, **11**, **15**, **23**, 27 |
| 10 | 8.6 | 3, **5**, **7**, 13, **21**, **25** |
| 11 | 9.5 | 1, 7, **11**, **30**, **35**, **45** |
| 11 | 9.6 | **1**, **3**, 15, **19**, 20, **33** |
| 12 | 10.1 | **11** |
| 12 | 10.2 | **5**, **47** (43 in 8th ed.), 59 (55 in 8th ed.) |
| 12 | 10.3 | 7, **57** |
| 12 | 10.4 | **9**, **11** |
| 12 | 10.5 | 1, **3**, **13** |
| 13 | Beelen 6 | 6.16, 6.17 (except d), 6.18, 6.19 |

Bold numbers are the ones the course page marked as "do first".

### Additional exercise statements given in the course plan

- **Week 2:** "Show you are smarter than Kenneth H. Rosen by giving a direct proof
  for Example 3 in Section 1.7."
- **Week 5:** "Prove that for any integer $n > 1$ and non-negative integer $k$, the
  integer $n-1$ divides $n^k - 1$." (Directly relevant to week 13's polynomial
  divisibility, and a common exam shape.)
- **Week 12:** the graph-theoretic proof of Cantor–Schröder–Bernstein is Exercise 41
  in Section 2.5 — i.e. the theorem is taught via graphs, not via cardinality
  arguments, and should be answered in those terms.

---

## Textbook mapping

| Textbook | Used for | File |
|---|---|---|
| Rosen, *Discrete Mathematics and Its Applications* (2025 release; 8th ed. acceptable) | The backbone: logic, sets, functions, number theory, congruences, induction, counting, binomial, inclusion–exclusion, relations, graphs | `Kenneth Rosen - Discrete Mathematics and Its Applications - 8th edition.pdf` |
| Beelen et al., *Discrete Mathematics* | Week 13 only: polynomials and the extended Euclidean algorithm | `discrete_math_book.pdf` |

Both PDFs are gitignored and are **not** redistributed in this repository. The
material in `content/` is original explanation written against these sources, with
references retained rather than copyrighted text reproduced.

---

## The fourteen topics

| Slug | Title (Danish) | Weeks | Key problem types |
|---|---|---|---|
| `logic-and-proofs` | Logik og beviser | 1–2 | Truth tables, tautology checking, choosing a proof technique |
| `sets` | Mængder | 2–3 | Set operations, cardinality, power sets, Cartesian products |
| `functions` | Funktioner | 3 | Injectivity, surjectivity, bijectivity, composition |
| `number-theory` | Talteori | 5 | gcd, Euclid, extended Euclid (Bézout), primes, totient |
| `congruences` | Kongruenser | 4, 6 | Solving congruences, CRT, modular arithmetic |
| `induction-and-recursion` | Induktion og rekursion | 6–7 | Induction, generalized induction, recursion evaluation |
| `counting` | Tælling | 8 | Permutations, combinations, restrictions, circular, derangements |
| `pigeonhole` | Skuffeprincippet | 8 | Pigeonhole, generalized form, subset-sum collisions |
| `binomial-theorem` | Binomialformlen | 9 | Coefficients of monomials in expansions |
| `inclusion-exclusion` | Inklusion–eksklusion | 10 | Overlapping restrictions, derangements, onto functions |
| `relations` | Relationer | 11 | Reflexive/symmetric/antisymmetric/transitive, partial and total orders |
| `graphs` | Grafte | 12 | Degrees, handshaking, Euler/Hamilton, planarity, colouring |
| `cantor-schroeder-bernstein` | Cantor–Schröder–Bernstein | 12 | Constructing a bijection from two injections |
| `polynomials` | Polynomier | 13 | Polynomial gcd, extended Euclid, irreducibility |

---

## How the pieces connect

```
                   course week plan
                          │
              data/curriculum_mapping/curriculum.json
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
   topic cheatsheets   exam question     problem-type
   content/topics/     content/exams/    taxonomy
        │                 │             data/problem_database/
        │                 │                 │
        └────────┬────────┴────────┬────────┘
                 │                 │
          scripts/build_site.py   notebooks/
                 │                 │
             website/          calculators in
                            src/discrete_tools.py
```

- The **topic cheatsheet** answers "what is the formula and how do I apply it".
- The **problem type** answers "which formula applies here" — the index that turns a
  novel-looking exam question into a familiar one.
- The **exam question database** answers "has this exact shape appeared before".
- The **calculator** answers "let me check my arithmetic".

The intended use is: search the site for a keyword or problem type → land on a
worked example → adapt it to the actual numbers → verify with the notebook.
