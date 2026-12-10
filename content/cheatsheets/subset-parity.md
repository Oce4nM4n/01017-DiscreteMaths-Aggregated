# Subset Parity cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Parity of a subset | paritet af en delmængde | Whether the subset has an even or odd number of elements. |
| Odd-sized subset | ulige delmængde | A subset with an odd number of elements. |
| Even-sized subset | lige delmængde | A subset with an even number of elements. |
| Odd count of odd numbers | ulige antal ulige tal | A subset containing an odd number of odd integers. |
| Binomial sum identity | binomialsumsidentitet | $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$ for $n\ge1$. |
| Symmetric difference | symmetrisk differens | $A\triangle B = (A\setminus B)\cup(B\setminus A)$; parity satisfies $|A\triangle B|\equiv |A|+|B|\pmod 2$. |
| Characteristic vector | karakteristisk vektor | $\mathbf 1_A\in\{0,1\}^n$; the parity of $|A|$ is $\mathbf 1_A\cdot\mathbf 1\pmod 2$. |
| Even-weight subsets | jævnvægtige delmængder | Even-sized subsets of $[n]$ form a subspace of $\mathbb F_2^n$ of dimension $n-1$ ($n\ge1$). |
| Complement mapping | komplementafbildning | $A\mapsto [n]\setminus A$ flips the size parity exactly when $n$ is odd. |
| Fixed-point-free involution | fastpunktfri involution | $S\mapsto S\triangle\{1\}$ pairs every even-sized subset with an odd-sized one, proving the $2^{n-1}$ split. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Even/odd subset split | $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$ ($n\ge1$) | Counting subsets by parity of size. |
| Total subsets | $2^n$ | All subsets of an $n$-element set. |
| Odd # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ ($O\ge1$) | Subsets with an odd number of odd elements. |
| Even # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ ($O\ge1$) | Subsets with an even number of odd elements. |
| Odd # of even elements | $2^O\cdot 2^{E-1} = 2^{O+E-1}$ ($E\ge1$) | Subsets with an odd number of even elements. |
| Symmetric difference parity | $|A\triangle B| = |A|+|B|-2|A\cap B| \equiv |A|+|B|\pmod 2$ | Parity of the symmetric difference of two sets. |
| Even/odd split | $\#\{\text{even-sized}\} = \#\{\text{odd-sized}\} = 2^{n-1}$ for $n\ge1$ | Equal split of subsets by size parity; toggle one fixed element. |
| Edge case $n=0$ | Only $\emptyset$: 1 even-sized, 0 odd-sized | The $2^{n-1}$ formula fails at $n=0$. |
| Complement flips parity iff $n$ odd | $|[n]\setminus A| = n-|A|$ | Complementation flips size parity exactly when $n$ is odd. |
| Root-of-unity filter (mod 2) | $\sum_{k\text{ even}}\binom nk = \frac{(1+1)^n+(1-1)^n}{2}$ | Extract the even-sized terms from $(1+x)^n$. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $2^n$ | All subsets of an $n$-element set. |
| $2^{n-1}$ | Even-sized subsets (or odd-sized) of an $n$-element set, $n\ge1$. |
| $\sum_{k\text{ odd}}\binom Ok = 2^{O-1}$ | Odd-sized selection from $O$ odd numbers. |
| $\sum_{k\text{ even}}\binom Ek = 2^{E-1}$ | Even-sized selection from $E$ even numbers. |
| $2^{O+E-1}$ | Subsets with odd # of odd elements (or odd # of even elements), when $O,E\ge1$. |
| $|A\triangle B|\equiv |A|+|B|\pmod 2$ | Parity of the symmetric difference. |
| $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}\ (n\ge1)$ | Equal split of subsets by size parity. |
| $|[n]\setminus A| = n-|A|$ | Complement flips parity iff $n$ is odd. |
| $\mathbf 1_A\cdot\mathbf 1_B = |A\cap B|\pmod 2$ | Dot product of characteristic vectors modulo 2. |
| $\frac{(1+1)^n+(1-1)^n}{2} = \sum_{k\text{ even}}\binom nk$ | Root-of-unity filter for even $k$. |

## The 99-integers problem

**Set**: $\{1, 2, \dots, 99\}$ — 99 positive integers not exceeding 99.
- **Odd numbers**: $\{1, 3, 5, \dots, 99\}$ — 50 odds ($O=50$).
- **Even numbers**: $\{2, 4, 6, \dots, 98\}$ — 49 evens ($E=49$).

### Q1: How many subsets have an ODD number of ODD numbers?

- Choose an odd-sized subset from the 50 odd numbers: $\sum_{k\text{ odd}}\binom{50}{k} = 2^{49}$.
- Choose ANY subset from the 49 even numbers: $2^{49}$.
- **Total**: $2^{49} \times 2^{49} = 2^{98}$.

### Q2: How many subsets have 49 elements?

- Choose any 49 from 99: $\binom{99}{49}$.

### Q3: How many subsets have an ODD number of ODD numbers AND an EVEN number of EVEN numbers?

- Odd-sized subset from 50 odds: $2^{49}$.
- Even-sized subset from 49 evens: $2^{48}$.
- **Total**: $2^{49} \times 2^{48} = 2^{97}$.

