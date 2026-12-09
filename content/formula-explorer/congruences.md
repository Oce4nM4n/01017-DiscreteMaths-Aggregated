# Formula explorer: Congruences

This page collects the modular-arithmetic formulas used across the congruences workthroughs (E16 q18, E19 q19–q20).

---

## 1. Definition of congruence

**Formula:** $$a \equiv b \pmod m \iff m \mid (a - b)$$

**Variables:** $a, b$ are integers; $m$ is the modulus (positive integer).

**Conditions:** $m > 0$. Reads "$a$ is congruent to $b$ modulo $m$".

**Equivalent form:** $$a \equiv b \pmod m \iff a \bmod m = b \bmod m$$

**When it applies:** To express that $a$ and $b$ have the same remainder when divided by $m$. This is the fundamental definition; every congruence proof starts here.

**Derivation:** [congruence-definition](../derivations/congruence-definition.md)

---

## 2. Cancellation in congruences

**Formula:** $$ac \equiv bc \pmod m,\ \gcd(c, m) = 1 \;\Rightarrow\; a \equiv b \pmod m$$

**Variables:** $a, b, c$ are integers; $m$ is the modulus.

**Conditions:** $\gcd(c, m) = 1$ (i.e., $c$ is invertible modulo $m$). You may only "cancel" $c$ when it is coprime to the modulus.

**When it applies:** To simplify a congruence by removing a common factor on both sides, provided that factor shares no prime factor with the modulus.

**Why the condition matters:** If $\gcd(c, m) \ne 1$, cancellation can fail. Example: $2 \cdot 3 \equiv 2 \cdot 5 \pmod 4$ ($6 \equiv 10 \equiv 2$) but $3 \not\equiv 5 \pmod 4$.

**Derivation:** [cancellation](../derivations/cancellation.md)

---

## 3. Modular inverse

**Formula:** $$a^{-1} \pmod m \text{ exists } \iff \gcd(a, m) = 1$$

**Variables:** $a$ is an integer; $m$ is the modulus.

**Conditions:** $m > 1$ typically; $\gcd(a, m) = 1$ is necessary and sufficient.

**Computation:** If $sa + tm = 1$ (from Bézout), then $a^{-1} \equiv s \pmod m$.

**When it applies:** To "divide by $a$" modulo $m$: multiply by $a^{-1}$ instead. Used to solve linear congruences $ax \equiv b \pmod m$ when $\gcd(a, m) = 1$.

**Derivation:** [modular-inverse](../derivations/modular-inverse.md)

---

## 4. Solvability of linear congruences

**Formula:** $$ax \equiv b \pmod m \text{ is solvable } \iff d \mid b,\quad d = \gcd(a, m)$$

**Variables:** $a, b, m$ are integers; $x$ is the unknown; $d = \gcd(a, m)$.

**Conditions:** $m > 0$.

**Number of solutions:** When solvable, there are exactly $d$ distinct solutions modulo $m$ (equivalently, one solution modulo $m/d$).

**Method:** Divide the entire congruence by $d$: $(a/d)x \equiv b/d \pmod{m/d}$. Now $\gcd(a/d, m/d) = 1$, so $a/d$ is invertible; multiply by its inverse.

**Derivation:** [linear-congruence-solvability](../derivations/linear-congruence-solvability.md)

---

## 5. Fermat's little theorem

**Formula:** $$a^{p-1} \equiv 1 \pmod p\quad\text{for prime } p,\ p \nmid a$$

**Variables:** $p$ is prime; $a$ is an integer not divisible by $p$.

**Conditions:** $p$ prime and $p \nmid a$. Equivalently, $a^p \equiv a \pmod p$ holds for all integers $a$ (including when $p \mid a$).

**When it applies:** To reduce large powers modulo a prime. Also used in primality testing and cryptography (RSA).

**Derivation:** [fermats-little-theorem](../derivations/fermats-little-theorem.md)

---

## Related

- Topic guide: [Congruences](../topics/congruences.md)
- Cheatsheet: [Congruences](../cheatsheets/congruences.md)
- Notebook: [congruences.ipynb](../notebooks/congruences.ipynb)
- Calculator: congruences_system_solver, solve_linear_congruence
- Simulation: [Euclid's algorithm simulation](../simulations/euclid.html)
