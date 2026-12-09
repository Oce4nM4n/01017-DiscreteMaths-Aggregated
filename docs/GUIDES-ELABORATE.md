# Task: elaborate the Learning-derived guided guides

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): `content/guides/*.md` and new files under `content/guides/`.
Do NOT touch content/exams/, content/topics/, content/cheatsheets/, content/workthroughs/,
src/, tests/, website/, scripts/, notebooks/, docs/, .gitignore.
Do NOT commit, push, or create branches.  DO NOT WRITE ANY PDF FILES.

## Context
`Learning/Learning/` holds seven long study chats (about 8 300 lines) that the user
wrote while learning the course. They are the source material for the seven guides in
`content/guides/`:

| Learning chat | Guide |
|---|---|
| `can-you-make-a-demo-that-can-do-the-euclidean-algorithm-for-me-both.md` | `euclidean-algorithm.md` |
| `circular-seating.md` | `circular-seating.md` |
| `how-many-permutations-of-abcde-contain-none-of-ab-bc-cd-so-we-have.md` | `restricted-permutations.md` |
| `inclusion-exclusion-inclusion-exclusion-applications-of.md` | `inclusion-exclusion-applications.md` (also the source for `odd-even-subsets.md` and `partitions-in-combinatorics.md`) |
| `odd-and-even-subsets.md` | `odd-even-subsets.md` |
| `teach-me-about-partitions-in-combinatorics-use-the-nodes-from-odd-and.md` | `partitions-in-combinatorics.md` |
| `teach-me-the-generalized-induction-formula-as-used-in-this-example.md` | `generalized-induction.md` |

The guides already exist and are good. Your job is to make them **complete and
exhaustive**: everything a student asked in those chats, answered and distilled, with
the reasoning shown, plus enough extra practice that a similar exam question is never
new.

## Work
1. Read each Learning chat in full and each corresponding guide.
2. For every question, insight, "why?", edge case, counter-example, warning and
   worked calculation in the chat, make sure it appears in the guide — either already
   present, or added now.
3. Add any **missing material** to the guide it belongs to. Keep the existing voice
   and structure (title, intro, "Why it comes up on the exam", method, worked
   solution with several examples, "Your turn" with a collapsible `<details>`
   answer block, common traps, calculator snippet).
4. Extend each guide with:
   - a short **"Formulae used"** list (LaTeX) — the formulae the guide relies on;
   - at least **two more worked examples** beyond the ones already there, ideally
     one of them an exam-style multiple-choice question with the options listed and
     the correct one explained;
   - **"Exam traps"** drawn from the chat's warnings;
   - a **"Related"** section linking `../topics/<topic>.md`,
     `../cheatsheets/<topic>.md`, `../workthroughs/` (pick the specific workthrough
     files that exercise the same method — they are named `<exam-id>.md`, e.g.
     `e24-q4.md`) and the other guides.
5. If a chat contains a **question the guides do not answer**, answer it explicitly
   and add it to the guide (do not invent answers — derive them; verify arithmetic
   with `.venv/bin/python`).
6. Make sure every code snippet in the guides actually runs in the repo's venv:
   `.venv/bin/python` (bare `python3` has no sympy). Use `from discrete_tools import ...`
   and functions that really exist — check `src/discrete_tools.py` first. Report any
   function a guide names that does not exist (do not edit `src/`; just report it).
7. Check the maths: every number in every worked example must be correct. Verify the
   arithmetic with Python. The exam is unforgiving about off-by-one errors.

## Style
- English, same tone as the existing guides.
- LaTeX in `$...$`; never a raw backslash command outside math.
- Do not duplicate the topic guides verbatim — link to them instead. The guides are
  about *doing the problem*, the topic guides are about *the facts*.

## Verification
Write a small script under `.work/` that, for every `content/guides/*.md`:
- extracts each ```python block and runs it with `.venv/bin/python` (with `src/` on
  the path) and reports any non-zero exit or traceback;
- checks every relative markdown link target exists on disk;
- checks no control characters and no unrendered LaTeX outside `$...$`.
Fix everything it reports.

## Report
Per guide: what you added, which chat questions you answered, the verification output
(clean), and any missing `discrete_tools` functions you found.
