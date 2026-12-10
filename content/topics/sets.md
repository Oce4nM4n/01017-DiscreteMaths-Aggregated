# Sets

## Key facts

- A set (en mængde) is an unordered collection of distinct elements. Order and repetition do not matter: $\{1,2\}=\{2,1,1\}$.
- The empty set $\varnothing$ has no elements, while $\{\varnothing\}$ has exactly one element: the empty set itself.
- $A\subseteq B$ means every element of $A$ is in $B$; $A\subsetneq B$ additionally requires $A\ne B$.
- Union means “at least one,” intersection means “both,” and difference $A\setminus B$ means “in $A$ but not in $B$.”
- Complements are relative to a stated universal set $U$: $\overline A=U\setminus A$.
- Set algebra satisfies commutativity, associativity, and distributivity, just as ordinary arithmetic does for many of its operations.
- De Morgan’s laws negate intersections and unions: negation changes $\cap$ to $\cup$, and vice versa.
- For finite sets, $|A\cup B|=|A|+|B|-|A\cap B|$; the overlap is subtracted because it was counted twice.
- A set with $n$ elements has $2^n$ subsets, including $\varnothing$ and itself.
- The Cartesian product (det cartesiske produkt) contains ordered pairs: $|A\times B|=|A||B|$.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Power set | Potensmængden | $\mathcal P(A)=\{S:S\subseteq A\}$ is the set of all subsets of $A$; for finite $A$, $|\mathcal P(A)|=2^{|A|}$. |
| Cartesian product | Det cartesiske produkt | $A\times B=\{(a,b):a\in A,\ b\in B\}$ is the set of ordered pairs with $(a,b)=(c,d)\iff a=c\land b=d$. |
| Disjoint sets | Disjunkte mængder | Sets $A,B$ are disjoint if $A\cap B=\varnothing$; a family is pairwise disjoint when every distinct pair has empty intersection. |
| Partition | En opdeling | A partition of $A$ is a collection of nonempty, pairwise disjoint subsets whose union is $A$; equivalence classes form a partition. |
| Symmetric difference | Den symmetriske differens | $A\triangle B=(A\setminus B)\cup(B\setminus A)=\{x:(x\in A)\oplus(x\in B)\}$ holds the elements in exactly one of $A,B$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| De Morgan's laws for sets | $\overline{A\cup B}=\overline A\cap\overline B$ and $\overline{A\cap B}=\overline A\cup\overline B$. | To move a complement across a union or intersection; negation flips $\cup$ to $\cap$ and vice versa. |
| Inclusion–exclusion (3 sets) | $|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|$. | To count the union of three sets: add singles, subtract pairs, add back the triple. |
| Distributivity | $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ and $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$. | To expand or factor set expressions mixing $\cup$ and $\cap$. |
| Power-set size | $|\mathcal P(A)|=2^{|A|}$ for finite $A$. | To count all subsets of a finite set. |
| Cartesian-product size | $|A\times B|=|A|\,|B|$. | To count ordered pairs or combinations from two finite sets. |

## Formulae & identities

### Sets and their basic notation

**Set.** A set is an unordered collection of distinct elements; order and repetition do not matter, so $\{1,2\}=\{2,1,1\}$. $x\in A$ means "$x$ is an element of $A$"; $x\notin A$ its negation.

1. Is $\{1,2,2,3\}=\{3,2,1\}$? - Repetition and order do not matter; both are $\{1,2,3\}$. **Answer:** Yes, equal.
2. Is $\{1,2\}$ a subset of $\{1,2,3\}$? - Every element of $\{1,2\}$ is in $\{1,2,3\}$. **Answer:** Yes, $\{1,2\}\subseteq\{1,2,3\}$.

**Empty set and singleton.** $\varnothing$ has no elements ($|\varnothing|=0$), while $\{\varnothing\}$ has exactly one element (the empty set itself), so $\varnothing\ne\{\varnothing\}$.

