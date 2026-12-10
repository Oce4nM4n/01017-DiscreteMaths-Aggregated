# Graphs (Grafte)

## Key facts

- A graph (graf) is $G=(V,E)$: vertices (toppe) $V$ and edges (kanter) $E$ joining endpoints. A simple graph (enkel graf) has no loops or parallel edges; a multigraph (multigraf) allows parallel edges; a pseudograph (pseudograf) also allows loops; a directed graph (orienteret graf) has directed edges.
- The degree (grad) $\deg(v)$ counts incident edges; a loop contributes $2$ to its vertex’s degree.
- The handshaking lemma (håndtrykslemma) is $\sum_{v\in V}\deg(v)=2\lvert E\rvert$. Consequently, the number of odd-degree vertices is even.
- A simple graph on $n$ vertices has at most $\binom n2$ edges. The complete graph (fuldstændig graf) $K_n$ attains this bound and has degree $n-1$ at every vertex.
- A path (sti) visits distinct vertices; a cycle (cykel/kredsløb) is a closed path. A graph is connected (sammenhængende) when every pair of vertices is joined by a path.
- A bipartite graph (bipartit graf) has a bipartition $(V_1,V_2)$ such that every edge joins the two parts. Thus $\sum_{v\in V_1}\deg(v)=\sum_{v\in V_2}\deg(v)=\lvert E\rvert$.
- The complete bipartite graph $K_{m,n}$ has $mn$ edges; vertices in the two parts have degrees $n$ and $m$, respectively.
- The hypercube (hypercube) $Q_n$ has $2^n$ vertices, each of degree $n$, and $n2^{n-1}$ edges.
- A tree (træ) is a connected acyclic graph. A tree on $n$ vertices has exactly $n-1$ edges.
- An Euler circuit (Eulerkredsløb) uses every edge exactly once and returns to its start. An Euler path (Eulersti) uses every edge exactly once.
- A Hamilton circuit (Hamiltonkredsløb) visits every vertex exactly once and returns to its start. Dirac’s theorem is sufficient, not necessary: $\deg(v)\ge n/2$ for every vertex implies a Hamilton circuit.
- Two graphs are isomorphic (isomorfe) when a bijection of the vertex sets preserves adjacency. Equal vertex counts, edge counts, and degree sequences are necessary but not sufficient.
- Cayley’s formula: the number of labelled trees on $n$ vertices is $n^{n-2}$.
- Euler’s formula for connected planar graphs: $\lvert V\rvert-\lvert E\rvert+\lvert F\rvert=2$; a simple planar graph on $n\ge3$ vertices has at most $3n-6$ edges.

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Graph | Graf | $G=(V,E)$ with vertices (toppe) $V$ and edges (kanter) $E$ joining endpoints. |
| Simple graph | Enkel graf | No loops or parallel edges; on $n$ vertices at most $\binom n2$ edges. |
| Degree | Grad | $\deg(v)$ counts incident edges; a loop contributes $2$ to its vertex's degree. |
| Path | Sti | A walk visiting distinct vertices — no repeated vertex. |
| Cycle | Cykel | A closed path: start and end vertex coincide, no other repetition. |
| Connected | Sammenhængende | Every pair of vertices is joined by a path. |
| Tree | Træ | Connected and acyclic; on $n$ vertices exactly $n-1$ edges. |
| Bipartite | Bipartit | Vertices split into parts $V_1,V_2$ so every edge crosses the parts. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Handshaking lemma | $\sum_{v\in V}\deg(v)=2\lvert E\rvert$; the number of odd-degree vertices is even. | To get the edge count from degrees or reject impossible degree sequences. |
| Tree edge count | A tree on $n$ vertices has exactly $n-1$ edges. | To check whether a connected acyclic graph is a tree. |
| Euler circuit | Connected and all degrees even $\iff$ an Euler circuit exists. | To decide a closed trail using every edge exactly once. |
| Euler path | Connected and exactly $0$ or $2$ odd degrees $\iff$ an Euler path exists. | To decide a trail using every edge once; endpoints are the odd vertices. |
| Dirac's theorem | $\deg(v)\ge n/2$ for every $v$ ($n\ge3$) $\Rightarrow$ a Hamilton circuit exists. | A sufficient (not necessary) condition for a Hamilton circuit. |
| Cayley's formula | $n^{n-2}$ labelled trees on $n$ vertices. | To count labelled trees. |
| Euler's formula | Connected planar: $\lvert V\rvert-\lvert E\rvert+\lvert F\rvert=2$. | To relate vertices, edges, and faces in a planar embedding. |
| Planar edge bound | Simple planar $n\ge3$: $\lvert E\rvert\le3n-6$. | To prove non-planarity, e.g. $K_5$ since $10>3\cdot5-6=9$. |

