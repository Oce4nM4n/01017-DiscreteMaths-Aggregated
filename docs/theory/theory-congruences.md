# Theory — Congruences

## Purpose

Congruences are **modular arithmetic**: doing arithmetic with remainders. Instead of working with full integers, we work with "remainder classes" modulo m, where two numbers are treated as the same when they leave the same remainder upon division by m.

**Why it matters.** Congruences simplify problems by throwing away the parts that don't matter (the multiples of m) and keeping only the remainder. They are used to solve linear equations like `ax ≡ b (mod m)`, to handle systems of simultaneous remainder conditions via the Chinese remainder theorem, and underpin much of computer science (hashing, checksums, cryptography) and number theory (Fermat, Euler). The central ideas are: congruence respects addition, subtraction, and multiplication; cancellation requires invertibility (`gcd(c, m) = 1`); and the Chinese remainder theorem lets you combine remainders with coprime moduli into one remainder.

## Notation

| Symbol | Plain-English meaning | Example |
|---|---|---|
| `a ≡ b (mod m)` | a and b have the same remainder mod m (equivalently `m \| (a − b)`) | `17 ≡ 2 (mod 5)` |
| `m \| (a − b)` | m divides (a − b) | `5 \| 15` since `17 − 2 = 15` |
| `gcd(a, m)` | Greatest common divisor of a and m | `gcd(6, 10) = 2` |
| `a⁻¹ (mod m)` | **Modular inverse** of a mod m: a number with `a·a⁻¹ ≡ 1 (mod m)` | `3⁻¹ ≡ 2 (mod 5)` since `3·2 = 6 ≡ 1` |
| `ℤ_m` or `ℤ/mℤ` | The set of residue classes `{0, 1, …, m−1}` | `ℤ₅ = {0,1,2,3,4}` |
| `[a]` or `ā` | The residue class of a mod m | `[17] = [2]` in ℤ₅ |

**Two equivalent definitions:** `a ≡ b (mod m)` means either (i) a and b have the same remainder when divided by m, or (ii) `m | (a − b)`. These are the same thing: `a = qm + r`, `b = q'm + r` implies `a − b = (q−q')m`.

## Core syllabus

### 1. Congruence rules — arithmetic on residues

`a ≡ b (mod m)` iff `m | (a − b)`.

Congruence respects addition, subtraction, and multiplication: if `a ≡ b` and `c ≡ d (mod m)`, then:
- `a + c ≡ b + d (mod m)`
- `a − c ≡ b − d (mod m)`
- `a·c ≡ b·d (mod m)`

*Why:* `a − b = km` and `c − d = lm`, so `(a + c) − (b + d) = (k + l)m`, and `(ac − bd) = a(c − d) + b(a − b) = a·lm + b·km = (al + bk)m`. So m divides the difference. This means we can reduce numbers mod m at any point during a calculation without changing the result — that's what makes modular arithmetic practical.

Also: `a^k ≡ b^k (mod m)` if `a ≡ b` (repeat multiplication).

### 2. Cancellation — invertibility is the key

`a·c ≡ b·c (mod m)` does **not** let you cancel c in general. You can cancel c exactly when `gcd(c, m) = 1`.

*Why:* `a·c ≡ b·c (mod m)` means `m | c(a − b)`. If `gcd(c, m) = 1`, then by the general divisibility fact (gcd(a,b)=1 and a\|bc → a\|c), `m | (a − b)`, so `a ≡ b`. If `gcd(c, m) = d > 1`, cancellation can fail: `2·1 ≡ 2·6 (mod 10)` (both ≡ 2) but `1 ≢ 6 (mod 10)` — here c = 2, m = 10, gcd = 2 ≠ 1.

So cancellation needs **invertibility**: c has a multiplicative inverse mod m iff `gcd(c, m) = 1` (Bézout: `s·c + t·m = 1` → `s·c ≡ 1 (mod m)`).

### 3. Linear congruence: `ax ≡ b (mod m)`

The linear congruence `ax ≡ b (mod m)`:

- **Has a solution iff `g = gcd(a, m)` divides b.** (`g | b`)
- If solvable, there are exactly **g solutions modulo m**.
- **Method:** divide through by g: `(a/g)x ≡ b/g (mod m/g)`. Now `gcd(a/g, m/g) = 1`, so `a/g` is invertible mod `m/g`. Multiply by its inverse:
  $$x \equiv (b/g) \cdot (a/g)^{-1} \pmod{m/g}.$$
  This gives one solution `x₀` mod `m/g`; the g solutions mod m are `x₀, x₀ + m/g, x₀ + 2·m/g, …, x₀ + (g−1)·m/g`.

*Why the condition `g | b`:* `ax ≡ b (mod m)` means `ax − b = km`, i.e. `ax − km = b`, a linear combination of a and m. By Bézout, every linear combination of a and m is a multiple of `g = gcd(a, m)`. So b must be a multiple of g. Conversely, if `g | b`, Bézout gives us the coefficients to build a solution.