1. What is $|\{\varnothing,\{\varnothing\}\}|$? - The set contains two distinct elements: $\varnothing$ and $\{\varnothing\}$. **Answer:** 2.
2. Is $\varnothing\subseteq A$ true for every set $A$? - Yes: the condition "every element of $\varnothing$ is in $A$" is vacuously true. **Answer:** Yes — exam trap: students often answer no.

**Subset and proper subset.** $A\subseteq B\iff\forall x\,(x\in A\to x\in B)$; $A\subsetneq B$ means $A\subseteq B$ and $A\ne B$.

1. Is $\{1,2\}\subsetneq\{1,2\}$? - Subset yes, but equal, so not proper. **Answer:** No.
3. Is $\varnothing\subsetneq\{1\}$? - $\varnothing\subseteq\{1\}$ and $\varnothing\ne\{1\}$. **Answer:** Yes.

**Set equality.** $A=B\iff\forall x\,(x\in A\leftrightarrow x\in B)$: prove mutual inclusion $A\subseteq B$ and $B\subseteq A$.

1. Prove $\{1,2,3\}=\{3,2,1\}$. - Same elements, so mutual inclusion holds. **Answer:** Equal.
2. Show $A\cap B=A$ iff $A\subseteq B$. - If $A\cap B=A$, every element of A is in B; conversely if $A\subseteq B$ then $A\cap B=A$. **Answer:** $A\cap B=A\iff A\subseteq B$.

**Power set.** $\mathcal P(A)=\{S:S\subseteq A\}$ is the set of all subsets (potensmængden); for finite $A$, $|\mathcal P(A)|=2^{|A|}$.

1. List $\mathcal P(\{1,2\})$. - $\{\varnothing,\{1\},\{2\},\{1,2\}\}$. **Answer:** $\{\varnothing,\{1\},\{2\},\{1,2\}\}$.
2. How many subsets does $\{1,2,3,4\}$ have? - $2^4=16$. **Answer:** 16 — exam trap: do not answer $2^4-1$ unless the empty set is excluded.

**Cardinality.** $|A|$ is the number of elements of a finite set $A$.

1. $|\{1,2,2,3\}|$? - Distinct elements are 1,2,3. **Answer:** 3.
2. $|\mathcal P(\varnothing)|$? - $\mathcal P(\varnothing)=\{\varnothing\}$, so size 1. **Answer:** 1 — exam trap: not 0.

**Cartesian product.** $A\times B=\{(a,b):a\in A,\ b\in B\}$ contains ordered pairs; $(a,b)=(c,d)\iff a=c\land b=d$, and $|A\times B|=|A|\,|B|$.

1. $|\{1,2\}\times\{a,b,c\}|$? - $2\cdot3=6$. **Answer:** 6.
2. List $\{1,2\}\times\{a,b\}$. - $\{(1,a),(1,b),(2,a),(2,b)\}$. **Answer:** $\{(1,a),(1,b),(2,a),(2,b)\}$.

### Set operations

**Union.** $A\cup B=\{x:x\in A\lor x\in B\}$: elements in at least one of the sets (foreningen).

1. $\{1,2,3\}\cup\{2,3,4\}$? - $\{1,2,3,4\}$. **Answer:** $\{1,2,3,4\}$.
2. $A\cup\varnothing$? - Nothing is added. **Answer:** $A$.

**Intersection.** $A\cap B=\{x:x\in A\land x\in B\}$: elements in both sets (snitmængden).

1. $\{1,2,3\}\cap\{2,3,4\}$? - $\{2,3\}$. **Answer:** $\{2,3\}$.
2. $A\cap\varnothing$? - No element can be in the empty set. **Answer:** $\varnothing$.

**Set difference.** $A\setminus B=\{x:x\in A\land x\notin B\}$: elements in $A$ but not in $B$.

1. $\{1,2,3,4\}\setminus\{2,4\}$? - $\{1,3\}$. **Answer:** $\{1,3\}$.
2. $\varnothing\setminus A$? - No elements to remove. **Answer:** $\varnothing$ — exam trap: students sometimes answer $A$.

**Symmetric difference.** $A\triangle B=(A\setminus B)\cup(B\setminus A)=\{x:(x\in A)\oplus(x\in B)\}$: elements in exactly one of the sets.

