# Derivation — Inclusion–exclusion for overlapping sets

## What we're deriving

Size of a union:

- 2 sets: `|A ∪ B| = |A| + |B| − |A ∩ B|`.
- 3 sets: `|A ∪ B ∪ C| = Σ|single| − Σ|pairwise| + |A ∩ B ∩ C|`.
- k sets: alternate sum over all nonempty intersections.

## First principles

When we add `|A| + |B|`, elements in the intersection `A ∩ B` are counted twice. We want every element counted exactly once, so we correct the overcount.

## Step-by-step reasoning

### 2 sets

`|A|` counts elements only in A plus elements in A∩B. `|B|` counts elements only in B plus elements in A∩B. So `A∩B` elements are counted twice. Subtract once:

```
|A ∪ B| = |A| + |B| − |A ∩ B|.
```

### 3 sets — why the triple is added back

Singles: `|A|+|B|+|C|`. An element in exactly 2 sets is counted twice → subtract its pairwise intersection once → now counted once ✓. An element in all 3 sets: counted 3 times in singles, subtracted `C(3,2)=3` times in pairs → net 0 ✗. Add back the triple once → net 1 ✓.

```
|A ∪ B ∪ C| = Σ|single| − Σ|pairwise| + |triple|.
```

### General k sets — why it always works

For an element in exactly `r` sets, its net contribution is:

```
C(r,1) − C(r,2) + C(r,3) − … + (−1)ʳ⁺¹ C(r,r) = 1   (binomial identity)
```

So every element, regardless of how many sets it belongs to, ends up counted exactly once.

## Numeric example

`|A|=10, |B|=8, |C|=7, |A∩B|=3, |A∩C|=2, |B∩C|=2, |A∩B∩C|=1`:

Union = `10+8+7 − 3−2−2 + 1 = 25 − 7 + 1 = 19`.

## How to adapt when conditions change

| Condition | Approach |
|---|---|
| "At least one of several properties" | Count union via inclusion–exclusion |
| "None of several properties" | Total − union (complement) |
| Derangements | IE over "object i fixed" properties |
| Surjections | IE over "value j not in image" |

## Exam reconstruction (1 minute)

1. "At least one / union / any of several" → add singles, subtract overlaps, add back triple.
2. "None / avoid all" → total minus the IE union.
3. Draw the Venn; make sure every region is counted exactly once.
4. Trap: don't forget to add back the triple intersection for 3+ sets.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/inclusion-exclusion.md`
- Simulation: `../../content/simulations/sim-inclusion-exclusion.html`