### Q4: How many subsets have an ODD number of EVEN numbers AND an EVEN number of ODD numbers?

- Odd-sized subset from 49 evens: $2^{48}$.
- Even-sized subset from 50 odds: $2^{49}$.
- **Total**: $2^{48} \times 2^{49} = 2^{97}$.

## General formulas

For a set with $O$ odd numbers and $E$ even numbers ($O,E\ge1$):

| Condition | Count |
|---|---|
| Odd # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ |
| Even # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ |
| Odd # of even elements | $2^O\cdot 2^{E-1} = 2^{O+E-1}$ |
| Even # of even elements | $2^O\cdot 2^{E-1} = 2^{O+E-1}$ |

**Proof of $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$**:
- $(1+1)^n = \sum_k \binom nk = 2^n$ (total).
- $(1-1)^n = \sum_k (-1)^k \binom nk = 0$ (alternating).
- Adding: $2\sum_{k\text{ even}}\binom nk = 2^n \Rightarrow \sum_{k\text{ even}}\binom nk = 2^{n-1}$.
- Subtracting: $2\sum_{k\text{ odd}}\binom nk = 2^n \Rightarrow \sum_{k\text{ odd}}\binom nk = 2^{n-1}$.

## Identities & manipulation techniques

- **Toggle argument**: Fix element 1 and map $S\mapsto S\triangle\{1\}$. This is a bijection between even- and odd-sized subsets, so there are exactly $2^{n-1}$ of each for $n\ge1$.
- **Symmetric difference example**: $\{1,2,3\}\triangle\{2,3,4\} = \{1,4\}$, of size 2; check $|A|+|B| = 3+3 = 6 \equiv 0 \equiv 2\pmod2$.
- **Characteristic vectors**: $|A|\bmod 2$ is the dot product $\mathbf 1_A\cdot\mathbf 1$ over $\mathbb F_2$; $|A\triangle B|\bmod 2$ is $(\mathbf 1_A+\mathbf 1_B)\cdot\mathbf 1$.
- **Complement pairing for odd $n$**: For $n=5$, complement maps even-sized subsets to odd-sized ones — another proof of the even/odd split.
- **Even-weight subspace**: The symmetric difference of two even-sized sets is even-sized, so even-weight subsets form a subspace of $\mathbb F_2^n$ of dimension $n-1$.

## Common exam traps

- Forgetting that the choice of odd elements and even elements are INDEPENDENT — multiply the counts.
- Using $2^n$ instead of $2^{n-1}$ when restricting by parity — exactly half are even-sized, half odd-sized (for $n\ge1$).
- Confusing "odd number of odd elements" with "odd-sized subset" — these are different conditions.
- Not handling edge cases: if $O=0$ or $E=0$, the corresponding count is $0$ or $1$ (not $2^{-1}$).
- Computing $\binom{99}{49}$ when the question asks about parity — completely different answer.
- The equal split $2^{n-1}$ fails for $n=0$: only $\emptyset$ exists, so 1 even-sized and 0 odd-sized subset.
- "Odd number of odd elements" $\ne$ "odd-sized subset" — different conditions; use the $2^{O-1}2^E$ formulas.
- Choices of odd and even elements are independent — multiply the counts, do not add them.
- If $O=0$ or $E=0$, the corresponding count degenerates (0 or 1), never $2^{-1}$.
- $|A\triangle B|\ne|A|+|B|$ in general; subtract $2|A\cap B|$.

## Quick self-check

1. **Set {1..99}**: Subsets with odd # of odd elements?
   Answer: $2^{49} \times 2^{49} = 2^{98}$.

2. **Set {1..99}**: Subsets with 49 elements?
   Answer: $\binom{99}{49}$.

3. **Set {1..99}**: Odd # of odd AND even # of even?
   Answer: $2^{49} \times 2^{48} = 2^{97}$.

4. **General**: $O=3$ odds, $E=5$ evens. Odd # of odd elements?
   Answer: $2^{2}\cdot 2^{5} = 2^{7} = 128$.

5. **Even subsets of {1,2,3}**: $\emptyset,\{1,2\},\{1,3\},\{2,3\}$.  
   Answer: 4 $= 2^{2}$.

6. **Symmetric difference**: $\{1,3,5\}\triangle\{3,4,5\} = \{1,4\}$, size 2; $3+3 = 6 \equiv 0 \equiv 2\pmod2$.  
   Answer: Check holds.

7. **Odd subsets of {1..5}**:  
   Answer: $2^{4} = 16$.

8. **Edge case $n=0$**: Even-sized and odd-sized subsets of $\emptyset$.  
   Answer: 1 even-sized ($\emptyset$), 0 odd-sized.

9. **O=4, E=2**: Subsets with odd # of odd elements and odd # of even elements.  
   Answer: $2^{3}\cdot2^{1} = 16$.

## Related

- Topic guide: `/topics/counting/`
- Guide: `/guides/odd-even-subsets/`
- Topic: `/topics/binomial-theorem/`
- Cheatsheet: [Counting](../cheatsheets/counting.md)
