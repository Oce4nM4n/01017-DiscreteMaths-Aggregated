# Derivation — Multinomial coefficient

## What we're deriving

Number of arrangements of `n` objects where `m₁` are of type 1, `m₂` of type 2, …, `mᵣ` of type `r`, objects of the same type indistinguishable:

```
n! / (m₁! · m₂! · … · mᵣ!),   m₁ + … + mᵣ = n.
```

## First principles

If all `n` objects were distinct, there'd be `n!` arrangements. But objects of the same type are indistinguishable, so arrangements that differ only by permuting same-type objects are identical — we've overcounted.

## Step-by-step reasoning

1. Start with `n!` arrangements of `n` distinct objects.
2. The `m₁` objects of type 1 can be permuted among themselves in `m₁!` ways, all giving the same final arrangement → divide by `m₁!`.
3. Same for each type → divide by `m₂!, …, mᵣ!`.

```
n! / (m₁! m₂! … mᵣ!).
```

**Why division is exact:** every final arrangement corresponds to exactly `m₁!·m₂!·…·mᵣ!` distinct-object arrangements (all internal permutations of same-type groups), uniformly, so dividing removes the overcount exactly.

## Numeric example

"MISSISSIPPI": M=1, I=4, S=4, P=2, n=11.

```
11! / (1!·4!·4!·2!) = 39916800 / (1·24·24·2) = 39916800 / 1152 = 34650.
```

## Exam reconstruction (1 minute)

1. "Arrange the letters of [word] with repeated letters" → multinomial.
2. Count total letters n, count each repeated letter's frequency mᵢ → `n! / ∏ mᵢ!`.
3. Trap: divide by each frequency's factorial, not just once.

## Links

- Topic guide: `../../content/topics/counting.md`