## Formulae & identities

### Degrees and handshaking

### Handshaking lemma. $\displaystyle\sum_{v\in V}\deg(v)=2\lvert E\rvert$: every edge contributes $2$ to the degree sum (one at each endpoint); a loop contributes $2$ at its single endpoint.

1. Degrees $2,2,3,3,3,3,3$: sum $19$, odd — possible? - No: the sum must be even; five odd-degree vertices violates the corollary. **Answer:** Impossible — exam trap: do not report $\lfloor19/2\rfloor=9$ edges; the sequence is already ruled out.
3. Edges from degree sum $30$? - $\lvert E\rvert=30/2=15$. **Answer:** 15 — exam trap: divide by $2$ exactly once.

### Odd-degree vertices. The number of vertices of odd degree is even.

1. Can a graph have exactly one odd-degree vertex? - No: the count must be even. **Answer:** No — exam trap: parity check rejects odd counts immediately.
2. Degrees $1,2,3,4$: how many odd? - $1$ and $3$: two, even. **Answer:** 2 — passes this necessary check (but may still fail the full graphical-sequence test).

### Degree bound. $0\le\deg(v)\le n-1$ in a simple graph on $n$ vertices.

1. Degree $5$ in a simple graph on $5$ vertices? - Max is $4$. **Answer:** Impossible — exam trap: no vertex can connect to more than $n-1$ others without parallel edges or loops.

### Edge counts

### Simple graph maximum. $\lvert E\rvert\le\binom n2=\frac{n(n-1)}2$ for a simple graph on $n$ vertices.

1. Max edges in a simple graph on $6$ vertices? - $\binom62=15$. **Answer:** 15 — exam trap: $\binom n2$ counts edges, not vertices.
3. $\binom{6}{2}$ vs $\binom{6}{3}$? - $15$ vs $20$; edge count is $\binom62$. **Answer:** 15 — exam trap: do not choose triples; edges are pairs.

### Complete graph. $K_n$: $\lvert E\rvert=\binom n2$, every vertex degree $n-1$.

1. $K_4$ edges and degrees? - $\binom42=6$ edges; every vertex degree $3$. **Answer:** 6 edges, degree 3 — exam trap: degree $n-1=3$, not $n$.

### Complete bipartite. $K_{m,n}$: $\lvert E\rvert=mn$; vertices in part of size $m$ have degree $n$, vertices in part of size $n$ have degree $m$.

1. $K_{3,4}$ edges? - $3\cdot4=12$. **Answer:** 12 — exam trap: $mn$, not $m+n$ nor $m^2+n^2$; when $m=n$ beware writing $n^2$ as $2n$.
3. Degrees in $K_{3,4}$? - Part of 3 vertices: degree $4$; part of 4 vertices: degree $3$. **Answer:** 4 and 3 — exam trap: each vertex connects to all vertices of the opposite part.

### Bipartite handshaking. $\displaystyle\sum_{v\in V_1}\deg(v)=\sum_{v\in V_2}\deg(v)=\lvert E\rvert$: every edge has exactly one endpoint in each part.

1. Bipartite graph with $\sum_{V_1}\deg=12,\ \sum_{V_2}\deg=10$? - Not bipartite with these parts: the two sums must both equal $\lvert E\rvert$. **Answer:** Impossible — exam trap: unequal part sums rule out bipartiteness for the given partition.
3. Apply to a non-bipartite graph? - Invalid: the equality uses that every edge crosses the cut, which fails inside a part. **Answer:** No — exam trap: only for bipartite graphs with the correct bipartition.

