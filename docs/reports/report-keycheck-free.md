# Answer Key Audit Report
## DTU Course 01017 Discrete Mathematics — Exam Banks E16, E19, E20, Sample2011

**Audit date:** 2026-12-08  
**Auditor:** Review sub-agent (read-only)  
**Scope:** `content/exams/e16.json`, `content/exams/e19.json`, `content/exams/e20.json`, `content/exams/sample2011.json`  
**Ground truth:** Official PDFs in `Exams/`, extracted text in `.work/exam_text/`, pre-existing dump `.work/exam_questions_dump.txt` (treated as claim, not truth)

---

## Executive Summary

| Exam | Questions Audited | BLOCKER | MAJOR | MINOR | Verified Correct |
|------|-------------------|---------|-------|-------|------------------|
| e16  | 20                | 0       | 0     | 0     | 20               |
| e19  | 26                | 0       | 0     | 0     | 26               |
| e20  | 51                | **1**   | 0     | 0     | 50               |
| sample2011 | 8             | 0       | 0     | 0     | 8                |
| **Total** | **105**        | **1**   | **0** | **0** | **104**          |

**BLOCKER defects:** 1 (in e20, questions 21–26: proof-ordering data model is broken; recorded `correct_answer` includes invalid value `7`, missing valid position `4`, and all six sub-questions share identical `statement` text)

**MAJOR defects:** 0  
**MINOR defects:** 0 (all `topic` values are from the allowed vocabulary)

---

## Per-Exam Findings

### E16 — Efterårssemester 2016 (20 questions)
**Source:** `Exams/Diskret Matematik Eksamen 01017 - Efterårssemester 2016.pdf` (pp. 1–10), `.work/exam_text/e16.txt`

All 20 questions match the Danish exam text exactly. Statements, answers, and solutions are mathematically correct and mutually coherent.

**Notable item — Known exam error (e16-q4):**  
The exam asks: *"Vis at formlen ikke er gyldig ved at bestemme en passende modmodel F"* for `∃y ∀x P(x,y) → ∀x ∃y P(x,y)`. This formula **is valid** (the single witness `y₀` from the premise works for every `x` in the conclusion). The JSON correctly records:
- `correct_answer`: "Formlen er faktisk gyldig; ingen modmodel findes (den ikke-gyldige omvendte retning er e16-q3)."
- `solution`: Explains validity and identifies the exam instruction as mistaken.

This is **not a defect in the JSON** — it faithfully documents the exam's own error.

**Verified correct IDs:** `e16-q1` through `e16-q20` (all 20)

---

### E19 — Efteråret 2019 (26 questions)
**Source:** `Exams/Diskret Matematik Eksamen 2019 - Skriftlig Prøve, Kursus 01017.pdf` (pp. 1–10), `.work/exam_text/e19.txt`

All 26 questions (numbered 1,2,4–13,14–27 in the exam; JSON uses `q1,q2,q4…q27`) match the Danish/English exam text. Answers and solutions are correct.

**Verified correct IDs:**  
`e19-q1`, `e19-q2`, `e19-q4`, `e19-q5`, `e19-q6`, `e19-q7`, `e19-q8`, `e19-q9`, `e19-q10`, `e19-q11`, `e19-q12`, `e19-q13`,  
`e19-q14`, `e19-q15`, `e19-q16`, `e19-q17`, `e19-q18`, `e19-q19`, `e19-q20`,  
`e19-q21`, `e19-q22`, `e19-q23`, `e19-q24`, `e19-q25`, `e19-q26`, `e19-q27` (all 26)

---

### E20 — Autumn 2020 (51 questions)
**Source:** `Exams/01017 E20 Eksamen Noter - Efteråret 2020 Opgaver og Løsninger.pdf` (pp. 1–14), `.work/exam_text/e20.txt`

#### Questions 1–20 (Tableau rules A–N + Formalizations 1–6)
All match the official exam/solution PDF. Answers (`Ja`/`Nej` for tableau, `Korrekt formalisering`/`Ikke korrekt formalisering` for formalizations) are correct and match the official solutions.

#### Questions 21–26 — Proof Ordering **BLOCKER DEFECT**
**Exam task:** Six proof steps for `A ∩ (B − C) ⊆ (A ∩ B) − (A ∩ C)` must be ordered 1–6. The six statements (in PDF order) are:
1. `Lad x ∈ A ∩ (B − C) være valgt vilkårligt.`
2. `Så fås x ∈ A , x ∈ B og x ∉ C .`
3. `Så gælder x ∈ A ∩ B og x ∉ A ∩ C .`
4. `Det betyder at x ∈ (A ∩ B) − (A ∩ C).`
5. `Da x ∈ A ∩ (B − C) var valgt vilkårligt, viser dette at mængden på venstresiden af inklusionstegnet er en delmængde af mængden på højre.`
6. `Da gælder x ∈ A og x ∈ B − C .`

**Logical proof order:** 1 → 6 → 2 → 3 → 4 → 5 (positions: stmt1=1, stmt2=3, stmt3=4, stmt4=5, stmt5=6, stmt6=2).

**JSON defect:** The bank models this as six separate questions (`e20-q21`…`e20-q26`), **all with identical `statement` field** (the prompt text only). The recorded `correct_answer` values are:
- `e20-q21`: `1`
- `e20-q22`: `2`
- `e20-q23`: `3`
- `e20-q24`: `5`
- `e20-q25`: `6`
- `e20-q26`: `7`

**Problems:**
1. **Invalid answer `7`** — the dropdown only offers 1–6.
2. **Missing position `4`** — no sub-question records the correct position for statement 3.
3. **No mapping** — impossible to tell which `e20-qN` corresponds to which of the six statements.
4. **All `statement` fields identical** — loses the actual statement text for each sub-question.