1. $\{1,2,3\}\triangle\{2,3,4\}$? - $\{1,4\}$. **Answer:** $\{1,4\}$.
2. $A\triangle A$? - No element is in exactly one of two identical sets. **Answer:** $\varnothing$.

**Complement.** $\overline A=U\setminus A$ relative to a stated universal set $U$ (komplementet).

1. With $U=\{0,\ldots,9\}$ and $A=\{0,2,4,6,8\}$, $\overline A$? - $\{1,3,5,7,9\}$. **Answer:** $\{1,3,5,7,9\}$.
2. $\overline{\overline A}$? - Complement twice returns $A$. **Answer:** $A$ — exam trap: always relative to the same $U$.

### Algebraic identities

**Commutativity.** $A\cup B=B\cup A$ and $A\cap B=B\cap A$: order of the operands does not matter.

1. Is $A\setminus B=B\setminus A$ in general? - No: $\{1,2\}\setminus\{2,3\}=\{1\}$ but $\{2,3\}\setminus\{1,2\}=\{3\}$. **Answer:** No — difference is not commutative — exam trap.
2. Is $A\cup B=B\cup A$ always? - Yes by commutativity. **Answer:** Yes.

**Associativity.** $(A\cup B)\cup C=A\cup(B\cup C)$ and $(A\cap B)\cap C=A\cap(B\cap C)$: parentheses may be dropped for chains of unions or of intersections.

1. Is $(A\cup B)\cap C=A\cup(B\cap C)$ generally? - No; union and intersection do not associate across each other. **Answer:** No — exam trap: don't mix $\cup$ and $\cap$ without parentheses.
2. Show $(A\cap B)\cap C=A\cap(B\cap C)$. - Both equal $\{x:x\in A\land x\in B\land x\in C\}$. **Answer:** Equal.

**Distributivity.** $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ and $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$: one operation distributes over the other.

1. Expand $A\cap(B\cup C)$. - $(A\cap B)\cup(A\cap C)$. **Answer:** $(A\cap B)\cup(A\cap C)$.
2. Simplify $A\cup(A\cap B)$. - Absorption (derived from distributivity): $=A$. **Answer:** $A$ — exam trap: do not "distribute" to get $(A\cup A)\cap(A\cup B)$ and stop there without absorbing.

**Idempotence.** $A\cup A=A$ and $A\cap A=A$.

1. Simplify $(A\cup B)\cap(A\cup B)$. - Idempotence applied to $A\cup B$: result is $A\cup B$. **Answer:** $A\cup B$.
2. $A\cup A\cup A$? - $A$. **Answer:** $A$.

**Absorption.** $A\cup(A\cap B)=A$ and $A\cap(A\cup B)=A$.

1. Simplify $A\cap(A\cup B)$. - Absorption: $=A$. **Answer:** $A$.
2. Simplify $(A\cup B)\cap A$. - Commutativity then absorption: $=A$. **Answer:** $A$.

**De Morgan's laws for sets.** $\overline{A\cup B}=\overline A\cap\overline B$ and $\overline{A\cap B}=\overline A\cup\overline B$: negation changes $\cup$ to $\cap$ and vice versa.

1. With $U=\{0,\ldots,9\}$, $A=\{0,2\}$, $B=\{2,4\}$: compute $\overline{A\cap B}$. - $A\cap B=\{2\}$, complement is $\{0,1,3,4,5,6,7,8,9\}$. **Answer:** $\{0,1,3,4,5,6,7,8,9\}$.
2. Check the same via $\overline A\cup\overline B$. - $\overline A\cup\overline B=\{1,3,4,5,6,7,8,9\}\cup\{0,1,3,5,6,7,8,9\}=\{0,1,3,4,5,6,7,8,9\}$. **Answer:** Same — De Morgan verified.

**Complement laws.** $A\cup\overline A=U$, $A\cap\overline A=\varnothing$, $\overline U=\varnothing$, $\overline{\varnothing}=U$.