### Hypercube

### Hypercube $Q_n$. $\lvert V\rvert=2^n$ vertices (bitstrings of length $n$), degree $n$ at every vertex, $\lvert E\rvert=\frac{2^n\cdot n}{2}=n2^{n-1}$ edges.

1. $Q_4$: vertices, degree, edges? - $16$ vertices, degree $4$, $\frac{16\cdot4}{2}=32$ edges. **Answer:** 16, 4, 32 — exam trap: edges $n2^{n-1}=4\cdot8=32$, not $n2^n=64$ (that double-counts).
3. $Q_3$ edges? - $3\cdot2^{2}=12$. **Answer:** 12 — exam trap: the cube graph has 12 edges.

### Trees

### Tree edge count. A tree on $n$ vertices has exactly $n-1$ edges; equivalently, connected + acyclic $\Rightarrow$ $n-1$ edges; connected + $n-1$ edges $\Rightarrow$ tree; acyclic + $n-1$ edges $\Rightarrow$ tree.

1. Tree on $10$ vertices? - $9$ edges. **Answer:** 9 — exam trap: not $n=10$ edges.
3. Connected graph on $7$ vertices with $7$ edges — tree? - No: it has $n$ edges, so it contains a cycle. **Answer:** No — exam trap: tree needs exactly $n-1$.

### Cayley’s formula. Labelled trees on $n$ vertices: $n^{n-2}$.

1. Labelled trees on $4$ vertices? - $4^{2}=16$. **Answer:** 16 — exam trap: applies to labelled trees; unlabelled counting is much harder.

### Euler circuits and paths

### Euler circuit criterion. A connected graph has an Euler circuit iff every vertex has even degree (uses every edge exactly once, returns to start).

1. Connected graph, all degrees even — Euler circuit? - Yes. **Answer:** Yes — exam trap: connectivity is required; isolated vertices (degree $0$) are fine only if the graph minus isolated vertices is connected.
3. Connected graph with all degrees even but disconnected? - Criterion applied per nontrivial component; an Euler circuit of the whole graph needs one nontrivial connected component. **Answer:** Connectivity matters — exam trap: check connectivity of the graph with isolated vertices removed.

### Euler path criterion. A connected graph has an Euler path (uses every edge exactly once, possibly different endpoints) iff it has exactly $0$ or $2$ odd-degree vertices. $0$ gives a closed Euler circuit; $2$ gives a path from one odd vertex to the other.

1. Degrees $4,4,4,3,3$, connected: Euler path? - Exactly two odd degrees ($3,3$): yes, an Euler path from one degree-3 vertex to the other. **Answer:** Yes — exam trap: $0$ odd degrees also qualifies (then it is a circuit).
3. Four odd-degree vertices: Euler path? - No: need exactly $0$ or $2$. **Answer:** No — exam trap: more than two odd vertices rules out any single trail using all edges.

### Hamilton cycles

### Dirac’s theorem. If $G$ is a simple graph on $n\ge3$ vertices and $\deg(v)\ge n/2$ for every vertex $v$, then $G$ has a Hamilton circuit. Sufficient, not necessary.

1. $n=6$, every degree $\ge3$: Hamilton circuit? - Dirac applies ($3\ge6/2$): yes. **Answer:** Yes — exam trap: the theorem proves existence only; failing it does not rule out a Hamilton circuit (e.g. $C_5$).
3. $C_5$: Dirac condition? - Degrees $2<5/2=2.5$; condition fails, but $C_5$ has a Hamilton circuit (itself). **Answer:** Not necessary — exam trap: do not use Dirac to prove nonexistence.

### Hamilton vs Euler. Euler: every edge exactly once, degrees decide; Hamilton: every vertex exactly once, no simple degree criterion decides it in general.

1. “Euler counts edges; Hamilton counts vertices.” True? - Yes: this is the core distinction. **Answer:** True — exam trap: do not apply the even-degree test to Hamilton questions.

### Isomorphism

### Isomorphism. $G\cong H$ iff there is a bijection $\phi:V(G)\to V(H)$ preserving adjacency: $uv\in E(G)\iff\phi(u)\phi(v)\in E(H)$.

