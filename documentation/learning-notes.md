# Learning notes — distilled from the seven student chats

Cross-cutting study notes for DTU 01017 Discrete Mathematics, distilled from the seven
archived study chats in `Learning/Learning/`. Each section is written so a student can
revise from it directly.

## Per-chat key insights

### 1. inclusion-exclusion-applications
- The inclusion–exclusion formula alternates signs: add single sets, subtract pairwise intersections, add triple intersections, and so on.
- "None of the properties" uses the complementary form: start from the universe size and apply the same alternating sum.
- Onto functions from an $m$-element set to an $n$-element set: $\sum_{j=0}^n(-1)^j\binom nj(n-j)^m$.
- Derangements: $D_n = n!\sum_{k=0}^n\frac{(-1)^k}{k!}$; the student verified $D_5 = 44$.
- Prime-counting sieve: integers in $\{1,\dots,30\}$ divisible by none of 2, 3, 5 equals 8 (seven primes plus 1).

### 2. euclidean-algorithm
- The key invariant: $\gcd(a,b) = \gcd(b, a \bmod b)$ via division with remainder $a = q b + r$.
- Extended Euclid back-substitutes to give Bézout coefficients $u,v$ with $\gcd(a,b) = ua + vb$.
- The modular inverse of $a$ mod $m$ exists iff $\gcd(a,m)=1$; it is the Bézout coefficient of $a$ reduced mod $m$.
- Linear congruence $ax\equiv b\pmod m$ has solutions iff $\gcd(a,m)\mid b$.
- Polynomial gcd works over fields ($\mathbb Q$, $\mathbb F_p$) with monic normalization; over $\mathbb Z[x]$ use Gauss's lemma (content × primitive part). The student's demo verified $\gcd(252,105)=21$ with $u=-2, v=5$.

### 3. odd-even-subsets
- Half-parity principle: for $n\ge1$, exactly $2^{n-1}$ subsets have even size and $2^{n-1}$ have odd size (toggle one fixed element to pair them).
- Fails for $n=0$: the empty set has one (even-sized) subset.
- Splitting elements into odds and evens: choosing the odd part and even part independently multiplies the counts.
- $r$-types theorem: with $r$ independent binary properties, each of the $2^r$ parity classes has size $2^{n-r}$.

### 4. circular-seating
- Circular permutations of $k$ distinct people: $(k-1)!$ — fix one person to break rotational symmetry.
- Reflections identified (necklace/bracelet): $(k-1)!/2$ for $k\ge3$.
- Choose-then-arrange two-stage count: $\binom nk(k-1)!$.
- "Two people together" trick: glue them into one block, arrange $(k-1)$ entities cyclically, multiply by $2!$ for the block's internal order.

### 5. generalized-induction
- Induct on a well-founded order, not just one variable. For $\mathbb N\times\mathbb N$ use lexicographic order: $(a,b)<(c,d)$ iff $a<c$, or $a=c$ and $b<d$.
- Strengthen the hypothesis: assume the claim for *all* lexicographically smaller pairs, then the case split mirrors the recursive definition.
- Base cases are the two edges ($m=0$ for all $n$, and $n=0$ for all $m$).

### 6. partitions-in-combinatorics
- Set partitions into exactly $k$ blocks: Stirling numbers of the second kind $S(n,k)$.
- All set partitions (any number of blocks): Bell number $B_n = \sum_k S(n,k)$.
- Integer partitions $p(n)$: write $n$ as a sum of positive integers, order ignored.
- Cycle-type bridge: a block of size $j$ seats in a circle in $(j-1)!$ ways. Permutations of $n$ with profile $1^{m_1}2^{m_2}\cdots$: $\dfrac{n!}{\prod_j (j!)^{m_j}\,m_j!}$.

### 7. restricted-permutations
- Inclusion–exclusion over forbidden consecutive blocks: glue each forbidden block into one super-item.
- Critical distinction: overlapping blocks ($AB,BC$) merge into one triple block ($ABC$); disjoint blocks ($AB,CD$) stay separate.
- The transcript's claimed correction "658" is impossible since $5! = 120$; the verified answer is **64**.

