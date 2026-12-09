# Derivation: Solvability of linear congruences

**Formula:** $$ax \equiv b \pmod m \text{ is solvable } \iff d \mid b,\quad d = \gcd(a, m)$$

## Statement

The linear congruence $ax \equiv b \pmod m$ (with $m > 0$) has a solution for $x$ if and only if $d = \gcd(a, m)$ divides $b$. When solvable, it has exactly $d$ distinct solutions modulo $m$ (equivalently, exactly one solution modulo $m/d$).

## Derivation

Rewrite the congruence as a linear Diophantine equation:

$$ax + my = b$$

for some integer $y$. By Bézout's identity, the values of $ax + my$ are exactly the multiples of $\gcd(a, m) = d$. So a solution exists iff $d \mid b$.

When $d \mid b$, divide the entire congruence by $d$:

$$(a/d)x \equiv b/d \pmod{m/d}.$$

Now $\gcd(a/d, m/d) = 1$, so $a/d$ is invertible modulo $m/d$ (see cancellation), giving the unique solution modulo $m/d$:

$$x \equiv (b/d)(a/d)^{-1} \pmod{m/d}.$$

Lifting back to modulo $m$ gives $d$ solutions:

$$x_0,\; x_0 + m/d,\; x_0 + 2m/d,\; \ldots,\; x_0 + (d-1)m/d.$$

## Example

Solve $6x \equiv 9 \pmod{15}$. Here $d = \gcd(6, 15) = 3$, and $3 \mid 9$, so solutions exist. Divide by 3:

$$2x \equiv 3 \pmod 5.$$

Since $2^{-1} \equiv 3 \pmod 5$ ($2 \cdot 3 = 6 \equiv 1$), $x \equiv 3 \cdot 3 = 9 \equiv 4 \pmod 5$. The three solutions modulo 15 are $4, 9, 14$. Check: $6 \cdot 4 = 24 \equiv 9 \pmod{15}$. ✓

## When solvability fails

$6x \equiv 7 \pmod{15}$: $d = 3$ but $3 \nmid 7$, so no solution exists — every value of $6x \bmod 15$ is a multiple of 3, while 7 is not.

## When to use

To decide whether a linear congruence has solutions and to find them all. Used throughout modular arithmetic, including in the congruences workthroughs.

**Related workthroughs:** E19 q19–q20.

**Formula explorer:** [congruences](../formula-explorer/congruences.md)