1. Same vertex count, edge count, degree sequence: isomorphic? - Necessary only, not sufficient. **Answer:** Not necessarily — exam trap: non-isomorphic graphs can share all three invariants.
3. Isomorphism preserves degree of corresponding vertices: $\deg(v)=\deg(\phi(v))$. True? - Yes: adjacency is preserved. **Answer:** Yes — exam trap: this is a necessary condition, useful for ruling out isomorphisms.

### Directed graphs

### Digraph degree sums. $\displaystyle\sum_v\deg^-(v)=\sum_v\deg^+(v)=\lvert E\rvert$: every edge contributes one to an outdegree and one to an indegree.

1. Digraph with $\sum\deg^+=7,\ \sum\deg^-=5$? - Impossible: both must equal $\lvert E\rvert$. **Answer:** Impossible — exam trap: directed graphs do not use the factor $2$ of the undirected handshaking lemma.

### Planar graphs (brief)

### Euler’s formula. Connected planar graph: $\lvert V\rvert-\lvert E\rvert+\lvert F\rvert=2$.

1. Connected planar graph with $6$ vertices, $10$ edges: faces? - $6-10+F=2\Rightarrow F=6$. **Answer:** 6 — exam trap: $F$ includes the outer face.
3. Simple planar graph on $n\ge3$: $\lvert E\rvert\le3n-6$. True? - Yes: follow from Euler’s formula and face length $\ge3$. **Answer:** Yes — exam trap: applies to simple planar graphs; $K_5$ violates it ($10>3\cdot5-6=9$), so $K_5$ is non-planar.


### More graph facts
**Number of edges in a graph with given degrees.** If the degree sequence is $d_1,\dots,d_n$, then $|E|=\frac12\sum_i d_i$ (must be even).

1. Degrees $1,1,2,2,2$: $|E|$? - $(1+1+2+2+2)/2=8/2=4$. **Answer:** 4.
2. Degrees $1,2,3$: $|E|$? - Sum 6, $|E|=3$, but is it graphical? Even sum is necessary not sufficient. **Answer:** $|E|=3$ by formula (may still be non-graphical).

### Number of possible simple graphs on $n$ labelled vertices. $2^{\binom n2}$: each pair is independently an edge or not.

1. Simple graphs on 3 labelled vertices? - $2^{\binom32}=2^3=8$. **Answer:** 8.
2. Simple graphs on 2 labelled vertices? - $2^1=2$ (edge or no edge). **Answer:** 2.

### Connected components lower bound. A graph on $n$ vertices with $k$ connected components has at least $n-k$ edges (each component of size $s_i$ needs $\ge s_i-1$ edges).

1. 10 vertices, 3 components: at least $10-3=7$ edges. **Answer:** 7.
2. A tree is the case $k=1$: $n-1$ edges. **Answer:** $n-1$.

### Bipartite graph maximum edges. $K_{\lfloor n/2\rfloor,\lceil n\rceil}$ maximizes edges among bipartite graphs on $n$ vertices: $\lfloor n^2/4\rfloor$ (Mantel's theorem special case).

1. Max edges in a bipartite graph on 5 vertices? - $\lfloor25/4\rfloor=6$ ($K_{2,3}$). **Answer:** 6.
2. $K_{2,3}$ has $2\cdot3=6$ edges. **Answer:** 6.

### Complement of a graph. $\overline G$ has the same vertices and $uv\in E(\overline G)\iff uv\notin E(G)$; $|E(\overline G)|=\binom n2-|E(G)|$.

1. Complement of $K_n$? - The empty graph on $n$ vertices (0 edges). **Answer:** Empty graph.
2. $|E(\overline G)|$ for $G$ with 4 vertices and 3 edges? - $\binom42-3=6-3=3$. **Answer:** 3.

### Degree of a vertex in the complement. $\deg_{\overline G}(v)=n-1-\deg_G(v)$ in a simple graph on $n$ vertices.

1. In $K_4$, $\deg_{\overline G}(v)$? - $4-1-3=0$ (complement is empty). **Answer:** 0.
2. In the empty graph on 4 vertices, degree in complement? - $4-1-0=3$ (complement is $K_4$). **Answer:** 3.

