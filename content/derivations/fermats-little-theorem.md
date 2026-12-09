# Derivation: Fermat's little theorem

**Formula:** $$a^{p-1} \equiv 1 \pmod p\quad\text{for prime } p,\ p \nmid a$$

## Statement

If $p$ is prime and $a$ is not divisible by $p$, then $a^{p-1} \equiv 1 \pmod p$.

Equivalently, $a^p \equiv a \pmod p$ for all integers $a$ (including when $p \mid a$).

## Proof sketch

Consider the $p-1$ numbers $a, 2a, 3a, \ldots, (p-1)a$ modulo $p$.
- Since $p \nmid a$, multiplication by $a$ permutes the non-zero residues mod $p$: the values $a, 2a, \ldots, (p-1)a$ are all distinct mod $p$ and none is $0$.
- So they are exactly $1, 2, \ldots, p-1$ in some order.
- Multiply them all: $a \cdot 2a \cdot \cdots \cdot (p-1)a \equiv 1 \cdot 2 \cdot \cdots \cdot (p-1) \pmod p$.
- Left side: $a^{p-1} (p-1)!$. Right side: $(p-1)!$.
- Since $p \nmid (p-1)!$, we can cancel $(p-1)!$ (it's invertible mod $p$), giving $a^{p-1} \equiv 1 \pmod p$.

## When to use

To reduce large powers modulo a prime: compute the exponent mod $p-1$ (since $a^{p-1} \equiv 1$, powers repeat with period dividing $p-1$). Used in primality testing and RSA cryptography.

**Related workthroughs:** E16 q18, E19 q19–q20 (appears in formula lists).

**Formula explorer:** [congruences](../formula-explorer/congruences.md)
