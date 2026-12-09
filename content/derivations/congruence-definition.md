# Derivation: Congruence definition and modular arithmetic

## 1. Definition of congruence

**Formula:** $$a \equiv b \pmod m \iff m \mid (a - b)$$

### Meaning

$a \equiv b \pmod m$ ("$a$ is congruent to $b$ modulo $m$") means $a$ and $b$ differ by a multiple of $m$. Equivalently, $a$ and $b$ have the same remainder when divided by $m$:

$$a \equiv b \pmod m \iff a \bmod m = b \bmod m$$

## 2. Congruence is an equivalence relation

Congruence modulo $m$ is reflexive, symmetric, and transitive:
- **Reflexive:** $a \equiv a \pmod m$ since $m \mid 0$.
- **Symmetric:** if $a \equiv b \pmod m$ then $b \equiv a \pmod m$ since $m \mid (a-b) \implies m \mid (b-a)$.
- **Transitive:** if $a \equiv b \pmod m$ and $b \equiv c \pmod m$ then $a \equiv c \pmod m$ since $m \mid (a-b)$ and $m \mid (b-c) \implies m \mid (a-c)$.

## 3. Arithmetic modulo m

Congruences respect addition, subtraction, and multiplication:
- If $a \equiv b \pmod m$ and $c \equiv d \pmod m$, then $a + c \equiv b + d \pmod m$.
- Similarly $a - c \equiv b - d \pmod m$ and $ac \equiv bd \pmod m$.

This lets you reduce numbers modulo $m$ at any point in a computation.

## 4. Cancellation (when valid)

**Formula:** $$ac \equiv bc \pmod m,\ \gcd(c, m) = 1 \;\Rightarrow\; a \equiv b \pmod m$$

You may cancel $c$ only when $\gcd(c, m) = 1$ (i.e., $c$ is invertible mod $m$). If $\gcd(c, m) \ne 1$, cancellation can fail:
- $2 \cdot 3 \equiv 2 \cdot 5 \pmod 4$ ($6 \equiv 10 \equiv 2$), but $3 \not\equiv 5 \pmod 4$.

## 5. Modular inverse

**Formula:** $$a^{-1} \pmod m \text{ exists } \iff \gcd(a, m) = 1$$

If $sa + tm = 1$ (Bézout), then reducing mod $m$ gives $sa \equiv 1 \pmod m$, so $a^{-1} \equiv s \pmod m$.

**Related workthroughs:** E16 q18, E19 q19–q20.

**Formula explorer:** [congruences](../formula-explorer/congruences.md)