### Walk vs path vs trail. A walk may repeat vertices/edges; a trail repeats no edge; a path repeats no vertex.

1. A path is always a trail; a trail need not be a path. **Answer:** True.
2. A closed trail with no repeated vertex except start=end is a cycle. **Answer:** Cycle.

### Number of spanning trees of $K_n$. Cayley: $n^{n-2}$ (already in main section; distinct entry: Matrix-Tree theorem generalizes).

1. Already Cayley's formula. **Answer:** $n^{n-2}$.
2. Spanning trees of $K_3$? - $3^{1}=3$. **Answer:** 3.

### Euler path in a disconnected graph. An Euler path using every edge requires all edges in one connected component (ignoring isolated vertices).

1. Already covered; distinct entry: check the nontrivial component. **Answer:** One nontrivial component.
2. Isolated vertices (degree 0) do not break the Euler criterion. **Answer:** Ignore isolated vertices.

### Handshaking for directed graphs already in main section.


### Directed handshaking. In a digraph, $\sum_v\deg^+(v)=\sum_v\deg^-(v)=|E|$: every edge contributes one out-degree and one in-degree.

1. Digraph with edges $(1,2),(2,3),(1,3)$: sum of out-degrees? - $2+1+0=3=|E|$. **Answer:** 3.
2. Does $\sum\deg^+=\sum\deg^-$ fail for an undirected graph? - Undirected graphs don't have separate in/out degrees; use handshaking $\sum\deg=2|E|$ instead. **Answer:** Different rule for undirected — exam trap.

### Complete graph $K_n$ edge count. $|E(K_n)|=\binom n2$: every pair of distinct vertices is an edge.

1. $|E(K_5)|$? - $\binom52=10$. **Answer:** 10.
2. Is $K_n$ bipartite for $n\ge3$? - No: $K_3$ contains a triangle, not bipartite. **Answer:** No — exam trap: $K_n$ is not bipartite for $n\ge3$.

### Trees. A tree on $n$ vertices is connected and acyclic, and has exactly $n-1$ edges; conversely a connected graph with $n-1$ edges is a tree.

1. A tree on 8 vertices has how many edges? - $8-1=7$. **Answer:** 7.
2. Is every acyclic graph with $n-1$ edges a tree? - No: it must also be connected (a forest with $n-1$ edges is a tree only if connected). **Answer:** No — exam trap: connectivity is required.

### Handshaking and degree parity

$\sum_v\deg(v)=2\lvert E\rvert$: every edge contributes 2 to the degree sum; hence the number of odd-degree vertices is even, and a loop contributes 2.

1. Degrees $2,2,3,3,3,3,3$ possible? - Sum is 19 (odd) and there are five odd degrees: impossible. **Answer:** Impossible — do not report $\lfloor19/2\rfloor=9$.
2. Edges from degree sum 30? - $\lvert E\rvert=30/2=15$. **Answer:** 15 — divide by 2 exactly once.

### Maximum edges in simple and bipartite graphs

Simple graph: $\lvert E\rvert\le\binom n2$. Bipartite on $n$ vertices: max $\lfloor n^2/4\rfloor$, attained by $K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$.

1. Max edges in a simple graph on 6 vertices? - $\binom62=15$. **Answer:** 15.
2. Max edges in a bipartite graph on 5 vertices? - $\lfloor25/4\rfloor=6$, attained by $K_{2,3}$. **Answer:** 6.

### Euler and Hamilton criteria

Euler circuit: connected and all degrees even. Euler path: connected and exactly 0 or 2 odd degrees. Hamilton: Dirac is sufficient, not necessary.

1. Connected, all degrees even — Euler circuit? - Yes. **Answer:** Yes — connectivity is required.
2. Degrees $4,4,4,3,3$, connected — Euler path or circuit? - Two odd degrees: an Euler path (not a circuit), with endpoints at the two degree-3 vertices. **Answer:** Euler path.

### Isomorphism invariants

$G\cong H$ via an adjacency-preserving bijection; equal vertex counts, edge counts, and degree sequences are necessary but not sufficient.