1. $A\cup\overline A$? - Every element of $U$ is in $A$ or its complement. **Answer:** $U$.
2. $A\cap\overline A$? - No element is both in $A$ and outside it. **Answer:** $\varnothing$.

### Families of sets and partitions

**Family of sets.** A family $\{A_i\}_{i\in I}$ is a set of sets indexed by $I$; $\bigcup_{i\in I}A_i=\{x:\exists i\in I\,(x\in A_i)\}$ and $\bigcap_{i\in I}A_i=\{x:\forall i\in I\,(x\in A_i)\}$.

1. $\bigcup_{i=1}^{3}\{i,i+1\}$ for $A_1=\{1,2\},A_2=\{2,3\},A_3=\{3,4\}$? - $\{1,2,3,4\}$. **Answer:** $\{1,2,3,4\}$.
2. $\bigcap_{i=1}^{3}\{i,i+1\}$ with the same sets? - No common element to all three. **Answer:** $\varnothing$.

**Pairwise disjoint.** Sets $A_1,\ldots,A_n$ are pairwise disjoint if $A_i\cap A_j=\varnothing$ for all $i\ne j$.

1. Are $\{1,2\},\{2,3\},\{3,4\}$ pairwise disjoint? - No: $\{1,2\}\cap\{2,3\}=\{2\}$. **Answer:** No — exam trap: disjointness is pairwise, not just "empty total intersection."
2. Are $\{1,2\},\{3,4\},\{5,6\}$ pairwise disjoint? - Yes. **Answer:** Yes.

**Partition.** A partition of $A$ is a collection of nonempty, pairwise disjoint sets whose union is $A$; equivalence classes of an equivalence relation form a partition (see relations).

1. Is $\{\{1,2\},\{3\},\{4,5\}\}$ a partition of $\{1,2,3,4,5\}$? - Yes: nonempty, pairwise disjoint, union is the whole set. **Answer:** Yes.
2. Is $\{\{1,2\},\{2,3\},\{4,5\}\}$ a partition of $\{1,\ldots,5\}$? - No: not pairwise disjoint ($\{1,2\}\cap\{2,3\}=\{2\}$) and not a cover issue... it covers but overlaps. **Answer:** No — exam trap: both conditions must hold.

### Counting elements of sets

**Two-set counting.** $|A\cup B|=|A|+|B|-|A\cap B|$: add the sizes and subtract the overlap, counted twice.

1. $|A|=10,|B|=7,|A\cap B|=3$: $|A\cup B|$? - $10+7-3=14$. **Answer:** 14 — exam trap: forgetting the overlap gives 17.
2. $|A|=5,|B|=5,A\cap B=\varnothing$: $|A\cup B|$? - $5+5=10$. **Answer:** 10.

**Difference counting.** $|A\setminus B|=|A|-|A\cap B|$.

1. $|A|=12,|A\cap B|=4$: $|A\setminus B|$? - $12-4=8$. **Answer:** 8.
2. $|A\setminus B|$ when $A\subseteq B$? - $A\cap B=A$, so $|A|-|A|=0$. **Answer:** 0.

**Three-set counting.** $|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|$: add singles, subtract pairs, add the triple (see inclusion-exclusion).

1. $|A|=|B|=|C|=10$, all pairwise intersections 4, triple 2: union? - $30-12+2=20$. **Answer:** 20 — exam trap: sign of the triple term is plus.
2. Same but omitting the triple term: $30-12=18$ — wrong; correct is 20. **Answer:** 20.

**Complement counting.** $|\overline A|=|U|-|A|$.

1. $|U|=50,|A|=18$: $|\overline A|$? - $50-18=32$. **Answer:** 32.
2. Count numbers in $\{1,\ldots,100\}$ not divisible by 5. - $100-\lfloor100/5\rfloor=100-20=80$. **Answer:** 80.

### Proving set equality by mutual inclusion

To prove $A=B$, show mutual inclusion: $A\subseteq B$ via $x\in A\Rightarrow x\in B$ and $B\subseteq A$ via $x\in B\Rightarrow x\in A$.

