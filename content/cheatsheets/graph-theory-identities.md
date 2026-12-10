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
| Path | en sti | A sequence of distinct vertices $v_0,\dots,v_k$ with each consecutive pair adjacent; length = number of edges $k$. |
| Cycle | en cyklus | A closed path with $k\ge3$ where only the first and last vertex coincide. |
| Connected | forbundet | A graph is connected if there is a path between every pair of vertices. |
| Component | en komponent | A maximal connected subgraph; every vertex belongs to exactly one component. |
| Adjacency matrix | en nabo-matrix | $A_{ij} = 1$ if vertices $i,j$ are adjacent, else $0$; $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$. |
| Chromatic number | kromatisk tal | $\chi(G)$: the minimum number of colors in a proper vertex-coloring (adjacent vertices get different colors). |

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
| Euler circuit | Connected graph has an Euler circuit iff every vertex has even degree | Decide whether a route uses every edge once and returns to the start. |
| Dirac's theorem | Simple graph on $n\ge3$ vertices with $\delta(G)\ge n/2$ is Hamiltonian | Sufficient condition for the existence of a Hamiltonian cycle. |
| Tree characterization | Connected + $n-1$ edges $\iff$ acyclic + $n-1$ edges $\iff$ tree | Recognize a tree from any two of: connected, acyclic, $n-1$ edges. |
| Tree leaves | Every tree with $n\ge2$ has at least two leaves (degree-1 vertices) | Structural argument used in inductions on trees. |
| Planar edge bound | Simple planar graph with $V\ge3$: $E\le 3V-6$ (bipartite: $E\le 2V-4$) | Quick non-planarity test by edge count alone. |
| Cayley's formula | $K_n$ has $n^{n-2}$ spanning trees | Count spanning trees of a complete graph. |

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
| $(A^k)_{ij}$ | Number of walks of length $k$ from vertex $i$ to vertex $j$ in the adjacency matrix $A$. |
| $E\le 3V-6$ | Edge bound for simple planar graphs ($V\ge3$); $E\le 2V-4$ if the graph is bipartite. |
| $n^{n-2}$ | Number of spanning trees of $K_n$ (Cayley's formula). |
| $\chi(G)\le\Delta(G)+1$ | Greedy coloring bound; Brooks' theorem sharpens this unless $G$ is complete or an odd cycle. |
| Leaves $\ge2$ | Every tree on $n\ge2$ vertices has at least two degree-1 vertices. |

## Derivations & why they work

**Handshaking Lemma**: Each edge $\{u,v\}$ contributes exactly 1 to $\deg(u)$ and 1 to $\deg(v)$. So summing degrees over all vertices counts each edge exactly twice. Hence $\sum\deg = 2|E|$.

**Consequence — even number of odd-degree vertices**: Since $2|E|$ is even, the sum of degrees is even. Even-degree vertices contribute even amounts, so the sum of odd degrees must be even — meaning there's an even number of odd-degree vertices.

**Tree edges**: A tree is minimally connected — removing any edge disconnects it. Adding vertices one at a time, each new vertex needs exactly one new edge to stay connected without cycles. $n$ vertices $\Rightarrow n-1$ edges.

**Euler's formula**: Build the planar graph by adding edges one at a time. Each edge either splits a face (increasing $F$ by 1, increasing $E$ by 1, net change 0 to $V-E+F$) or connects two components. Starting from a single vertex ($V=1,E=0,F=1$), $V-E+F$ stays 2 throughout.

## Identities & manipulation techniques

- **Adjacency matrix powers**: To count walks of length $k$ from $i$ to $j$, compute $(A^k)_{ij}$. Example: in a triangle graph, $(A^2)_{11} = 2$ — the two length-2 walks out-and-back via either neighbor, which equals $\deg(1)$.
- **Euler circuit test**: Count odd-degree vertices: 0 ⇒ Euler circuit; 2 ⇒ Euler trail between them; more than 2 ⇒ neither exists.
- **Spanning trees of $K_n$**: Cayley's formula $n^{n-2}$. Example: $K_4$ has $4^2 = 16$ spanning trees.
- **Planarity quick check**: If $E > 3V-6$ ($V\ge3$), the graph is non-planar. Example: $K_5$ has $V=5, E=10 > 9 = 3\cdot5-6$, so $K_5$ is non-planar.
- **Tree leaves from degrees**: For a tree, $\sum\deg(v) = 2(n-1)$; if $n\ge2$ and there were fewer than two leaves, the degree sum would be at least $2n$, a contradiction.
- **Greedy coloring**: Order the vertices and give each the smallest available color; this uses at most $\Delta(G)+1$ colors.

## Common exam traps

- Forgetting loops count as degree 2 in the Handshaking Lemma.
- Applying $|E| \le \binom n2$ to multigraphs — it only holds for simple graphs.
- Confusing $V-E+F=2$ (planar, connected) with other Euler characteristics.
- Assuming a graph with $n-1$ edges is a tree — it could be disconnected with cycles.
- Forgetting that bipartite graphs have no odd cycles.
- Counting each edge only once in the degree sum — it's counted twice.
- Confusing Eulerian (every edge exactly once) with Hamiltonian (every vertex exactly once).
- $n-1$ edges does not imply a tree unless the graph is also connected (disconnected graphs with cycles exist).
- The planar bound $E\le 3V-6$ assumes a simple graph; multigraphs can violate it.
- Dirac's and Ore's conditions are sufficient, not necessary: a graph can be Hamiltonian without meeting them.
- A walk may repeat vertices and edges; a trail may repeat vertices but not edges; a path repeats neither.

## Quick self-check

1. **Handshaking**: A graph has 10 edges. What is $\sum\deg(v)$?
   Answer: $2\cdot 10 = 20$.

2. **Complete graph**: $K_7$ has how many edges?
   Answer: $\binom72 = 21$.

3. **Tree**: A tree with 15 vertices has how many edges?
   Answer: $14$.

4. **Planar**: Connected planar graph with $V=8, E=12$. How many faces?
   Answer: $F = 2 - V + E = 2 - 8 + 12 = 6$.

5. **Euler circuit**: Connected graph with degrees 3, 3, 2, 2, 2.  
   Answer: Sum of degrees is 12, so 6 edges; exactly two odd vertices → an Euler trail exists, but no Euler circuit.

6. **Spanning trees**: How many spanning trees does $K_4$ have?  
   Answer: $4^{4-2} = 16$.

7. **Planarity**: Simple graph with $V=7, E=16$.  
   Answer: $3V-6 = 15 < 16$, so the graph is non-planar.

8. **Walks**: Triangle graph — how many walks of length 2 from a vertex to itself?  
   Answer: 2 (out-and-back via either of the two neighbors).

9. **Tree leaves**: A tree on 12 vertices — how many edges, and how many leaves at minimum?  
   Answer: 11 edges; at least 2 leaves.

## Related

- Topic guide: `/topics/graphs/`
- Cheatsheet: [Counting](../cheatsheets/counting.md)
- Cheatsheet: [Number theory](../cheatsheets/number-theory.md)
- Cheatsheet: [Modular arithmetic](../cheatsheets/modular-arithmetic.md)
