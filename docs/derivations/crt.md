# Derivation — Chinese remainder theorem

## What we're deriving

System `x ≡ a₁ (mod m₁)`, `x ≡ a₂ (mod m₂)`, … with pairwise coprime moduli. There is a unique solution modulo `M = m₁·m₂·…·mₖ`.

## Condition

Pairwise coprime: `gcd(mᵢ, mⱼ) = 1` for all `i ≠ j`. If not coprime, a solution exists only if `aᵢ ≡ aⱼ (mod gcd(mᵢ,mⱼ))` for every pair, and then the modulus is `lcm`, not product.

## Step-by-step reasoning (2-modulus case)

`x ≡ a₁ (mod m₁)`, `x ≡ a₂ (mod m₂)`, `gcd(m₁,m₂)=1`.

1. From the first: `x = a₁ + m₁·k`.
2. Substitute in the second: `a₁ + m₁·k ≡ a₂ (mod m₂)` → `m₁·k ≡ (a₂−a₁) (mod m₂)`.
3. Since `gcd(m₁,m₂)=1`, `m₁` has an inverse mod `m₂`. Multiply by `m₁⁻¹`: `k ≡ (a₂−a₁)·m₁⁻¹ (mod m₂)`.
4. So `k = k₀ + m₂·t`, and `x = a₁ + m₁·k₀ + m₁·m₂·t` → unique mod `m₁·m₂`.

## Why pairwise coprime matters

We need `m₁` invertible mod `m₂`, which requires `gcd(m₁,m₂)=1`. Without it, the step `m₁·k ≡ c (mod m₂)` may have no solution or multiple solutions mod `m₂`.

## Numeric example

`x ≡ 4 (mod 14)`, `x ≡ 2 (mod 3)`. `gcd(14,3)=1` ✓.
`x = 4 + 14k`. Substitute: `4 + 14k ≡ 2 (mod 3)` → `1 + 2k ≡ 2 (mod 3)` → `2k ≡ 1 (mod 3)` → `k ≡ 2 (mod 3)` (since `2·2=4≡1`).
`k = 2 + 3m` → `x = 4 + 14(2+3m) = 32 + 42m`. So `x ≡ 32 (mod 42)`. ✓

## Exam reconstruction (1 minute)

1. "System of congruences, find x" → CRT if moduli pairwise coprime.
2. Write `x = a₁ + m₁k`, substitute, solve the linear congruence for k.
3. Check pairwise coprime first; if not, check compatibility and use lcm.
4. Answer unique mod product (or lcm).

## Links

- Topic guide: `../../content/topics/congruences.md`
