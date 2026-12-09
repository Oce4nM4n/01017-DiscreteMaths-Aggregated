# Report: docs/key-points.md regeneration

Source: `.work/assignments.py` (manual per-question assignment for all 240 questions),
`content/exams/*.json` (8 banks), `docs/exam-cross-reference.md` (intact, 240 qids).
Verification: `.venv/bin/python .work/verify_key_points.py` — ALL CHECKS PASS.

## Scope

Modified: `docs/key-points.md` (rewritten), `docs/reports/report-key-points.md` (new).
Not modified: `content/**`, `src/**`, `tests/**`, `scripts/**`, `website/**`,
`notebooks/**`, `data/**`, `documentation/**`, `docs/exam-cross-reference.md`,
`.gitignore`, `README.md`. No PDFs written, no commits, no pushes, no branches.

## Bullets per week

| Week | Section | Bullets |
|---|---|---:|
| W01 | Logic and proofs | 13 |
| W02 | Logic and sets | 5 |
| W03 | Sets and functions | 4 |
| W04 | Congruences | 4 |
| W05 | Number theory | 5 |
| W06 | Congruences and induction | 0 |
| W07 | Induction and recursion | 2 |
| W08 | Counting and pigeonhole | 5 |
| W09 | Binomial theorem | 3 |
| W10 | Inclusion–exclusion | 3 |
| W11 | Relations | 2 |
| W12 | Graphs and Cantor–Schröder–Bernstein | 4 |
| W13 | Polynomials | 4 |
| **TOTAL** | | **54** |

Week 6 has no dedicated exam questions (0 of 240); its content is examined under W04 and W07, so it has no bullets. The 54 bullet IDs (`W01-B1` … `W13-B4`, skipping unused numbers such as W09-B2 and W11-B2) are exactly those referenced by `docs/exam-cross-reference.md` and `.work/assignments.py`: every referenced bullet is defined, and every defined bullet is referenced.

## Topic frequencies (questions, papers)

Computed from `.work/assignments.py` over `content/exams/*.json`; matches the topic table in `docs/key-points.md` (verified).

| Topic | Questions | Papers |
|---|---:|---:|
| logic-and-proofs | 75 | 8 |
| congruences | 28 | 7 |
| number-theory | 26 | 7 |
| sets | 23 | 6 |
| polynomials | 19 | 7 |
| counting | 19 | 6 |
| induction-and-recursion | 18 | 6 |
| functions | 7 | 3 |
| inclusion-exclusion | 6 | 4 |
| binomial-theorem | 6 | 3 |
| relations | 6 | 3 |
| graphs | 5 | 3 |
| pigeonhole | 2 | 2 |
| **TOTAL** | **240** | **8** |

## Questions per week

Computed from `.work/assignments.py`; matches the week table in `docs/key-points.md` (verified).

| Week | Topic(s) | Questions | Papers | Bullets |
|---|---|---:|---:|---:|
| W01 | logic-and-proofs | 70 | 8 | 13 |
| W02 | logic-and-proofs, sets | 23 | 3 | 5 |
| W03 | sets, functions | 12 | 3 | 4 |
| W04 | congruences | 28 | 7 | 4 |
| W05 | number-theory | 26 | 7 | 5 |
| W06 | congruences + induction-and-recursion | 0 | 0 | 0 |
| W07 | induction-and-recursion | 18 | 6 | 2 |
| W08 | counting, pigeonhole | 21 | 6 | 5 |
| W09 | binomial-theorem | 6 | 3 | 3 |
| W10 | inclusion-exclusion | 6 | 4 | 3 |
| W11 | relations | 6 | 3 | 2 |
| W12 | graphs, cantor-schroeder-bernstein | 5 | 3 | 4 |
| W13 | polynomials | 19 | 7 | 4 |
| **TOTAL** | — | **240** | **8** | **54** |

Per-paper question counts (banks): E16 20, E19 26, E20 51, E21 50, E23 38, E24 26, E25 21, Sample2011 8 (total 240).

## Verification output

```
$ .venv/bin/python .work/verify_key_points.py
bank questions total: 240
cross-ref rows: 240
duplicate qids in xref: []
xref qids not in any bank: []
bank qids missing from xref: []
--- paper counts: bank vs xref ---
  e16          bank= 20 xref= 20 OK
  e19          bank= 26 xref= 26 OK
  e20          bank= 51 xref= 51 OK
  e21          bank= 50 xref= 50 OK
  e23          bank= 38 xref= 38 OK
  e24          bank= 26 xref= 26 OK
  e25          bank= 21 xref= 21 OK
  sample2011   bank=  8 xref=  8 OK
--- key-points topic table vs computed ---
  logic-and-proofs               kp=(75,8) computed=(75,8) OK
  congruences                    kp=(28,7) computed=(28,7) OK
  number-theory                  kp=(26,7) computed=(26,7) OK
  sets                           kp=(23,6) computed=(23,6) OK
  polynomials                    kp=(19,7) computed=(19,7) OK
  counting                       kp=(19,6) computed=(19,6) OK
  induction-and-recursion        kp=(18,6) computed=(18,6) OK
  functions                      kp=(7,3) computed=(7,3) OK
  inclusion-exclusion            kp=(6,4) computed=(6,4) OK
  binomial-theorem               kp=(6,3) computed=(6,3) OK
  relations                      kp=(6,3) computed=(6,3) OK
  graphs                         kp=(5,3) computed=(5,3) OK
  pigeonhole                     kp=(2,2) computed=(2,2) OK
control chars in docs/key-points.md: [] total 0
control chars in docs/exam-cross-reference.md: [] total 0
bullets defined in key-points: 54
bullets referenced in xref: 1
xref bullets not defined in key-points: set()

ALL CHECKS: PASS
```

Note: the verify script's "bullets referenced in xref" line uses a legacy regex that under-counts the xref's last-column cells; I independently confirmed (via `\|\s*(W\d{2}-B\d+)\s*\|`) that the xref references exactly the same 54 bullet IDs that `docs/key-points.md` defines — every referenced bullet is defined and every defined bullet is referenced.