1. Same counts and degree sequence: isomorphic? - Not necessarily; matching invariants never proves isomorphism. **Answer:** Not necessarily — an explicit bijection is required.
2. Isomorphism preserves degrees: $\deg(v)=\deg(\phi(v))$? - Yes, since adjacency is preserved. **Answer:** Yes — a useful necessary condition.

### Complement and components

$\overline G$ has the same vertices with $uv\in E(\overline G)\iff uv\notin E(G)$, so $\lvert E(\overline G)\rvert=\binom n2-\lvert E(G)\rvert$; $k$ components require at least $n-k$ edges.

1. Complement of $K_n$? - The empty graph on $n$ vertices (0 edges). **Answer:** Empty graph.
2. 10 vertices, 3 components: at least how many edges? - $10-3=7$. **Answer:** 7.

## Formulas

| Formula | When to use |
|---|---|
| $\displaystyle\sum_{v\in V}\deg(v)=2\lvert E\rvert$ | Handshaking lemma: edge count from degrees or parity rejection. |
| Number of odd-degree vertices is even | Reject degree sequences with an odd number of odd entries. |
| $0\le\deg(v)\le n-1$ (simple graph) | Check whether a proposed degree is feasible. |
| $\lvert E\rvert\le\binom n2=\dfrac{n(n-1)}2$ | Maximum edges in a simple graph on $n$ vertices. |
| $\lvert E(K_n)\rvert=\binom n2,\ \deg(v)=n-1$ | Complete graph $K_n$: edge count and degrees. |
| $\lvert E(K_{m,n})\rvert=mn$ | Complete bipartite graph edges; degrees $n$ (part of size $m$) and $m$ (part of size $n$). |
| $\sum_{v\in V_1}\deg(v)=\sum_{v\in V_2}\deg(v)=\lvert E\rvert$ | Bipartite graph: both part-degree sums equal the edge count. |
| $\lvert V(Q_n)\rvert=2^n,\ \deg(v)=n,\ \lvert E\rvert=n2^{n-1}$ | Hypercube: vertices, degree, edges (divide by $2$ for edges). |
| Tree: $\lvert E\rvert=n-1$ | Connected acyclic graph on $n$ vertices. |
| Cayley: $n^{n-2}$ | Labelled trees on $n$ vertices. |
| Euler circuit: connected $\land$ all degrees even | Closed trail using every edge exactly once. |
| Euler path: connected $\land$ ($0$ or $2$ odd degrees) | Trail using every edge exactly once; endpoints are the odd vertices if $2$. |
| Dirac: $\deg(v)\ge n/2\ \forall v\Rightarrow$ Hamilton circuit | Sufficient condition for a Hamilton circuit (not necessary). |
| $G\cong H\iff\exists\text{ adjacency-preserving bijection }\phi$ | Graph isomorphism test. |
| $\sum_v\deg^-(v)=\sum_v\deg^+(v)=\lvert E\rvert$ | Directed graphs: indegree and outdegree sums. |
| $\lvert V\rvert-\lvert E\rvert+\lvert F\rvert=2$ | Euler’s formula for connected planar graphs. |
| Simple planar ($n\ge3$): $\lvert E\rvert\le3n-6$ | Planarity edge bound; used to show $K_5$ non-planar. |

## Worked example

**Example 1 — three formulas for $K_{2n}$.** Consider the following statements about the complete graph $K_{2n}$:

1. It has $\binom{2n}{2}$ edges.
2. It has $2\binom n2+n^2$ edges.
3. It has $n(2n-1)$ edges.

Which statements are true?

**Solution.**

First, $K_{2n}$ has one edge for every unordered pair of its $2n$ vertices, so

$$
\lvert E(K_{2n})\rvert=\binom{2n}{2}
=\frac{(2n)(2n-1)}2
=n(2n-1).
$$

For the second expression, split the vertices into two sets of $n$ vertices each. There are

- $\binom n2$ edges inside the first set,
- $\binom n2$ edges inside the second set, and
- $n^2$ edges between the sets.

Therefore

$$
2\binom n2+n^2
=n(n-1)+n^2
=2n^2-n
=n(2n-1).
$$

