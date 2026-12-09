# Derivation — Permutations P(n,k) and Combinations C(n,k)

## What we're deriving

- `P(n,k) = n · (n−1) · … · (n−k+1) = n! / (n−k)!` — ordered selection of `k` distinct objects from `n`.
- `C(n,k) = n! / (k! · (n−k)!)` — unordered selection of `k` objects from `n`.

## First principles

We fill `k` ordered slots with distinct objects drawn from `n` available objects, without replacement.

## Step-by-step reasoning

### Permutations — why we multiply descending factors

Slot 1: `n` choices. Slot 2: one object is used, so `n−1` choices. … Slot `k`: `n−k+1` choices.

Since the slots are ordered and choices independent, multiply:

```
P(n,k) = n · (n−1) · … · (n−k+1) = n! / (n−k)!.
```

### Combinations — why we divide by k!

`P(n,k)` counts *ordered* selections: each unordered group of `k` objects is counted `k!` times (once for each ordering of the group). Since a combination ignores order, divide by `k!`:

```
C(n,k) = P(n,k) / k! = n! / (k! · (n−k)!).
```

**The division is a symmetry correction:** we overcounted by exactly the `k!` internal orderings of the chosen group, and every group is overcounted equally, so dividing is exact.

## Numeric example

Choose 3 of 7 students:
- `C(7,3) = 7!/(3!·4!) = (7·6·5)/(3·2·1) = 35`.
- Check via P: `P(7,3) = 7·6·5 = 210`; divide by `3! = 6` → `35`. ✓

## How to adapt when conditions change

| Condition | Formula |
|---|---|
| Order matters, distinct, no replacement | `P(n,k)` |
| Order doesn't matter, distinct, no replacement | `C(n,k)` |
| Order matters, replacement allowed | `nᵏ` |
| Order doesn't matter, replacement allowed | `C(n+k−1, k)` (multichoose) |
| All n objects, order matters | `n! = P(n,n)` |

## Exam reconstruction (1 minute)

1. "Choose / select / committee / hand" (order irrelevant) → **C(n,k)**.
2. "President/VP/secretary / arrange / rank / order" → **P(n,k)**.
3. Can the same item be picked twice? If yes → replacement formulas; if no → P/C without replacement.
4. Forgot whether to divide by k!? Ask: "Does swapping two chosen items make a different outcome?" If no → divide by k!.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/counting.md`
