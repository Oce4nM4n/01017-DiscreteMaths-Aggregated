# Theory — Number theory

## Purpose

Number theory is the study of the integers and their relationships: divisibility, primes, greatest common divisors, least common multiples, and modular arithmetic. It asks questions like "which numbers divide which?", "what is the largest number dividing both a and b?", and "can we solve ax ≡ b (mod m)?".

**Why it matters.** The tools here — Euclid's algorithm, Bézout's identity, the gcd–lcm identity — are among the oldest and most useful in mathematics. Euclid's algorithm computes gcd efficiently without factoring. Bézout's identity expresses the gcd as a combination of the two numbers, which is exactly what you need to find modular inverses and solve linear congruences. The gcd–lcm identity connects two seemingly different ideas (greatest common divisor and least common multiple) with one simple product formula. These are workhorse tools used in congruences, cryptography (RSA), and computer science.

You do not need deep analytic number theory — just divisibility, Euclid's algorithm, Bézout, and gcd–lcm — but you should be able to run the algorithm by hand and explain why each step works.

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `a \| b` | **a divides b**: b = a·k for some integer k | `3 \| 12` (12 = 3·4) |
| `a ∤ b` | a does not divide b | `5 ∤ 12` |
| `gcd(a, b)` | **Greatest common divisor**: largest positive integer dividing both a and b | `gcd(12, 18) = 6` |
| `sfd(a, b)` | Same as gcd (some courses use "sfd") | — |
| `lcm(a, b)` | **Least common multiple**: smallest positive integer that is a multiple of both | `lcm(4, 6) = 12` |
| `a mod b` | Remainder when a is divided by b | `17 mod 5 = 2` |
| `φ(n)` | Euler's totient: count of 1 ≤ k ≤ n with gcd(k,n) = 1 | `φ(6) = 2` (1 and 5) |
| `p`, `q` | Usually denote primes | 2, 3, 5, 7, … |
| `ℕ`, `ℤ` | Natural numbers, integers | — |
| `≡ (mod m)` | Congruent modulo m (same remainder) — see congruences page | `17 ≡ 2 (mod 5)` |

**Convention:** divisibility `a \| b` is usually defined for `a ≠ 0`; `0 \| b` is false (division by zero). Every nonzero integer divides 0 (since 0 = a·0).

## Core syllabus

### 1. Divisibility and primes

`a \| b` (read "a divides b") means `b = a·k` for some integer k. We also say a is a divisor/factor of b, or b is a multiple of a.

Basic facts:
- `1 \| n` and `n \| n` for every integer n.
- `n \| 0` for every nonzero n (0 = n·0).
- If `a \| b` and `b \| c`, then `a \| c` (divisibility is transitive).
- If `a \| b` and `a \| c`, then `a \| (b + c)` and `a \| (xb + yc)` for any integers x, y (divisibility is preserved under linear combinations).

A **prime** is a positive integer p > 1 whose only positive divisors are 1 and p. Examples: 2, 3, 5, 7, 11, … The number 1 is **not** prime (it has only one positive divisor). Every integer > 1 is either prime or a product of primes (fundamental theorem of arithmetic — stated here, proved in extension).

### 2. Euclid's lemma and the general divisibility fact

**Euclid's lemma:** If p is prime and `p \| ab`, then `p \| a` or `p \| b`.

*Why primality matters:* If p is prime and p does not divide a, then `gcd(p, a) = 1`. Bézout gives `1 = s·p + t·a`. Multiply by b: `b = s·pb + t·ab`. Since p divides both terms on the right (`p \| pb` and `p \| ab`), p divides b. So if p ∤ a then p \| b; hence p \| a or p \| b.

**General form:** If `gcd(a, b) = 1` and `a \| bc`, then `a \| c`. (Same proof, using Bézout for a and b instead of needing p prime.)

Trap: `a \| bc` does **not** imply `a \| b` or `a \| c` unless a is prime or coprime to the other factor. Example: `6 \| (2·3)` = 6, but 6 ∤ 2 and 6 ∤ 3. Here 6 is composite, so Euclid's lemma does not apply.

### 3. Euclid's algorithm

To compute `gcd(a, b)` (assume a ≥ b > 0):
1. Divide a by b: `a = q·b + r`, with `0 ≤ r < b`.
2. Replace (a, b) with (b, r).
3. Repeat until the remainder is 0. The last non-zero remainder is `gcd(a, b)`.