All three expressions are equal. **All three statements are true.**

Fast elimination:

- $2\binom{2n}{2}$ double-counts every edge and is not the edge count.
- $\binom{2n}{n}$ chooses vertices but does not count edges.
- $2n(2n-1)$ is the degree sum, not the number of edges; the handshaking lemma requires division by $2$.

**Example 2 — an impossible degree sequence.** A simple graph is claimed to have degrees

$$
2,2,3,3,3,3,3.
$$

**Solution.**

The proposed degree sum is

$$
2+2+3+3+3+3+3=19.
$$

But $\sum_v\deg(v)=2\lvert E\rvert$ must be even. Equivalently, there are five vertices of odd degree, but the number of odd-degree vertices must be even. Therefore **such a graph does not exist**.

Do not compute $\lfloor19/2\rfloor=9$ edges: the odd degree sum already eliminates every option. This is usually the fastest graph question to answer.

**Example 3 — Euler versus Hamilton.** A connected graph has degrees $4,4,4,3,3$.

**Solution.**

- It has an Euler path because exactly two vertices have odd degree.
- It has no Euler circuit because two degrees are odd.
- The degree list alone does not settle the Hamilton questions. A vertex of degree $1$ would rule out a Hamilton circuit, but the listed degrees do not provide a general Hamilton test.

This distinction is a frequent distractor: **Euler counts edges; Hamilton counts vertices.**

## Calculator

```python
from math import comb

from discrete_tools import bipartite_degree_check, hypercube_info

n = 6
print(comb(2 * n, 2))          # 66
print(2 * comb(n, 2) + n**2)   # 66
print(n * (2 * n - 1))         # 66

degree_sum = sum([2, 2, 3, 3, 3, 3, 3])
print(degree_sum, degree_sum % 2)  # 19 1

info = hypercube_info(4)
print(info["vertices"], info["edges"], info["degree"])  # 16 32 4

result = bipartite_degree_check([5, 5, 5, 5], [4, 4, 4, 4, 4])
print(result["classification"])  # Exists without multiple edges
```

## Common exam traps

- Forgetting that a loop contributes $2$ to its vertex’s degree.
- Dividing the degree sum by $2$ twice, or failing to divide it by $2$ at all.
- Checking only that the degree sum is even; a sequence can still be non-graphical. The handshaking lemma is necessary, not sufficient.
- Counting $\binom n2$ as the number of vertices in $K_n$ instead of its number of edges.
- Using $n^2$ for $K_{m,n}$ when $m\ne n$; the edge count is $mn$.
- Applying the bipartite handshaking equality to the two vertex classes of a non-bipartite graph.
- Counting $Q_n$’s edges as $n2^n$ instead of $n2^{n-1}$; every edge is counted at both endpoints.
- Claiming a tree has $n$ edges. A tree on $n$ vertices has $n-1$ edges.
- Forgetting connectivity when applying the Euler criterion.
- Saying exactly two odd degrees are required for any Euler path. Zero odd degrees gives an Euler circuit, which is also an Euler path.
- Treating an Euler path as a closed route; a non-circuit Euler path has different endpoints, namely the two odd-degree vertices.
- Claiming Dirac’s condition is necessary. It is sufficient only; for example, $C_5$ has a Hamilton circuit but does not satisfy Dirac’s bound.
- Treating equal degree sequences as proof of isomorphism. Non-isomorphic graphs can have the same degree sequence.
- Using the undirected handshaking lemma for a directed graph. Directed graphs satisfy separate incoming- and outgoing-degree sums.
- Allowing parallel edges when the question explicitly says “simple graph.”
- Forgetting that $F$ in Euler’s formula includes the outer face.
- A loop contributes 2 to its vertex’s degree, not 1.
- A tree needs exactly $n-1$ edges AND connectedness; $n-1$ edges alone is not enough.
- Dirac’s condition is sufficient, not necessary: $C_5$ has a Hamilton circuit but fails Dirac’s bound.
- Equal degree sequences do not prove isomorphism; non-isomorphic graphs can share all invariants.
- $K_n$ is not bipartite for $n\ge3$ (it contains triangles).
- The undirected handshaking lemma has a factor 2; digraphs use separate in- and out-degree sums equal to $\lvert E\rvert$.

