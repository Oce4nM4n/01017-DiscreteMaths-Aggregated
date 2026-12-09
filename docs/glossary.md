# Glossary of notation

Consolidated reference for every symbol used across the 01017 Discrete Mathematics
theory pages, formula explorer, derivations and exam system. Symbols are grouped
by topic; each entry gives the meaning and where it appears.

## Counting

| Symbol | Meaning | Appears in |
|---|---|---|
| `n!` | n factorial = n·(n−1)·…·1 | permutations, arrangements |
| `P(n,k)` | permutations of k ordered from n = n!/(n−k)! | counting, functions |
| `C(n,k)` or `binom nk` | combinations of k unordered from n = n!/(k!(n−k)!) | counting |
| `Dₙ` | derangements of n = n!·Σ(−1)ᵏ/k! ≈ n!/e | counting, inclusion-exclusion |
| `mⁿ` | functions from an n-set to an m-set (n independent m-way choices) | counting, functions |
| `C(n+m−1, m−1)` | stars & bars: n identical into m distinct, empty allowed | counting |
| `C(n−1, m−1)` | stars & bars: n identical into m distinct, nonempty | counting |
| `n!/(m₁!…mᵣ!)` | multinomial: arrange n with r indistinguishable types | counting |
| `(n−1)!` | circular arrangements, rotations identified | counting |
| `(n−1)!/2` | bracelet/necklace, rotations+reflections identified (n≥3) | counting |
| `2·(n−1)!` | two specific items adjacent in a row | counting |
| `2·(n−2)!` | two specific items adjacent in a circle | counting |
| `Σ(−1)ʲ C(m,j)(m−j)ⁿ` | surjections n→m (inclusion–exclusion) | counting |

## Sets & logic

