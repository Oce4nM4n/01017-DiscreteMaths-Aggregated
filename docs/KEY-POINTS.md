# Task: the exam-priority key bullet list, cross-referenced to the exams

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): `docs/key-points.md`, `docs/exam-cross-reference.md`, and new
files under `.work/` that you create.
Do NOT touch content/, src/, tests/, website/, scripts/, notebooks/, .gitignore.
Do NOT commit, push, or create branches.  DO NOT WRITE ANY PDF FILES.

## Context
`docs/key-points.md` currently has only 3 bullets per topic (87 lines) and does not
cross-reference anything. The user's very first requirement for this repository was:

> "make a key bullet point list, cross referencing to make sure to focus on the
> important stuff which is in exams"

so this file must become the **revision priority list**: the things that actually
appear on the exam, each bullet backed by the exam questions where it appears, plus a
clear statement of how likely it is to be worth points.

The exam is a 3-hour digital multiple-choice paper with exactly one correct answer per
question, no negative marking, and multi-part questions worth one point per part
all-or-nothing. So the priority is: (1) things that appear in EVERY paper, (2) things
that appear in several papers, (3) things that appear once.

## Work

1. Read `content/exams/*.json` (all 8 banks, 240 questions) and build a frequency map:
   which topic, which technique, which formula appears in how many questions and in
   which papers. Use the `topic` field, the `statement`, the `options` and the
   `solution` text — not just the topic field, because several questions are tagged
   with the wrong topic or with several topics.
2. Rewrite `docs/key-points.md` as the master list, organised by **course week**
   (the 13-week plan from the official course page, week 1 = logic … week 13 =
   polynomials + extended Euclidean algorithm). For each week:
   - a short "What this week is about" paragraph (2–4 sentences),
   - the **must-know bullets** (8–20 per week): each bullet is one fact, formula or
     technique, written so it can be recalled under time pressure, in one or two
     lines, with the LaTeX in `$...$`,
   - an **"Exam evidence"** line for the week: which exam question ids and which
     papers exercise it (e.g. "seen in E21 q17, E23 q11, E25 q4 — 3 of 8 papers"),
   - a **"Red flags"** list: the mistakes that turn a right method into a wrong
     answer in this topic.
3. Write `docs/exam-cross-reference.md`: a table mapping every one of the 240 question
   ids to its topic(s), the technique it tests, and the key-points bullet that covers
   it (bullet IDs like `W07-B3`). Add a per-paper summary table (paper, question
   count, topic histogram, the single most exam-critical idea of that paper).
   Group by exam so a student can sit one paper and see what to revise for it.
4. Finish with a **"Top 20 for the last 24 hours"** list at the end of
   `docs/key-points.md`: the twenty things most worth memorising, ordered, each with
   the reason (how many papers / how many questions it covers).
5. Make every claim in the file verifiable against `content/exams/*.json`. Do not
   invent exam frequencies — compute them.

## Style
- English. Danish exam statements stay in their original wording where quoted.
- LaTeX in `$...$`; never a raw backslash command outside math.
- Tables in GitHub-flavoured markdown.
- No PDF files.

## Verification
Write a script under `.work/` that re-reads `content/exams/*.json` and checks:
- every question id in `docs/exam-cross-reference.md` exists and appears exactly once,
- every question id in `docs/exams/`... (no) — every question id in the bank appears in
  the cross-reference,
- every exam-paper summary count matches the bank,
- the frequency numbers quoted in `docs/key-points.md` match the computed ones
  (spot-check the top 20 by recomputing),
- no control characters.
Report the output; it must be clean.

## Report
The computed frequency table (topic → count, paper → count), what you changed, the
verification output, and anything you noticed that suggests a content bug in the banks
(e.g. a question tagged with an obviously wrong topic) — report those, do not fix
`content/exams/` yourself.
