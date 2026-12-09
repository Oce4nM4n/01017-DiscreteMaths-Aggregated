# Derivation: Circular arrangements

**Formula:** $$(n-1)!$$

## Statement

The number of ways to arrange $n$ distinct objects around a circle, where rotations of the same arrangement are considered identical, is

$$(n-1)!.$$

## Derivation

Arrange the $n$ objects in a row: $n!$ linear arrangements. In a circle, shifting every object one seat clockwise gives the same relative arrangement, and there are $n$ such shifts (rotations) of each circular arrangement. So each circular arrangement corresponds to $n$ linear arrangements, giving

$$\frac{n!}{n} = (n-1)!.$$

Equivalently: fix one particular object's position to break the rotational symmetry, then arrange the remaining $n-1$ objects linearly in the remaining seats: $(n-1)!$ ways.

## Example

In how many ways can 6 people be seated around a round table?

$$(6-1)! = 5! = 120.$$

If reflections (clockwise vs counterclockwise order) are also considered the same — e.g. a necklace that can be flipped over — the count is $(n-1)!/2$ for $n \ge 3$.

## Condition

Rotations are considered the same arrangement; only the relative (cyclic) order matters. If the seats are numbered, so rotations are distinct, the count is $n!$ as for a linear arrangement.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
