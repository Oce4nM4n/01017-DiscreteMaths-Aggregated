# Derivation: Bézout's identity

**Formula:** $$\gcd(a, b) = sa + tb,\quad s, t \in \mathbb{Z}$$

## Statement

For any integers $a, b$ (not both zero), there exist integers $s, t$ such that $sa + tb = \gcd(a, b)$. The pair $(s, t)$ is called Bézout coefficients.

## How the extended Euclidean algorithm finds s and t

Run Euclid's algorithm, recording each division:

$$a = b q_1 + r_1$$
$$b = r_1 q_2 + r_2$$
$$r_1 = r_2 q_3 + r_3$$
$$\vdots$$
$$r_{m-2} = r_{m-1} q_m + r_m$$
$$r_{m-1} = r_m q_{m+1} + 0$$

The last non-zero remainder $r_m = \gcd(a, b)$.

Now back-substitute to express $r_m$ as a combination of $a$ and $b$:
1. From the second-to-last equation: $r_m = r_{m-2} - r_{m-1} q_m$.
2. Substitute $r_{m-1}$ from the previous equation, etc.
3. Eventually $r_m$ is expressed as $sa + tb$.

## Example (E16 q17): gcd(343, 105)

- $343 = 3 \cdot 105 + 28$
- $105 = 3 \cdot 28 + 21$
- $28 = 1 \cdot 21 + 7$
- $21 = 3 \cdot 7 + 0$

So $\gcd = 7$. Back-substitute:
- $7 = 28 - 1 \cdot 21$
- $21 = 105 - 3 \cdot 28$, so $7 = 28 - (105 - 3 \cdot 28) = 4 \cdot 28 - 105$
- $28 = 343 - 3 \cdot 105$, so $7 = 4(343 - 3 \cdot 105) - 105 = 4 \cdot 343 - 13 \cdot 105$

Thus $s = 4$, $t = -13$. Check: $4 \cdot 343 + (-13) \cdot 105 = 1372 - 1365 = 7$. ✓

## When to use

To express a gcd as a linear combination, solve linear Diophantine equations $ax + by = c$, and compute modular inverses (when $\gcd(a, m) = 1$, Bézout gives $sa + tm = 1$, so $a^{-1} \equiv s \pmod m$).

**Related workthroughs:** E16 q17.

**Formula explorer:** [number-theory](../formula-explorer/number-theory.md)
