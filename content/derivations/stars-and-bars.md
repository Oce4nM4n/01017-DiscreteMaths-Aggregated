# Derivation: Stars and bars

**Formula:** $$\binom{n+k-1}{k-1} = \binom{n+k-1}{n}$$

## Statement

The number of ways to distribute $n$ identical (indistinguishable) objects into $k$ distinct (distinguishable) slots, with empty slots allowed, equals the number of nonnegative integer solutions of

$$x_1 + x_2 + \cdots + x_k = n, \qquad x_i \ge 0,$$

where $x_i$ is the number of objects in slot $i$. The count is

$$\binom{n+k-1}{k-1} = \binom{n+k-1}{n}.$$

## Derivation

Line up the $n$ identical objects as a row of stars:

$$\star\ \star\ \cdots\ \star$$

To split the row into $k$ slots, insert $k-1$ identical bars into the row. Everything before the first bar is slot 1's share, everything between bar 1 and bar 2 is slot 2's share, and so on, with everything after the last bar going to slot $k$. Two adjacent bars, or a bar at either end, simply mean an empty slot.

Every placement corresponds to exactly one string of $n$ stars and $k-1$ bars — a string of length $n+k-1$. Choosing which $k-1$ of the $n+k-1$ positions hold the bars (equivalently, which $n$ positions hold the stars) determines the whole placement, and every such choice gives a valid placement. This is a bijection, so

$$\#\text{placements} = \binom{n+k-1}{k-1} = \binom{n+k-1}{n}.$$

## Variant: no empty slots

If every slot must receive at least one object ($x_i \ge 1$), place one object in each of the $k$ slots first, then distribute the remaining $n-k$ objects arbitrarily:

$$\#\text{placements} = \binom{(n-k)+k-1}{k-1} = \binom{n-1}{k-1}, \qquad n \ge k,$$

and 0 if $n < k$. Equivalently: choose $k-1$ of the $n-1$ gaps between neighboring stars for the bars, so no gap between bars is empty.

## Variant: upper bounds on slot sizes

If slot $i$ holds at most $c_i$ objects, start from the unrestricted count and subtract placements violating a bound using inclusion–exclusion. For each subset of slots forced to exceed their caps, pre-place $c_i+1$ objects in each such slot, then count the rest by stars and bars; add and subtract by the parity of the subset size.

## Example

8 identical candies among 4 children, empty slots allowed:

$$\binom{8+4-1}{4-1} = \binom{11}{3} = \frac{11\cdot10\cdot9}{3\cdot2\cdot1} = 165.$$

Each child gets at least one candy:

$$\binom{8-1}{4-1} = \binom73 = \frac{7\cdot6\cdot5}{6} = 35.$$

## When to use

Exactly the "indistinguishable objects, distinguishable slots" cell of the objects-in-slots matrix. Do not use it when the objects are distinct ($m^n$ instead) or when the slots are indistinguishable (integer partitions instead).

**Formula explorer:** [objects-in-slots](../formula-explorer/objects-in-slots.md)
**Cheatsheet:** [Objects in Slots cheatsheet](../pages/cheatsheet-objects-in-slots.html)
