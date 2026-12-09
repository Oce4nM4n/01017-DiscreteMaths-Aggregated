# 01017 Discrete Mathematics — Exam Prep Toolkit

An aggregated, self-contained toolkit for **01017 Discrete Mathematics** at the Technical
University of Denmark (DTU): a searchable study website, a full worked question bank
from eight past exams, per-topic cheatsheets, guided workthroughs for every single exam
question, and Python calculators you can plug values into.

Everything is offline: the site is plain static HTML with its own bundled LaTeX
renderer, and the notebooks need nothing but the Python standard library plus sympy.

## What's in here

| Path | What it is |
|---|---|
| `website/` | The static study site — search any exam question, read worked solutions and guided workthroughs, browse topic cheatsheets. Open `website/index.html` in a browser. |
| `content/exams/*.json` | The structured question bank: every question from every past exam, with the correct answer and a reasoned worked solution. |
| `content/exams/*.md` | The same content as readable markdown, one section per question. |
| `content/topics/*.md` | One topic guide per course topic: key facts, a comprehensive **Formulae & identities** section (every formula with two exam-style example questions), worked examples, calculator usage, and the classic exam traps. |
| `content/cheatsheets/*.md` | One cheatsheet/glossary per topic: the identities, equivalences and step-by-step manipulation recipes (e.g. every way to rewrite `ab ≡ cd (mod m)`). |
| `content/workthroughs/*.md` | **One guided workthrough per exam question** (240 of them): the question, a strategy, a numbered step-by-step solution, the formulae used, and the common traps. |
| `content/guides/*.md` | Seven longer guided guides on recurring problem types (circular seating, Euclidean algorithm, generalized induction, inclusion–exclusion applications, odd/even subsets, partitions, restricted permutations). |
| `content/simulations/` | Interactive HTML simulations distilled from the course material. |
| `src/discrete_tools.py` | The Python calculator library — gcd and extended Euclid, polynomial gcd, CRT, binomial coefficients and identities, permutations, circular permutations, derangements, surjections, totient, relation/function classifiers, set algebra, tautology checking, hypercubes, pigeonhole helpers, and more. |
| `notebooks/` | Jupyter notebooks: a full course walkthrough, an exam-solutions notebook, a formula cheatsheet, and one notebook per topic. |
| `tests/` | pytest suite for the calculator library. |
| `scripts/build_site.py` | Generates `website/` from `content/`. Stdlib only, idempotent, no network. |
| `docs/` | The exam-prioritised key bullet list and the task reports. |
| `typst-cheatsheet.typ`, `typst-template/` | The original Typst cheat sheet and its DTU template package. |
| `src/legacy_scripts/` | The original Danish-language helper scripts (congruence solving, modulo calculator, extended Euclid table generator). |

## Quick start

```bash
uv venv .venv --python 3.14
uv pip install --python .venv/bin/python sympy pytest nbformat nbclient ipykernel polars

# run the calculator tests
.venv/bin/python -m pytest tests/ -q

# use the calculators
.venv/bin/python -c "
import sys; sys.path.insert(0, 'src')
from discrete_tools import extended_euclidean_table, binomial_example_table
print(extended_euclidean_table(252, 198))
for row in binomial_example_table([4, 5, 6]):
    print(row)
"

# rebuild the website after editing content/
.venv/bin/python scripts/build_site.py

# re-execute the notebooks (stores real outputs in the .ipynb files)
.venv/bin/python .work/execute_notebooks.py

# open the site
xdg-open website/index.html
```

## The website

`website/index.html` works straight from disk — no server, no build step needed to view
it. It is fully static and works offline.

- **Search** everything at once: question statements, answer options, answers, worked
  solutions, topic tags, topic and cheatsheet titles, and the workthroughs. Press
  <kbd>/</kbd> to jump to the search box.
- **Exam pages** render each past exam with a table of contents, the correct answer
  marked, the worked solution, a link to the guided workthrough, and a *hide/show all
  solutions* toggle so you can sit the paper before revealing answers. The print
  stylesheet produces a clean question paper or a clean answer key.
- **Topic pages** give the topic guide for each of the 14 course topics, with a sidebar
  for moving between them, plus a link to the matching cheatsheet.
- **Cheatsheet pages** collect the identities and manipulation recipes per topic.
- **Workthrough pages** give the full guided solution for every exam question.
- **Calculators page** documents every function in `src/discrete_tools.py` and when to
  reach for it during the exam.
- **Notebooks page** lists every notebook with an "Open in VS Code" deep link.

## The exam

The 2026 exam is a **3-hour digital multiple-choice paper**:

- exactly one correct answer per question,
- no negative marking,
- a question with several sub-parts is worth one point per part, all-or-nothing,
- the exam counts for 84%, and the four mandatory homeworks for 16% (4% each).

That shape drives the design of everything here: the emphasis is on recognising which
formula applies quickly, computing without error under time pressure, and eliminating
the plausible wrong option.

## Course scope

| Week | Topic |
|---|---|
| 1 | Logic, statements, truth tables |
| 2 | Proofs: direct, contrapositive, contradiction, equivalence |
| 3 | Sets and set algebra |
| 4 | Functions: injective, surjective, composition |
| 5 | Number theory: divisors, primes, gcd, Euclidean algorithm |
| 6 | Chinese remainder theorem, congruences, mathematical induction |
| 7 | Induction and recursion, structural induction |
| 8 | Counting, pigeonhole principle, permutations and combinations |
| 9 | Binomial coefficients and the binomial formula |
| 10 | Inclusion–exclusion and applications |
| 11 | Relations: equivalence relations, partial orderings |
| 12 | Graphs; the Cantor–Schröder–Bernstein theorem (graph-theoretic proof) |
| 13 | Polynomials and the extended Euclidean algorithm (Beelen et al., Ch. 6) |

## Exam papers covered

`e16`, `e19`, `e20`, `e21`, `e23`, `e24`, `e25`, and the December 2011 sample exam —
240 questions in total, each with its worked solution **and** a guided workthrough.

The original PDFs are **not** committed to this repository — they are large and
copyrighted. The extracted question bank in `content/exams/` is the committed,
copyright-clean derivative: the question statements, answers, and worked solutions.

## Sources

This repository merges three earlier projects:

- <https://github.com/SFSteffensen/Discrete-Math-DTU-tools> — the Python calculator library and notebooks
- <https://github.com/sefischery/DiskretScripts> — the Danish-language helper scripts
- `01017-discrete-math-cheatsheet` — the Typst cheat sheet

plus the official DTU course page for 01017 (2026) and the Rosen / Beelen et al.
course textbooks, which are used as reference material but not redistributed here.

## Attribution

Author: **Oce4nm4n**

Built with Claude Code.

## Constraints honoured

- No PDF files are tracked in the repository.
- No remote is configured; the history was re-initialised locally.
- The site build is stdlib-only and idempotent; the notebooks are the only thing that
  needs third-party packages.
