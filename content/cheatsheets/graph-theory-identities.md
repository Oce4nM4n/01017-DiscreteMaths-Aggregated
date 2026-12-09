# Graph Theory Identities cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Degree of a vertex | grad af et hjørne | Number of edges incident to $v$; loops count twice. |
| Handshaking Lemma | håndtrykslemmaet | $\sum_{v\in V}\deg(v) = 2|E|$. |
| Complete graph | komplet graf | $K_n$: every pair of distinct vertices adjacent; $|E| = \binom n2$. |
| Bipartite graph | biparit graf | Vertices split into two parts; edges only across parts. |
| Tree | træ | Connected acyclic graph; $n$ vertices $\Rightarrow n-1$ edges. |
| Planar plan | plan graf | Can be drawn in the plane without edge crossings. |
| Euler characteristic | Eulers karakteristik | $V - E + F = 2$ for connected planar graphs. |
| Graph complement | komplementær graf | Same vertices; edge iff NOT an edge in original. |
| Odd-degree vertex | uligegrads hjørne | Vertex with odd degree; their count is always even. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Handshaking Lemma | $\sum_{v\in V}\deg(v) = 2|E|$ | Relating degrees to edge count. |
| Directed handshaking | $\sum\outdeg(v) = \sum\indeg(v) = |E|$ | Directed graphs: in-degree equals out-degree totals. |
| Complete graph size | $K_n$ has $\binom n2$ edges | Maximum edges in a simple graph on $n$ vertices. |
| Tree edge count | Tree on $n$ vertices has $n-1$ edges | Recognizing trees; spanning trees. |
| Euler's formula | $V - E + F = 2$ (connected planar) | Planar graph face counting. |
| Bipartite max edges | Max $|E| = a\cdot b$ for parts of size $a,b$ | Dense bipartite graphs. |
| Complement edge count | $|E(\bar G)| = \binom n2 - |E(G)|$ | Working with complements. |
| Odd-degree count even | Number of odd-degree vertices is even | Parity arguments on degree sequences. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $\sum_{v\in V}\deg(v) = 2|E|$ | Handshaking Lemma — each edge contributes 2 to degree sum. |
| $\deg(v) \le n-1$ | Max degree in simple graph on $n$ vertices. |
| $|E| \le \binom n2 = n(n-1)/2$ | Max edges in simple graph. |
| $V - E + F = 2$ | Euler's formula for connected planar graphs. |
| $|E(\bar G)| = \binom n2 - |E(G)|$ | Edges in complement graph. |
| $n-1$ | Edges in a tree on $n$ vertices. |
| $a\cdot b$ | Max edges in bipartite graph with parts $a,b$. |

## Derivations & why they work

**Handshaking Lemma**: Each edge $\{u,v\}$ contributes exactly 1 to $\deg(u)$ and 1 to $\deg(v)$. So summing degrees over all vertices counts each edge exactly twice. Hence $\sum\deg = 2|E|$.

**Consequence — even number of odd-degree vertices**: Since $2|E|$ is even, the sum of degrees is even. Even-degree vertices contribute even amounts, so the sum of odd degrees must be even — meaning there's an even number of odd-degree vertices.

**Tree edges**: A tree is minimally connected — removing any edge disconnects it. Adding vertices one at a time, each new vertex needs exactly one new edge to stay connected without cycles. $n$ vertices $\Rightarrow n-1$ edges.

**Euler's formula**: Build the planar graph by adding edges one at a time. Each edge either splits a face (increasing $F$ by 1, increasing $E$ by 1, net change 0 to $V-E+F$) or connects two components. Starting from a single vertex ($V=1,E=0,F=1$), $V-E+F$ stays 2 throughout.

## Common exam traps

- Forgetting loops count as degree 2 in the Handshaking Lemma.
- Applying $|E| \le \binom n2$ to multigraphs — it only holds for simple graphs.
- Confusing $V-E+F=2$ (planar, connected) with other Euler characteristics.
- Assuming a graph with $n-1$ edges is a tree — it could be disconnected with cycles.
- Forgetting that bipartite graphs have no odd cycles.
- Counting each edge only once in the degree sum — it's counted twice.

## Quick self-check

1. **Handshaking**: A graph has 10 edges. What is $\sum\deg(v)$?
   Answer: $2\cdot 10 = 20$.

2. **Complete graph**: $K_7$ has how many edges?
   Answer: $\binom72 = 21$.

3. **Tree**: A tree with 15 vertices has how many edges?
   Answer: $14$.

4. **Planar**: Connected planar graph with $V=8, E=12$. How many faces?
   Answer: $F = 2 - V + E = 2 - 8 + 12 = 6$.

## Related

- Topic guide: `/topics/graphs/`
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Cheatsheet: [Number theory](../cheatsheets/number-theory.md)
- Cheatsheet: [Modular arithmetic](../cheatsheets/modular-arithmetic.md)
