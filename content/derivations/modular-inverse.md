# Derivation: Modular inverse and linear congruence solvability

## 1. When a modular inverse exists

**Formula:** $$a^{-1} \pmod m \text{ exists } \iff \gcd(a, m) = 1$$

### Proof

($\Rightarrow$) If $a^{-1} \equiv s \pmod m$, then $as \equiv 1 \pmod m$, so $m \mid (as - 1)$, i.e. $as - 1 = tm$ for some integer $t$, so $as - tm = 1$. Any common divisor of $a$ and $m$ divides $1$, so $\gcd(a, m) = 1$.

($\Leftarrow$) If $\gcd(a, m) = 1$, Bézout gives integers $s, t$ with $sa + tm = 1$. Reducing mod $m$: $sa \equiv 1 \pmod m$, so $s$ is the inverse of $a$ modulo $m$.

### Computing the inverse

Use the extended Euclidean algorithm to find $s, t$ with $sa + tm = 1$; then $a^{-1} \equiv s \pmod m$.

### Example (E19 q20)

Solve $17x \equiv 2 \pmod{22}$. First $\gcd(17, 22) = 1$, so 17 is invertible mod 22. Extended Euclid: $22 = 1 \cdot 17 + 5$, $17 = 3 \cdot 5 + 2$, $5 = 2 \cdot 2 + 1$. Back-substitute: $1 = 5 - 2 \cdot 2 = 5 - 2(17 - 3 \cdot 5) = 7 \cdot 5 - 2 \cdot 17 = 7(22 - 17) - 2 \cdot 17 = 7 \cdot 22 - 9 \cdot 17$. So $-9 \cdot 17 \equiv 1 \pmod{22}$, meaning $17^{-1} \equiv -9 \equiv 13 \pmod{22}$. Then $x \equiv 2 \cdot 13 = 26 \equiv 4 \pmod{22}$.

## 2. Solvability of linear congruences

**Formula:** $$ax \equiv b \pmod m \text{ is solvable } \iff d \mid b,\quad d = \gcd(a, m)$$

### Proof

$ax \equiv b \pmod m$ means $ax - b = tm$ for some $t$, i.e. $ax - tm = b$. This is a linear Diophantine equation in $x, t$, solvable iff $\gcd(a, m) \mid b$ (i.e. $d \mid b$).

### Number of solutions

When solvable, there are exactly $d = \gcd(a, m)$ distinct solutions modulo $m$ (equivalently, a unique solution modulo $m/d$).

### Method

1. Compute $d = \gcd(a, m)$. If $d \nmid b$, no solution.
2. If $d \mid b$, divide through by $d$: $(a/d)x \equiv b/d \pmod{m/d}$. Now $\gcd(a/d, m/d) = 1$, so $a/d$ is invertible mod $m/d$.
3. Multiply by $(a/d)^{-1}$ to get $x \equiv x_0 \pmod{m/d}$.
4. Lift back to mod $m$: solutions are $x_0, x_0 + m/d, \ldots, x_0 + (d-1)m/d$.

### Example (E19 q20): 34x ≡ 4 (mod 44)

$d = \gcd(34, 44) = 2$, and $2 \mid 4$, so solvable with 2 solutions mod 44.
Divide by 2: $17x \equiv 2 \pmod{22}$. From above, $x \equiv 4 \pmod{22}$.
Solutions mod 44: $x = 4$ and $x = 4 + 22 = 26$. Check: $34 \cdot 4 = 136 = 3 \cdot 44 + 4 \equiv 4$; $34 \cdot 26 = 884 = 20 \cdot 44 + 4 \equiv 4$. ✓

**Related workthroughs:** E19 q20.

**Formula explorer:** [congruences](../formula-explorer/congruences.md)
