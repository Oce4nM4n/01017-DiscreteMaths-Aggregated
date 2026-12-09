# Formula & case explorer

A searchable library of formula families and **all their variations** — conditions,
variables, when/why each applies, worked examples, related formulas, and links to
walkthroughs and theory. Use this to identify the right formula from question wording
and to adapt it when conditions change.

## How to use

1. Find the family matching the question (counting → arrangements; number theory → gcd/CRT; etc.).
2. Match the exact conditions (distinct vs identical, rotations, reflections, adjacency, fixed points).
3. Read the formula, variables, and a worked example.
4. Click through to the derivation (docs/derivations/) and topic guide (content/topics/).

## Master formula table

| # | Formula | Family | Conditions | Variables | When it applies | Link |
|---|---|---|---|---|---|---|
| F1 | `n!` | Permutations | n distinct objects, ordered, all used | n | Order n objects in a row | [counting](#counting) |
| F2 | `P(n,k)` | Permutations | n distinct, choose k ordered, no replacement | n,k | Ordered selection of k from n | [counting](#counting) |
| F3 | `C(n,k)` | Combinations | n distinct, choose k unordered, no replacement | n,k | Unordered selection of k from n | [counting](#counting) |
| F4 | `n^k` | Functions | n domain, m codomain (here m=n), replacement | n,k | k independent n-way choices | [counting](#counting) |
| F5 | `m^n` | Functions | n distinct balls, m distinct boxes, any number | m,n | Distribute distinct into distinct | [counting](#counting) |
| F6 | `P(m,n)` | Injections | n distinct → m distinct, distinct outputs, m≥n | m,n | One box per box / injective | [counting](#counting) |
| F7 | `(n−1)!` | Circular | n distinct, rotations identified | n | Round table, relative order | [counting](#counting) |
| F8 | `(n−1)!/2` | Circular | n distinct, rotations+reflections, n≥3 | n | Necklace / bracelet | [counting](#counting) |
| F9 | `C(n+m−1,m−1)` | Stars & bars | n identical, m distinct boxes, empty allowed | n,m | Identical into distinct | [counting](#counting) |
| F10 | `C(n−1,m−1)` | Stars & bars | n identical, m distinct boxes, nonempty, n≥m | n,m | Identical into distinct, full | [counting](#counting) |
| F11 | `Dₙ` | Derangements | n distinct, no fixed point | n | Nobody gets their own | [counting](#counting) |
| F12 | `C(n,k)·Dₙ₋ₖ` | Derangements | exactly k fixed points | n,k | Exactly k people get own | [counting](#counting) |
| F13 | `n!/(m₁!…mᵣ!)` | Multinomial | n objects, r types, mᵢ of type i, indistinguishable | n,mᵢ | Arrange word with repeats | [counting](#counting) |
| F14 | `2·(n−1)!` | Adjacency | row, A and B adjacent | n | Two together in a row | [counting](#counting) |
| F15 | `n! − 2·(n−1)!` | Adjacency | row, A and B NOT adjacent | n | Two separated in a row | [counting](#counting) |
| F16 | `2·(n−2)!` | Adjacency | circle, A and B adjacent, n≥2 | n | Two together at round table | [counting](#counting) |
| F17 | `(n−1)! − 2·(n−2)!` | Adjacency | circle, A and B NOT adjacent | n | Two separated at round table | [counting](#counting) |
| F18 | `Σ(−1)ʲC(m,j)(m−j)ⁿ` | Surjections | n→m onto | m,n | Every codomain value hit | [counting](#counting) |
| F19 | `|A|+|B|−|A∩B|` | Sets | 2 sets union | — | Inclusion-exclusion, 2 sets | [sets](#sets) |
| F20 | `gcd·lcm = ab` | Number theory | positive integers | a,b | Relate gcd and lcm | [number-theory](#number-theory) |
| F21 | `gcd = sa+tb` | Number theory | Bézout, extended Euclid | a,b,s,t | Linear combination = gcd | [number-theory](#number-theory) |
| F22 | `p∥ab ⇒ p∥a or p∥b` | Number theory | p prime | p,a,b | Euclid's lemma | [number-theory](#number-theory) |
| F23 | `gcd(a,b)=1, a|bc ⇒ a|c` | Number theory | coprime condition | a,b,c | General Euclid's lemma | [number-theory](#number-theory) |
| F24 | CRT unique mod M | Number theory | moduli pairwise coprime | mᵢ,aᵢ | System of congruences | [number-theory](#number-theory) |
| F25 | `Σ C(n,k)aⁿ⁻ᵏbᵏ` | Binomial | expand (a+b)ⁿ | a,b,n | Binomial expansion | [binomial](#binomial) |
| F26 | `2ⁿ` | Sets | subsets of n-element set | n | All subsets | [sets](#sets) |
| F27 | `mⁿ` | Functions | n→m functions | m,n | All functions | [functions](#functions) |
| F28 | `Σᵥ deg(v) = 2m` | Graphs | any undirected graph | v | Handshaking lemma: degree sum = 2×edges | [graphs](./theory-graphs.md) |
| F29 | tree edges = `n−1` | Graphs | tree on n vertices | n | A tree has exactly n−1 edges | [graphs](./theory-graphs.md) |
| F30 | `C(n,2)` | Graphs | complete graph Kₙ edges | n | Every pair of vertices joined | [graphs](./theory-graphs.md) |
| F31 | `⌈n/m⌉` | Pigeonhole | n objects into m containers | n,m | At least one container holds ⌈n/m⌉ | [pigeonhole](./theory-pigeonhole.md) |
| F32 | `|A|≤|B| ∧ |B|≤|A| ⇒ |A|=|B|` | Cantor–Schröder–Bernstein | injections exist both directions | A,B | A bijection exists | [cantor-schroeder-bernstein](./theory-cantor-schroeder-bernstein.md) |
| F33 | `(x−α) | p ⇔ p(α)=0` | Polynomials | factor theorem | x,α,polynomial p | Linear factor x−α iff α is a root | [polynomials](./theory-polynomials.md) |
| F34 | equivalence classes partition `A` | Relations | equivalence relation on A | A | Classes are disjoint and cover A | [relations](./theory-relations.md) |

## Detailed catalogue

### Counting — arrangements & selections

Full detail with conditions, variables, examples, and related formulas:
[Counting formulae & cases](./counting.md)

### Number theory — gcd, lcm, Bézout, Euclid, CRT

[Number theory formulae](./number-theory.md)

### Functions — mⁿ, injections, surjections

[Functions formulae](./functions.md)

### Sets — union, inclusion-exclusion, powerset

[Sets formulae](./sets.md)

### Logic — quantifiers, equivalences, truth tables

[Logic formulae](./logic.md)

## Finding the right formula — recognition guide

| Question wording | Likely family | First formula to try |
|---|---|---|
| "arrange / order / rank / president-VP-secretary" | Permutations | P(n,k) |
| "choose / select / committee / hand" | Combinations | C(n,k) |
| "round table / circle / necklace / bracelet" | Circular | (n−1)! [or /2] |
| "identical items into boxes / candies to children" | Stars & bars | C(n+m−1,m−1) |
| "nobody gets their own / no fixed point" | Derangements | Dₙ |
| "exactly k get their own" | Derangements | C(n,k)·Dₙ₋ₖ |
| "A and B together / adjacent" | Adjacency | block: 2·(n−1)! (row) |
| "A and B separated / not adjacent" | Adjacency | complement: total − together |
| "functions from n-set to m-set" | Functions | mⁿ |
| "injective / one-to-one / distinct outputs" | Injections | P(m,n) |
| "onto / surjective / every value hit" | Surjections | IE formula |
| "at least one of several / union" | Sets/IE | inclusion-exclusion |
| "none of several / avoid all" | Sets/IE | total − IE union |
| "gcd as sa+tb / Bézout" | Number theory | extended Euclid |
| "system of congruences / x ≡ ..." | Number theory | CRT (pairwise coprime) |
| "expand (a+b)ⁿ / coefficient" | Binomial | C(n,k)aⁿ⁻ᵏbᵏ |

## Adjacent case families (often confused)

| Case | Condition | Formula | Distinguishing feature |
|---|---|---|---|
| Circular, rotations only | round table | (n−1)! | reflections distinct |
| Bracelet/necklace | flipping allowed | (n−1)!/2 | reflections identified (n≥3) |
| A and B adjacent (row) | block method | 2·(n−1)! | glue pair, ×2 internal swap |
| A and B adjacent (circle) | block method | 2·(n−2)! | circular block |
| Exactly k fixed points | derangement variant | C(n,k)·Dₙ₋ₖ | choose fixed, derange rest |

Each entry above links to its derivation in `docs/derivations/` and its topic guide in `content/topics/`.
