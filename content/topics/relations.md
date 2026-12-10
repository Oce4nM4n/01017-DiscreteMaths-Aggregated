# Relations (Relationer)

## Key facts

- A relation (en relation) on $A$ is a subset $R\subseteq A\times A$; it need not contain every ordered pair.
- Reflexive (refleksiv): $(x,x)\in R$ for every $x\in A$.
- Irreflexive (irrefleksiv): $(x,x)\notin R$ for every $x\in A$.
- Symmetric (symmetrisk): $(x,y)\in R\Rightarrow(y,x)\in R$.
- Antisymmetric (antisymmetrisk): $(x,y)\in R$ and $(y,x)\in R$ imply $x=y$.
- Transitive (transitiv): $(x,y)\in R$ and $(y,z)\in R$ imply $(x,z)\in R$.
- Symmetric and antisymmetric are different properties. A relation can be antisymmetric without being symmetric.
- An equivalence relation (en ækvivalentrelation) is reflexive, symmetric, and transitive.
- An equivalence relation partitions $A$ into disjoint equivalence classes (ækvivalentklasser).
- A partial order (en delvis ordning) is reflexive, antisymmetric, and transitive; a total order (en total ordning) additionally compares every pair.
- A Hasse diagram (Hasse-diagram) draws only the covering relations: omit loops and edges implied by transitivity.
- Composition of relations: $S\circ R=\{(x,z):\exists y,\ xRy\land ySz\}$; apply $R$ first.
- A relation $R$ is a function iff every $x\in A$ is related to exactly one $y\in A$.

## Formulae & identities

### Relation definition

### Relation on $A$. Any subset $R\subseteq A\times A$; there are $2^{|A|^2}$ relations on an $|A|$-element set since each ordered pair is independently in or out.

1. Relations on $\{1,2\}$? - $2^{4}=16$ ordered pairs subsets. **Answer:** 16 — exam trap: count pairs ($|A|^2=4$), not elements.
2. Is $\varnothing$ a relation on $A$? - Yes: $\varnothing\subseteq A\times A$ (the empty relation). **Answer:** Yes — exam trap: the empty relation is irreflexive, symmetric, antisymmetric, transitive, but not reflexive (unless $A=\varnothing$).

### Reflexive and irreflexive

### Reflexive. $\forall x\in A:\ (x,x)\in R$; all diagonal pairs $(x,x)$ must be present.

1. $R=\{(1,1),(2,2)\}$ on $\{1,2\}$ reflexive? - Yes: both diagonal pairs present. **Answer:** Yes.
2. Same $R$ on $\{1,2,3\}$ reflexive? - No: $(3,3)$ missing. **Answer:** No — exam trap: reflexivity is relative to the chosen set $A$.

### Irreflexive. $\forall x\in A:\ (x,x)\notin R$; no diagonal pairs.

1. $R=\{(1,2),(2,3)\}$ on $\{1,2,3\}$ irreflexive? - No diagonal pairs. **Answer:** Yes.
2. Can a relation be both reflexive and irreflexive? - Only on $A=\varnothing$; otherwise impossible. **Answer:** Only on the empty set — exam trap: on a nonempty set they are opposites.

### Symmetric and antisymmetric

### Symmetric. $(x,y)\in R\Rightarrow(y,x)\in R$ for all $x,y$: the matrix of $R$ is symmetric across the diagonal.

1. $R=\{(1,2),(2,1)\}$ on $\{1,2\}$ symmetric? - Yes: both directions present. **Answer:** Yes.
2. $R=\{(1,2)\}$ symmetric? - No: $(2,1)$ missing. **Answer:** No — exam trap: one directed pair without its reverse breaks symmetry.

### Antisymmetric. $(x,y)\in R\land(y,x)\in R\Rightarrow x=y$: no two-way street between distinct elements; diagonal pairs are allowed.

1. $R=\{(1,1),(1,2)\}$ antisymmetric? - Yes: the only pair with both directions would need $(2,1)$, absent. **Answer:** Yes — exam trap: diagonal pairs never violate antisymmetry since $x=y$.
2. $R=\{(1,2),(2,1)\}$ on $\{1,2\}$ antisymmetric? - No: both directions with $1\ne2$. **Answer:** No — exam trap: a relation can be neither symmetric nor antisymmetric (e.g. $\{(1,2),(2,3),(3,1)\}$), or both (only subsets of the diagonal).

