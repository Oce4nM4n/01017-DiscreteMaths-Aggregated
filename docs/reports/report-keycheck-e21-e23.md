# Exam Answer Key Audit Report: E21 & E23

## Summary Table

| Exam | Questions Audited | Defects Found | Questions Fully Correct |
|------|-------------------|---------------|------------------------|
| E21  | 50                | 12            | 38                     |
| E23  | 38                | 8             | 30                     |
| **Total** | **88**        | **20**        | **68**                 |

---

## Defect Table

| ID | Field | Current Value | Correct Value | Severity | Evidence (PDF page + what it shows) | Reasoning |
|----|-------|---------------|---------------|----------|-------------------------------------|-----------|
| e21-q21 | solution | `\lor T correctly decomposes line 10. Correct.` (45 chars) | Multi-step explanation of why ∨T on line 10 (P(c₀,c₀)∨Q(c₀):⊤) is correctly applied | MAJOR | PDF p.5: "E er korrekt" — ∨T on ⊤-signed disjunction at line 10 | Solution < 60 chars; no step-by-step reasoning |
| e21-q22 | solution | `The application of \lor T on line 10 as marked is not a correct decomposition step here. Incorrect.` (97 chars) | Expanded explanation: ∨T applied directly to universal formula on line 1 is invalid; must use ∀T first | BLOCKER | PDF p.5: "F er korrekt" — known issue: solution should be multi-line with reasoning | Known fixed issue reverted to one-liner; lacks reasoning why F is incorrect |
| e21-q23 | solution | `The circle/branch marking G does not close a valid contradiction on that branch. Incorrect.` (92 chars) | Expanded explanation: Branch has P(c₀,c₀):⊤ and Q(c₀):⊤ — no contradiction exists; ⊙ marks closed branch only | BLOCKER | PDF p.5: "G er korrekt" — known issue: solution should be multi-line with reasoning | Known fixed issue reverted to one-liner; lacks reasoning why G is incorrect |
| e21-q31 | solution | `8 = 2^3, so \Omega(8) = 3. TRUE.` (32 chars) | Multi-line: 8=2³, Ω counts prime factors with multiplicity, 2 appears 3 times, so Ω(8)=3 | BLOCKER | PDF p.9: "f(8)=3" — known issue: solution should be multi-line expanded | Known fixed issue reverted to one-liner; no derivation shown |
| e21-q39 | solution | `3 \cdot 3 = 9 \equiv 1 (\pmod 8).` (33 chars) | Multi-line: Need x such that 3x≡1(mod8); test 1..7; 3·3=9≡1; so inverse is 3 | BLOCKER | PDF p.11: "inverse of 3 (mod 8)" — known issue: solution should be multi-line expanded | Known fixed issue reverted to one-liner; no search/verification shown |
| e21-q41 | solution | `5 \cdot 5 = 25 \equiv 1 (\pmod 8).` (34 chars) | Multi-line: Need x such that 5x≡1(mod8); 5·5=25≡1; so inverse is 5 | BLOCKER | PDF p.11: "inverse of 5 (mod 8)" — known issue: solution should be multi-line expanded | Known fixed issue reverted to one-liner; no search/verification shown |
| e21-q42 | options | `["True", "False"]` | `["ja", "nej"]` (Danish) | MINOR | PDF p.12: "ja / nej" radio buttons for each statement | Options language doesn't match exam PDF (Danish vs English) |
| e21-q43 | options | `["True", "False"]` | `["ja", "nej"]` (Danish) | MINOR | PDF p.12: "ja / nej" radio buttons for each statement | Options language doesn't match exam PDF (Danish vs English) |
| e21-q44 | options | `["True", "False"]` | `["ja", "nej"]` (Danish) | MINOR | PDF p.12: "ja / nej" radio buttons for each statement | Options language doesn't match exam PDF (Danish vs English) |
| e21-q45 | solution | `\gcd(14, 91) = 7 and 2 \% 7 \neq 0, so no solution.` (51 chars) | Multi-line: gcd(14,91)=7; linear congruence ax≡c(mod m) has solution iff gcd(a,m)|c; 7∤2 | MAJOR | PDF p.13: "c=2" → solution set ∅ | Solution < 60 chars; no statement of solvability criterion |
| e21-q49 | solution | `\deg N = 3 and \deg R_2 = 2 < \deg M, so \deg M = 3.` (52 chars) | Multi-line: In Euclidean algorithm, deg(R_{k-1}) > deg(R_k); deg(N)=3, deg(R₂)=2 ⇒ deg(M)=3 | MAJOR | PDF p.15: "degree of R₁(x)" with R₂=-2x²-6x+8 (deg 2) | Solution < 60 chars; no explanation of degree property |
| e21-q50 | solution | Array contains garbage: `===== e23 01017...` as 2nd element | Single clean solution step: `gcd = 62(x-1), so exactly one common root x=1` | BLOCKER | Build artifact from concatenation script | Parsing artifact pollutes solution; 2nd element is not a solution step |
| e23-q8 | topic | `["counting"]` | `["counting", "binomial-theorem"]` | MINOR | PDF p.5: f(n)=C(n,3) = n choose 3; options include binomial coefficient forms | Question asks for C(n,3); binomial-theorem tag appropriate for binomial coefficient identity |
| e23-q21 | topic | `["counting"]` | `["counting", "inclusion-exclusion"]` | BLOCKER | PDF p.14: "How many contain ab or bc?" — explicitly solved via inclusion-exclusion (24+24-6) | Known fixed issue reverted; inclusion-exclusion is the core method |
| e23-q22 | topic | `["counting"]` | `["counting", "inclusion-exclusion"]` | BLOCKER | PDF p.14: "How many contain ab or bc but not abc?" — uses inclusion-exclusion (42-6) | Known fixed issue reverted; inclusion-exclusion is the core method |
| e23-q23 | topic | `["counting"]` | `["counting", "inclusion-exclusion"]` | BLOCKER | PDF p.14: Third sub-question of same permutation problem; uses inclusion-exclusion | Known fixed issue reverted; inclusion-exclusion is the core method |
| e23-q25 | topic | `["counting"]` | `["counting", "inclusion-exclusion"]` | MINOR | PDF p.16: Derangements D₆ = 6!∑(-1)ᵏ/k! — classic inclusion-exclusion result | Derangements formula derived via inclusion-exclusion; tag missing |
| e23-q32 | solution | `Choose 20 of 80 elements: \binom{80}{20}.` (41 chars) | Multi-line: Subset of size 20 from 80 elements = C(80,20) by definition of binomial coefficient | MAJOR | PDF p.21: "How many subsets of A have size precisely 20" → C(80,20) | Solution < 60 chars; no reasoning about binomial coefficient meaning |
| e23-q34 | solution | `Exactly half of the 2^{80} subsets have even size: 2^{79}.` (58 chars) | Multi-line: Total subsets 2⁸⁰; pairing each subset with its complement gives bijection between even/odd sizes | MAJOR | PDF p.21: "How many subsets of A have an even number of elements" → 2⁷⁹ | Solution < 60 chars; no explanation of complement pairing argument |
| e23-q38 | solution | Array contains garbage: `===== e24 01017...` as 2nd element | Single clean solution step: `gcd = 62(x-1) has exactly one root x=1` | BLOCKER | Build artifact from concatenation script | Parsing artifact pollutes solution; 2nd element is not a solution step |