*Why it works:* `gcd(a, b) = gcd(b, r)` because any common divisor of a and b also divides r = a − q·b, and any common divisor of b and r also divides a = q·b + r. So the set of common divisors is unchanged at each step; the gcd is preserved. The remainments strictly decrease, so the process terminates. When remainder is 0, the last non-zero remainder divides everything before it — it is the gcd.

### 4. Extended Euclid and Bézout's identity

**Bézout's identity:** For any integers a, b (not both zero), there exist integers s, t such that
$$\gcd(a, b) = s \cdot a + t \cdot b.$$

Moreover, every number of the form `s·a + t·b` (a linear combination of a and b) is a multiple of `gcd(a, b)`, and `gcd(a, b)` is the *smallest positive* such linear combination.

**Extended Euclid:** Run Euclid's algorithm, recording each remainder as a linear combination of a and b, then back-substitute to express the final remainder (the gcd) as `s·a + t·b`.

*Why it works:* Each remainder `r_i = a_i − q_i·b_i` is itself a linear combination of the previous two remainders, which are themselves linear combinations of a and b. By induction, every remainder — including the last one (the gcd) — is `s·a + t·b` for some integers s, t.

Consequence: `gcd(a, b) = 1` iff there exist s, t with `s·a + t·b = 1`. This is the key to modular inverses.

### 5. The gcd–lcm identity

For positive integers a, b:
$$a \cdot b = \gcd(a, b) \cdot \operatorname{lcm}(a, b).$$

Equivalently: `lcm(a, b) = a·b / gcd(a, b)`.

*Why (prime-by-prime):* Write a and b in prime factorization:
`a = ∏ pᵢ^αᵢ`, `b = ∏ pᵢ^βᵢ`.
- `gcd` takes the **minimum** exponent for each prime: `∏ pᵢ^min(αᵢ,βᵢ)`.
- `lcm` takes the **maximum** exponent: `∏ pᵢ^max(αᵢ,βᵢ)`.
- `gcd · lcm` takes `min + max = αᵢ + βᵢ` for each prime, which is exactly `a · b = ∏ pᵢ^(αᵢ+βᵢ)`.