### Symmetric ≠ antisymmetric. They are independent properties; neither implies the other.

1. Divisibility $a\mid b$ on $\mathbb Z_{>0}$ antisymmetric? - If $a\mid b$ and $b\mid a$ then $a=b$ (positive integers). **Answer:** Yes — exam trap: not symmetric since $2\mid4$ but $4\nmid2$.
2. Equality $=$ both symmetric and antisymmetric? - Yes: $x=y\Rightarrow y=x$, and $x=y\land y=x\Rightarrow x=y$ trivially. **Answer:** Yes — exam trap: equality is the standard example of both.

### Transitive

### Transitive. $(x,y)\in R\land(y,z)\in R\Rightarrow(x,z)\in R$: check only composable pairs where the second element of one pair equals the first of the other.

1. $R=\{(1,2),(2,3),(1,3)\}$ transitive? - The only composable chain $1R2,\ 2R3$ requires $1R3$, present. **Answer:** Yes — exam trap: test composable pairs, not all pairs.
2. $R=\{(1,2),(2,3)\}$ transitive? - No: $1R2,\ 2R3$ but $1R3$ missing. **Answer:** No — exam trap: one missing consequence breaks transitivity.

### Transitive closure. The smallest transitive relation containing $R$: add all forced consequences $(x,z)$ for chains $xRy_1R\cdots Rz$.

1. Transitive closure of $\{(1,2),(2,3)\}$? - Add $(1,3)$: $\{(1,2),(2,3),(1,3)\}$. **Answer:** $\{(1,2),(2,3),(1,3)\}$ — exam trap: closure adds pairs, never removes them.
2. Transitive closure of $\{(1,2),(2,1)\}$? - Add $(1,1),(2,2)$ (from $1R2R1$ and $2R1R2$). **Answer:** $\{(1,2),(2,1),(1,1),(2,2)\}$ — exam trap: two-cycles force diagonal pairs.

### Equivalence relations

### Equivalence relation. Reflexive + symmetric + transitive. Equivalence classes $[a]_R=\{x\in A:(a,x)\in R\}$ form a partition of $A$: pairwise disjoint, covering $A$.

1. Congruence modulo $3$ on $\mathbb Z$ is an equivalence relation? - Reflexive ($a-a=0$ divisible by 3), symmetric ($a-b$ divisible by 3 iff $b-a$ is), transitive ($a-b,b-c$ divisible by 3 ⇒ $a-c$ divisible by 3). **Answer:** Yes — exam trap: the classes are $[0],[1],[2]\pmod3$.
2. Classes of congruence mod 3 partition $\mathbb Z$? - Yes: every integer is in exactly one class. **Answer:** Yes — exam trap: equivalence classes never overlap and cover everything.

### Equivalence class. $[a]_R=\{x\in A:aRx\}$; $aRb \iff [a]_R=[b]_R$.

1. $[1]$ for congruence mod 3? - $\{\dots,-2,1,4,7,\dots\}=\{x:x\equiv1\pmod3\}$. **Answer:** $\{x\in\mathbb Z:x\equiv1\pmod3\}$.
2. $[1]_R=[2]_R$ iff $1R2$? - Yes: elements are in the same class exactly when related. **Answer:** Yes — exam trap: different classes are disjoint.

### Partial and total orders

### Partial order. Reflexive + antisymmetric + transitive. Also called a poset $(A,\preceq)$.

1. $\subseteq$ on $\mathcal P(\{1,2\})$ a partial order? - Reflexive ($A\subseteq A$), antisymmetric ($A\subseteq B\land B\subseteq A\Rightarrow A=B$), transitive. **Answer:** Yes — exam trap: standard example.
2. $\le$ on $\mathbb R$ a partial order? - Yes; in fact a total order. **Answer:** Yes — every total order is a partial order.

### Total order. Partial order where every pair is comparable: $\forall x\ne y,\ xRy\lor yRx$.