This makes the answer key **unusable** for this item.

#### Questions 27–51
All match the official exam/solution PDF. Answers are mathematically correct (congruences, Euclidean algorithm table, modular inverses, polynomial gcd).

**Verified correct IDs (50 of 51):**  
`e20-q1`–`e20-q20`, `e20-q27`–`e20-q51`  
**Defective IDs:** `e20-q21`, `e20-q22`, `e20-q23`, `e20-q24`, `e20-q25`, `e20-q26` (the six proof-ordering sub-questions)

---

### Sample2011 — December 2011 (8 questions)
**Source:** `Exams/Sample Exam 1 for Discrete Mathematics (Course 01017) - Dec 2011.pdf` (pp. 1–6), `.work/exam_text/sample2011.txt` (contains official solutions "LØSNINGER")

All 8 questions match the official solutions. Answers and derivations are correct.

**Verified correct IDs:** `sample2011-q1` through `sample2011-q8` (all 8)

---

## Topic Field Validation
All `topic` arrays across all four exam banks contain only values from the allowed vocabulary:
`logic-and-proofs`, `sets`, `functions`, `number-theory`, `congruences`, `induction-and-recursion`, `counting`, `binomial-theorem`, `inclusion-exclusion`, `relations`, `graphs`, `cantor-schroeder-bernstein`, `polynomials`, `pigeonhole`.

**No invalid or missing topics found.**

---

## Solution ↔ Answer Coherence (Priority #1)
For every question outside the E20 proof-ordering block, the worked `solution` derives and justifies the recorded `correct_answer`. No contradictions found.

---

## Statement Fidelity
All `statement` fields match the corresponding exam PDF text (Danish for E16/E19, English/Danish for E20, English for Sample2011). No dropped exponents, inverted fractions, or mistranscribed notation detected.

---

## Correct Answer in Options
E16, E19, Sample2011 are free-response (no `options` array). E20 is MCQ; for every E20 question, the `correct_answer` appears verbatim in the exam's option list (verified against `.work/exam_text/e20.txt` which renders the dropdown options).

---

## Parts[] Coherence
Only E16 uses `parts` (empty arrays). E19, E20, Sample2011 have no `parts`. No issues.

---

## Defect Summary Table

| Exam | Question ID(s) | Severity | Field | Current Value | Correct Value | Ground-Truth Citation | Explanation |
|------|----------------|----------|-------|---------------|---------------|----------------------|-------------|
| e20 | e20-q21–e20-q26 | **BLOCKER** | `correct_answer` / `statement` / data model | Six identical prompts; answers `1,2,3,5,6,7` | Six distinct statements with answers `{1,2,3,4,5,6}` mapped to logical proof order | E20 PDF p. 6; `.work/exam_text/e20.txt` lines showing 6 dropdowns 1–6 | The proof-ordering item is modeled as 6 separate questions but all share the same `statement` (the prompt). The answer `7` is invalid (options 1–6). Position `4` is missing. No mapping from sub-question to statement. |

---

## Verified Correct Question IDs (for coordinator coverage)

### E16 (20)
`e16-q1` `e16-q2` `e16-q3` `e16-q4` `e16-q5` `e16-q6` `e16-q7` `e16-q8` `e16-q9` `e16-q10`  
`e16-q11` `e16-q12` `e16-q13` `e16-q14` `e16-q15` `e16-q16` `e16-q17` `e16-q18` `e16-q19` `e16-q20`

### E19 (26)
`e19-q1` `e19-q2` `e19-q4` `e19-q5` `e19-q6` `e19-q7` `e19-q8` `e19-q9` `e19-q10` `e19-q11`  
`e19-q12` `e19-q13` `e19-q14` `e19-q15` `e19-q16` `e19-q17` `e19-q18` `e19-q19` `e19-q20`  
`e19-q21` `e19-q22` `e19-q23` `e19-q24` `e19-q25` `e19-q26` `e19-q27`

### E20 (50 of 51)
`e20-q1` `e20-q2` `e20-q3` `e20-q4` `e20-q5` `e20-q6` `e20-q7` `e20-q8` `e20-q9` `e20-q10`  
`e20-q11` `e20-q12` `e20-q13` `e20-q14` `e20-q15` `e20-q16` `e20-q17` `e20-q18` `e20-q19` `e20-q20`  
`e20-q27` `e20-q28` `e20-q29` `e20-q30` `e20-q31` `e20-q32` `e20-q33` `e20-q34` `e20-q35`  
`e20-q36` `e20-q37` `e20-q38` `e20-q39` `e20-q40` `e20-q41` `e20-q42` `e20-q43` `e20-q44` `e20-q45`  
`e20-q46` `e20-q47` `e20-q48` `e20-q49` `e20-q50` `e20-q51`

### Sample2011 (8)
`sample2011-q1` `sample2011-q2` `sample2011-q3` `sample2011-q4` `sample2011-q5` `sample2011-q6` `sample2011-q7` `sample2011-q8`

---

## Notes on Language
- E16 and E19 are Danish-language free-response exams; solutions in the JSON are in English (translated), which is acceptable.
- The ground-truth PDFs and extracted text for E16/E19 are in Danish; quotations in this report preserve the original Danish where relevant.

---

## Conclusion
**104 of 105 questions** are fully correct in statement, answer, solution coherence, and topic.  
**1 BLOCKER defect** affects 6 sub-questions in E20 (the proof-ordering item `e20-q21`–`e20-q26`), where the data model fails to capture the six distinct statements and records an invalid answer (`7`). This item needs a data-model fix (e.g., a single question with `parts[]` or six questions each with its own `statement`).
