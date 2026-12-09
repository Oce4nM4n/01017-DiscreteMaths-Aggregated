# Report — Topics B

## Status

Completed the eight assigned topic cheatsheets. Each file follows the shared schema and includes key facts, a formula/use table, reasoned worked examples, one runnable calculator block, and concrete exam traps with Danish terminology.

## Files written

- `content/topics/counting.md`
- `content/topics/binomial-theorem.md`
- `content/topics/inclusion-exclusion.md`
- `content/topics/relations.md`
- `content/topics/graphs.md`
- `content/topics/cantor-schroeder-bernstein.md`
- `content/topics/polynomials.md`
- `content/topics/pigeonhole.md`

## Calculator additions

- `inclusion_exclusion_count(sets)` in `src/discrete_tools.py`
- `cantor_schroeder_bernstein_bijection(a_set, b_set, f, g)` in `src/discrete_tools.py`

Additive tests were added in `tests/test_discrete_tools.py` for union-size inclusion–exclusion, construction/validation of a Cantor–Schröder–Bernstein bijection, and rejection of a non-injection.

## Verification

- All eight assigned files exist and contain every required schema heading.
- All eight Python calculator blocks were executed independently in `.venv` with `PYTHONPATH=src`; all passed.
- Quantitative checks passed for the committee count, binomial coefficient, inclusion–exclusion examples, complete-graph identities, polynomial EEA rows and Bézout identities, Cantor–Schröder–Bernstein bijection, and pair-sum pigeonhole sharpness.
- Final test command: `python -m pytest tests/ -q`
- Result: **69 passed in 1.29s**.
- `git diff --check` passed for the modified source and test files; the eight Markdown files have no trailing whitespace.

## Concerns / notes

- The Beelen et al. EEA stops at the literal last nonzero remainder `3` in the worked polynomial example, while a monic gcd is `1`. The topic explicitly distinguishes these conventions and includes both Bézout forms.
- Concurrent topic-file edits were observed in the shared working tree during production. The assigned files were reconciled against the brief and revalidated in their final state.
- No PDF was written, `.gitignore` was not modified, and no commit, push, or branch was created.