*Why g solutions:* After dividing by g, the modulus shrinks to `m/g` and the solution is unique mod `m/g`. Lifting back to mod m gives g distinct solutions spaced `m/g` apart.

### 4. Chinese remainder theorem (CRT)

A system
$$x \equiv a_1 \pmod{m_1},\quad x \equiv a_2 \pmod{m_2},\ \dots,\quad x \equiv a_k \pmod{m_k}$$
with **pairwise coprime** moduli (`gcd(m_i, m_j) = 1` for i ≠ j) has a **unique solution modulo M = m₁·m₂·…·m_k**.

**Method for 2 moduli:**
1. Write `x = a₁ + m₁·k` (satisfies the first congruence automatically).
2. Substitute into the second: `a₁ + m₁k ≡ a₂ (mod m₂)`, so `m₁k ≡ a₂ − a₁ (mod m₂)`.
3. Since `gcd(m₁, m₂) = 1`, `m₁` is invertible mod `m₂`, so solve for k: `k ≡ (a₂ − a₁)·m₁⁻¹ (mod m₂)`.
4. Then `x = a₁ + m₁k` is the unique solution mod `m₁m₂`.

For k moduli, combine two at a time (pairwise coprime is preserved), or use the general CRT formula.

*Why it works:* Pairwise coprimality means each modulus is invertible modulo the others, so each congruence can be satisfied independently without disturbing the others. The solution is unique mod M because if x and y both satisfy all congruences, then `m_i | (x − y)` for every i, and since the m_i are pairwise coprime, `M | (x − y)`, so x ≡ y (mod M).

## Intuition & why

**Why congruence respects +, −, ×:** Working mod m means "ignore multiples of m." If a and b differ by a multiple of m, and c and d differ by a multiple of m, then any sum/difference/product built from them differs by a multiple of m too. So the result only depends on the residues, not the representatives — the operations are *well-defined* on residue classes. Division is the exception: it is not well-defined unless the divisor is invertible (`gcd = 1`).

**Why cancellation needs invertibility:** `ac ≡ bc` means `m | c(a − b)`. To conclude `m | (a − b)` we need to "remove" c from the divisibility statement, which is valid exactly when c shares no factor with m (`gcd(c,m) = 1`). Otherwise c could be supplying the factors of m that make `m | c(a−b)` true without `m | (a−b)`.

**Why `g | b` is the solvability condition:** `ax ≡ b (mod m)` is really `ax − my = b` for some integers x, y — a linear combination of a and m equals b. The smallest positive value such a combination can take is `gcd(a, m)`, and all values are multiples of it. So b must be a multiple of `gcd(a, m)`.

**Why there are g solutions:** Once we divide by g, we're working mod `m/g` where the leading coefficient is invertible, so there's one solution mod `m/g`. Each such solution lifts to g solutions mod m (adding multiples of `m/g`).

**Why CRT needs pairwise coprime:** If moduli share a factor, the congruences may conflict. Example: `x ≡ 1 (mod 2)` and `x ≡ 0 (mod 4)` — the first says x is odd, the second says x is divisible by 4 (even), contradiction. Pairwise coprime guarantees no such hidden conflict, and lets each step invert the running modulus modulo the next one.

## Worked examples

### Example 1 — A CRT system with two moduli

Solve:
$$x \equiv 4 \pmod{14},\qquad x \equiv 2 \pmod{3}.$$

`gcd(14, 3) = 1`, so CRT applies and the solution is unique mod `14·3 = 42`.

Step 1: `x = 4 + 14k` (satisfies the first congruence).
Step 2: substitute into the second:
`4 + 14k ≡ 2 (mod 3)` → `1 + 2k ≡ 2 (mod 3)` (since 4 ≡ 1 and 14 ≡ 2 mod 3) → `2k ≡ 1 (mod 3)`.
Step 3: inverse of 2 mod 3 is 2 (since `2·2 = 4 ≡ 1`), so `k ≡ 2·1 = 2 (mod 3)`. So `k = 2 + 3m`.
Step 4: `x = 4 + 14(2 + 3m) = 4 + 28 + 42m = 32 + 42m`, so
$$x \equiv 32 \pmod{42}.$$

Check: 32 mod 14 = 4 ✓; 32 mod 3 = 2 ✓. Unique mod 42. ✓

### Example 2 — Solving a linear congruence with g solutions

Solve `6x ≡ 4 (mod 10)`.

`g = gcd(6, 10) = 2`. Does 2 divide 4? Yes, so solutions exist, and there are exactly g = 2 solutions mod 10.

Divide through by 2: `3x ≡ 2 (mod 5)`. Now `gcd(3, 5) = 1`, inverse of 3 mod 5 is 2 (`3·2 = 6 ≡ 1`), so `x ≡ 2·2 = 4 (mod 5)`.

So mod 10 the solutions are `x ≡ 4` and `x ≡ 4 + 5 = 9 (mod 10)`.

