# Sets cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Set | en mængde | Unordered collection of distinct elements. |
| Empty set | den tomme mængde | $\varnothing$; size 0. $\{\varnothing\}$ has size 1. |
| Subset | undermængde | $A \subseteq B$: every element of $A$ is in $B$. |
| Proper subset | en stram undermængde | $A \subsetneq B$: $A \subseteq B$ and $A \ne B$. |
| Union | foreningen | $A \cup B = \{x: x\in A \lor x\in B\}$. |
| Intersection | snitmængden | $A \cap B = \{x: x\in A \land x\in B\}$. |
| Difference | forskellen | $A \setminus B = \{x: x\in A \land x\notin B\}$. |
| Complement | komplementet | $\overline A = U \setminus A$ relative to universe $U$. |
| Cartesian product | det cartesiske produkt | $A \times B = \{(a,b): a\in A, b\in B\}$. |
| Power set | potensmængden | $\mathcal P(A) = \{X: X \subseteq A\}$; size $2^{\lvert A\rvert}$. |
| Symmetric difference | symmetrisk differens | $A \triangle B = (A\setminus B) \cup (B\setminus A)$. |
| Partition | en opdeling | Pairwise disjoint subsets whose union is the whole set. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Extensionality | $A=B \iff \forall x\,(x\in A \leftrightarrow x\in B)$ | Prove set equality by mutual inclusion. |
| De Morgan (sets) | $\overline{A \cap B} = \overline A \cup \overline B$; $\overline{A \cup B} = \overline A \cap \overline B$ | Negate intersections/unions relative to $U$. |
| Distributivity | $A \cap (B \cup C) = (A\cap B) \cup (A\cap C)$; $A \cup (B \cap C) = (A\cup B) \cap (A\cup C)$ | Restructure set expressions. |
| Inclusion–exclusion (2 sets) | $\lvert A \cup B\rvert = \lvert A\rvert + \lvert B\rvert - \lvert A \cap B\rvert$ | Count union without double-counting overlap. |
| Power set size | $\lvert\mathcal P(A)\rvert = 2^{\lvert A\rvert}$ | Count all subsets of a finite set. |
| Cartesian product size | $\lvert A \times B\rvert = \lvert A\rvert \lvert B\rvert$ | Count ordered pairs. |
| Symmetric difference | $A \triangle B = (A \cup B) \setminus (A \cap B)$ | Elements in exactly one of $A,B$. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $A \subseteq B \iff \forall x\,(x\in A \Rightarrow x\in B)$ | Prove subset relation. |
| $A = B \iff A \subseteq B \land B \subseteq A$ | Prove set equality. |
| $\overline{A \cap B} = \overline A \cup \overline B$ | De Morgan: complement of intersection. |
| $\overline{A \cup B} = \overline A \cap \overline B$ | De Morgan: complement of union. |
| $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ | Distribute $\cap$ over $\cup$. |
| $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ | Distribute $\cup$ over $\cap$. |
| $\lvert A \cup B\rvert = \lvert A\rvert + \lvert B\rvert - \lvert A \cap B\rvert$ | Two-set union count. |
| $\lvert A \setminus B\rvert = \lvert A\rvert - \lvert A \cap B\rvert$ | Count part of $A$ outside $B$. |
| $\lvert\mathcal P(A)\rvert = 2^{\lvert A\rvert}$ | Number of subsets of $A$. |
| $\lvert A \times B\rvert = \lvert A\rvert \lvert B\rvert$ | Ordered pairs count. |
| $A \triangle B = (A \setminus B) \cup (B \setminus A)$ | Symmetric difference. |

## Identities & manipulation techniques

- **Rewrite differences/complements first**: $A \setminus B = A \cap \overline B$; $\overline A = U \setminus A$. Then apply distributivity.
- **De Morgan on sets**: $\overline{A \cap B} = \overline A \cup \overline B$; $\overline{A \cup B} = \overline A \cap \overline B$. Always flip $\cap \leftrightarrow \cup$ and complement each set.
- **Distributivity both ways**: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ AND $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.
- **Absorption**: $A \cup (A \cap B) = A$; $A \cap (A \cup B) = A$.
- **Double complement**: $\overline{\overline A} = A$ (relative to fixed $U$).
- **Set difference identities**: $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$; $A \setminus (B \cap C) = (A \setminus B) \cup (A \setminus C)$.
- **Prove $A = B$**: Show $A \subseteq B$ and $B \subseteq A$ (mutual inclusion). Or use algebraic laws to transform one side into the other.
- **Inclusion–exclusion re-expression**: For 3 sets: $\lvert A \cup B \cup C\rvert = \sum\lvert A\rvert - \sum\lvert A\cap B\rvert + \lvert A\cap B\cap C\rvert$. General: alternating sum over nonempty intersections.
- **Power set trick**: $\mathcal P(A) \cap \mathcal P(B) = \mathcal P(A \cap B)$; $\mathcal P(A) \cup \mathcal P(B) \subseteq \mathcal P(A \cup B)$.
- **Calculator**: `evaluate_set_expression("A inter ~(B without C)", {"A": {0,2,4,6,8}, "B": {1,2,3,4,5}, "C": {3,4,5,6,7}}, set(range(10)))` returns `{0,4,6,8}`.

## Common exam traps

- Confusing $\varnothing$ with $\{\varnothing\}$. First has size 0; second has size 1.
- Treating sets as ordered lists. $\{1,2\} = \{2,1\}$.
- Taking complement relative to unspecified universe. Always use the $U$ given in the question.
- Reading $A \setminus B$ as "all elements not in both". It means $A \cap \overline B$.
- Forgetting parentheses when mixing operations. Rewrite complements/differences explicitly, then combine.
- Applying De Morgan without changing both the connective ($\cap \leftrightarrow \cup$) and complementing each set.
- Adding set sizes and forgetting overlap in $\lvert A \cup B\rvert$.
- Counting Cartesian product as $\lvert A\rvert + \lvert B\rvert$. It is multiplication.
- Saying a finite set has $2^{\lvert A\rvert -1}$ subsets. Number of subsets is $2^{\lvert A\rvert}$; $2^{n-1}$ counts subsets of specified parity when $n\ge 1$.

## Quick self-check

1. **Simplify** $A \cap \overline{(B \setminus C)}$ using De Morgan.  
   Answer: $A \cap (\overline B \cup C) = (A \cap \overline B) \cup (A \cap C)$.

2. **Prove** $\overline{A \cup B} = \overline A \cap \overline B$ by mutual inclusion.  
   Answer: $x \in \overline{A \cup B} \iff x \notin A \cup B \iff x \notin A \land x \notin B \iff x \in \overline A \cap \overline B$.

3. **Count**: $\lvert A \cup B \cup C\rvert$ given $\lvert A\rvert=10,\lvert B\rvert=12,\lvert C\rvert=8$, pairwise intersections $4,3,2$, triple intersection $1$.  
   Answer: $10+12+8-4-3-2+1 = 22$.

4. **True/False**: $\mathcal P(A \cup B) = \mathcal P(A) \cup \mathcal P(B)$.  
   Answer: False. Counterexample: $A=\{1\}, B=\{2\}$. $\{1,2\} \in \mathcal P(A\cup B)$ but not in $\mathcal P(A)\cup\mathcal P(B)$.

5. **Calculator**: Run `evaluate_set_expression("A inter ~(B without C)", ...)` from the topic guide.  
   Answer: Returns `{0, 4, 6, 8}`.

## Related

- Topic guide: `/topics/sets/`
- Guide: `/guides/inclusion-exclusion-applications/`
- Guide: `/guides/odd-even-subsets/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
