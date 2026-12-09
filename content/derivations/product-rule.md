# Derivation: Product rule (multiplication principle)

**Formula:** $$n_1 \cdot n_2 \cdot \cdots \cdot n_m$$

## Statement

If a procedure consists of $m$ independent steps and step $i$ can be carried out in $n_i$ ways (regardless of the choices made in earlier steps), then the total number of ways to carry out the whole procedure is

$$n_1 \cdot n_2 \cdot \cdots \cdot n_m.$$

## Derivation

Step 1 offers $n_1$ options. For each option of step 1, step 2 offers $n_2$ options, giving $n_1 n_2$ combinations after two steps. Continuing, after step $i$ there are $n_1 n_2 \cdots n_i$ combinations, so after all $m$ steps there are $n_1 n_2 \cdots n_m$ distinct outcomes. Equivalently, each outcome is one cell of an $m$-dimensional grid of size $n_1 \times n_2 \times \cdots \times n_m$.

## Condition

The steps must be independent: the number of options at step $i$ may not depend on earlier choices. If it does, the product rule does not apply directly — split into cases or combine with the sum rule instead.

## Example

How many different license plates consist of 3 letters followed by 3 digits?

- Letters: 26 choices for each of 3 positions.
- Digits: 10 choices for each of 3 positions.

Total: $26^3 \cdot 10^3 = 17\,576\,000$ plates.

## When to use

Whenever counting outcomes of a multi-step procedure with independent choices — passwords, menu combinations, routes through a network, and so on. The product rule underlies permutations, combinations, and counting with repetition.

**Related workthroughs:** E19 q14–q15.

**Formula explorer:** [counting](../formula-explorer/counting.md)
