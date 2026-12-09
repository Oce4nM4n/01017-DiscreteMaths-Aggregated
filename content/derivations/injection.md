# Derivation: Injections (one-to-one functions)

**Formula:** $$\frac{m!}{(m-n)!} = P(m, n),\quad m \ge n$$

## Statement

The number of injective (one-to-one) functions from an $n$-element domain to an $m$-element codomain, where $m \ge n$, is

$$\frac{m!}{(m-n)!} = P(m, n).$$

If $m < n$, there are no injective functions (by the pigeonhole principle).

## Derivation

An injective function assigns distinct codomain values to the $n$ domain elements:

- $f(1)$: $m$ choices
- $f(2)$: $m-1$ choices (cannot reuse $f(1)$)
- ...
- $f(n)$: $m-n+1$ choices

By the product rule, the total is

$$m(m-1)\cdots(m-n+1) = \frac{m!}{(m-n)!}.$$

This is exactly the number of permutations of $n$ items chosen from $m$, i.e. $P(m, n)$: we choose and order $n$ distinct values for the $n$ domain elements.

## Example

How many injective functions are there from a 3-element set $\{a, b, c\}$ to a 5-element set $\{1, 2, 3, 4, 5\}$?

$$P(5, 3) = \frac{5!}{2!} = 5 \cdot 4 \cdot 3 = 60.$$

## Condition

Order matters (which domain element gets which value) and no value may be reused (injectivity). Requires $m \ge n$; otherwise the count is 0. If repetition is allowed, the count is $m^n$ (functions and sequences); if the domain and codomain have the same size, injective functions are bijections and the count is $n!$.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