1. $\le$ on $\mathbb R$ total? - Yes: any two reals are comparable. **Answer:** Yes.
3. Divisibility on $\{1,2,3\}$ total? - No: $2$ and $3$ are incomparable ($2\nmid3,\ 3\nmid2$). **Answer:** No — exam trap: partial orders need not compare every pair.

### Hasse diagram / cover relations. Draw $x\prec y$ only when $xRy$, $x\ne y$, and there is no $z$ with $xRz\land zRy$ (no element strictly between). Omit loops and transitively implied edges.

1. Hasse diagram of $(\{1,2,3\},\le)$? - Chain $1\prec2\prec3$; the edge $1\prec3$ is omitted (implied by transitivity). **Answer:** Two edges — exam trap: do not draw all comparable pairs; only covers.
2. Hasse diagram of divisibility on $\{1,2,3,6\}$? - $1\prec2,\ 1\prec3,\ 2\prec6,\ 3\prec6$; $1\prec6$ omitted (implied via 2 or 3). **Answer:** Four edges forming a diamond — exam trap: $1\mid6$ directly but $1\not\prec6$ in the cover sense because intermediates exist.

### Composition and closure

### Composition. $S\circ R=\{(x,z):\exists y,\ xRy\land ySz\}$: apply $R$ first, then $S$; this matches function composition order $(S\circ R)(x)=S(R(x))$ when they are functions.

1. $R=\{(1,2)\},\ S=\{(2,3)\}$: $S\circ R$? - $(1,3)$ via $y=2$. **Answer:** $\{(1,3)\}$ — exam trap: $R\circ S$ would be empty here; order matters.
3. $R\circ R$ of $\{(1,2),(2,3)\}$? - $(1,3)$ only. **Answer:** $\{(1,3)\}$.

### Function test. $R\subseteq A\times B$ is a function iff $\forall x\in A\ \exists!y\in B:\ xRy$ (each row of the relation matrix has exactly one entry).

1. $R=\{(1,a),(2,b),(2,c)\}$ a function? - No: $2$ related to both $b,c$. **Answer:** No — exam trap: exactly one output per input.
2. $R=\{(1,a),(2,b)\}$ on $A=\{1,2\}$? - Yes. **Answer:** Yes.


### More relation properties
**Number of reflexive relations on $A$.** $2^{|A|^2-|A|}$: the $|A|$ diagonal pairs are forced present, the off-diagonal pairs are free.

1. Reflexive relations on $\{1,2\}$? - $2^{4-2}=2^2=4$. **Answer:** 4.
2. Reflexive relations on $\varnothing$? - $2^0=1$ (the empty relation). **Answer:** 1.

### Number of symmetric relations on $A$. $2^{\binom{|A|}{2}+|A|}=2^{|A|(|A|+1)/2}$: diagonal pairs free, each off-diagonal pair $\{x,y\}$ chosen together with its reverse.

1. Symmetric relations on $\{1,2\}$? - $2^{3}=8$ (diagonal 2 free + one off-diagonal pair). **Answer:** 8.
2. Symmetric relations on $\{1,2,3\}$? - $2^{6}=64$. **Answer:** 64.

### Number of antisymmetric relations on $A$. $3^{\binom{|A|}{2}}\cdot 2^{|A|}$: each off-diagonal pair $\{x,y\}$ has 3 choices (neither, $(x,y)$, or $(y,x)$), diagonal pairs free.

1. Antisymmetric relations on $\{1,2\}$? - $3^1\cdot2^2=12$. **Answer:** 12.
2. Antisymmetric and reflexive on $\{1,2\}$? - Diagonal forced present; off-diagonal 3 choices: 3. **Answer:** 3.

### Equivalence relations on $A$ counted by Bell numbers. The number of equivalence relations on an $n$-element set is the Bell number $B_n$ (counts partitions).

1. Equivalence relations on a 3-element set? - $B_3=5$. **Answer:** 5 — exam trap: equals the number of partitions.
2. Equivalence relations on a 2-element set? - $B_2=2$. **Answer:** 2.

### Transitive relations are not easily counted. No simple closed formula; checking transitivity requires examining composable pairs.

1. Is transitivity decidable by checking composable pairs only? - Yes: only pairs $(x,y),(y,z)$ matter. **Answer:** Yes.
2. Does symmetry plus transitivity imply reflexivity? - No: the empty relation is symmetric and transitive but not reflexive on a nonempty set. **Answer:** No — exam trap.