1. Show $A\cup\varnothing=A$. - $\varnothing$ adds nothing so $A\cup\varnothing\subseteq A$; every element of $A$ is in the union so $A\subseteq A\cup\varnothing$. **Answer:** $A\cup\varnothing=A$.
2. Show $A\cap U=A$ for a universal set $U$. - Every element of $A$ lies in $U$, so $A\cap U=A$; also $A\cap U\subseteq A$. **Answer:** $A\cap U=A$.

### Absorption law

$A\cup(A\cap B)=A$ and $A\cap(A\cup B)=A$: the larger expression absorbs the smaller one.

1. Simplify $(A\cup B)\cap A$. - Commutativity gives $A\cap(A\cup B)$, then absorption gives $A$. **Answer:** $A$.
2. Simplify $A\cup(A\cap B)$. - Directly absorption: the result is $A$. **Answer:** $A$.

### Double complement

$\overline{\overline A}=A$ relative to the same universal set $U$: complementing twice restores the original set.

1. $\overline{\overline{\{1,2\}}}$ with $U=\{1,2,3\}$? - First complement is $\{3\}$, complementing again gives $\{1,2\}$. **Answer:** $\{1,2\}$ — exam trap: always relative to the same $U$.
2. $\overline{\overline U}$? - $\overline U=\varnothing$ and $\overline{\varnothing}=U$. **Answer:** $U$.

### Counting by complement

$|\overline A|=|U|-|A|$: count what lies outside $A$ by subtracting from the universe.

1. $|U|=40,\ |A|=15$: $|\overline A|$? - $40-15=25$. **Answer:** 25.
2. Numbers in $\{1,\dots,60\}$ not divisible by 6? - $60-\lfloor60/6\rfloor=60-10=50$. **Answer:** 50.

### Set difference as intersection with complement

$A\setminus B=A\cap\overline B$: rewrite a difference so De Morgan and distributivity apply.

1. Rewrite $A\setminus(B\cup C)$. - $A\cap\overline{B\cup C}=A\cap(\overline B\cap\overline C)$ by De Morgan. **Answer:** $A\cap\overline B\cap\overline C$.
2. $(A\setminus B)\cap C$? - $(A\cap\overline B)\cap C=A\cap C\cap\overline B$. **Answer:** $A\cap C\cap\overline B$.

## Formulas

| Formula | When to use |
|---|---|
| $A\cup B=\{x:x\in A\text{ or }x\in B\}$ | Express or compute the union (foreningen). |
| $A\cap B=\{x:x\in A\text{ and }x\in B\}$ | Express or compute the intersection (snitmængden). |
| $A\setminus B=\{x:x\in A\text{ and }x\notin B\}$ | Express “elements of $A$ not in $B$.” |
| $\overline A=U\setminus A$ | Express the complement (komplementet) relative to $U$. |
| $A\subseteq B\iff\forall x\,(x\in A\Rightarrow x\in B)$ | Prove a subset relation or translate it to logic. |
| $A=B\iff\forall x\,(x\in A\leftrightarrow x\in B)$ | Prove equality of sets by mutual inclusion. |
| $\overline{A\cap B}=\overline A\cup\overline B$ | Negate an intersection (De Morgan’s law). |
| $\overline{A\cup B}=\overline A\cap\overline B$ | Negate a union (De Morgan’s law). |
| $A\cup(B\cup C)=(A\cup B)\cup C$ | Remove parentheses without changing the set. |
| $A\cap(B\cap C)=(A\cap B)\cap C$ | Remove parentheses without changing the set. |
| $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ | Distribute intersection over union. |
| $A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$ | Distribute union over intersection. |
| $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Count a two-set union without double-counting the overlap. |
| $\lvert A\setminus B\rvert=\lvert A\rvert-\lvert A\cap B\rvert$ | Count the part of $A$ outside $B$. |
| $\lvert\mathcal P(A)\rvert=2^{\lvert A\rvert}$ | Count all subsets (potensmængden) of a finite set. |
| $\lvert A\times B\rvert=\lvert A\rvert\lvert B\rvert$ | Count ordered pairs in a Cartesian product. |

