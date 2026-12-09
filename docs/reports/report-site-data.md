# Report: wire machine-readable data + documentation into the static site

**Repo:** `/home/ocean/Documents/DiscreteMaths/DiscreteMaths` (branch `main`)
**File modified:** `scripts/build_site.py` only (plus generated output under `website/`)
**Build command:** `python3 scripts/build_site.py` (stdlib-only)
**Result:** "Site validation passed." with 0 errors, exit code 0

---

## New pages added

| Page | Path | Source | Nav position |
|------|------|--------|--------------|
| Curriculum map | `website/pages/curriculum-map.html` | `data/curriculum_mapping/curriculum.json` | After Exam cross-reference |
| Problem types | `website/pages/problem-types.html` | `data/problem_database/problem_types.json` | After Curriculum map |
| Notes | `website/pages/notes.html` | `documentation/curriculum_overview.md` + `documentation/learning-notes.md` | Last |
| Key points | `website/pages/key-points.html` | `docs/key-points.md` (read from disk) | After Notebooks |
| Exam cross-reference | `website/pages/exam-cross-reference.html` | `docs/exam-cross-reference.md` (read from disk) | After Key points |

All five pages live in `website/pages/` (depth 1) and use `render_base_page()` with `depth=1`, so nav links resolve as siblings (`topic-*.html`, `exam-*.html`, etc.) and root links use `../` (e.g. `../exams.html`).

## Navigation entries added

The `NAV_ITEMS` tuple now lists, in order:

Home, Exams, Topics, Guides, Simulations, Calculators, Interactive solvers, Cheatsheets, Workthroughs, Notebooks, **Key points**, **Exam cross-reference**, **Curriculum map**, **Problem types**, **Notes**

Every nav target resolves to an existing file; `validate_site` checks this and passes with 0 errors.

## Search-index entries added

Five new records appended to `website/search-index.json` and `website/assets/js/search-index.js`:

- `curriculum-map` — "Curriculum map", tags: `["curriculum-map"]`, URL `pages/curriculum-map.html`
- `problem-types` — "Problem types", tags: `["problem-types"]`, URL `pages/problem-types.html`
- `notes` — "Notes", tags: `["notes"]`, URL `pages/notes.html`
- `key-points` — "Key points", tags: `["key-points"]`, URL `pages/key-points.html`
- `exam-cross-reference` — "Exam cross-reference", tags: `["exam-cross-reference"]`, URL `pages/exam-cross-reference.html`

Search text is derived from page content (curriculum week topics/content, problem-type names/keywords/signals/method, notes markdown, key-points markdown, cross-reference markdown), so the search bar finds "key points", "cross-reference", "curriculum", "problem types", "derangement", "modular inverse", "week 9", etc.

## Fixes applied

### `_rewrite_content_links()` extended to guides + missing-target reporting

Applied to guide pages (previously only cheatsheets/workthroughs). Extended patterns for pages in `website/pages/`:

- `../topics/<slug>.md` → `topic-<slug>.html`
- `../cheatsheets/<slug>.md` → `cheatsheet-<slug>.html`
- `../workthroughs/<qid>.md` → `workthrough-<qid>.html`
- `../guides/<slug>.md` → `guide-<slug>.html`
- `./<slug>.md` (sibling guide) → `guide-<slug>.html`

Link text is preserved unchanged (no double-escaping of already-rendered HTML, e.g. math `<span>` tags inside link text). Any `../…md` target with no corresponding content file is reported via warnings and left unrewritten rather than silently linked.

Fixed a regex that used `([^<]*)` for link text — it failed when link text contained rendered math spans (`<span class="math…">`). Changed to `(.+?)` and stopped double-escaping the text.

### `docs/../data/` link fix in `_render_doc_page`

Added `content.replace("](../data/", "]](../../data/")` so `../data/` references from `website/pages/` resolve one level higher (to repo root).

### Stale root-level HTML cleanup

`build_site()` now removes any `website/*.html` not in the expected root-page set (previously left stale `solvers.html` with outdated nav).

### LaTeX guard fixed (visible text only)

`_visible_text_for_latex_guard()` now strips `<script>`/`<style>` blocks, `<code>` blocks, and attribute values (`aria-label`, `title`, `alt`, `data-*`) before scanning visible text for raw LaTeX patterns (`\frac`, `\binom`, `\sum`, `\forall`, `$$`, bare `$`).

- **Before:** 6,702 warnings (almost all false positives from `aria-label` attributes)
- **After:** 382 warnings (202 raw LaTeX patterns + 180 unmatched `$`)

Remaining warnings are genuine leaks in visible text — e.g. `\sum_{k=0}^{n}` in exam-e21 question statements. These originate in source content files (`content/exams/*.json`, `content/workthroughs/*.md`, `content/guides/*.md`) which are outside the permitted change scope (`scripts/build_site.py` and `website/**` only). They are warnings, not errors; the build passes with 0 errors.

### `docs/key-points.md` read from disk, never written

`render_key_points_markdown()` / hard-coded `KEY_POINTS` is no longer used for page generation. `build_site()` reads `docs/key-points.md` and `docs/exam-cross-reference.md` from disk via `_read_text_file()`, warning (not crashing) if either is missing. Nothing writes to `docs/`.

### Idempotency

Running `python3 scripts/build_site.py` twice produces **byte-identical** output (verified via `md5sum` across all `website/*.html`, `*.json`, `*.js` files).

### Validation

`validate_site()` returns only `errors` (was previously returning a tuple that caused `TypeError`). Checks: nav targets exist, all internal links resolve, search index contains all exams/topics/new pages, topic sections present, `docs/key-points.md` covers all controlled topics (case-insensitive with topic-slug fallback), calculators match public functions. **0 errors.**

## Build output

```
Built 8 exam pages, 14 topic guides, 240 questions, and 524 search records.
Site validation passed.
```

## Scope compliance

- Only `scripts/build_site.py` and `website/**` changed.
- No PDFs added.
- `.gitignore` not modified.
- No commits, pushes, or branches.
- No third-party dependencies (stdlib only).
- `docs/` read from disk, never written to.
