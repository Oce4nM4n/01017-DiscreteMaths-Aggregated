# Derivation — Sum rule and product rule

## What we're deriving

- **Sum rule:** if a task can be done in one of `t` mutually exclusive ways, with `Nᵢ` ways for alternative `i`, the total is `N₁ + N₂ + … + Nₜ`.
- **Product rule:** for `m` sequential independent choices with `n₁, n₂, …, nₘ` options, the total is `n₁ · n₂ · … · nₘ`.

## First principles

We count a **finite set of outcomes** by partitioning it into disjoint pieces, or by building it choice by choice.

## Step-by-step reasoning

### Sum rule — why we ADD

Suppose outcome `O` can happen in exactly one of several mutually exclusive cases (alternatives). "Mutually exclusive" means no outcome belongs to two cases at once.

Let `Sᵢ` be the set of outcomes in alternative `i`, with `|Sᵢ| = Nᵢ`. Because the cases are disjoint, the sets `Sᵢ` don't overlap. The total set of outcomes is the union `S₁ ∪ S₂ ∪ … ∪ Sₜ`, and since it's a disjoint union:

```
|S₁ ∪ … ∪ Sₜ| = |S₁| + … + |Sₜ| = N₁ + … + Nₜ.
```

**Why add, never multiply?** Because each actual outcome lives in exactly one alternative. Adding counts each outcome once. Multiplying would be for *sequential* choices inside a single case, not for choosing *between* cases.

### Product rule — why we MULTIPLY

Suppose a procedure has `m` sequential steps. Step `i` has `nᵢ` options, and the options at step `i` do not depend on earlier choices (independent).

Build an outcome as a tuple `(c₁, c₂, …, cₘ)` where `cᵢ` is the choice at step `i`. There are `n₁` options for `c₁`, and for **each** of those, `n₂` options for `c₂`, etc. So the total number of tuples is

```
n₁ · n₂ · … · nₘ.
```

**Why multiply?** The choices are independent and sequential: fixing an earlier choice branches into `nᵢ` later options, so the counts compound multiplicatively.

**The dependence trap:** if a later choice's number of options depends on an earlier choice, you can't just multiply — you must split into cases first, then apply the product rule *within* each case, then add across cases (sum rule).

## Numeric example

Committee with a chair: choose 3 people from 5, then pick a chair among them.

- Case approach (choose committee, then chair): `C(5,3) = 10` committees × `3` chair choices = `30`.
- Direct: choose chair (5 options) then choose 2 others from remaining 4: `5 · C(4,2) = 5 · 6 = 30`. ✓ Same answer — product rule inside the direct method.

## How to adapt when conditions change

| Condition change | What to do |
|---|---|
| Alternatives overlap | Use inclusion–exclusion, not plain sum rule |
| Later choice depends on earlier | Split into cases, product rule within each, sum across |
| Order matters | Use permutations P(n,k), not combinations |
| Repetition allowed | Options stay the same each step (mⁿ style) |

## Exam reconstruction (1 minute)

1. "OR / either/or / mutually exclusive" → **add** (sum rule).
2. "AND / then / in sequence / independent steps" → **multiply** (product rule).
3. If a later step's options depend on an earlier one → **case-split first**.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/counting.md`
- Walkthroughs: counting exam questions in `content/exams/`
