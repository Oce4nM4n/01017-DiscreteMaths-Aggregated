# Derivation: Sum of the first n positive integers

**Formula:** $$\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$$

## Derivation by pairing (Gauss's trick)

Write the sum forwards and backwards:

$$S = 1 + 2 + 3 + \cdots + (n-1) + n$$
$$S = n + (n-1) + (n-2) + \cdots + 2 + 1$$

Add the two equations term by term:

$$2S = (1+n) + (2+n-1) + (3+n-2) + \cdots + ((n-1)+2) + (n+1)$$

Each pair sums to $n+1$, and there are $n$ pairs:

$$2S = n(n+1)$$

Divide by 2:

$$S = \frac{n(n+1)}{2}$$

## Derivation by induction (optional check)

- Base $n = 1$: $\sum_{k=1}^{1} k = 1 = \frac{1 \cdot 2}{2}$. ✓
- Step: assume $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$. Then
  $$\sum_{k=1}^{n+1} k = \frac{n(n+1)}{2} + (n+1) = (n+1)\left(\frac{n}{2} + 1\right) = (n+1)\frac{n+2}{2} = \frac{(n+1)((n+1)+1)}{2}.$$

## When to use

Whenever you need to add consecutive integers $1 + 2 + \cdots + n$ without adding term by term.

**Related workthroughs:** E16 q15–q16, E19 q16–q18 (appears in formula lists; not always directly used).

**Formula explorer:** [induction-and-recursion](../formula-explorer/induction-and-recursion.md)
