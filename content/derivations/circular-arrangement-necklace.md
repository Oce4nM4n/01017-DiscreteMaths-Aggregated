# Derivation: Circular arrangements with reflections identified (necklace / bracelet)

**Formula:** $$(n-1)!/2 \qquad (n\ge3)$$

## Statement

The number of ways to arrange $n$ distinct objects around a circle where rotations are identified **and** reflections (clockwise vs counterclockwise order) are also identified — as for a necklace that can be flipped over, or a bracelet — is

$$\frac{(n-1)!}{2} \qquad \text{for } n\ge3.$$

## Derivation

Start from the oriented count: $n$ distinct objects around a circle, rotations identified, gives $(n-1)!$ arrangements (fix one object, arrange the remaining $n-1$ linearly; see derivation [circular-arrangement](../derivations/circular-arrangement.md)).

Each oriented seating has a mirror image obtained by reversing the clockwise order. Reversing twice gives the original, so the $(n-1)!$ oriented seatings split into mirror pairs $\{S, S^{\mathsf{rev}}\}$.

For $n\ge3$ with all objects distinct, no seating equals its own mirror image: that would require the cyclic order to read the same forwards and backwards, forcing two distinct objects to occupy the same position — impossible. Hence every pair has exactly two distinct members, and dividing by 2 counts each unoriented seating once:

$$\frac{(n-1)!}{2}.$$

Equivalently from linear arrangements: $n!$ linear orders, divide by $n$ rotations and by 2 reflections:

$$\frac{n!}{n\cdot2} = \frac{(n-1)!}{2}.$$

## Worked example

6 distinct beads on a necklace (reflections identified):

$$(6-1)!/2 = 5!/2 = 120/2 = \mathbf{60}.$$

## Edge cases

- $n=1$: only 1 arrangement; the formula would give $0!/2 = 1/2$, invalid. Count is $1$.
- $n=2$: the two orders $(a,b)$ and $(b,a)$ are rotations of each other already, and the mirror image is the same seating; count is $1$, not $1!/2 = 1/2$.
- So the $(n-1)!/2$ formula applies for $n\ge3$ only.

## Numbered seats variant

If the seats are labelled (rotations distinct) but reflections still identified: $n!/2$ for $n\ge3$.

## Related

- Cheatsheet: [Circular permutations](../cheatsheets/circular-permutations.md)
- Derivation: [Circular arrangements](../derivations/circular-arrangement.md)
- Derivation: [Two-table seating](../derivations/two-table-seating.md)
- Guide: [Circular seating](../guides/circular-seating.md)
