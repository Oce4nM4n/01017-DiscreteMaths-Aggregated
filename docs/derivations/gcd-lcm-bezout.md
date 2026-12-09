# Derivation — Number theory: gcd–lcm, Bézout, Euclid's lemma

## What we're deriving

- `a · b = gcd(a,b) · lcm(a,b)` (for positive integers).
- Bézout: `gcd(a,b) = s·a + t·b` for some integers s, t; every linear combination `s·a + t·b` is a multiple of `gcd(a,b)`.
- Euclid's lemma: prime `p | ab` ⇒ `p | a` or `p | b`; more generally `gcd(a,b)=1` and `a | bc` ⇒ `a | c`.

## First principles

Prime factorization: write `a = ∏ pᵢ^αᵢ`, `b = ∏ pᵢ^βᵢ`. For each prime `pᵢ`, `gcd` takes the **minimum** exponent, `lcm` takes the **maximum** exponent.

## Step-by-step reasoning

### gcd–lcm identity

For prime `pᵢ`: exponent in `gcd` is `min(αᵢ,βᵢ)`, in `lcm` is `max(αᵢ,βᵢ)`. Sum: `min+max = αᵢ+βᵢ`. Multiplying over all primes:

```
gcd(a,b) · lcm(a,b) = ∏ pᵢ^(min+max) = ∏ pᵢ^(αᵢ+βᵢ) = a · b.
```

### Bézout

Run the extended Euclidean algorithm, tracking each remainder as a linear combination of `a` and `b`. The last non-zero remainder (the gcd) is expressed as `s·a + t·b`. Conversely, any `s·a + t·b` is divisible by `gcd(a,b)` (since gcd divides both a and b).

### Euclid's lemma

If prime `p | ab` and `p ∤ a`, then `gcd(p,a)=1`. By Bézout, `1 = s·p + t·a`. Multiply by `b`: `b = s·pb + t·ab`. Since `p | pb` and `p | ab`, `p | b`. So `p | a` or `p | b`.

General form: `gcd(a,b)=1` and `a | bc`. Write `1 = s·a + t·b`, multiply by `c`: `c = s·ac + t·bc`. Since `a | ac` and `a | bc`, `a | c`.

## Numeric example

`gcd(343,105)`: Euclid gives `343=3·105+28`, `105=3·28+21`, `28=1·21+7`, `21=3·7+0` → gcd=7. Back-substitute: `7 = 28−21 = 28−(105−3·28) = 4·28−105 = 4·(343−3·105)−105 = 4·343−13·105`. So `s=4, t=−13`. Check: `4·343+(−13)·105 = 1372−1365 = 7`. ✓

`lcm(343,105) = 343·105/7 = 5145`.

## Exam reconstruction (1 minute)

1. "gcd and lcm of a,b" → `a·b = gcd·lcm`.
2. "Write gcd as sa+tb" → extended Euclid / back-substitution (Bézout).
3. "p prime, p|ab, which must divide?" → Euclid's lemma → `p|a` or `p|b`.
4. "gcd(a,b)=1, a|bc, what follows?" → `a|c` (general Euclid).
5. Trap: `a|bc` alone does NOT imply `a|b` or `a|c` (need coprimality or primality).

## Links

- Topic guide: `../../content/topics/number-theory.md`
