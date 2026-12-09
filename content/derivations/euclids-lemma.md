# Derivation: Euclid's lemma and LCM formula

## Euclid's lemma

**Formula:** $$p \mid ab \Rightarrow p \mid a \text{ or } p \mid b\quad\text{for prime } p$$

### Proof sketch

Suppose $p \mid ab$ but $p \nmid a$. Since $p$ is prime and $p \nmid a$, we have $\gcd(p, a) = 1$. By Bézout, there exist $s, t$ with $sp + ta = 1$. Multiply by $b$: $spb + tab = b$. Since $p \mid ab$, we have $p \mid tab$, and clearly $p \mid spb$, so $p \mid (spb + tab) = b$. Hence $p \mid b$.

### Why primality is essential

For composite $p$, the conclusion can fail. Example: $4 \mid 2 \cdot 6 = 12$, but $4 \nmid 2$ and $4 \nmid 6$.

## LCM formula

**Formula:** $$\operatorname{lcm}(a, b) = \frac{|ab|}{\gcd(a, b)}$$

### Intuition

The product $ab$ contains all prime factors of $a$ and all of $b$, but the shared factors (the gcd) are counted twice. Dividing by $\gcd(a, b)$ removes the duplication, leaving the least common multiple.

### Example

$\operatorname{lcm}(6, 9) = \frac{|6 \cdot 9|}{\gcd(6, 9)} = \frac{54}{3} = 18$.

**Related workthroughs:** E16 q17 (number theory), E19 q15 (counting — lcm used for intersection of multiples).

**Formula explorer:** [number-theory](../formula-explorer/number-theory.md)
