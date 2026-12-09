# Theory — Binomial theorem

## Purpose

The binomial theorem tells us how to expand a power of a sum, `(a+b)ⁿ`, into a sum of simpler terms. It is one of the most useful tools in discrete mathematics because it connects **algebra** (expanding expressions) with **counting** (choosing items). Whenever you see `(a+b)ⁿ` or need to know how many ways there are to choose `k` things from `n`, the binomial theorem is usually involved. It also explains why the rows of Pascal's triangle are what they are, and it underlies probability, the normal distribution, and many counting formulas.

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `(a+b)ⁿ` | the binomial `(a+b)` raised to the power `n` |
| `n` | a non-negative integer; the exponent / number of factors |
| `C(n,k)` or `binom nk` or `ₖCₙ` | binomial coefficient: "n choose k" — the number of ways to pick k items from n distinct items |
| `n!` | n factorial: `n·(n−1)·…·1` (with `0! = 1`) |
| `Σₖ₌₀ⁿ` | sum over k from 0 up to n |
| `aⁿ⁻ᵏ·bᵏ` | a typical term of the expansion: `a` to power `n−k`, `b` to power `k` |
| `C(n,k) = n! / (k!·(n−k)!)` | formula for computing a binomial coefficient |
| `(1+x)ⁿ` | special case where `a = 1`, `b = x` |
| `Pascal's triangle` | the triangular array of `C(n,k)` values |

---

## Core syllabus

### The binomial theorem (statement)

For any non-negative integer `n`,

$$(a+b)^n = \sum_{k=0}^{n} C(n,k)\, a^{\,n-k} b^k$$

Expanded, this reads:

$$(a+b)^n = C(n,0)a^n + C(n,1)a^{n-1}b + C(n,2)a^{n-2}b^2 + \cdots + C(n,n)b^n$$

**Conditions:** `n` is a non-negative integer. `a` and `b` can be any numbers (or variables).

### What each piece means

- The expansion has exactly `n+1` terms (one for each `k = 0, 1, …, n`).
- In term `k`, the powers of `a` and `b` always add up to `n`: `(n−k) + k = n`. This is why there is no `aⁿ⁺¹` or `b⁻¹` term — every term has total degree `n`.
- The coefficient of `aⁿ⁻ᵏbᵏ` is exactly `C(n,k)`.

### Why the coefficient is C(n,k) — the counting argument

Write `(a+b)ⁿ` as a product of `n` factors:

$$(a+b)^n = (a+b)(a+b)\cdots(a+b) \quad\text{($n$ factors)}$$

To build one term of the expansion, you choose either `a` or `b` from each factor and multiply the choices. Suppose you want the term `aⁿ⁻ᵏbᵏ`. That means you picked `b` from exactly `k` of the `n` factors, and `a` from the remaining `n−k` factors.

How many ways are there to choose *which* `k` factors contribute their `b`? Exactly `C(n,k)` — choose `k` factors out of `n`. Each such choice produces one copy of `aⁿ⁻ᵏbᵏ`, so the total coefficient is `C(n,k)`.

**This is the key idea:** the binomial coefficient is not magic — it is just a count of choices.

### Special case: (1+x)ⁿ

Set `a = 1` and `b = x`:

$$(1+x)^n = \sum_{k=0}^{n} C(n,k)\, x^k$$

Since `1ⁿ⁻ᵏ = 1`, every term is just `C(n,k)·xᵏ`.

Two important consequences follow by plugging in values of `x`:

1. **Set x = 1:** `2ⁿ = Σₖ₌₀ⁿ C(n,k)`. The sum of all binomial coefficients in row `n` is `2ⁿ`. Intuitively, `2ⁿ` counts all subsets of an `n`-element set, and `C(n,k)` counts subsets of size `k`, so adding over all `k` counts all subsets.

