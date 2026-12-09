# 01017 Notebooks Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build three executable Jupyter notebooks (`01017_exam_prep.ipynb`, `01017_exam_solutions.ipynb`, `01017_cheatsheet.ipynb`) for DTU 01017 Discrete Mathematics, generated from a script under `.work/`, executed end-to-end with real outputs, and verified.

**Architecture:** Extend the existing `.work/build_notebooks.py` generator (topic facts/examples/demos/watch-outs + cheatsheet builder already verified). Add: exam bank loader, exam-questions section for `exam_prep`, a full `exam_solutions` builder, and a `main()` that writes all three notebooks as nbformat JSON via `json.dump`. Then execute each notebook with `nbclient.ExecutePreprocessor` (nbconvert is absent from the venv).

**Tech Stack:** Python, nbformat, nbclient (ExecutePreprocessor), sympy, polars, discrete_tools.py library.

**Spec:** `.work/briefs/NOTEBOOK-BUILD.md`, `.work/briefs/CONTENT-SCHEMA.md`, `.work/briefs/SHARED-STATE.md`, `src/discrete_tools.py`, `tests/test_discrete_tools.py`, `data/curriculum_mapping/curriculum.json`.

## Global Constraints
- No PDF files; do not modify `.gitignore`, `src/discrete_tools.py`, tests, or `content/*`.
- Do not commit, push, or create branches.
- Write scope: `notebooks/01017_*.ipynb`; generator + execute script under `.work/` (gitignored); report at `.work/briefs/report-notebooks.md`.
- Every notebook must execute top-to-bottom with zero errors; saved outputs must be real; no network access.
- No hardcoded faked answers; code must actually compute.
- Each notebook under ~2 MB; every `discrete_tools` function called must be grep-verified.
- `pytest tests/ -q` must still pass.

## Review Focus
1. `content/exams/*.json` empty at build time → exam sections empty with a clear pending note; regenerate when content lands. (Most likely to bite.)
2. `extended_euclidean_table` / `polynomial_extended_euclidean_table` import polars — polars is installed (2.2.0), verify.
3. `nbconvert` absent → must use nbclient ExecutePreprocessor; set kernel `path` to repo root so `setup_source()` finds `src/discrete_tools.py`.
4. Every function referenced in generated notebook code must exist in `discrete_tools.py` (grep-verify).
5. Notebook file sizes under ~2 MB.

## Tasks

### Task 1: Extend `.work/build_notebooks.py`
**Files:**
- Edit: `.work/build_notebooks.py` (append `load_exams`, `build_question_code`, `question_cells`, `exam_questions_section_cells`, `build_exam_prep`, `solution_question_cells`, `build_exam_solutions`, `main`)
- Test: run `.venv/bin/python .work/build_notebooks.py`; expect all three notebooks written.

**Interfaces:**
- Consumes: existing helpers (`markdown`, `code`, `setup_source`, `topic_cells`, `calculator_catalogue_cells`, `self_test_cells`, `build_cheatsheet`, `orientation_markdown`, `TOPICS`, `EXAM_DIR`).
- Produces: `notebooks/01017_exam_prep.ipynb`, `notebooks/01017_exam_solutions.ipynb`, `notebooks/01017_cheatsheet.ipynb`.

- [ ] **Step 1:** Append new builder functions + `main()` to `.work/build_notebooks.py`.
- [ ] **Step 2:** Run generator; verify all three notebooks are written and are valid nbformat JSON under 2 MB.

### Task 2: Execute all three notebooks
**Files:**
- Create: `.work/execute_notebooks.py` (nbclient ExecutePreprocessor, kernel path = repo root).
- Test: run it; expect zero execution errors and real saved outputs.

- [ ] **Step 1:** Write `.work/execute_notebooks.py`.
- [ ] **Step 2:** Execute all three notebooks; confirm no errors and outputs present.

### Task 3: Verify
**Files:**
- Test: grep-verify every `discrete_tools` function called exists; run `.venv/bin/python -m pytest tests/ -q`; confirm notebooks valid JSON and under 2 MB.

- [ ] **Step 1:** Grep-verify function names.
- [ ] **Step 2:** Run pytest; confirm still passes.
- [ ] **Step 3:** Confirm file sizes and nbformat validity.

### Task 4: Write report
**Files:**
- Create: `.work/briefs/report-notebooks.md`.

- [ ] **Step 1:** Write report: files written, execution method, exam coverage, missing calculators, content errors, limitations.
- [ ] **Step 2:** Return short summary to caller.
