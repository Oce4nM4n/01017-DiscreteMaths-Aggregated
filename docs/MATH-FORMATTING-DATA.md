# Brief: fix LaTeX / math formatting in the exam + content data

Repo: `/home/ocean/Documents/DiscreteMaths/DiscreteMaths` (branch `main`).

The website renders content with a LaTeX-to-Unicode renderer. A rendered page must never
show a raw backslash command to the reader (`\cdot`, `\land`, `\mathbb{N}`, `\binom`, …).
Right now large parts of the content still do.

## Evidence of the current state (already measured)

Bare LaTeX outside `$...$` / `$$...$$` / `\(...\)` / `\[...\]`, per exam bank
(count of text fields containing at least one LaTeX command outside math delimiters):

```
e16  7     e19 10     e20 35     e21 68     e23 60     e24 6     e25 6     sample2011 11
```

Also:
- `content/exams/e16.json`: **3 statements have unbalanced `$$` delimiters**
  (`e16-q15`, `e16-q16`, `e16-q18` open `$$` but close with a single `$`).
- Many solutions start with a placeholder line of the form `((Over N with x ≥ y: both sides true, witnessed by y = 0.))`
  — the doubled parentheses are noise from the extraction/enrichment pipeline. Every such
  `((...))` line must become a normal prose step (or be dropped if it adds nothing).
- Some extracted PDF text lost the backslash of an operator, so the text reads
  `A land q land (p rightar…` instead of `A \land q \land (p \Rightarrow …`.
  Restore the backslash for the operator words listed below.

## Tasks

### 1. Wrap bare LaTeX fragments in math delimiters
For every text field in the content files (see scope), find LaTeX fragments that are NOT
already inside a math delimiter and wrap them in `$...$` (inline) or `$$...$$` (display).

A "LaTeX fragment" is a maximal run of text that contains **at least one LaTeX command**
and is made only of math-ish tokens: letters/digits, spaces, `+ - * / = < > ^ _ ( ) [ ] { } | , . :`
and LaTeX commands. It must not swallow trailing prose punctuation — keep a final `.` or `,`
outside the math span unless it is clearly part of the expression (e.g. `\ldots.`).

Recognised LaTeX commands (at minimum):
`\alpha \beta \gamma \delta \epsilon \theta \lambda \mu \nu \pi \rho \sigma \tau \phi \psi \omega
\Gamma \Delta \Theta \Lambda \Pi \Sigma \Phi \Psi \Omega
\mathbb \mathbf \mathcal \mathrm \operatorname \text \textbf \mathit
frac dfrac tfrac sum prod int lim binom dbinom choose
leq le geq ge neq equiv approx sim simeq cong
in notin ni subset subseteq supseteq subsetneq cup cap setminus emptyset varnothing
land lor wedge vee neg lnot implies iff to leftrightarrow Rightarrow Leftrightarrow
to not mapsmapsto
exists forall
cdot times div pm mp
ldots dots cdots vdots ddots
ldots in begin end cases array align left right quad qquad hspace
lfloor rfloor lceil rceil lvert rvert lVert rVert
perp parallel angle triangle square diamond
setminus
mod pmod
infty partial
setminus
gcd lcm det dim ker
left right
overline hat tilde bar vec
mathbb N Z Q R C
emptyset
`
Also treat these *literal* (non-command) LaTeX-ish fragments as math when they are clearly
expressions: `2C(n,2)`, `C(n,2)`, `n choose 2` are prose — leave them; but `2 \binom{n}{2}`,
`n!`, `4^n`, `x_1` inside a command-bearing run stay together.

### 2. Balance the `$$` delimiters
Fix the 3 unbalanced e16 statements so every `$$` opens and closes with `$$`
(use `$$ ... $$` for display math, `$...$` for inline).

### 3. Restore lost backslashes on operators
Only inside fragments that are already mathematical (i.e. adjacent to LaTeX commands, or
between capitalised atoms / parentheses). Mapping, longest first:

```
rightarpoons/rightar -> \Rightarrow
Leftarrow -> \Leftarrow
Leftrightarrow -> \Leftrightarrow
leftrightarrow -> \leftrightarrow
Leftrightarrow -> \Leftrightarrow
leftrightarrow -> \leftrightarrow
Rightarrow -> \Rightarrow
Leftarrow -> \Leftarrow
implies -> \implies
iff -> \iff
land  -> \land   (only between atoms, e.g. "A land q", "A1, A2 land B")
lor   -> \lor
neq   -> \neq
equiv -> \equiv
cap   -> \cap
cup   -> \cup
setminus -> \setminus
subset -> \subseteq
supset -> \supseteq
in    -> \in     (only in "x in N", "a in A" style, i.e. lowercase atom between spaces)
elem  -> \in
times -> \times
cdot -> \cdot
sum   -> \sum
prod  -> \prod
mod   -> \mod
pmod  -> \pmod
gcd   -> \gcd
lcm   -> \lcm
```
Do NOT change ordinary English words ("cap" in "cap and gown", "in" in "in the exam",
"land" in "land of the free", "mod" in "modulo" is fine to leave alone).

### 4. Clean up placeholder solution steps
Replace every solution step that is exactly `((...))` with either a clean prose step or
remove it, so that no solution step begins with `((` and ends with `))`.
Do the same in the mirrored `.md` files by regenerating them, not by hand-editing.

### 5. Keep the JSON ↔ Markdown mirrors in sync
`content/exams/*.md` are generated from the JSON by `.work/gen_md_twins.py`.
After editing the JSON, regenerate all 8 mirrors:
```
.venv/bin/python .work/gen_md_twins.py
```

### 6. Do not change meaning
- Do NOT change any `correct_answer` value.
- Do NOT change the *wording* of a solution step except to (a) add/remove math delimiters,
  (b) restore a lost backslash, (c) remove the `((...))` wrapper, (d) balance `$$`.
- Do NOT delete a solution step that carries information.
- Do NOT change statements except for math delimiters / lost backslashes / `$$` balance.
- The last solution line of every question must still contain the `correct_answer` text.

## Scope (files you may modify)

- `content/exams/*.json`
- `content/exams/*.md` (only via the generator)
- `content/guides/*.md`
- `content/topics/*.md`
- `content/cheatsheets/*.md`
- `.work/gen_md_twins.py` (only if you must extend it; keep it working for all 8 banks)
- new helper/verification scripts under `.work/` (e.g. `.work/fix_math.py`, `.work/verify_math.py`)

Do NOT modify: `scripts/**`, `website/**`, `src/**`, `tests/**`, `notebooks/**`, `docs/**`,
`data/**`, `documentation/**`, `.gitignore`, `README.md`, `pyproject.toml`, `requirements.txt`.
Other agents are concurrently editing `scripts/build_site.py`, `website/**`, `src/discrete_tools.py`,
`notebooks/**` and `docs/`.

## Hard constraints
- **DO NOT WRITE ANY PDF FILES.** Do not add PDFs to the repo.
- **DO NOT MODIFY `.gitignore`.**
- Do not commit. Do not push. Do not create branches.
- Use `.venv/bin/python` (bare `python3` has no pip/sympy).

## Verification you must run and report
Write `.work/verify_math.py` that, for every content file in scope, reports:
1. the number of text fields still containing a LaTeX command outside math delimiters
   (target: **0**);
2. the number of unbalanced `$$` (target: **0**);
3. the number of `((...))` placeholder steps (target: **0**);
4. for each exam JSON: that every question's `correct_answer` is unchanged from a
   snapshot you take **before** editing, and that each solution's last line still
   contains the correct answer (target: **0** violations);
5. the number of questions per bank after editing (must stay 20/26/51/50/38/26/21/8).

Report the before/after numbers in `.work/briefs/report-math-data.md` and in your final
message. Do not silently skip a file — if you decide a field must stay raw, say so and why.