2. **Set x = −1:** `0 = Σₖ₌₀ⁿ (−1)ᵏ C(n,k)` for `n ≥ 1`. The alternating sum of a row is zero. Intuitively, the number of even-sized subsets equals the number of odd-sized subsets.

### Pascal's identity

$$C(n,k) = C(n-1,k-1) + C(n-1,k)$$

with boundary conditions `C(n,0) = C(n,n) = 1`.

**Why it works (combinatorial proof):** Fix one distinguished element, call it `x`, in an `n`-element set. To choose `k` elements:

- Either `x` is chosen: then choose the other `k−1` from the remaining `n−1` → `C(n−1,k−1)` ways.
- Or `x` is not chosen: then choose all `k` from the remaining `n−1` → `C(n−1,k)` ways.

These two cases are disjoint and exhaustive, so add them. This is exactly how Pascal's triangle is built: each entry is the sum of the two entries above it.

### Symmetry identity

$$C(n,k) = C(n,n-k)$$

**Why:** choosing `k` items to keep is the same as choosing `n−k` items to leave behind. So row `n` reads the same forwards and backwards: `1, n, …, n, 1`.

---

## Intuition & why — building from fundamentals

**Multiplication comes from independent choices.** Each of the `n` factors `(a+b)` offers an independent choice: `a` or `b`. The fundamental counting (product) rule says independent choices multiply, which is why there are `2ⁿ` total choice-paths before combining like terms.

**Division / factorial comes from overcounting.** `C(n,k) = n!/(k!(n−k)!)` works like this: there are `n!` ways to order all `n` items, but we only care about which `k` are chosen (not their order), so divide by `k!`, and we don't care about the order of the `n−k` leftovers either, so divide by `(n−k)!`.

**Subtraction appears in the alternating sum.** Setting `x = −1` makes terms with odd `k` negative. The result being zero says even-sized and odd-sized subsets are perfectly balanced — a fact that has a beautiful direct proof (pair each subset with its symmetric difference with a fixed element).

**Symmetry appears because "chosen" vs "not chosen" are two sides of the same coin.** `C(n,k)` counts subsets of size `k`; `C(n,n−k)` counts subsets of size `n−k`, which are exactly the complements. Complementation is a bijection, so the counts are equal.

---

## Worked examples

### Example 1 — Expand (a+b)⁴

Using the theorem with `n = 4`:

$$(a+b)^4 = C(4,0)a^4 + C(4,1)a^3b + C(4,2)a^2b^2 + C(4,3)ab^3 + C(4,4)b^4$$

Compute coefficients: `C(4,0)=1`, `C(4,1)=4`, `C(4,2)=6`, `C(4,3)=4`, `C(4,4)=1`.