### Composition is associative. $(T\circ S)\circ R=T\circ(S\circ R)$ for relations.

1. Composition order: apply the rightmost relation first. **Answer:** Rightmost first.
2. Is relation composition commutative? - No: $S\circ R\ne R\circ S$ generally. **Answer:** No — exam trap.

### Partial orders on a fixed set. Counted by complicated formulas; small cases enumerated. The subset order $\subseteq$ on $\mathcal P(A)$ is a partial order.

1. $\subseteq$ on $\mathcal P(\{1,2\})$: how many comparable pairs? - List: $(\varnothing,\varnothing),(\varnothing,\{1\}),\ldots$ total $|\{(X,Y):X\subseteq Y\}|=3^2=9$ (each element: in neither, in Y only, in both). **Answer:** 9.
2. Comparable pairs $=3^{|A|}$ for the subset order. **Answer:** $3^{|A|}$.

### Equivalence classes form a partition. Already in main section; distinct entry: the classes are pairwise disjoint and their union is $A$.

1. Two distinct equivalence classes are disjoint. **Answer:** True.
2. Every element belongs to exactly one equivalence class. **Answer:** True.

### Functions as relations. A relation $R\subseteq A\times B$ is a function iff every row has exactly one entry.

1. Already in main section; distinct entry: matrix view. **Answer:** Each row exactly one entry.
2. Not every relation is a function. **Answer:** Correct.


### Reflexive, symmetric, transitive counts (small cases). On an $n$-element set: reflexive relations $2^{n^2-n}$ (diagonal forced), symmetric $2^{n(n+1)/2}$, equivalence relations $=B_n$ (Bell number, counts partitions).

1. Reflexive relations on $\{1,2\}$? - $2^{4-2}=4$. **Answer:** 4.
2. Equivalence relations on a 3-element set? - $B_3=5$ (equals number of partitions). **Answer:** 5 — exam trap: equals Bell number.

### Composition applies rightmost first

$S\circ R=\{(x,z):\exists y,\ xRy\land ySz\}$: apply $R$ first, then $S$; this matches function composition order.

1. $R=\{(1,2)\},\ S=\{(2,3)\}$: $S\circ R$? - $(1,3)$ via $y=2$. **Answer:** $\{(1,3)\}$ — exam trap: $R\circ S$ is empty here, so order matters.
2. Is relation composition commutative? - No: $S\circ R\ne R\circ S$ generally. **Answer:** No.

### Transitive closure

Add every pair forced by a chain; a closure adds pairs, never removes them.

1. Transitive closure of $\{(1,2),(2,3)\}$? - Add $(1,3)$ because $1R2$ and $2R3$. **Answer:** $\{(1,2),(2,3),(1,3)\}$.
2. Transitive closure of $\{(1,2),(2,1)\}$? - Add $(1,1),(2,2)$ from the two-cycles $1R2R1$ and $2R1R2$. **Answer:** $\{(1,2),(2,1),(1,1),(2,2)\}$ — exam trap: two-cycles force diagonal pairs.

### Hasse diagram cover relations

Draw $x\prec y$ only when $xRy$, $x\ne y$, and no $z$ lies strictly between ($xRz\land zRy$); omit transitively implied edges.

1. Hasse diagram of $(\{1,2,3\},\le)$? - Chain $1\prec2\prec3$; the edge $1\prec3$ is omitted. **Answer:** Two edges — exam trap: draw only covers, not every comparable pair.
2. Hasse diagram of divisibility on $\{1,2,3,6\}$? - $1\prec2,\ 1\prec3,\ 2\prec6,\ 3\prec6$ (a diamond); $1\prec6$ is omitted. **Answer:** Four edges — exam trap: $1\mid6$ directly but $6$ is not a cover of $1$.

### Equivalence classes partition

Distinct equivalence classes are disjoint, every element lies in exactly one class, and the classes cover $A$.

1. Classes of congruence mod 3 on $\{0,\dots,5\}$? - $\{0,3\},\{1,4\},\{2,5\}$. **Answer:** Three disjoint classes covering the set.
2. Can two distinct equivalence classes overlap? - No: they are either equal or disjoint. **Answer:** No — exam trap: classes never partially overlap.