## Cross-cutting lessons (numbered for revision)

1. **Always check the complement.** "None" / "avoid" problems are usually solved as total minus union of bad events.
2. **Restricted permutations = inclusion–exclusion over forbidden blocks.** Glue each forbidden pattern, then alternate signs over glued combinations.
3. **Generalized induction: strengthen the claim.** Hypothesize "all smaller pairs" (or all smaller instances), not just the immediate predecessor.
4. **Half-parity halves the work.** Instead of summing binomial coefficients, pair subsets by toggling one element to get $2^{n-1}$ even and $2^{n-1}$ odd.
5. **Verify numerically before writing down an answer.** A claimed answer larger than the obvious total (e.g. 658 vs $5!=120$) is impossible — the computation wins.
6. **Well-founded order matters.** Induction on $\mathbb N\times\mathbb N$ needs lexicographic (or another well-founded) order; state it explicitly.
7. **Polynomial gcds are up to a scalar.** Normalize to monic over a field; over $\mathbb Z[x]$ use Gauss's lemma content × primitive part.
8. **Blocks are unordered.** In cycle-type counting, divide by $m_j!$ for blocks of the same size — omitting it overcounts.

## Reusable Python helpers (from `src/discrete_tools.py`)

| Helper | What it does | Call example |
|---|---|---|
| `inclusion_exclusion_count(sets)` | Union size of a sequence of sets via alternating sum. | `inclusion_exclusion_count([A, B, C])` |
| `derangements_count(n)` | $D_n$, derangements of $n$ elements. | `derangements_count(5)` → 44 |
| `count_permutations_with_constraints(items, must_not_contain_any=[...])` | Permutations avoiding given consecutive blocks. | `count_permutations_with_constraints('ABCDE', must_not_contain_any=['AB','BC','CD'])` → 64 |
| `extended_euclidean_table(a, b)` | gcd + Bézout coefficients as a polars table (prints $gcd = ua+vb$). | `extended_euclidean_table(252, 105)` |
| `solve_linear_congruence(a, b, m)` | Solve $ax\equiv b\pmod m$; returns `(residue, period)` or `None`. | `solve_linear_congruence(18, 12, 30)` → `(4, 5)` |
| `subset_count_size(n, k)` | $\binom nk$. | `subset_count_size(5, 2)` → 10 |
| `subset_parity_counts_1_to_n(n)` | Parity split of subsets of $\{1,\dots,n\}$. | `subset_parity_counts_1_to_n(5)` |
| `circular_permutations(n)` | $(n-1)!$ circular arrangements. | `circular_permutations(5)` → 24 |
| `circular_permutations_with_reflections(n)` | $(n-1)!/2$ for $n\ge3$ (reflections identified). | `circular_permutations_with_reflections(6)` → 60 |
| `set_partitions_count(n, k)` | Stirling $S(n,k)$. | `set_partitions_count(4, 2)` → 7 |
| `integer_partition_count(n)` | $p(n)$. | `integer_partition_count(5)` → 7 |
| `binomial_coefficient(n, k)` | $\binom nk$, 0 outside range. | `binomial_coefficient(4, 2)` → 6 |

All snippets in the guides run against `src/discrete_tools.py` via `PYTHONPATH=src .venv/bin/python`.

## Open questions from the chats (not fully answered)

- Polynomial extended Euclid over $\mathbb Z[x]$: a Bézout identity need not exist there (e.g. $\gcd(2,x)=1$ but $1=2u+xv$ has no solution); the demo shows the identity over $\mathbb Q[x]$ only. A student-friendly statement of exactly when a $\mathbb Z[x]$ Bézout identity exists was not fully resolved.
- The restricted-permutations transcript contains a student answer of 658 and a teacher "correction" that is itself inconsistent ($5! = 120$ bounds every answer). The verified answer 64 supersedes both; the transcript's reasoning was never fully reconciled.
- The prime-counting sieve example counts 1 together with the primes; a clean separation of "primes in a range" from "numbers not divisible by small primes" (Legendre's formula connection) was mentioned but not developed.
