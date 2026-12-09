# Theory — Induction & recursion

## Purpose
Mathematical induction proves statements for all natural numbers; recursion defines
functions/sequences in terms of themselves. Both rest on the same idea: base + step.

## Notation

| Symbol | Meaning |
|---|---|
| `P(n)` | proposition depending on n |
| `f(n)` | recursively defined function |
| Base case | n = 0 (or n = 1) |
| Inductive step | P(n) ⇒ P(n+1) |

## Core syllabus

### Principle of induction
To prove ∀n∈ℕ, P(n):
1. **Base:** prove P(0) (or P(1)).
2. **Step:** assume P(n) (inductive hypothesis), prove P(n+1).
Then P(n) holds for all n.

### Strong induction
Assume P(0),…,P(n) all true, prove P(n+1). Useful when P(n+1) needs several earlier values.

### Recursive definition
Define f(0) = base value; f(n) in terms of f(0),…,f(n−1). Example:
f(0)=1; f(n)=2·Σₖ₌₀ⁿ⁻¹f(k).

## Why it works

Induction is valid because ℕ is well-ordered: if some n failed P, there'd be a smallest counterexample; the base rules out n=0 and the step rules out any n+1 given n. Contradiction → no counterexample.

## Worked examples

**Example.** f(0)=1; f(n)=2·Σₖ₌₀ⁿ⁻¹f(k). Find f(4).
f(0)=1; f(1)=2·1=2; f(2)=2·(1+2)=6; f(3)=2·(1+2+6)=18; f(4)=2·(1+2+6+18)=2·27=**54**.

**Example.** Prove f(n)=1+5·4ⁿ for f(0)=6, f(n+1)=4f(n)−3.
Base n=0: f(0)=6=1+5·1 ✓. Assume f(n)=1+5·4ⁿ. Step: f(n+1)=4(1+5·4ⁿ)−3=4+20·4ⁿ−3=1+20·4ⁿ=1+5·4·4ⁿ=1+5·4ⁿ⁺¹ ✓.

## Structural induction
Prove properties of recursively defined structures (strings, trees, formulas): base on simplest, step on construction rules.

## Common traps
- Forgetting the base case.
- Assuming P(n+1) instead of proving it from P(n).
- Using strong induction when simple suffices (or vice versa).
- Off-by-one in base (start at 0 vs 1).

## Core vs extension
**Core:** weak induction, strong induction, recursive functions, structural induction.
**Extension:** transfinite induction, well-founded recursion, loop invariants.

## Links
- Topic guide: `../../content/topics/induction-and-recursion.md`