## Worked example

**Problem.** Let

$$
U=\{0,1,2,\ldots,9\},\qquad
A=\{0,2,4,6,8\},
$$

$$
B=\{1,2,3,4,5\},\qquad
C=\{3,4,5,6,7\}.
$$

Simplify $A\cap\overline{(B\setminus C)}$. The options are

1. $\{0,4,6,8\}$
2. $\{2\}$
3. $\{0,8\}$
4. $\{0,3,4,5,6,7,8\}$

**Solution.**

1. Compute the inner difference:
   $$
   B\setminus C=\{1,2\}.
   $$
2. Take its complement **inside $U$**:
   $$
   \overline{B\setminus C}
   =U\setminus\{1,2\}
   =\{0,3,4,5,6,7,8,9\}.
   $$
3. Intersect with $A$:
   $$
   A\cap\overline{B\setminus C}
   =\{0,2,4,6,8\}\cap\{0,3,4,5,6,7,8,9\}
   =\{0,4,6,8\}.
   $$

Fast elimination:

- Option 2 results from failing to take the complement; it is $A\cap(B\setminus C)$.
- Option 3 comes from using $\overline B\cap\overline C$ instead of the correct $\overline B\cup C$ for $\overline{B\setminus C}$.
- Option 4 contains $3,5,6,7$, which are not in $A$; intersecting with $A$ is mandatory. It also omits $9$ from the complement.

Therefore the correct choice is **option 1**.

**Equivalent simplification.** Using De Morgan and distributivity,

$$
A\cap\overline{(B\setminus C)}
=A\cap(\overline B\cup C)
=(A\cap\overline B)\cup(A\cap C)
=\{0,8\}\cup\{4,6,8\}
=\{0,4,6,8\}.
$$

This second form is useful when the answer choices use set operations instead of listing elements.

## Calculator

```python
from discrete_tools import evaluate_set_expression

U = set(range(10))
sets = {
    "A": {0, 2, 4, 6, 8},
    "B": {1, 2, 3, 4, 5},
    "C": {3, 4, 5, 6, 7},
}

result = evaluate_set_expression("A inter ~(B without C)", sets, U)
print(result)  # {0, 4, 6, 8}
```

## Common exam traps

- Confusing $\varnothing$ with $\{\varnothing\}$. The first has size $0$; the second has size $1$.
- Treating sets as ordered lists. $\{1,2\}$ and $\{2,1\}$ are the same set.
- Taking a complement relative to an unspecified universe. Always use the $U$ given in the question.
- Reading $A-B$ as “all elements not in both sets.” It means $A\setminus B$: elements in $A$ but not in $B$.
- Forgetting parentheses when mixing operations. Rewrite complements and differences explicitly, then combine intersections and unions; always follow the parentheses in the question.
- Applying De Morgan without changing both the connective and the quantifiers, if any.
- Adding set sizes and forgetting the overlap in $|A\cup B|$.
- Counting the Cartesian product as $|A|+|B|$. The factors in a Cartesian product are ordered.
- Saying a finite set has $2^{|A|-1}$ subsets. The number of subsets is $2^{|A|}$; $2^{n-1}$ counts subsets of a specified parity when $n\ge1$.
- $\varnothing\subseteq A$ is true for every set $A$ by vacuous truth — do not answer "no" just because the empty set has no elements.
- $\{\varnothing\}\ne\varnothing$: the former has one element (the empty set itself), the latter has none.
- A complement $\overline A$ is only defined relative to a stated universal set $U$; always use the $U$ given in the question.
- $A\setminus B\ne B\setminus A$ in general: set difference is not commutative.
- A set with $n$ elements has $2^n$ subsets including $\varnothing$, not $2^n-1$.

## Quick self-check