Check: `6·4 = 24 ≡ 4 (mod 10)` ✓; `6·9 = 54 ≡ 4 (mod 10)` ✓. Exactly 2 solutions. ✓

### Example 3 — Cancellation failure

`2·1 ≡ 2·6 (mod 10)` because both sides are `2 (mod 10)`. But cancelling 2 would give `1 ≡ 6 (mod 10)`, which is false. Here `gcd(2, 10) = 2 ≠ 1`, so 2 is not invertible mod 10 and cancellation is invalid. ✓ (Illustrates why the gcd condition is essential.)

### Example 4 — A linear congruence with no solution

`4x ≡ 6 (mod 10)`? `g = gcd(4, 10) = 2`, and 2 divides 6, so solutions exist. Hmm, let me pick one with no solution: `4x ≡ 7 (mod 10)`. `g = 2`, and 2 ∤ 7, so **no solution**. Indeed `4x` is always even mod 10 (values 0, 4, 8, 2, 6 as x runs), never 7. ✓

Good example showing the `g | b` condition matters.

### Example 5 — Reducing mod m mid-calculation

Compute `37 · 53 (mod 7)` without big multiplication.

`37 ≡ 2 (mod 7)` and `53 ≡ 4 (mod 7)` (since 35+2 and 49+4).
So `37 · 53 ≡ 2 · 4 = 8 ≡ 1 (mod 7)`.

Check: `37 · 53 = 1961`; `1961 / 7 = 280 r 1` → `1961 ≡ 1 (mod 7)` ✓. Reducing first is much easier. This works because multiplication respects congruence.

## Connections — how congruences link to other topics

- **Number theory:** Congruences are the natural home of divisibility. `a ≡ b (mod m)` iff `m | (a − b)`. Bézout's identity gives modular inverses (`gcd(a,m) = 1` → a has an inverse mod m). Fermat's little theorem and Euler's theorem are congruence results (extension).
- **Sets:** Residue classes mod m partition ℤ into m disjoint sets (`[0], [1], …, [m−1]`). ℤ_m is the set of these classes; addition/multiplication on ℤ_m is well-defined because congruence respects operations.
- **Functions:** `f(x) = x mod m` is a function from ℤ to `{0,…,m−1}`. Solving `ax ≡ b (mod m)` is finding preimages under multiplication-by-a on ℤ_m.
- **Counting:** The number of solutions to `ax ≡ b (mod m)` is `gcd(a, m)` when solvable — a counting statement. Totient φ(m) counts invertible residues (used in CRT/Euler extensions).
- **Logic:** Congruence rules are implications (`a≡b ∧ c≡d → a+c≡b+d`); cancellation conditions are hypotheses you must check. Proofs of the CRT use direct construction and uniqueness arguments.

## Common traps — and how to avoid them

| Trap | Why it happens | How to avoid |
|---|---|---|
| Cancelling c without checking `gcd(c, m) = 1` | Treats congruence like ordinary equality | Check invertibility first; if gcd > 1, cancellation can give wrong results. |
| Assuming CRT applies to any moduli | Forgets pairwise-coprime requirement | Check `gcd(m_i, m_j) = 1` for all pairs; if not, check compatibility first. |
| Forgetting the solvability condition `gcd(a, m) \| b` | Focuses on finding x, not existence | Always check `g | b` before solving `ax ≡ b (mod m)`. |
| Reporting only one solution when there are g | Forgets the lift from mod m/g to mod m | List all g solutions spaced `m/g` apart. |
| Confusing `a ≡ b (mod m)` with `a = b` | Treats congruence as equality | Congruent means same remainder, not same number (e.g. 17 ≡ 2 mod 5 but 17 ≠ 2). |
| Reducing incorrectly: thinking `a^k ≡ b^k` needs more than `a ≡ b` | Over-cautious | `a ≡ b` ⇒ `a^k ≡ b^k` for any k ≥ 1 by repeated multiplication. |
| Mixing up modulus when dividing | Forgets to divide the modulus too | When dividing `ax ≡ b (mod m)` by g, the modulus becomes `m/g`. |

## Core vs extension

**Core (examined):** congruence definition (`m | a − b` / same remainder); congruence respects +, −, ×; `a^k ≡ b^k`; cancellation requires `gcd(c, m) = 1`; linear congruence `ax ≡ b (mod m)` — solvability iff `gcd(a,m) | b`, exactly g solutions mod m, method via dividing by g and inverting; Chinese remainder theorem for pairwise coprime moduli (unique solution mod product; 2-modulus construction method).

**Extension (useful, not core):** Euler's theorem `a^φ(m) ≡ 1 (mod m)`; Fermat's little theorem; modular inverses in depth; quadratic residues; CRT for non-coprime moduli (compatibility condition); orders and primitive roots.

## Links

- Derivation: `../derivations/crt.md`
- Formula explorer: `../formula-explorer/number-theory.md`
- Topic guide: `../../content/topics/congruences.md`