### Function test via the relation matrix

$R\subseteq A\times B$ is a function iff every row has exactly one entry: $\forall x\in A\ \exists!y\in B:\ xRy$.

1. $R=\{(1,a),(2,b),(2,c)\}$ a function? - No: input 2 has two outputs. **Answer:** No — exam trap: exactly one output per input.
2. $R=\{(1,a),(2,b)\}$ on $A=\{1,2\}$? - Yes: every row has exactly one entry. **Answer:** Yes.

### Composition of relations is associative but not commutative. $(R\circ S)\circ Q=R\circ(S\circ Q)$; apply the rightmost relation first; generally $R\circ S\ne S\circ R$.

1. Composition order: which relation applies first in $R\circ S$? - $S$ (rightmost) applies first. **Answer:** $S$ first — exam trap: rightmost first.
2. Is relation composition commutative? - No: $R\circ S\ne S\circ R$ generally. **Answer:** No.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Relation | Relation | Any subset $R\subseteq A\times A$ of ordered pairs; there are $2^{|A|^2}$ relations on an $|A|$-element set. |
| Reflexive | Refleksiv | $\forall x\in A:\ (x,x)\in R$; all diagonal pairs are present. |
| Irreflexive | Irrefleksiv | $\forall x\in A:\ (x,x)\notin R$; no diagonal pairs are present. |
| Symmetric | Symmetrisk | $(x,y)\in R\Rightarrow(y,x)\in R$; the matrix is symmetric across the diagonal. |
| Antisymmetric | Antisymmetrisk | $(x,y),(y,x)\in R\Rightarrow x=y$; no two-way street between distinct elements. |
| Transitive | Transitiv | $(x,y),(y,z)\in R\Rightarrow(x,z)\in R$; only composable pairs need checking. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Equivalence relation | Reflexive $\land$ symmetric $\land$ transitive; its classes form a partition of $A$. | To recognize relations that split a set into disjoint classes. |
| Class equality | $aRb\iff[a]_R=[b]_R$. | To test whether two elements lie in the same equivalence class. |
| Number of relations | $2^{|A|^2}$ on an $|A|$-element set: each ordered pair is independently in or out. | To count all possible relations on a finite set. |
| Number of reflexive | $2^{|A|^2-|A|}$: the $|A|$ diagonal pairs are forced, the rest free. | To count reflexive relations. |
| Number of symmetric | $2^{|A|(|A|+1)/2}$: diagonal pairs free, each off-diagonal pair chosen with its reverse. | To count symmetric relations. |
| Partial vs total order | Partial: reflexive, antisymmetric, transitive. Total: in addition every pair is comparable. | To classify order relations such as $\le$ or divisibility. |

## Formulas

| Formula | When to use |
|---|---|
| $R\subseteq A\times A$ | A relation on $A$ is any set of ordered pairs. |
| $2^{\lvert A\rvert^2}$ | Number of relations on an $\lvert A\rvert$-element set. |
| $\forall x\in A:\ (x,x)\in R$ | Test reflexivity. |
| $\forall x\in A:\ (x,x)\notin R$ | Test irreflexivity. |
| $(x,y)\in R\Rightarrow(y,x)\in R$ | Test symmetry. |
| $(x,y)\in R\land(y,x)\in R\Rightarrow x=y$ | Test antisymmetry. |
| $(x,y)\in R\land(y,z)\in R\Rightarrow(x,z)\in R$ | Test transitivity. |
| Reflexive $\land$ symmetric $\land$ transitive | Conclude equivalence relation. |
| Reflexive $\land$ antisymmetric $\land$ transitive | Conclude partial order. |
| Partial order $\land\ \forall x\ne y:\ xRy\lor yRx$ | Conclude total order. |
| $[a]_R=\{x\in A:(a,x)\in R\}$ | Equivalence class of $a$. |
| $aRb\iff[a]_R=[b]_R$ | Same class iff related. |
| $S\circ R=\{(x,z):\exists y,\ xRy\land ySz\}$ | Composition: apply $R$ first, then $S$. |
| $x\prec y$ cover: $xRy,\ x\ne y,\ \nexists z(xRz\land zRy)$ | Hasse-diagram edges; drop transitive consequences. |
| $\forall x\ \exists!y:\ xRy$ | Relation is a function (exactly one output per input). |

