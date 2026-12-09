# Task: wire the new cheatsheets + calculators into the site, and fix the LaTeX rendering

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): scripts/build_site.py, website/assets/**, and new files under
website/ that the build generates (the build writes into website/ - that is fine).
Do NOT touch src/, tests/, content/exams/*.json or content/topics/*.md (other agents own those).
Do NOT commit, push, or create branches. No PDF files.

The site is a static site built by `scripts/build_site.py` (stdlib-only Python, idempotent,
`.venv/bin/python scripts/build_site.py`). It must keep working with `file://` (no CDN, no
network). Read the whole build script before editing - it is ~3300 lines.

## 1. Cheatsheets are NOT yet in the site (biggest gap)
`content/cheatsheets/` already contains 14 markdown files, one per topic:
  logic-and-proofs.md  sets.md  functions.md  number-theory.md  congruences.md
  induction-and-recursion.md  counting.md  binomial-theorem.md  inclusion-exclusion.md
  relations.md  graphs.md  cantor-schroeder-bernstein.md  polynomials.md  pigeonhole.md
Each has an H1 "# <Title> cheatsheet" and these H2 sections:
  ## Glossary / Definitions, ## Key theorems, ## Formula table,
  ## Identities & manipulation techniques, ## Common exam traps, ## Quick self-check, ## Related
The build script has NO support for content/cheatsheets/. Add it, following EXACTLY the pattern
already used for `content/topics/*.md` and `content/guides/*.md`:
  - a page per cheatsheet at website/cheatsheet-<slug>.html (pick the naming that fits the
    existing conventions and keep the link scan happy),
  - a nav entry (look at how topics and guides appear in the nav),
  - index/listing pages: an index of all cheatsheets, and links to the cheatsheets from the
    relevant topic pages (and from the exam pages' "related study material" if such a block
    exists),
  - search-index records for every cheatsheet (see build_search_records) so that searching for a
    term inside a cheatsheet (for example "totient", "hockey stick", "inclusion-exclusion",
    "Cantor-Schroeder-Bernstein") finds it,
  - the "Related" links inside the markdown must resolve to real pages (fix or map them).
Also add a "Cheatsheets" section to the home page if the home page has similar sections.
Run the build and verify the generated pages contain the section headings and that the search
index contains the cheatsheet entries.

## 2. Register the 13 new binomial/combinatorics calculators
They exist in src/discrete_tools.py but are not listed in the CALCULATOR_GUIDES table in
scripts/build_site.py (~line 1555). Add an entry for each of:
  binomial_simplify(n, k)                    binomial_expansion(n, x=1, y=1)
  binomial_identity_check(n, m, r)           multiset_coefficient(n, k)
  hockey_stick(n, r)                         binom_row(n)
  choose_arrange_breakdown(n, k, r)          circular_permutation_count(n, distinguish_left_right=True, rotations_identical=True)
  surjection_count(n, k)                     derangement_count(n)
  binomial_example_table(values=None)        binom_sanity_check(n, k)
  binomial_coefficient_series(n)
Match the existing entry format exactly (name, signature, one-line description, example call,
when to use it, expected output). Read the actual function bodies in src/discrete_tools.py so the
signatures, semantics and outputs you document are correct - do not guess.

## 3. Fix the LaTeX / formulae rendering ("the formulae and working don't format properly")
The site uses its own offline LaTeX renderer (`_render_math`, `_render_math_fragment`,
`_expand_math_constructs`, `render_inline` in scripts/build_site.py). The user reports that
statements, options and worked solutions do not format properly.
  - `render_inline` currently auto-wraps any line containing a LaTeX command in `$...$`
    (around line 1136-1148). That heuristic is too aggressive: a line that merely mentions a
    command inside prose gets mangled. Make the auto-wrapping safe (only wrap when the line looks
    like a formula, e.g. it is short and mostly maths), and never wrap a line that already
    contains a `$...$` span.
  - The question pagination links use `question.statement[:70]` raw, so raw LaTeX leaks into the
    nav links ("← Previous: $\\forall x ..."). Use the existing `plain_text(...)` helper to strip
    markup before truncating, for both the previous and next links.
  - Check the renderer on the real exam data: after the exam JSONs are fixed, render a few
    statements/options/solutions and confirm that \frac, \binom, \sum with limits, ^ and _,
    \pmod, \equiv, \mathbb, \sqrt and \text all come out readable, with no stray backslashes,
    no "fracab", no unbalanced braces and no literal "$" left on the page.
  - Add a build-time guard: after rendering, scan the generated HTML for leftover raw LaTeX
    markers (e.g. a "\\" followed by a LaTeX command name inside a rendered .math span, or "$"
    characters in text nodes) and print a warning listing the offending files and snippets.
    Make sure the build does not fail on content you cannot fix, but the report must be clean
    for content/exams + content/cheatsheets + content/topics.
  - Do not add MathJax/KaTeX or any CDN/remote asset: the site must work offline from file://.

## 4. Regression guards
  - `.venv/bin/python scripts/build_site.py` must succeed and be idempotent (running it twice
    produces identical output).
  - the build's own link check must pass (it scans generated html for broken links).
  - do not regress the existing UX work in website/assets/css/site.css and website/assets/js/site.js
    (responsive layout at 375px, keyboard focus, "/" search shortcut, theme toggle + persistence,
    search-result navigation, print modes). Keep those behaviours working.
  - report the number of pages generated before and after your change.

## Report
List: the new routes you added, the calculator entries you registered, the LaTeX fixes you made,
the before/after page counts, and any remaining raw-LaTeX warnings (and why they remain).

## 5. NEW (added later): wire in the guided workthroughs and the notebook links
A parallel agent is creating `content/workthroughs/` - one markdown file per exam question,
named after the question id with underscores replaced by hyphens, e.g. `e21-q17.md`,
`sample2011-q3.md`. The files have a fixed structure (H1, "The question", "Strategy",
"Step-by-step solution", "Formulae used", "Common traps", "Related").

Add support for this new content type, mirroring how content/guides/*.md is handled:
  - one page per workthrough, plus an index of all workthroughs,
  - nav entry, home-page section, and links from every exam question to its workthrough (a
    "Guided workthrough" link on each question block, using the id-derived filename above),
  - a link back from the workthrough page to the exam question it belongs to,
  - search-index records for every workthrough so a student can search a phrase from a worked
    solution and land on it.
The directory may be empty or absent when you build - handle that gracefully (skip the content
type, do not crash), and re-run the build once the directory exists.

Also make sure the notebook pages/links are present and clearly labelled, so a student can find
the Jupyter notebooks from the site.

## 6. NEW (added later): do not edit these files
Another agent owns `website/assets/js/site.js` and `website/assets/css/site.css` (it is adding
"Open in VS Code" buttons for the notebooks). Do NOT modify those two files. If you need extra
CSS or JS for your pages, create NEW files (e.g. website/assets/css/cheatsheets.css) and add the
include lines in scripts/build_site.py, which you own.
