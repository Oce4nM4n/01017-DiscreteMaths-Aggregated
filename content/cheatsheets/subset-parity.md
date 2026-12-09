# Subset Parity cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Parity of a subset | paritet af en delmængde | Whether the subset has an even or odd number of elements. |
| Odd-sized subset | ulige delmængde | A subset with an odd number of elements. |
| Even-sized subset | lige delmængde | A subset with an even number of elements. |
| Odd count of odd numbers | ulige antal ulige tal | A subset containing an odd number of odd integers. |
| Binomial sum identity | binomialsumsidentitet | $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$ for $n\ge1$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Even/odd subset split | $\sum_{k\text{ even}}\binom nk = \sum_{k\text{ odd}}\binom nk = 2^{n-1}$ ($n\ge1$) | Counting subsets by parity of size. |
| Total subsets | $2^n$ | All subsets of an $n$-element set. |
| Odd # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ ($O\ge1$) | Subsets with an odd number of odd elements. |
| Even # of odd elements | $2^{O-1}\cdot 2^E = 2^{O+E-1}$ ($O\ge1$) | Subsets with an even number of odd elements. |
| Odd # of even elements | $2^O\cdot 2^{E-1} = 2^{O+E-1}$ ($E\ge1$) | Subsets with an odd number of even elements. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $2^n$ | All subsets of an $n$-element set. |
| $2^{n-1}$ | Even-sized subsets (or odd-sized) of an $n$-element set, $n\ge1$. |
| $\sum_{k\text{ odd}}\binom Ok = 2^{O-1}$ | Odd-sized selection from $O$ odd numbers. |
| $\sum_{k\text{ even}}\binom Ek = 2^{E-1}$ | Even-sized selection from $E$ even numbers. |
| $2^{O+E-1}$ | Subsets with odd # of odd elements (or odd # of even elements), when $O,E\ge1$. |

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

## Common exam traps

- Forgetting that the choice of odd elements and even elements are INDEPENDENT — multiply the counts.
- Using $2^n$ instead of $2^{n-1}$ when restricting by parity — exactly half are even-sized, half odd-sized (for $n\ge1$).
- Confusing "odd number of odd elements" with "odd-sized subset" — these are different conditions.
- Not handling edge cases: if $O=0$ or $E=0$, the corresponding count is $0$ or $1$ (not $2^{-1}$).
- Computing $\binom{99}{49}$ when the question asks about parity — completely different answer.

## Quick self-check

1. **Set {1..99}**: Subsets with odd # of odd elements?
   Answer: $2^{49} \times 2^{49} = 2^{98}$.

2. **Set {1..99}**: Subsets with 49 elements?
   Answer: $\binom{99}{49}$.

3. **Set {1..99}**: Odd # of odd AND even # of even?
   Answer: $2^{49} \times 2^{48} = 2^{97}$.

4. **General**: $O=3$ odds, $E=5$ evens. Odd # of odd elements?
   Answer: $2^{2}\cdot 2^{5} = 2^{7} = 128$.

## Related

- Topic guide: `/topics/counting/`
- Guide: `/guides/odd-even-subsets/`
- Topic: `/topics/binomial-theorem/`
- Cheatsheet: [Counting](../cheatsheets/counting.md)