## Worked example

**Problem.** Let $S=\{1,2,3,4\}$ and

$$
R=\{(1,1),(2,2),(3,3),(4,4),(1,2),(2,3),(1,3),(2,4),(1,4)\}.
$$

Which description is correct?

1. Equivalence relation, but not a partial order.
2. Partial order, but not an equivalence relation.
3. Neither equivalence relation nor partial order.
4. Total order.

**Solution.**

Check the properties in the fastest useful order.

1. **Reflexive:** all four pairs $(x,x)$ are present. So reflexivity holds.
2. **Symmetric:** $(1,2)\in R$, but $(2,1)\notin R$. Symmetry fails, so $R$ cannot be an equivalence relation. This eliminates option 1.
3. **Antisymmetric:** no two different elements occur in both directions, so antisymmetry holds.
4. **Transitive:** the only nontrivial composable chains are
   $$
   1R2,\ 2R3\Rightarrow1R3,
   $$
   $$
   1R2,\ 2R4\Rightarrow1R4,
   $$
   and $(2,3),(3,3)$ only requires $(2,3)$, which is present. Thus transitivity holds.

Therefore $R$ is a **partial order**, but not an equivalence relation: **option 2**.

It is not a total order because $3$ and $4$ are incomparable:

$$
(3,4)\notin R\quad\text{and}\quad(4,3)\notin R.
$$

The Hasse diagram has only the covering relations

$$
1\prec2,\qquad2\prec3,\qquad2\prec4.
$$

The edges $1\prec3$ and $1\prec4$ are omitted because transitivity already implies them.

## Calculator

```python
from discrete_tools import classify_relation

s = {1, 2, 3, 4}
r = {
    (1, 1), (2, 2), (3, 3), (4, 4),
    (1, 2), (2, 3), (1, 3),
    (2, 4), (1, 4),
}

result = classify_relation(s, r)
print(result)
# {'reflexive': True, 'irreflexive': False, 'symmetric': False,
#  'antisymmetric': True, 'transitive': True,
#  'classification': ['Partial order']}
```

## Common exam traps

- Treating antisymmetric as “the relation contains $(y,x)$ whenever it contains $(x,y)$.” That is symmetry; antisymmetry forbids both directions unless $x=y$.
- Claiming every relation is reflexive or irreflexive. A relation may be neither.
- Testing transitivity on every pair rather than only on composable pairs $(x,y)$ and $(y,z)$.
- Missing a transitive consequence and declaring the relation not transitive.
- Concluding “equivalence” from symmetry and transitivity alone; reflexivity is also required.
- Concluding “partial order” from reflexivity and antisymmetry alone; transitivity is also required.
- Calling a partial order total without checking every pair of distinct elements.
- Forgetting that divisibility on positive integers is reflexive, antisymmetric, and transitive, but not symmetric.
- Including every transitive edge in a Hasse diagram. Draw only covering relations.
- Assuming the direction of a Hasse diagram is fixed by convention; check which endpoint is larger in the stated order.
- Confusing an equivalence class with a single representative of that class.
- Thinking equivalence classes may overlap. Equivalence classes are pairwise disjoint and cover the whole set.
- Antisymmetric does not mean "not symmetric": the properties are independent, and a diagonal-only relation is both.
- Symmetry plus transitivity does not imply reflexivity: the empty relation is symmetric and transitive but not reflexive on a nonempty set.
- Reflexivity is relative to the chosen set $A$: $\{(1,1),(2,2)\}$ is reflexive on $\{1,2\}$ but not on $\{1,2,3\}$.
- A partial order need not compare every pair: under divisibility on $\{1,2,3\}$, the elements 2 and 3 are incomparable.
- In a Hasse diagram draw only covering relations, not every transitively implied edge.

## Worked examples

**Example 2 — neither reflexive nor irreflexive.** $R=\{(1,1),(2,3)\}$ on $\{1,2,3\}$. Classify reflexivity.

