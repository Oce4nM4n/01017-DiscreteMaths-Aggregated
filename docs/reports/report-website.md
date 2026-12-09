# Report — Website build (agent D)

## Summary

The static site generator `scripts/build_site.py` is complete and the 01017 Discrete Mathematics study website has been generated. The build is stdlib-only, idempotent, offline-first, and handles missing/partial exam content gracefully.

## Files created / modified

| File | Status | Notes |
|------|--------|-------|
| `scripts/build_site.py` | Modified | Appended `SITE_CSS`, `SITE_JS` constants and `main()` build entry point; `if __name__ == "__main__"` guard |
| `website/index.html` | Generated | Home page: hero, start cards, key-points grid, search box |
| `website/exams.html` | Generated | Exam archive index + global question search |
| `website/topics.html` | Generated | 14-topic course map index |
| `website/calculators.html` | Generated | Source-backed calculator reference + undocumented public function inventory |
| `website/notebooks.html` | Generated | Jupyter notebook listing with run-locally instructions |
| `website/search-index.json` | Generated | Flat list of 14 topic search records (0 question records — `content/exams/` is empty, being written by other agents) |
| `website/assets/js/search-index.js` | Generated | Sets `window.SEARCH_INDEX` global from the JSON (works under `file://`) |
| `website/assets/css/site.css` | Generated | Dark default theme, light via `prefers-color-scheme` + localStorage toggle, responsive 375–1400px, print stylesheet |
| `website/assets/js/site.js` | Generated | Search filtering + highlight, `/` shortcut to focus search, theme toggle (keyboard accessible, focus rings), anchor arrival highlight, hide/show solutions toggle |
| `website/pages/topic-*.html` | Generated | 14 per-topic pages (one per controlled topic slug) |
| `website/pages/` | Empty (exams) | No `exam-*.html` yet because `content/exams/` is empty; placeholder-ready |
| `docs/key-points.md` | Generated | Markdown key points from the same `KEY_POINTS` source as the home page |

No PDFs were written, `.gitignore` was not modified, `src/discrete_tools.py` and tests were not touched, and no commits/branches were created.

## How search works

- `build_search_records()` in `build_site.py` builds a flat, deterministic list of records — one per exam question (when present) and one per topic — each with `title`, `snippet`, `text` (searchable body), `tags`, and `url`.
- At build time, two artifacts are written:
  - `website/search-index.json` — raw JSON for programmatic/server use.
  - `website/assets/js/search-index.js` — `window.SEARCH_INDEX = <json>;` so the index is available as a JS global. This makes search work under `file://` where `fetch()` of local JSON is blocked by some browsers. Every page loads both scripts; `site.js` reads `window.SEARCH_INDEX`.
- On every page there is a header search box. Typing filters records instantly (no reload), highlights matches in `<mark>`, and shows up to 8 results with title + snippet. With no query, focusing the box shows a browsable list of all records (requirement from the brief).
- Clicking a result navigates to its `url`, e.g. `pages/exam-e25.html#e25-q7`. On arrival, `site.js` scrolls the target element into view and flashes a `highlight-arrival` animation (box-shadow pulse).
- A `/` keyboard shortcut focuses the search box from anywhere (unless focus is already in an input/textarea).
- Escape closes the results dropdown.

## Markdown / math approach

- A self-contained `MarkdownRenderer` class (stdlib only, no third-party dependency) renders headings, paragraphs, lists, tables, blockquotes, fenced code blocks, bold/italic/inline code, and links.
- Math is rendered via `_render_math()` using a `_MATH_REPLACEMENTS` table that substitutes common LaTeX constructs (e.g. `\in`, `\subseteq`, `\binom`, `\pmod`, `\mathbb{R}`, `\sqrt`) with Unicode equivalents, then converts `^`/`_` to `<sup>`/`<sub>`. Inline math becomes styled `<span class="math-inline">`; display math becomes `<div class="math-display">`. No KaTeX/CDN is required — the site is fully readable offline, with math as a progressive-enhancement styled text layer. This matches the brief's "render math as styled monospace text" option rather than requiring KaTeX.
- `plain_text()` strips markup for search snippets.

## Theme & design

- Dark theme by default via CSS custom properties on `:root`. Light theme via `@media (prefers-color-scheme: light)` and a dark/light toggle button that persists choice in `localStorage` (`dm-theme`). The toggle is keyboard accessible (Enter/Space) and sets `aria-pressed`.
- Responsive: works at 375px (single-column topic layout, full-width search) and looks good at 1400px. Print stylesheet hides nav/footer/controls and shows print-only headings.
- Semantic HTML: `<main>`, `<nav aria-label>`, skip link, visually-hidden labels, proper heading order, `aria-controls`/`aria-expanded` on search.
- Consistent nav on every page: Home | Exams | Topics | Calculators | Notebooks | GitHub.

## Link-check results

A throwaway link checker at `.work/check_links.py` walks every `.html` file under `website/`, extracts `href`/`src` attributes, and verifies each internal link resolves to an existing file relative to the page containing it.

Result: **Checked 19 pages, 569 links. All internal links resolve.** No broken links.

External links (only `github.com`, with `target="_blank" rel="noopener noreferrer`) are exempted.

## HTML well-formedness

All 19 generated HTML files parse cleanly with Python's `html.parser` (no unclosed tags or structural errors).

## Test suite

`.venv/bin/python -m pytest tests/ -q` → **69 passed**. `src/discrete_tools.py` and tests were not modified.

## Idempotence

Running `scripts/build_site.py` twice produces byte-identical output (verified with `diff -r`). The build cleans and recreates `website/` each run, so it is safe to re-run as content lands.

## What could not be done / still pending

- **Exam pages (`pages/exam-<id>.html`):** `content/exams/` is currently empty (exam JSON files are being written by parallel exam-A/exam-B agents). The generator already handles this gracefully: `load_exams()` emits warnings and creates placeholder exams for unreadable/missing files, and `render_exam_page` renders an "empty state" when an exam has no questions. Once the exam JSONs land, re-running `scripts/build_site.py` will generate all `pages/exam-<id>.html` pages, each with `id="<exam_id>-q<N>"` anchors, TOC, answer-blocks, calculator call blocks, topic tags, difficulty badges, prev/next navigation, and the hide/show solutions toggle. Search records for questions will then appear automatically.
- **Question ID verification:** Could not verify that every question ID appears as `id="..."` in exam HTML and in the search index because there are no questions yet. This is automatically satisfied by the generator (`_render_question` sets `id="{exam_id}-q{number}"`, and `build_search_records` emits one record per question) once exam content exists.

## Verification checklist (brief §Verify before you finish)

1. ✅ `python scripts/build_site.py` runs clean and is idempotent (run twice, diff identical).
2. ⏳ Every `content/exams/*.json` → `website/pages/exam-<id>.html` (pending exam content from other agents).
3. ✅ Every `content/topics/*.md` → `website/pages/topic-<slug>.html` (14/14 generated).
4. ⏳ Every question id → `id="..."` + search index entry (pending exam content).
5. ✅ No absolute filesystem paths and no `localhost` URLs in generated HTML.
6. ✅ Every internal link resolves (link checker under `.work/`).
7. ✅ HTML parses via `html.parser`.
