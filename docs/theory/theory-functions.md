# Theory — Functions

## Purpose
Functions map each domain input to exactly one codomain output. Key properties:
injectivity (distinct outputs), surjectivity (every output hit), bijectivity (both),
and composition.

## Notation

| Symbol | Meaning |
|---|---|
| `f: A → B` | function from domain A to codomain B |
| `f∘g` | composition (apply g first, then f) |
| `f(A)` | image of A under f |
| `f⁻¹` | inverse (only if bijective) |

## Core syllabus

### Function count
- All functions A→B (|A|=n, |B|=m): `mⁿ`. Exponent is domain size n.
- Injective: `P(m,n) = m!/(m−n)!` (m≥n); 0 if n>m (pigeonhole).
- Surjective (onto): `Σⱼ₌₀ᵐ(−1)ʲ·C(m,j)·(m−j)ⁿ` (inclusion–exclusion over missing values).
- Bijective (n=m): `n!`.

### Properties
- Injective: f(x₁)=f(x₂) ⇒ x₁=x₂ (distinct inputs → distinct outputs).
- Surjective: every b∈B is f(a) for some a.
- Bijective: both → invertible.
- Composition f∘g: apply g first, then f. (f∘g)(x) = f(g(x)).

## Why it works

- **mⁿ:** n domain elements, each independently chooses one of m outputs → mⁿ.
- **Injective P(m,n):** assign distinct outputs: m, m−1, …, m−n+1 options.
- **Surjective IE:** total mⁿ minus functions missing ≥1 output value.

## Worked examples

**Example.** `{1,2,3} → {a,b}` functions: `2³ = 8`. (Not 3² — exponent is domain 3.)

**Example.** `{1,2,3} → {a,b,c,d}` injective: `P(4,3) = 4·3·2 = 24`.

**Example.** `{1,2,3} → {a,b}` onto: `2³ − C(2,1)·1³ = 8−2 = 6`.

## Composition trap
In f∘g, apply g FIRST then f (right-to-left). Don't reverse.

## Common traps
- Confusing mⁿ with nᵐ (exponent = domain).
- Forgetting injective → 0 if n>m (pigeonhole).
- Reversing composition order.
- Thinking surjective = injective (they're independent).

## Core vs extension
**Core:** mⁿ, injective, surjective, bijective, composition, counting each.
**Extension:** inverse functions, cardinality, countability, isomorphisms.

## Links
- Derivation: `../derivations/functions-injections-surjections.md`
- Formula explorer: `../formula-explorer/functions.md`
- Topic guide: `../../content/topics/functions.md`
