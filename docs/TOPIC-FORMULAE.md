# Task: make the 14 topic guides fully comprehensive, with a dedicated formula section

Repo: /home/ocean/Documents/DiscreteMaths/DiscreteMaths
WRITE SCOPE (only these): content/topics/*.md (the 14 files).
Do NOT touch content/cheatsheets/, content/exams/, content/guides/, content/workthroughs/,
src/, tests/, scripts/, website/ or notebooks/ - other agents own those.
Do NOT commit, push, or create branches. No PDF files.

## Why
The user wants: "Make sure the topic guides are fully comprehensive and have all content and stuff
and include all formulae. Also make it so theres a separate thing in each topic containing all the
identities and formulae and stuff. Also ensure that each walkthrough then relies on the formulae.
Make the formulae and stuff very comprehensive. for every formula also give 2 example questions
for how they can be used."

## The 14 topics
logic-and-proofs, sets, functions, number-theory, congruences, induction-and-recursion,
counting, binomial-theorem, inclusion-exclusion, relations, graphs,
cantor-schroeder-bernstein, polynomials, pigeonhole

(currently only 4.1K - 7.6K each; they must roughly double or more)

## Requirements for EACH content/topics/<topic>.md
1. A comprehensive, self-contained guide a student can learn the topic from. Keep the existing
   content - extend it, do not delete what is there - and fill the gaps. Cover the definitions,
   the theorems with their hypotheses, the proofs/arguments that are asked for, and the
   algorithmic techniques (including the calculators in src/discrete_tools.py that apply to the
   topic: name them and show a call).
2. A section with EXACTLY this heading, placed early (right after the introduction):
   `## Formulae & identities`
   Inside it, group the formulae under `###` sub-headings by kind, e.g.
   `### Definitions`, `### Counting formulas`, `### Identities`, `### Theorems`, `### Manipulating congruences`.
   Every entry must be:
   - a formula or theorem written in LaTeX inside `$...$` (or `$$...$$` for a display formula),
     with the symbols defined in words right after it;
   - followed by **exactly two example questions** that show how the formula is used, written as a
     numbered list "1. <question> - <how to use the formula> 2. <question> - <how to use the
     formula>". The examples must be REAL, exam-style questions (numerical or symbolic), each with
     a one-line indication of the formula/technique to apply and, where it is short, the answer.
     Vary the difficulty; include at least one "exam trap" style example per group where it makes
     sense (for example a question where the naive count is off by a factor of 2, or a question
     where a necessary condition is not sufficient).
3. The section must be exhaustive for the topic, not a token list. Concretely, the formulae list
   must include, where applicable:
   - logic-and-proofs: propositional connectives and their truth conditions, equivalence,
     implication, contrapositive, quantifier negation, predicate-logic syntax, the signed-tableau
     rules (∧T, ∧F, ∨T, ∨F, ∀T, ∀F, ∃T, ∃F, with the freshness conditions!), validity vs
     satisfiability, proof by contradiction, direct proof, induction, contrapositive, cases.
   - sets: the operations (union, intersection, difference, symmetric difference, complement),
     their algebraic identities (De Morgan, absorption, distributivity, idempotence), power set,
     families of sets, partitions, counting elements of a set.
   - functions: injective/surjective/bijective, inverse, composition, restriction, image/preimage,
     pigeonhole-style counting of functions, iterated functions, permutation as a bijection.
   - number-theory: division algorithm, gcd/lcm, Euclid's algorithm (and its complexity),
     Bezout, primes, Euclid's lemma, fundamental theorem of arithmetic, perfect numbers,
     Fermat/Euler, totient, Chinese remainder theorem, floor/ceiling identities.
   - congruences: congruence relation properties, addition/multiplication of congruences,
     cancelling, solving ax ≡ b (mod m) including the gcd criterion, the Chinese remainder
     theorem, powers modulo m, quadratic residues, Euler's theorem.
   - induction-and-recursion: the induction scheme, strong induction, the step case structure,
     divisibility proofs, sums of powers, recurrence relations and their solution, well-founded
     recursion, termination.
   - counting: the sum and product rules, permutations, combinations, multinomial, circular
     permutations (both conventions), inclusion-exclusion, surjections, derangements, the
     complement rule, the "at most one" case, balls-in-boxes.
   - binomial-theorem: the binomial coefficient, Pascal's rule, Vandermonde's identity, the hockey
     stick identity, the expansion of (x+y)^n, extracting coefficients, negative binomial,
     identities such as sum of binomials = 2^n and sum (-1)^k C(n,k) = 0.
   - inclusion-exclusion: the two-set and n-set forms, the derangement formula, counting onto
     functions, the complement technique, surjection counts, rook-style reasoning.
   - relations: reflexivity, symmetry, antisymmetry, transitivity, equivalence relations and
     classes, partial orders, total orders, well-orders, Hasse diagrams and cover relations,
     lattice/poset counting, composition and closure, the Cantor-Schröder-Bernstein link.
   - graphs: degrees, the handshake lemma, simple vs multigraph, bipartite graphs, K_{m,n},
     complete graphs, Euler circuits and the Euler criterion, Hamilton paths/cycles, planar graphs
     and Euler's formula, tree/forest counts (Cayley), matching, colourings.
   - cantor-schroeder-bernstein: the statement, the two injections, the explicit construction of
     the bijection from A - B0 and B - A0, how to find the bijection, the Schroeder-Bernstein
     proof structure.
   - polynomials: division with remainder, the factor theorem, the fundamental theorem of algebra,
     roots/multiplicities, the extended Euclidean algorithm for polynomials, Bezout for
     polynomials, gcd of polynomials, irreducibility, solving congruences modulo a polynomial.
   - pigeonhole: the principle, the generalised principle, balls in boxes, occupancy bounds,
     pigeonhole on subsets, Ramsey-flavoured consequences, infinite pigeonhole.
4. Each topic must also contain a `## Worked examples` section with at least 4 fully worked
   exam-style problems (statement, method, steps, answer), and a `## Related` section linking to
   the cheatsheet for the same topic (../cheatsheets/<topic>.md), the exam pages, and any relevant
   guide in ../guides/.
5. Keep the existing H1 and the section structure that the website builder expects. The site
   renders these files with the offline markdown+LaTeX renderer, so use LaTeX the same way the
   rest of the repo does (`$...$` inline, `$$...$$` display, `\\binom{n}{k}`, `\\frac{a}{b}`,
   `\\pmod{n}`, `\\mathbb{Z}` etc.). Do not use raw HTML.

## Cross-links
A parallel agent is generating content/workthroughs/*.md (one per exam question). Each workthrough
lists the formulae it uses. After you finish, write .work/briefs/report-topic-formulae.md that
contains:
(a) the final formula count per topic,
(b) any formula that a workthrough uses which is missing from the corresponding topic file (read
    content/workthroughs/*.md and extract every `## Formulae used` bullet, then diff against the
    topic's `## Formulae & identities` section - be thorough, normalise whitespace and LaTeX
    spacing when comparing), and add the missing ones to the topic files,
(c) a list of the two example questions per formula count so it is clear the requirement was met.

## Verification
For each of the 14 files check: it has an H1, a `## Formulae & identities` section, at least 25
formula entries, every formula entry has 2 example questions, a `## Worked examples` section with
>= 4 examples, and a `## Related` section. Print a table: topic | lines | formula entries |
example questions | worked examples. Every topic must have >= 25 formula entries and >= 50 example
questions.

Report the table and the list of additions you made in step (b).