## Quick self-check

1. The sum of degrees must be what? - Even, since it equals $2\lvert E\rvert$. **Answer:** Even.
2. Tree on 8 vertices: how many edges? - $8-1=7$. **Answer:** 7.
3. Max edges in a simple graph on 5 vertices? - $\binom52=10$. **Answer:** 10.
4. Connected, all degrees even: Euler circuit? - Yes. **Answer:** Yes.
5. $Q_3$ edges? - $3\cdot2^{2}=12$. **Answer:** 12.

## Worked examples

**Example 4 — complete bipartite edges.** $K_{3,4}$: edges and degrees.

**Statement.** Count edges and vertex degrees of $K_{3,4}$.

**Method.** $mn$ edges; part of size $m$ gives degree $n$, part of size $n$ gives degree $m$.

**Steps.**

1. Edges: $3\cdot4=12$.
2. The 3 vertices in the first part each connect to all 4 in the second: degree $4$.
3. The 4 vertices in the second part each connect to all 3 in the first: degree $3$.
4. Check handshaking: $3\cdot4+4\cdot3=12+12=24=2\cdot12$ ✓.

**Answer.** 12 edges; degrees 4 (first part) and 3 (second part) — exam trap: $mn$, not $m+n$.

**Example 5 — hypercube edges.** $Q_4$: vertices, degree, edges.

**Statement.** Compute the three hypercube parameters for $n=4$.

**Method.** $|V|=2^4$, degree $4$, $|E|=\frac{16\cdot4}{2}$.

**Steps.**

1. Vertices: $16$ (4-bit strings).
2. Degree: each vertex differs from $4$ others in one bit.
3. Edges: $\frac{16\cdot4}{2}=32=4\cdot2^3$.

**Answer.** 16 vertices, degree 4, 32 edges — exam trap: do not answer $64$ ($n2^n$ double-counts edges).

**Example 6 — planar edge bound.** Is a simple planar graph with $7$ vertices and $16$ edges possible?

**Statement.** Apply $\lvert E\rvert\le3n-6$.

**Steps.**

1. Bound: $3\cdot7-6=15$.
2. $16>15$, so impossible — exam trap: the bound is necessary; $16$ edges forces non-planarity.

**Answer.** Impossible — exam trap: $3n-6$ is a hard ceiling for simple planar graphs ($n\ge3$).

**Example 7 — isomorphism invariants.** Two graphs both have 6 vertices, 9 edges, degree sequence $3,3,3,3,3,3$. Are they isomorphic?

**Statement.** Decide whether shared invariants prove isomorphism.

**Method.** Equal invariants are necessary but not sufficient; exhibit or invoke non-isomorphic 3-regular graphs on 6 vertices (e.g., $K_{3,3}$ vs. the prism graph... actually both are 3-regular on 6 vertices; $K_{3,3}$ is bipartite, prism has triangles, so not isomorphic).

**Steps.**

1. Both are 3-regular on 6 vertices with 9 edges — invariants match.
2. $K_{3,3}$ has no triangles; the triangular prism graph has triangles → not isomorphic.

**Answer.** Not necessarily isomorphic — exam trap: invariants matching never proves isomorphism; an explicit bijection is required.

**Example 8 — Euler path parity.** Degrees $1,1,2,2,2$, connected. Euler path or circuit?

**Statement.** Classify the Euler-type trail existence.

**Method.** Count odd-degree vertices: two ($1,1$).

**Steps.**

1. Exactly two odd degrees → Euler path exists, from one degree-1 vertex to the other.
2. Not an Euler circuit since not all degrees even.
3. The endpoints are forced: the two odd-degree vertices.

**Answer.** Euler path (not circuit), endpoints are the two degree-1 vertices — exam trap: zero odd degrees would give a circuit; two gives a path with fixed endpoints.

## Related

- Cheatsheet: `../cheatsheets/graphs.md`
- Exams: `../exams/e22.md`, `../exams/e24.md`, `../exams/e25.md`
- Guides: `../guides/euler-hamilton.md`, `../guides/planar-graphs.md`
