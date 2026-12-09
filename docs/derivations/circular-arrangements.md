# Derivation — Circular arrangements: (n−1)! and bracelets (n−1)!/2

## What we're deriving

- Circular arrangements (rotations identified): `(n−1)!`.
- Necklace/bracelet (rotations AND reflections identified, n ≥ 3): `(n−1)! / 2`.

## First principles

A linear arrangement of `n` distinct objects is `n!`. Around a circle, shifting everyone one seat gives the *same* relative seating (rotation). We must quotient out that redundancy.

## Step-by-step reasoning

### Circular — why (n−1)!

Method A (divide by n): Each circular seating corresponds to exactly `n` linear arrangements (choose which object is "first", i.e. where to cut the circle). So divide linear count by `n`:

```
n! / n = (n−1)!.
```

Method B (fix one object): Fix object A's seat (removes rotational freedom). Arrange the remaining `n−1` objects relative to A in the `n−1` remaining seats: `(n−1)!`.

### Bracelet — why divide by 2

If flipping the circle is allowed (necklace/bracelet), each circular seating and its mirror image are the same. Each is counted twice (clockwise vs counter-clockwise), so divide once more by 2:

```
(n−1)! / 2,   n ≥ 3.
```

For n < 3 the reflection is the same as a rotation, so don't divide.

## Numeric example

Seat 6 people at a round table:
- Circular: `(6−1)! = 120`. (Not `6! = 720` — that overcounts by a factor of 6.)
- Bracelet (flipping allowed): `120 / 2 = 60`.

## How to adapt when conditions change

| Condition | Formula |
|---|---|
| Round table, rotations same | `(n−1)!` |
| Round table, rotations distinct (numbered seats) | `n!` |
| Necklace/bracelet, flipping same | `(n−1)! / 2` (n ≥ 3) |
| Two specified people adjacent | block: `2·(n−2)!` |
| Two specified people NOT adjacent | `(n−1)! − 2·(n−2)!` |

## Exam reconstruction (1 minute)

1. "Around a round table / circle / necklace / bracelet" → rotations identified → **(n−1)!**.
2. "Flipping allowed / can be turned over / clockwise = counterclockwise" → also divide by 2 → **(n−1)!/2**.
3. "Numbered seats / seat 1 matters" → rotations distinct → **n!**.
4. Trap: don't use n! for a plain round table.

## Links

- Formula explorer: `../formula-explorer/`
- Topic guide: `../../content/topics/counting.md`
- Simulation: `../../content/simulations/sim-circular.html`
