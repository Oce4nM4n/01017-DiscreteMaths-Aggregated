# Derivation — Stars & bars: identical balls into distinct boxes

## What we're deriving

- Identical balls, distinct boxes, empty allowed: `C(n+m−1, m−1)`.
- Identical balls, distinct boxes, every box nonempty: `C(n−1, m−1)` (n ≥ m).

where `n` = identical balls, `m` = distinct boxes.

## First principles

A distribution of identical balls among distinct boxes is fully described by *how many balls go in each box*. Since balls are identical, only the counts per box matter; since boxes are distinct, box labels matter.

## Step-by-step reasoning

### Empty allowed — stars and bars

Represent `n` identical balls as `n` stars `★`. Separate boxes with `m−1` bars `|`. A distribution is a sequence of `n` stars and `m−1` bars, e.g. `★★|★|★★★` means (2,1,3) across 3 boxes.

Total symbols: `n + m − 1`. Choose positions of the `m−1` bars:

```
C(n+m−1, m−1).
```

Equivalently choose positions of the `n` stars: `C(n+m−1, n)` — same value by symmetry.

### Nonempty — reserve one per box

If every box must be nonempty, put 1 ball in each box first (uses `m` balls), then distribute the remaining `n−m` identical balls freely among `m` boxes:

```
C((n−m)+m−1, m−1) = C(n−1, m−1),   n ≥ m.
```

If `n < m`, answer is `0` (pigeonhole: not enough balls for every box).

## Numeric example

5 identical candies, 3 distinct children, empty allowed:
`C(5+3−1, 3−1) = C(7,2) = 21`.

Nonempty: `C(5−1, 3−1) = C(4,2) = 6`. ✓ (matches listing in topic guide)

## How to adapt when conditions change

| Condition | Formula |
|---|---|
| Distinct balls, distinct boxes, any number | `mⁿ` |
| Identical balls, distinct boxes, empty allowed | `C(n+m−1, m−1)` |
| Identical balls, distinct boxes, nonempty | `C(n−1, m−1)` |
| Distinct balls, distinct boxes, one per box | `P(m,n)` |

## Exam reconstruction (1 minute)

1. "Identical / indistinguishable items, distinct boxes/groups" → **stars & bars**.
2. "Each box may be empty" → `C(n+m−1, m−1)`.
3. "Each box gets at least one" → `C(n−1, m−1)` (after reserving one each).
4. Are balls actually distinct? If yes → `mⁿ` or permutations instead.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/counting.md`
- Simulation: `../../content/simulations/sim-balls-boxes.html`
