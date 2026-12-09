# Relations cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Relation | en relation | $R \subseteq A \times A$; set of ordered pairs. |
| Reflexive | refleksiv | $\forall x\in A:\ (x,x)\in R$. |
| Irreflexive | irrefleksiv | $\forall x\in A:\ (x,x)\notin R$. |
| Symmetric | symmetrisk | $(x,y)\in R \Rightarrow (y,x)\in R$. |
| Antisymmetric | antisymmetrisk | $(x,y)\in R \land (y,x)\in R \Rightarrow x=y$. |
| Transitive | transitiv | $(x,y)\in R \land (y,z)\in R \Rightarrow (x,z)\in R$. |
| Equivalence relation | en ækvivalensrelation | Reflexive, symmetric, and transitive. |
| Equivalence class | en ækvivalensklasse | $[a]_R = \{x\in A: (a,x)\in R\}$. |
| Partition | en opdeling | Equivalence classes partition $A$ into disjoint subsets covering $A$. |
| Partial order | en delvis ordning | Reflexive, antisymmetric, transitive. |
| Total order | en total ordning | Partial order where $\forall x\ne y:\ (x,y)\in R \lor (y,x)\in R$. |
| Well order | en velordning | Total order where every nonempty subset has a least element. |
| Hasse diagram | et Hasse-diagram | Directed graph of covering relations; omits loops and transitive edges. |
| Covering relation | en dækningsrelation | $x\prec y$: $xRy$, $x\ne y$, and no $z$ with $xRzRy$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Equivalence relation | $R$ is equivalence $\iff$ reflexive $\land$ symmetric $\land$ transitive | Classify relation as equivalence. |
| Partial order | $R$ is partial order $\iff$ reflexive $\land$ antisymmetric $\land$ transitive | Classify as poset. |
| Total order | Partial order $\land$ $\forall x\ne y,\ (x,y)\in R\lor(y,x)\in R$ | Every pair comparable. |
| Equivalence classes partition | $[a]_R \cap [b]_R \ne\varnothing \iff [a]_R = [b]_R$; $\bigcup_{a\in A}[a]_R = A$ | Classes are disjoint and cover $A$. |
| Divisibility is poset | $a\mid b$ on $\mathbb Z_{>0}$ is reflexive, antisymmetric, transitive | Standard example of partial order. |
| Inclusion is poset | $A\subseteq B$ on $\mathcal P(A)$ is a partial order | Another standard poset. |
| Hasse = transitive reduction | Hasse diagram contains exactly covering relations | Draw minimal edges for poset. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $\forall x\in A:\ (x,x)\in R$ | Test reflexivity. |
| $\forall x\in A:\ (x,x)\notin R$ | Test irreflexivity. |
| $(x,y)\in R \Rightarrow (y,x)\in R$ | Test symmetry. |
| $(x,y)\in R \land (y,x)\in R \Rightarrow x=y$ | Test antisymmetry. |
| $(x,y)\in R \land (y,z)\in R \Rightarrow (x,z)\in R$ | Test transitivity. |
| Reflexive $\land$ symmetric $\land$ transitive | Conclude equivalence relation. |
| Reflexive $\land$ antisymmetric $\land$ transitive | Conclude partial order. |
| Partial order $\land\ \forall x\ne y,\ (x,y)\in R\lor(y,x)\in R$ | Conclude total order. |
| $[a]_R = \{x\in A: (a,x)\in R\}$ | Compute equivalence class of $a$. |
| $xRy \land yRz \Rightarrow xRz$ | Check only composable pairs for transitivity. |
| $a\mid b$ on $\mathbb Z_{>0}$ | Standard partial order (divisibility). |
| $A\subseteq B$ on $\mathcal P(A)$ | Standard partial order (inclusion). |

## Identities & manipulation techniques