| Symbol | Meaning | Appears in |
|---|---|---|
| `∪, ∩, \` | union, intersection, set difference | sets |
| `Aᶜ` or `¬A` | complement of A | sets, logic |
| `⊆, ⊂` | subset, proper subset | sets |
| `∅` | empty set | sets |
| `P(A)` / `2ᴬ` | powerset of A | sets |
| `2ⁿ` | number of subsets of an n-element set | sets |
| `|A|` | cardinality (size) of set A | sets, relations, CSB |
| `∧, ∨, ¬, →, ↔` | and, or, not, implies, iff | logic |
| `∀, ∃` | for all, there exists | logic |
| `⊨, ⊢` | semantic entailment, syntactic provability | logic |
| `T, F` / `1, 0` | true, false | logic |
| `p ∧ q`, `p ∨ q`, `¬p`, `p → q` | propositional forms | logic |
| `¬(p ∨ q) ⇔ ¬p ∧ ¬q` | De Morgan's laws | logic |

## Relations & functions

| Symbol | Meaning | Appears in |
|---|---|---|
| `a R b` / `(a,b) ∈ R` | a related to b under relation R | relations |
| `R ⊆ A × B` | relation from A to B | relations |
| `R⁻¹` | inverse relation | relations |
| `R ∘ S` | composition (do S, then R) | relations |
| `id_A` | identity relation on A | relations |
| `[a]` | equivalence class of a | relations |
| `A/R` | quotient set (set of equivalence classes) | relations |
| `≼` | partial order | relations, graphs |
| `f: A → B` | function from A to B | functions |
| `f: A ↪ B` | injection f from A to B | functions, CSB |
| `f: A ↠ B` | surjection f from A to B | functions |
| `f: A ↔ B` | bijection f from A to B | functions, CSB |
| `dom(f)`, `ran(f)` | domain, range of f | functions, relations |
| `f⁻¹` | inverse function (if bijective) | functions |

## Graphs

| Symbol | Meaning | Appears in |
|---|---|---|
| `G = (V, E)` | graph with vertices V, edges E | graphs |
| `n = \|V\|`, `m = \|E\|` | vertex count, edge count | graphs |
| `uv` / `{u,v}` | undirected edge between u, v | graphs |
| `(u,v)` | directed edge u→v | graphs |
| `deg(v)` | degree of v (incident edge count) | graphs |
| `N(v)` | neighbourhood of v | graphs |
| `u ~ v` | u adjacent to v | graphs |
| `d(u,v)` | shortest-path distance u to v | graphs |
| `Kₙ` | complete graph on n vertices | graphs |
| `A` | adjacency matrix (Aᵢⱼ = 1 iff edge) | graphs |
| `Σᵥ deg(v) = 2m` | handshaking lemma | graphs |
| tree on n vertices has n−1 edges | tree characterisation | graphs |

## Number theory & congruences

| Symbol | Meaning | Appears in |
|---|---|---|
| `gcd(a,b)` | greatest common divisor of a, b | number theory |
| `lcm(a,b)` | least common multiple of a, b | number theory |
| `ab = gcd·lcm` | gcd–lcm product identity | number theory |
| `gcd = sa + tb` | Bézout identity | number theory |
| `a | b` | a divides b | number theory, polynomials |
| `p ∥ ab ⇒ p ∥ a or p ∥ b` | Euclid's lemma (p prime) | number theory |
| `gcd(a,b)=1, a\|bc ⇒ a\|c` | general Euclid's lemma | number theory |
| `a ≡ b (mod m)` | congruence modulo m | congruences |
| `x ≡ aᵢ (mod mᵢ)` | system of congruences (CRT) | congruences |
| `M = m₁·…·mₖ` | product modulus (CRT, pairwise coprime) | congruences |

## Polynomials

| Symbol | Meaning | Appears in |
|---|---|---|
| `F[x]` | polynomials over field F | polynomials |
| `deg(p)` | degree of polynomial p | polynomials |
| `p | q` | p divides q | polynomials |
| `gcd(p,q)` | polynomial greatest common divisor | polynomials |
| `p(α)` | evaluate p at α | polynomials |
| `p(α) = 0` ⇔ `(x−α) | p` | factor theorem | polynomials |
| `p = q·s + r`, `deg(r) < deg(s)` | division algorithm | polynomials |

## Induction & recursion

| Symbol | Meaning | Appears in |
|---|---|---|
| `P(n)` | proposition depending on n | induction |
| Base case `P(0)` or `P(1)` | induction anchor | induction |
| Inductive step `P(n) ⇒ P(n+1)` | induction step | induction |
| `f(0) = c; f(n) = …f(k)…` | recursive definition | induction |

## Binomial theorem

| Symbol | Meaning | Appears in |
|---|---|---|
| `(a+b)ⁿ = Σ C(n,k) aⁿ⁻ᵏ bᵏ` | binomial expansion | binomial |
| Pascal's rule `C(n,k) = C(n−1,k−1)+C(n−1,k)` | Pascal's triangle recurrence | binomial |

## Pigeonhole principle

| Symbol | Meaning | Appears in |
|---|---|---|
| n objects into m containers, n > m | some container has ≥ 2 | pigeonhole |
| `⌈n/m⌉` | generalised pigeonhole lower bound | pigeonhole |
| n ≥ m·(k−1)+1 | guarantees ≥ k in one container | pigeonhole |

## Cantor–Schröder–Bernstein

| Symbol | Meaning | Appears in |
|---|---|---|
| `|A| ≤ |B|` | injection A → B exists | CSB, sets |
| `|A| = |B|` | bijection A ↔ B exists | CSB, sets |
| `ℵ₀` | cardinality of ℕ (countably infinite) | CSB |
| `𝔠` | cardinality of ℝ (continuum) | CSB |
| `|ℕ| = |ℤ| = |ℚ| = ℵ₀` | countable sets | CSB |
| `|ℝ| = 𝔠 > ℵ₀` | uncountable (diagonal argument) | CSB |

## Using the glossary

- Read the notation block at the start of each theory page first.
- When a formula uses an unfamiliar symbol, look it up here, then check the linked
  theory page and derivation.
- `|A|` means cardinality in sets/CSB but absolute value elsewhere — context decides.
