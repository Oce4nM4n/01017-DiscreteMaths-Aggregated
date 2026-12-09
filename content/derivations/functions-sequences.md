# Derivation: Functions and sequences with repetition

**Formula:** $$m^n$$

## Statement

The number of functions from an $n$-element domain to an $m$-element codomain — equivalently, the number of sequences of length $n$ over an alphabet of $m$ symbols — is

$$m^n.$$

## Derivation

A function $f: \{1, \ldots, n\} \to \{1, \ldots, m\}$ is determined by its $n$ values $f(1), \ldots, f(n)$:

- $f(1)$: $m$ choices
- $f(2)$: $m$ choices (values may be reused)
- ...
- $f(n)$: $m$ choices

Each of the $n$ positions is independent and options may be repeated, so by the product rule the total is $m \cdot m \cdots m = m^n$. The same argument counts sequences $(a_1, \ldots, a_n)$ with each $a_i$ chosen from $m$ symbols.

## Example

How many strings of length 4 can be formed from the digits 0–9 if digits may repeat? Each of the 4 positions has 10 choices:

$$10^4 = 10\,000$$

strings (from 0000 to 9999).

How many functions from a 3-element set to a 2-element set $\{0, 1\}$? $2^3 = 8$.

## Condition

Each position is independent and options may be reused (with replacement / repetition allowed). If values may not be reused, use permutations ($P(m, n)$); if the function must be injective, see injections.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