$$(a+b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$$

Check: coefficients are `1,4,6,4,1` — row 4 of Pascal's triangle. Powers of `a` go `4,3,2,1,0` and powers of `b` go `0,1,2,3,4`; each pair sums to 4. ✓

### Example 2 — Coefficient of x³ in (1+x)⁷

Special case `(1+x)ⁿ` with `n = 7`, term `k = 3`:

coefficient = `C(7,3) = 7!/(3!·4!) = (7·6·5)/(3·2·1) = 35`.

So the `x³` term is `35x³`.

### Example 3 — Sum of a row: prove Σ C(5,k) = 2⁵

$$(1+1)^5 = \sum_{k=0}^{5} C(5,k)·1^k = \sum_{k=0}^{5} C(5,k)$$

Left side: `2⁵ = 32`. Right side: `1 + 5 + 10 + 10 + 5 + 1 = 32`. ✓

Interpretation: a 5-element set has `2⁵ = 32` total subsets; `C(5,k)` counts subsets of size `k`; adding over all sizes gives all subsets.

### Example 4 — Coefficient of x²y³ in (x+y)⁵

Here `a = x`, `b = y`, `n = 5`. We want `aⁿ⁻ᵏbᵏ = x²y³`, so `n−k = 2` and `k = 3`. Consistent since `2+3 = 5`.

Coefficient = `C(5,3) = C(5,2) = 10`. So the term is `10x²y³`.

By symmetry `C(5,3) = C(5,2)` — choosing 3 y's equals choosing 2 x's. ✓

### Example 5 — Alternating sum: Σ (−1)ᵏ C(4,k) = 0

$$(1-1)^4 = \sum_{k=0}^{4} (-1)^k C(4,k) = 1 - 4 + 6 - 4 + 1 = 0$$

The even-sized subsets (`1, 6, 1`) total 8, and the odd-sized subsets (`4, 4`) total 8 — equal, so they cancel. ✓

---

## Connections — how this topic links to the rest of the course

- **Counting / sets:** `C(n,k)` counts k-subsets of an n-set, so `Σ C(n,k) = 2ⁿ` is the total number of subsets. This is the same `C(n,k)` used throughout counting.
- **Pascal's triangle:** each row is the binomial coefficients; Pascal's identity builds the triangle entry by entry.
- **Inclusion–exclusion:** the derangement formula `Dₙ = n!·Σ(−1)ᵏ/k!` uses the alternating binomial sum idea.
- **Polynomials:** `(a+b)ⁿ` is a polynomial; its coefficients are binomial coefficients. The factor theorem and roots connect when you view expansions as polynomials.
- **Probability (extension):** the binomial distribution `P(X=k) = C(n,k)pᵏ(1−p)ⁿ⁻ᵏ` comes directly from the binomial theorem with `a = 1−p`, `b = p`.
- **Number theory (extension):** `C(n,k)` divisibility properties (e.g. Lucas' theorem, Wolstenholme's theorem).

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| Exponents don't sum to n | Every term must be `aⁿ⁻ᵏbᵏ`; writing `aⁿbᵏ` breaks the total-degree rule. | Always check `(n−k) + k = n`. |
| Coefficient is P(n,k) not C(n,k) | Order doesn't matter in the expansion; `C(n,k)` counts subsets, `P(n,k)` counts ordered arrangements. | Use `C(n,k)` unless order genuinely matters. |
| Forgetting `C(n,0) = C(n,n) = 1` | The first and last terms are `aⁿ` and `bⁿ`, each with coefficient 1. | Remember boundaries of Pascal's triangle. |
| `(1+x)ⁿ` vs `(x+1)ⁿ` | Same value, but written in ascending vs descending powers of x. | Be consistent about which variable you call `a` vs `b`. |
| Misapplying symmetry | `C(n,k) = C(n,n−k)`, but this does NOT mean `C(n,k) = C(k,n)`. | The top number `n` stays fixed; only the bottom changes. |
| Alternating sum sign error | `Σ (−1)ᵏ C(n,k)` starts with `+` for `k=0`. | Check the first term is `+C(n,0) = +1`. |

---

## Core vs extension

**Core syllabus (examined):**
- Binomial theorem statement `(a+b)ⁿ = Σ C(n,k)aⁿ⁻ᵏbᵏ`
- Computing binomial coefficients `C(n,k) = n!/(k!(n−k)!)`
- Special case `(1+x)ⁿ`; consequences `Σ C(n,k) = 2ⁿ` and `Σ (−1)ᵏ C(n,k) = 0`
- Pascal's identity and symmetry `C(n,k) = C(n,n−k)`
- Finding a specific coefficient in an expansion

**Extension (useful, not usually examined in depth):**
- Generalized binomial theorem for non-integer / negative `n` (infinite series)
- Binomial distribution in probability
- Generating functions
- Multinomial theorem (expanding `(a+b+c)ⁿ`)
- Divisibility and congruence properties of binomial coefficients

---

## Links

- Derivation: `../derivations/binomial-theorem.md`
- Formula explorer: `../formula-explorer/binomial.md`
- Topic guide: `../../content/topics/binomial-theorem.md`