This lets you compute lcm from gcd (via Euclid's algorithm) without prime factorizing — much faster for large numbers.

## Intuition & why

**Why gcd is preserved by `gcd(a,b) = gcd(b, a mod b)`:** A common divisor of a and b must divide any combination `a − q·b`, in particular the remainder `r = a − q·b`. Conversely a common divisor of b and r must divide `q·b + r = a`. So the two pairs have exactly the same common divisors, hence the same greatest one. The remainder gets smaller each time, so we reach 0 quickly.

**Why Bézout's coefficients exist:** Think of Euclid's algorithm as building the gcd from a and b using only addition, subtraction, and multiplication by integers. Since each new remainder is `previous − quotient·(one before)`, substituting back expresses everything in terms of a and b. The final remainder (gcd) inherits this form: `gcd = s·a + t·b`.

**Why the gcd–lcm identity holds:** For each prime, gcd takes the smaller exponent (what both share) and lcm takes the larger (what is needed to cover both). Adding min + max gives the sum of exponents, which is what the product a·b has. So splitting each prime's exponent into "shared part" (min) and "extra part" (max − min) partitions the total exactly.

**Why Euclid's lemma needs primality:** If p is prime and p divides ab but not a, then p shares no factor with a, so the factor p in ab must come entirely from b. If p is composite (like 6), its factors can be split between a and b (6 divides 2·3 because 2 contributes the factor 2 and 3 contributes the factor 3), so p need not divide either alone.

## Worked examples

### Example 1 — Euclid's algorithm: gcd(343, 105)

```
343 = 3·105 + 28
105 = 3·28  + 21
 28 = 1·21  +  7
 21 = 3·7   +  0
```
The last non-zero remainder is 7, so `gcd(343, 105) = 7`.

Check: 343 = 7·49 and 105 = 7·15, and gcd(49, 15) = 1, so 7 is indeed the greatest common divisor. ✓

### Example 2 — Extended Euclid: Bézout coefficients for 343 and 105

Back-substitute from Example 1:

`7 = 28 − 21`
`21 = 105 − 3·28`, so `7 = 28 − (105 − 3·28) = 4·28 − 105`
`28 = 343 − 3·105`, so `7 = 4·(343 − 3·105) − 105 = 4·343 − 12·105 − 105 = 4·343 − 13·105`

So `s = 4`, `t = −13`, and `4·343 + (−13)·105 = 1372 − 1365 = 7`. ✓

This means `gcd(343, 105)` is a linear combination of 343 and 105, as Bézout promises.

### Example 3 — lcm via the gcd–lcm identity

`lcm(343, 105) = 343 · 105 / gcd(343, 105) = 36015 / 7 = 5145.`

Check by prime factorization: 343 = 7³, 105 = 3·5·7.
- `gcd = 7` (only common prime, min exponent 1).
- `lcm = 3 · 5 · 7³ = 3 · 5 · 343 = 5145`.
And `7 · 5145 = 36015 = 343 · 105`. ✓

Notice we did not need to factor 343 to get the lcm — we used Euclid's algorithm for the gcd, then one multiplication and division.

### Example 4 — Euclid's lemma needs primality

Does `6 \| (2·3)` imply `6 \| 2` or `6 \| 3`? `2·3 = 6`, so 6 divides 6. But 6 ∤ 2 and 6 ∤ 3. So the implication fails — because 6 is composite, its factors (2 and 3) are split across the two multiplicands.

By contrast, if a prime p divides ab, the prime cannot be split — p as a whole must divide a or b. That is Euclid's lemma.

### Example 5 — General divisibility fact

If `gcd(a, b) = 1` and `a \| bc`, then `a \| c`. Example: `gcd(4, 6) = 2`, not 1, so the condition fails — indeed `4 \| (6·2)` = 12 but `4 ∤ 2`. Good that we needed coprimality.

Example where it holds: `gcd(3, 5) = 1` and `3 \| (5·6)` = 30, so `3 \| 6`. True. ✓

## Connections — how number theory links to other topics

- **Congruences:** Bézout's identity gives modular inverses: if `gcd(a, m) = 1`, then `s·a + t·m = 1`, so `s·a ≡ 1 (mod m)` and s is the inverse of a mod m. Solving `ax ≡ b (mod m)` uses gcd(a, m) and the same division ideas.
- **Sets:** Multiples of a number form a set; common divisors are the intersection of divisor sets; gcd is the largest element of that intersection.
- **Functions:** `f(n) = n mod m` maps integers to residues; `gcd(a, ·)` is a function of one variable.
- **Logic:** Divisibility statements and Euclid's lemma are implications; proofs use direct reasoning and contradiction.
- **Counting:** gcd appears in counting reduced fractions, Euler's totient (counting coprime numbers), and necklace/bracelet counting (extension).
- **Induction:** Euclid's algorithm's termination and correctness are proved by induction/well-ordering.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| `a \| bc` ⇒ `a \| b` or `a \| c` | Looks like Euclid's lemma | Only valid if a is prime (or gcd(a,b)=1 giving a\|c). Composite counterexample: 6∥2·3 but divides neither. |
| Forgetting `gcd(a,m) \| b` condition for linear congruences | Seen later, but rooted here | A linear combination `s·a + t·b` is always a multiple of gcd(a,b). |
| Mixing up gcd and lcm | Both involve common multiples/divisors | gcd ≤ min(a,b); lcm ≥ max(a,b). Product identity ties them. |
| Thinking 1 is prime | "Only divisors 1 and itself" — but 1 = itself | Prime requires p > 1 with exactly two positive divisors. 1 has only one. |
| `gcd(d, m) = 1` assumed for d = gcd(a,b), m = lcm(a,b) | Overgeneralizing | Not true in general: gcd(12,18)=6, lcm=36, gcd(6,36)=6 ≠ 1. |
| Stopping Euclid's algorithm too early | Missing the last non-zero remainder | Continue until remainder is exactly 0; the gcd is the previous remainder. |
| Sign errors in back-substitution | Tracking s, t by hand is fiddly | Check your final `s·a + t·b = gcd` numerically (as in Example 2). |

## Core vs extension

**Core (examined):** divisibility `a \| b`; primes (1 not prime); Euclid's lemma; general form `gcd(a,b)=1 ∧ a\|bc → a\|c`; transitivity and linear-combination closure of divisibility; Euclid's algorithm (and why gcd is preserved); Bézout's identity (`gcd = s·a + t·b`, found by back-substitution); every linear combination is a multiple of gcd; gcd–lcm identity `a·b = gcd·lcm` and computing lcm from gcd.

**Extension (useful, not core):** prime factorization / fundamental theorem of arithmetic; Euler's totient φ(n); Fermat's little theorem; modular inverses and Euler's theorem; primitive roots; linear Diophantine equations `ax + by = c` in full generality.

## Links

- Derivation: `../derivations/gcd-lcm-bezout.md`
- Formula explorer: `../formula-explorer/number-theory.md`
- Simulation: `../../content/simulations/sim-euclid.html` (Euclidean algorithm)
- Topic guide: `../../content/topics/number-theory.md`
