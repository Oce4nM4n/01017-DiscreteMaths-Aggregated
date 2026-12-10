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
| Indexed family | en indekseret familie | Collection $\{A_i\}_{i\in I}$ of sets indexed by a set $I$. |
| Indexed union | den indekserede forening | $\bigcup_{i\in I} A_i = \{x: \exists i\in I,\ x\in A_i\}$. |
| Indexed intersection | den indekserede snit | $\bigcap_{i\in I} A_i = \{x: \forall i\in I,\ x\in A_i\}$. |
| Disjoint sets | disjunkte mængder | $A$ and $B$ disjoint if $A \cap B = \varnothing$. |
| Pairwise disjoint | parvis disjunkte | Every pair of distinct sets in the family has empty intersection. |
| Characteristic function | karakteristisk funktion | $\mathbf 1_A(x)=1$ if $x\in A$, else $0$; $\mathbf 1_{A\cup B}=\mathbf 1_A+\mathbf 1_B-\mathbf 1_{A\cap B}$. |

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
| Inclusion–exclusion (3 sets) | $\lvert A\cup B\cup C\rvert = \lvert A\rvert+\lvert B\rvert+\lvert C\rvert-\lvert A\cap B\rvert-\lvert A\cap C\rvert-\lvert B\cap C\rvert+\lvert A\cap B\cap C\rvert$ | Count union of three sets. |
| General inclusion–exclusion | $\lvert\bigcup_{i=1}^n A_i\rvert = \sum_{\emptyset\ne J\subseteq[n]}(-1)^{\lvert J\rvert+1}\lvert\bigcap_{j\in J}A_j\rvert$ | Alternating sum over all nonempty intersections. |
| Complement of union (generalized De Morgan) | $\overline{\bigcup_{i\in I}A_i} = \bigcap_{i\in I}\overline{A_i}$ | Negate an indexed union. |
| Complement of intersection (generalized De Morgan) | $\overline{\bigcap_{i\in I}A_i} = \bigcup_{i\in I}\overline{A_i}$ | Negate an indexed intersection. |
| Power set inclusion | $A\subseteq B \iff \mathcal P(A)\subseteq \mathcal P(B)$ | Relate subset and power-set inclusion. |
| Distributive law over indexed family | $A\cap\bigcup_{i\in I}B_i = \bigcup_{i\in I}(A\cap B_i)$ | Distribute intersection over indexed union. |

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
| $\bigcup_{i\in I} A_i = \{x: \exists i\in I,\ x\in A_i\}$ | Indexed union. |
| $\bigcap_{i\in I} A_i = \{x: \forall i\in I,\ x\in A_i\}$ | Indexed intersection. |
| $\lvert A\cup B\cup C\rvert = \sum\lvert A\rvert-\sum\lvert A\cap B\rvert+\lvert A\cap B\cap C\rvert$ | Three-set union count. |
| $\overline{\bigcup_{i\in I}A_i} = \bigcap_{i\in I}\overline{A_i}$ | Generalized De Morgan: complement of union. |
| $\overline{\bigcap_{i\in I}A_i} = \bigcup_{i\in I}\overline{A_i}$ | Generalized De Morgan: complement of intersection. |
| $A\subseteq B \iff \mathcal P(A)\subseteq \mathcal P(B)$ | Subset iff power-set inclusion. |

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
- **Nested complement**: $\overline{\overline{A}} = A$ relative to a fixed universe $U$; double negation cancels.
- **Distributing over indexed union**: $A \cap \bigcup_{i\in I} B_i = \bigcup_{i\in I}(A \cap B_i)$ and $A \cup \bigcap_{i\in I} B_i = \bigcap_{i\in I}(A \cup B_i)$.
- **Difference as intersection with complement**: $A \setminus B = A \cap \overline{B}$; use to convert difference into intersection form.
- **Symmetric difference as XOR**: $\mathbf 1_{A\triangle B}(x) = \mathbf 1_A(x) \oplus \mathbf 1_B(x)$; $A\triangle B = (A\cup B)\setminus(A\cap B)$.
- **Characteristic function algebra**: $\mathbf 1_{A\cap B}=\mathbf 1_A\mathbf 1_B$, $\mathbf 1_{A\cup B}=\mathbf 1_A+\mathbf 1_B-\mathbf 1_A\mathbf 1_B$, $\mathbf 1_{\overline A}=1-\mathbf 1_A$.
- **Proving disjointness**: To show $A\cap B=\varnothing$, assume $x\in A\cap B$ and derive a contradiction, or show every element of $A$ fails membership test for $B$.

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
- Forgetting that complement depends on the universe $U$; $\overline{A}$ changes if $U$ changes.
- Treating indexed union/intersection as if the index set matters to the result beyond which sets are included.
- Confusing disjoint ($A\cap B=\varnothing$) with one being a subset of the other's complement — actually these are equivalent: $A\subseteq\overline B \iff A\cap B=\varnothing$.
- Applying De Morgan without flipping union to intersection AND complementing each set.
- Thinking $\mathcal P(A\cup B) = \mathcal P(A)\cup\mathcal P(B)$ — false in general.
- Missing the triple-intersection add-back in the three-set inclusion–exclusion formula.
- Using $\lvert A\setminus B\rvert = \lvert A\rvert - \lvert B\rvert$ instead of $\lvert A\rvert - \lvert A\cap B\rvert$.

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

6. **Simplify** $\overline{(A\cup B)\cap\overline{C}}$ using De Morgan.  
   Answer: $\overline{A\cup B}\cup C = (\overline A\cap\overline B)\cup C$.

7. **Count**: $\lvert A\cup B\cup C\rvert$ with $\lvert A\rvert=5,\lvert B\rvert=7,\lvert C\rvert=6$, all pairwise intersections $2$, triple intersection $1$.  
   Answer: $5+7+6-2-2-2+1 = 13$.

8. **True/False**: $\mathcal P(A\cup B) = \mathcal P(A)\cup\mathcal P(B)$.  
   Answer: False. Counterexample $A=\{1\},B=\{2\}$: $\{1,2\}\in\mathcal P(A\cup B)$ but not in union of power sets.

9. **Indexed union**: $\bigcup_{i=1}^3 \{i,i+1\}$?  
   Answer: $\{1,2\}\cup\{2,3\}\cup\{3,4\} = \{1,2,3,4\}$.

10. **Disjointness**: Are $A=\{1,2,3\}$ and $B=\{x: x>3\}$ disjoint?  
    Answer: Yes, $A\cap B=\varnothing$ since no element of $A$ is $>3$.

## Related

- Topic guide: `/topics/sets/`
- Guide: `/guides/inclusion-exclusion-applications/`
- Guide: `/guides/odd-even-subsets/`
- Exam index: `/exams/`
- Calculator: `/calculators/`