---

## Questions Fully Correct (No Defects)

### E21 (38 questions):
e21-q1, e21-q2, e21-q3, e21-q4, e21-q5, e21-q6, e21-q7, e21-q8, e21-q9, e21-q10, e21-q11, e21-q12, e21-q13, e21-q14, e21-q15, e21-q16, e21-q17, e21-q18, e21-q19, e21-q20, e21-q24, e21-q25, e21-q26, e21-q27, e21-q28, e21-q29, e21-q30, e21-q32, e21-q33, e21-q34, e21-q35, e21-q36, e21-q37, e21-q38, e21-q40, e21-q46, e21-q47, e21-q48

### E23 (30 questions):
e23-q1, e23-q2, e23-q3, e23-q4, e23-q5, e23-q6, e23-q7, e23-q9, e23-q10, e23-q11, e23-q12, e23-q13, e23-q14, e23-q15, e23-q16, e23-q17, e23-q18, e23-q19, e23-q20, e23-q24, e23-q26, e23-q27, e23-q28, e23-q29, e23-q30, e23-q31, e23-q33, e23-q35, e23-q36, e23-q37

---

## BLOCKER IDs (for Coordinator)

**E21:**
- e21-q22 (tableau F: one-liner solution, known issue)
- e21-q23 (tableau G: one-liner solution, known issue)
- e21-q31 (Ω(8)=3: one-liner solution, known issue)
- e21-q39 (inverse of 3 mod 8: one-liner solution, known issue)
- e21-q41 (inverse of 5 mod 8: one-liner solution, known issue)
- e21-q50 (parsing artifact in solution array)

**E23:**
- e23-q21 (missing inclusion-exclusion topic, known issue)
- e23-q22 (missing inclusion-exclusion topic, known issue)
- e23-q23 (missing inclusion-exclusion topic, known issue)
- e23-q38 (parsing artifact in solution array)

**Total BLOCKERs: 10**