- **Property test order**: Check reflexivity first (fast: all $(x,x)$ present?). Then symmetry (check if every $(x,y)$ has $(y,x)$). Then antisymmetry (check no distinct $x,y$ have both directions). Then transitivity (only on **composable** pairs $(x,y),(y,z)$).
- **Transitivity mechanical test**: For each $(x,y)\in R$, for each $(y,z)\in R$, verify $(x,z)\in R$. Do NOT test all triples; only chains where middle matches.
- **Antisymmetry vs symmetry**: Symmetric = "if $(x,y)$ then $(y,x)$". Antisymmetric = "if BOTH $(x,y)$ and $(y,x)$ then $x=y$". A relation can be both (only diagonal pairs) or neither.
- **Equivalence relation $\Rightarrow$ partition**: Classes $[a]_R$ are disjoint, nonempty, cover $A$. Count classes = number of equivalence classes.
- **Hasse diagram recipe**:
  1. Draw all vertices.
  2. Add edge $x\to y$ (or upward line) if $x\prec y$ (covering: $xRy$, $x\ne y$, no $z$ with $xRzRy$).
  3. Omit loops $(x,x)$.
  4. Omit edges implied by transitivity (e.g., if $1\prec2$ and $2\prec3$, omit $1\prec3$).
- **Divisibility poset**: $a\mid b$ on positive integers. Reflexive ($a\mid a$), antisymmetric ($a\mid b\land b\mid a\Rightarrow a=b$), transitive ($a\mid b\land b\mid c\Rightarrow a\mid c$).
- **Total order check**: After confirming partial order, verify every distinct pair is comparable.
- **Calculator**: `classify_relation({1,2,3,4}, {(1,1),(2,2),(3,3),(4,4),(1,2),(2,3),(1,3),(2,4),(1,4)})` returns `{'reflexive': True, 'symmetric': False, 'antisymmetric': True, 'transitive': True, 'classification': ['Partial order']}`.

## Common exam traps

- Treating antisymmetric as "if $(x,y)$ then $(y,x)$". That's symmetry; antisymmetric forbids both directions unless $x=y$.
- Claiming every relation is reflexive or irreflexive. A relation may be neither.
- Testing transitivity on ALL pairs rather than only composable pairs $(x,y)$ and $(y,z)$.
- Missing a transitive consequence and declaring relation not transitive.
- Concluding "equivalence" from symmetry and transitivity alone; reflexivity also required.
- Concluding "partial order" from reflexivity and antisymmetry alone; transitivity also required.
- Calling a partial order total without checking every pair of distinct elements.
- Forgetting divisibility on positive integers is reflexive, antisymmetric, transitive, but NOT symmetric.
- Including every transitive edge in Hasse diagram. Draw only covering relations.
- Assuming Hasse diagram direction is fixed by convention; check which endpoint is larger in stated order.
- Confusing an equivalence class with a single representative of that class.
- Thinking equivalence classes may overlap. They are pairwise disjoint and cover the whole set.

## Quick self-check

1. **Classify** $R=\{(1,1),(2,2),(3,3),(4,4),(1,2),(2,3),(1,3),(2,4),(1,4)\}$ on $\{1,2,3,4\}$.  
   Answer: Reflexive (all loops), not symmetric ($(1,2)\in R$ but $(2,1)\notin$), antisymmetric (no distinct bidirectional), transitive (chains: $1R2R3\Rightarrow1R3$, $1R2R4\Rightarrow1R4$). Partial order, not equivalence.

2. **Equivalence classes** of $R$ on $\{1,2,3,4,5,6\}$ where $xRy \iff x\equiv y\pmod3$.  
   Answer: $[1]=\{1,4\}$, $[2]=\{2,5\}$, $[3]=\{3,6\}$. Partition: $\{\{1,4\},\{2,5\},\{3,6\}\}$.

3. **Hasse diagram** of divisibility on $\{1,2,3,4,6,12\}$.  
   Answer: Edges: $1\prec2$, $1\prec3$, $2\prec4$, $2\prec6$, $3\prec6$, $4\prec12$, $6\prec12$. Omit $1\prec4$, $1\prec6$, $1\prec12$, $2\prec12$, $3\prec12$.

4. **True/False**: A relation that is symmetric and transitive must be reflexive.  
   Answer: False. Empty relation on nonempty set is symmetric and transitive but not reflexive.

5. **Calculator**: Run `classify_relation` from guide example. Returns `['Partial order']`.

## Related

- Topic guide: `/topics/relations/`
- Topic: `/topics/graphs/` (Hasse diagrams are directed acyclic graphs)
- Topic: `/topics/counting/` (equivalence classes = partitions)
- Exam index: `/exams/`
- Calculator: `/calculators/`
