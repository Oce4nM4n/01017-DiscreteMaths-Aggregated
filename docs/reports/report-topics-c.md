# Topics-C report — four missing cheatsheets

## Files written

| File | Slug | Textbook basis |
|---|---|---|
| `content/topics/graphs.md` | graphs | Rosen Ch. 10.1–10.5 (week 12) |
| `content/topics/cantor-schroeder-bernstein.md` | cantor-schroeder-bernstein | Rosen §2.5 Exercise 41, graph-theoretic proof (week 12) |
| `content/topics/polynomials.md` | polynomials | Beelen et al. Ch. 6 (week 13) |
| `content/topics/pigeonhole.md` | pigeonhole | Rosen 6.2 (week 8) |

No files outside the topics-C write scope were touched. No PDFs written, no branches/commits/pushes.

## Section-by-section coverage

Every file follows the schema from `.work/briefs/CONTENT-SCHEMA.md` exactly:
`# Title (Dansk term)` → `## Key facts` → `## Formulas` (markdown table, `| Formula | When to use |`) → `## Worked example` (**Problem.** / **Solution.**) → `## Calculator` (runnable python) → `## Common exam traps`.

- **graphs.md**: simple/complete/bipartite graphs, degree, handshaking lemma, Euler paths/circuits, Hamilton paths/circuits + Dirac's theorem, planar graphs + Euler's formula V−E+F=2, the E≤3V−6 and E≤2V−4 bounds (K5, K3,3 non-planar), colouring (χ values), tree properties (|E|=|V|−1). Two worked examples (Euler path MC question; K3,3 non-planarity).
- **cantor-schroeder-bernstein.md**: precise theorem statement (injections f:A→B, g:B→A ⇒ bijection h:A→B), constructive proof via A0 = A\g(B), A_{i+1} = g(f(A_i)), C = ∪ Ai, h(a) = f(a) on C else g⁻¹(a); finite vs infinite case (ℕ0 → ℕ+). Worked example walks the finite construction layer by layer plus an infinite case and an MC check.
- **polynomials.md**: F[x], degree, division algorithm, divisibility, factor theorem, monic gcd, Euclidean algorithm, extended Euclidean/Bézout identity sf+tg=gcd(f,g), irreducibles, unique factorization, Z/F[x] parallel. Two worked examples (gcd(x⁴+x²+1, x²+x+1); Bézout for coprime x³+x+1 and x²+1).
- **pigeonhole.md**: basic and generalized form (⌈n/m⌉, m(k−1)+1), boxes-as-you-define-them, remainders mod n, prefix-sum subset sums, pair sums, birthday guarantee (367). Two worked examples (remainders MC; sum-to-21 selection).

## Calculator functions used (all already present in `src/discrete_tools.py`; none added)

- graphs: `bipartite_degree_check`, `hypercube_info`
- cantor-schroeder-bernstein: `cantor_schroeder_bernstein_bijection`
- polynomials: `polynomial_gcd`, `polynomial_extended_gcd`
- pigeonhole: `subset_count_size`, `minimum_selections_for_sum`, `subset_parity_counts_1_to_n`

No new functions were added to `src/discrete_tools.py` and no tests were added/modified — every needed calculator already existed, and the hard constraint of additive-only edits to the shared library was respected.

## Verification

Throwaway script: `.work/verify_topics_c.py` (gitignored scratch under `.work/`). It checks, for each of the four files: all six headings present in order, and that the exact calculator snippet ships and runs. Output:

```
graphs.md: all six headings present in order
graphs.md: calculator snippet OK
     > Exists without multiple edges
     > 8 12 3 True
cantor-schroeder-bernstein.md: all six headings present in order
cantor-schroeder-bernstein.md: calculator snippet OK
     > {1: 'z', 2: 'x', 3: 'y'}
     > True
polynomials.md: all six headings present in order
polynomials.md: calculator snippet OK
     > x**2 + x + 1
     > 1 1 -x
     > 1
pigeonhole.md: all six headings present in order
pigeonhole.md: calculator snippet OK
     > 11
     > 55
     > 32
```

Test suite: `.venv/bin/python -m pytest tests/ -q` → **69 passed** (identical to the baseline before my changes).

LaTeX conventions followed: `$...$` inline, `$$...$$` display, `\binom`, `\pmod`, `\gcd`; Danish terms in parentheses on first use; no filler prose. Structure cross-checked against the ten existing topic files (logic-and-proofs, sets, functions, number-theory, congruences, induction-and-recursion, counting, binomial-theorem, inclusion-exclusion, relations) — same heading names, order, and voice.

## Anything not done

Nothing from the assignment. The website (`scripts/build_site.py` templates) and exam question banks are owned by other agents and were deliberately not touched. One calculator that exists but was not used in a runnable snippet: `polynomial_extended_euclidean_table` (polars-backed table printer); `polynomial_extended_gcd` covers the same Bézout computation in snippet form.
