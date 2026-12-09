# Task: build a GUIDED WORKTHROUGH for every exam question

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): content/workthroughs/** (new directory), .work/build_workthroughs.py
(new), .work/briefs/report-workthroughs.md (new).
Do NOT touch src/, tests/, content/exams/*.json, content/topics/*.md, content/cheatsheets/,
content/guides/, scripts/, website/ or notebooks/ - other agents own those.
Do NOT commit, push, or create branches. No PDF files.

## Why
The user wants: "the guided workthroughs for problems are not finished. add them. and make sure
all exam questions are covered by the guided walkthroughs, so you can just follow the guided
workthroughs and come to the solution."

There are 240 exam questions across 8 banks:
  e16.json 20, e19.json 26, e20.json 51, e21.json 50, e23.json 38, e24.json 26, e25.json 21,
  sample2011.json 8   (total 240)
content/guides/ currently holds only 7 loose guides (circular-seating, euclidean-algorithm,
generalized-induction, inclusion-exclusion-applications, odd-even-subsets,
partitions-in-combinatorics, restricted-permutations) which cover a tiny fraction of the exam.

## Deliverable
A workthrough for EVERY one of the 240 questions, so that a student can start from a question id
and follow the workthrough to the answer.

Write a GENERATOR `.work/build_workthroughs.py` that reads every content/exams/*.json and writes
one markdown file per question into content/workthroughs/. Use a stable, predictable filename so
the website builder can link a question to its workthrough without a lookup table:
  content/workthroughs/<exam>-q<NN>.md      e.g. e21-q07.md, e24-q04.md, sample2011-q3.md
Use the question's own `id` from the JSON, lowercased, with underscores replaced by hyphens
(the ids already look like e21-q17 / sample2011-q3).

Each workthrough file must follow this EXACT structure (markdown, no HTML):

```
# Guided workthrough: <exam title> - question <number>

**Question id:** e21-q17
**Topic:** logic-and-proofs
**Exam:** 01017 Discrete Mathematics E21 Exam
**Worked solution in one line:** <the correct answer, one sentence>

## The question
<the statement, verbatim from the JSON, with the options listed as a bullet list, each option
marked with the correct one, and each part of the question rendered with its own correct option
and its own options list>

## Strategy
<2-5 sentences: how to recognise this problem type, which theorem/formula to reach for, and what
the plan of attack is. Name the actual formula or theorem by name, e.g. "Vandermonde's identity
with the index reindexed k -> r-k", "the signed-tableau rules ∃F / ∀F / ∧F / ∨T", "handshake
lemma", "Cantor-Schröder-Bernstein". This section must mention the exact identity or rule that
the walkthrough then applies.>

## Step-by-step solution
<numbered list, one step per line, the real reasoning. At least 3 steps for a normal question.
Every algebraic or combinatorial step must be shown. The final step must state the answer.>

## Formulae used
<a bullet list of the concrete formulae/identities/theorems used, written out in LaTeX, e.g.
- Vandermonde: $\sum_k \binom{m}{k}\binom{n}{r-k} = \binom{m+n}{r}$
- hockey stick: $\sum_{k=r}^{n} \binom{k}{r} = \binom{n+1}{r+1}$
This list must be a SUBSET of the formulae listed in the corresponding topic guide
content/topics/<topic>.md. If a formula is not yet listed there, still use it, and note it in
.work/briefs/report-workthroughs.md so the topic-guide agent can add it.>

## Common traps
<2-4 bullets: the mistake a student actually makes on this question type - for example reading
a superscript as a normal digit, forgetting to divide by rotations, using a sum-of-degrees
argument that only gives a necessary condition, dropping the "at most one" case, etc.>

## Related
- Topic guide: [topic name](../topics/<topic>.md)
- Cheatsheet: [topic name](../cheatsheets/<topic>.md)
- Calculator: <the function name from the question's `calculator` field, if any, else omit>
- Question on the site: <exam title>, question <number>
```

Rules:
- Every workthrough must contain a NON-EMPTY step-by-step solution whose last step states the
  final answer, and the "Worked solution in one line" must AGREE with the final step and with the
  question's `correct_answer` in the JSON. This coherence is the whole point of the task.
- If the JSON's `solution` array is already good, expand it into a proper step-by-step walkthrough
  (it is usually written as prose lines; turn it into numbered steps, add the missing motivation
  and any algebra).
- If the JSON's `solution` is thin (a bare one-liner), you MUST write the full reasoning yourself.
  Derive it from the statement and the correct answer. Never invent a different answer: the JSON's
  `correct_answer` is the key (it has been audited against the exam PDFs).
- For questions with `parts`, produce one numbered step-group per part and make each part's
  correct option visible.
- For e21-q17..e25 (the signed-tableau block), the statement contains a multi-line tableau; keep
  it as a fenced code block in "The question" so it stays readable.
- Use LaTeX inside `$...$` for every formula, exactly as the rest of the repo does.
- Make the generator deterministic: running it twice must produce byte-identical files.
- Write a `.work/briefs/report-workthroughs.md` that lists (a) how many workthroughs were written,
  (b) the list of formulae you used that are NOT yet present in the corresponding
  content/topics/<topic>.md (grouped by topic), and (c) any question whose JSON solution was too
  thin to expand confidently, so a human can check it.

## Quality bar
Spot-check at least 15 workthroughs from different exams and topics yourself and confirm:
- the one-line answer matches the JSON correct_answer,
- the last step matches the one-line answer,
- the formulae used are written correctly in LaTeX,
- the traps are specific to that question type (not generic filler).

## Verification
  .venv/bin/python .work/build_workthroughs.py
  ls content/workthroughs | wc -l          # must be 240
  .venv/bin/python .work/build_workthroughs.py && git status --short content/workthroughs   # no diff the second time
plus your own script that re-reads every generated file and checks that the one-line answer and
the final step agree with the JSON correct_answer, and that no file is missing a section.

Report: file count, the verification output, and the report file contents.