1. Is $\{1,2,2,3\}=\{3,2,1\}$? - Repetition and order do not matter. **Answer:** Yes, both are $\{1,2,3\}$.
2. List $\mathcal P(\{a,b\})$. - All subsets: $\varnothing,\{a\},\{b\},\{a,b\}$. **Answer:** $\{\varnothing,\{a\},\{b\},\{a,b\}\}$.
3. $|\{1,2,3\}\times\{x,y\}|$? - $3\cdot2=6$. **Answer:** 6.
4. Is $\varnothing\subseteq\varnothing$? - The condition is vacuously true. **Answer:** Yes.
5. Is $\{\varnothing\}=\varnothing$? - No: their sizes are $1$ and $0$. **Answer:** No.

## Worked examples

**Example 1 — De Morgan MCQ.** With $U=\{0,\ldots,9\}$, $A=\{0,2,4\}$, $B=\{2,4,6,8\}$: which set equals $\overline{A\cup B}$?

**Statement.** Compute $\overline{A\cup B}$ and match the options: $\{1,3,5,7,9\}$, $\{0,2,4,6,8\}$, $\{1,3,5,7\}$, $\{0,1,3,5,7,9\}$.

**Method.** Use De Morgan: $\overline{A\cup B}=\overline A\cap\overline B$, computing each complement relative to $U$.

**Steps.**

1. $A\cup B=\{0,2,4,6,8\}$.
2. Complement in $U$: $\{1,3,5,7,9\}$.
3. Check via De Morgan: $\overline A=\{1,3,5,6,7,8,9\}$, $\overline B=\{0,1,3,5,7,9\}$, intersection is $\{1,3,5,7,9\}$.

**Answer.** $\{1,3,5,7,9\}$ — the first option. Exam trap: $\{1,3,5,7\}$ forgets 9, which lies outside both sets but inside $U$.

**Example 2 — counting a union.** In a class, 18 students take mathematics, 12 take physics, and 7 take both. How many take mathematics or physics?

**Statement.** Find $|M\cup P|$ given $|M|=18,|P|=7? no: |P|=12,|M\cap P|=7$.

**Method.** Two-set counting: $|M\cup P|=|M|+|P|-|M\cap P|$.

**Steps.**

1. $|M\cup P|=18+12-7=23$.
2. Sanity check: only mathematics $=18-7=11$, only physics $=12-7=5$, both $=7$; total $11+5+7=23$.

**Answer.** 23 students — exam trap: $18+12=30$ double-counts the 7 who take both.

**Example 3 — subsets with a condition.** How many subsets of $\{1,2,3,4,5\}$ contain the element 1?

**Statement.** Count subsets containing 1.

**Method.** Fix element 1 as included; the remaining 4 elements are free: $2^4$ subsets. Equivalently, subsets of $\{1,\ldots,5\}$ containing 1 biject with subsets of $\{2,3,4,5\}$.

**Steps.**

1. Remaining elements: $\{2,3,4,5\}$, four of them.
2. Count: $2^4=16$.

**Answer.** 16 — exam trap: $2^5=32$ counts all subsets, not only those containing 1.

**Example 4 — Cartesian product count.** A menu has 4 starters and 6 main courses. How many two-course combinations (starter, main) are possible?

**Statement.** Count $S\times M$ with $|S|=4,|M|=6$.

**Method.** Cartesian product rule: $|S\times M|=|S|\,|M|$.

**Steps.**

1. $4\cdot6=24$.

**Answer.** 24 combinations — exam trap: order matters here ((starter,main) vs (main,starter) are different pairs), so we do not divide by 2.

**Example 5 — power size and parity.** How many subsets of $\{1,2,3\}$ have even size?

**Statement.** Count subsets of even cardinality.

**Method.** The subset sizes are $\binom30=1,\binom31=3,\binom32=3,\binom33=1$; even sizes: 0 and 2: $1+3=4$. Equivalently, exactly half of the $2^3=8$ subsets have even size (for $n\ge1$).

**Answer.** 4 — exam trap: $\varnothing$ has size 0, which is even, so it is included.

## Related

- Cheatsheet: `../cheatsheets/sets.md`
- Exams: `../exams/e20.md`, `../exams/e24.md`, `../exams/e21.md`, `../exams/e25.md`, `../exams/e23.md`
- Guides: `../guides/partitions-in-combinatorics.md`, `../guides/odd-even-subsets.md`