**Statement.** Decide whether $R$ is reflexive, irreflexive, both, or neither.

**Method.** Check diagonal pairs $(1,1),(2,2),(3,3)$.

**Steps.**

1. $(1,1)\in R$: not irreflexive.
2. $(2,2)\notin R$: not reflexive.
3. Therefore neither — exam trap: reflexivity/irreflexivity are not exhaustive; mixed cases exist.

**Answer.** Neither reflexive nor irreflexive.

**Example 3 — symmetry and antisymmetry together.** $R=\{(1,1),(2,2)\}$ on $\{1,2\}$.

**Statement.** Is $R$ symmetric? Antisymmetric?

**Method.** Both properties quantify over pairs in $R$.

**Steps.**

1. Symmetric: every pair is diagonal, so $(x,y)\in R\Rightarrow x=y\Rightarrow(y,x)=(x,x)\in R$. ✓
2. Antisymmetric: if $(x,y),(y,x)\in R$ then $x=y$ (since both are diagonal). ✓

**Answer.** Both symmetric and antisymmetric — exam trap: a relation can be both; the diagonal-only relations are exactly those.

**Example 4 — equivalence classes.** Congruence modulo 3 on $\{0,1,2,3,4,5\}$. List classes.

**Statement.** List the equivalence classes of $a\sim b\iff a\equiv b\pmod3$.

**Method.** Group elements by remainder mod 3.

**Steps.**

1. Remainder 0: $\{0,3\}$.
2. Remainder 1: $\{1,4\}$.
3. Remainder 2: $\{2,5\}$.
4. These three classes are disjoint and cover $\{0,\dots,5\}$. ✓

**Answer.** $\{0,3\},\{1,4\},\{2,5\}$ — exam trap: each class is a set; do not confuse a class with one of its elements.

**Example 5 — total order check.** Divisibility on $\{1,2,3\}$. Is it a total order?

**Statement.** Check comparability of every pair.

**Method.** List pairs: $1\mid2,\ 1\mid3,\ 1\mid1$ etc.; check $2$ vs $3$.

**Steps.**

1. Reflexive: yes ($n\mid n$).
2. Antisymmetric: yes on positive integers.
3. Transitive: yes.
4. Comparable pairs: $2$ and $3$: $2\nmid3$ and $3\nmid2$ → incomparable.

**Answer.** Partial order but not total — exam trap: $2$ and $3$ are incomparable under divisibility.

**Example 6 — Hasse diagram covers.** Divisibility poset on $\{1,2,3,6\}$. List cover relations.

**Statement.** Draw only the cover relations (no element strictly between).

**Steps.**

1. $1\mid2$ and nothing between: $1\prec2$ ✓.
2. $1\mid3$: $1\prec3$ ✓.
3. $1\mid6$: but $1\mid2\mid6$ and $1\mid3\mid6$, so $6$ is not a cover of $1$ ✗.
4. $2\mid6$: no element strictly between: $2\prec6$ ✓.
5. $3\mid6$: $3\prec6$ ✓.

**Answer.** Covers: $1\prec2,\ 1\prec3,\ 2\prec6,\ 3\prec6$ (a diamond) — exam trap: $1\prec6$ is not drawn even though $1\mid6$.

## Quick self-check

1. Is $R=\{(1,2),(2,1)\}$ on $\{1,2\}$ symmetric? - Yes: both directions are present. **Answer:** Yes.
2. Is it antisymmetric? - No: both directions hold with $1\ne2$. **Answer:** No.
3. Is $\le$ on $\mathbb R$ a total order? - Yes: every pair of distinct reals is comparable. **Answer:** Yes.
4. Classes of congruence mod 3 on $\{0,\dots,5\}$? - Group by remainder: $\{0,3\},\{1,4\},\{2,5\}$. **Answer:** $\{0,3\},\{1,4\},\{2,5\}$.
5. In $S\circ R$, which relation applies first? - $R$ (the rightmost relation applies first). **Answer:** $R$ first.

## Related

- Cheatsheet: `../cheatsheets/relations.md`
- Exams: `../exams/e21.md`, `../exams/e22.md`, `../exams/e24.md`
- Guides: `../guides/posets.md`, `../guides/equivalence-classes.md`
