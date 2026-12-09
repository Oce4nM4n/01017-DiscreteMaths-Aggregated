# Derivation: Cancellation in congruences

**Formula:** $$ac \equiv bc \pmod m,\quad \gcd(c, m) = 1 \;\Rightarrow\; a \equiv b \pmod m$$

## Statement

If $ac$ and $bc$ are congruent modulo $m$ and $c$ is coprime to the modulus $m$, then $a \equiv b \pmod m$. In words: a common factor $c$ may be cancelled from both sides of a congruence exactly when $\gcd(c, m) = 1$.

## Derivation

Since $\gcd(c, m) = 1$, Bézout's identity gives integers $s, t$ with $sc + tm = 1$, so $sc \equiv 1 \pmod m$ — that is, $c$ has a multiplicative inverse $c^{-1} \equiv s \pmod m$.

Starting from $ac \equiv bc \pmod m$, multiply both sides by $c^{-1}$:

$$a c c^{-1} \equiv b c c^{-1} \pmod m \;\Rightarrow\; a \equiv b \pmod m.$$

## Why the condition matters

Cancellation fails when $\gcd(c, m) \ne 1$. Example:

$$2 \cdot 3 \equiv 2 \cdot 5 \pmod 4 \quad (6 \equiv 10 \equiv 2),$$

but $3 \not\equiv 5 \pmod 4$ since $3 - 5 = -2$ is not divisible by $4$. Here $\gcd(2, 4) = 2 \ne 1$, so $2$ is not invertible modulo $4$ and cannot be cancelled.

## Example

Solve $7x \equiv 21 \pmod{10}$. Since $\gcd(7, 10) = 1$, cancel $7$: $x \equiv 3 \pmod{10}$. Check: $7 \cdot 3 = 21 \equiv 1 \pmod{10}$ and $21 \equiv 1 \pmod{10}$, so both sides agree. ✓

## When to use

To simplify a congruence by removing a common factor on both sides — the modular-arithmetic analogue of dividing both sides of an ordinary equation. It is the key step in solving linear congruences $ax \equiv b \pmod m$ (see linear-congruence-solvability).

**Related workthroughs:** E16 q18, E19 q19–q20.

**Formula explorer:** [congruences](../formula-explorer/congruences.md)
