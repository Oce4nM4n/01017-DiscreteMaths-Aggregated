# Graphs cheatsheet

## Glossary / Definitions

| Term (EN) | Term (DA) | Definition |
|---|---|---|
| Graph | en graf | $G=(V,E)$: vertices (toppe) $V$ and edges (kanter) $E$. |
| Simple graph | en enkel graf | No loops, no parallel edges. |
| Multigraph | en multigraf | Allows parallel edges. |
| Pseudograph | en pseudograf | Allows loops and parallel edges. |
| Directed graph | en orienteret graf | Edges have direction; arcs. |
| Degree | grad | $\deg(v)$: incident edges; loop counts 2. |
| Handshaking lemma | håndtrykslemma | $\sum_{v\in V}\deg(v) = 2\lvert E\rvert$. |
| Complete graph | en fuldstændig graf | $K_n$: all $\binom n2$ edges; degree $n-1$. |
| Bipartite graph | en bipartit graf | $V=V_1\cup V_2$ disjoint; every edge joins $V_1$ to $V_2$. |
| Complete bipartite | en fuldstændig bipartit graf | $K_{m,n}$: $mn$ edges; degrees $n$ and $m$. |
| Hypercube / $n$-cube | en hyperkube / $n$-kube | $Q_n$: $2^n$ vertices, degree $n$, $n2^{n-1}$ edges. |
| Path | en sti | Sequence of distinct vertices with consecutive edges. |
| Cycle | en cykel / kredsløb | Closed path; distinct vertices except start=end. |
| Connected | sammenhængende | Path between every pair of vertices. |
| Tree | et træ | Connected acyclic graph; $n$ vertices $\Rightarrow$ $n-1$ edges. |
| Euler circuit | en Eulerkredsløb | Uses every edge exactly once; returns to start. |
| Euler path | en Eulersti | Uses every edge exactly once; different start/end allowed. |
| Hamilton circuit | en Hamiltonkredsløb | Visits every vertex exactly once; returns to start. |
| Isomorphic | isomorfe | Bijection $V(G)\to V(H)$ preserving adjacency. |
| Planar graph | en plan graf | Drawable without edge crossings. |
| Adjacency matrix | tilstødende matrix | $n\times n$ matrix $A$ with $A_{ij}=1$ if edge $(i,j)\in E$, else $0$; symmetric for undirected graphs. |
| Adjacency list | tilstødende liste | For each vertex, a list of its neighbors; space $O(\lvert V\rvert+\lvert E\rvert)$. |
| Cut vertex | afskæringspunkt | Vertex whose removal increases the number of connected components. |
| Bridge | bro | Edge whose removal increases the number of connected components. |
| Connected components | forbundne komponenter | Maximal connected subgraphs; they partition $V$. |
| Distance / diameter | afstand / diameter | $d(u,v)$ = length of shortest path between $u,v$; diameter = $\max_{u,v} d(u,v)$. |

## Key theorems

| Theorem | Statement | When you need it |
|---|---|---|
| Handshaking lemma | $\sum_v\deg(v)=2\lvert E\rvert$; number of odd-degree vertices is even | Reject impossible degree sequences. |
| Maximum edges simple | $\lvert E\rvert \le \binom n2$ for simple graph on $n$ vertices | Bound edge count. |
| Complete graph $K_n$ | $\lvert E\rvert = \binom n2$, $\deg(v)=n-1$ | Standard reference graph. |
| Complete bipartite $K_{m,n}$ | $\lvert E\rvert = mn$, $\deg(v_1)=n$, $\deg(v_2)=m$ | Bipartite reference. |
| Bipartite degree sums | $\sum_{v\in V_1}\deg(v) = \sum_{v\in V_2}\deg(v) = \lvert E\rvert$ | Check consistency of bipartite degree sequences. |
| Hypercube $Q_n$ | $\lvert V\rvert=2^n$, $\lvert E\rvert=n2^{n-1}$, $\deg(v)=n$ | Standard family. |
| Tree edges | Connected acyclic $\Rightarrow$ $\lvert E\rvert = \lvert V\rvert - 1$ | Characterize trees. |
| Euler circuit | Connected + all degrees even | Closed trail using all edges. |
| Euler path | Connected + exactly 0 or 2 odd-degree vertices | Trail using all edges (not necessarily closed). |
| Dirac's theorem | $\deg(v)\ge n/2\ \forall v \Rightarrow$ Hamilton circuit exists | Sufficient (not necessary) for Hamilton cycle. |
| Gale–Ryser (bipartite) | $\sum d_1 = \sum d_2$, and for all $k$: $\sum_{i=1}^k d_1^{(i)} \le \sum_{j=1}^{n_2} \min(d_2^{(j)}, k)$ | Realize bipartite degree sequences. |
| Euler's formula (planar) | For connected planar graph: $\lvert V\rvert - \lvert E\rvert + \lvert F\rvert = 2$ | Relate vertices, edges, faces in a planar embedding. |
| Kuratowski's theorem | A graph is planar iff it contains no subdivision of $K_5$ or $K_{3,3}$. | Test whether a graph is planar. |
| Five color theorem | Every planar graph is 5-colorable: $\chi(G) \le 5$. | Upper bound on chromatic number for planar graphs. |
| Cayley's formula | Number of labeled trees on $n$ vertices = $n^{n-2}$. | Count labeled trees on a fixed vertex set. |
| Matrix-tree theorem | Number of spanning trees = any cofactor of the Laplacian matrix $L = D - A$. | Count spanning trees of a graph. |
| König's theorem | In a bipartite graph, size of maximum matching = size of minimum vertex cover. | Relate matching and covering in bipartite graphs. |

## Formula table

| Formula | Meaning / when to use |
|---|---|
| $\sum_{v\in V}\deg(v) = 2\lvert E\rvert$ | Handshaking lemma; find $\lvert E\rvert$ or reject sequence. |
| Number of odd-degree vertices is even | Quick rejection of degree sequence. |
| $\lvert E\rvert \le \binom n2 = n(n-1)/2$ | Max edges in simple graph. |
| $\lvert E(K_n)\rvert = \binom n2$, $\deg(v)=n-1$ | Complete graph stats. |
| $\lvert E(K_{m,n})\rvert = mn$ | Complete bipartite edge count. |
| $\sum_{V_1}\deg(v) = \sum_{V_2}\deg(v) = \lvert E\rvert$ | Bipartite degree sums equal. |
| $\lvert V(Q_n)\rvert=2^n$, $\lvert E(Q_n)\rvert=n2^{n-1}$, $\deg(v)=n$ | Hypercube stats. |
| $\lvert E\rvert = n-1$ for tree on $n$ vertices | Tree characterization. |
| Euler circuit: connected + all degrees even | Decide Euler circuit existence. |
| Euler path: connected + 0 or 2 odd degrees | Decide Euler path existence. |
| Dirac: $\deg(v)\ge n/2\ \forall v \Rightarrow$ Hamilton circuit | Sufficient condition for Hamilton cycle. |
| $G\cong H \iff \exists\phi:V(G)\to V(H)$ bijection preserving adjacency | Isomorphism definition. |
| Digraph: $\sum\deg^-(v)=\sum\deg^+(v)=\lvert E\rvert$ | Directed handshaking. |
| $\chi(G) \le \Delta(G)+1$ | Greedy coloring bound using max degree $\Delta(G)$. |
| $V-E+F=2$ | Euler's formula for connected planar graphs. |
| $n^{n-2}$ | Number of labeled trees on $n$ vertices (Cayley's formula). |
| $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$ | Powers of adjacency matrix count walks. |
| Spanning trees = any cofactor of Laplacian $L=D-A$ | Matrix-tree theorem. |
| $\lvert E\rvert \le 3\lvert V\rvert-6$ for $\lvert V\rvert\ge3$ | Necessary planar edge bound (not sufficient). |

## Identities & manipulation techniques

- **Handshaking lemma recipe**: Sum degrees, divide by 2 $\to$ edge count. If sum odd $\to$ impossible. Count odd-degree vertices; if odd count $\to$ impossible.
- **Degree sequence graphical test (Erdős–Gallai / Havel–Hakimi)**:
  1. Sort descending.
  2. Remove first $d$, subtract 1 from next $d$ entries.
  3. Repeat until all zero (graphical) or negative/not enough entries (not graphical).
- **Bipartite realization**: Sums must be equal. No degree in $V_1$ exceeds $\lvert V_2\rvert$, and vice versa. Then apply Gale–Ryser condition.
- **Euler vs Hamilton**: Euler counts **edges** (uses all edges); Hamilton counts **vertices** (visits all vertices). Don't confuse.
- **Euler criteria**: Must be connected. Circuit: all degrees even. Path: exactly 0 or 2 odd degrees. Two odd $\to$ path starts/ends at those vertices.
- **Dirac is sufficient only**: $C_5$ has Hamilton cycle but $\deg=2 < 5/2$. Never use Dirac to prove NON-existence.
- **Isomorphism**: Equal $|V|$, $|E|$, degree sequences are NECESSARY not sufficient. Check adjacency preservation.
- **Hypercube**: $Q_n$ is $n$-regular bipartite. Vertices = binary strings length $n$. Edges = differ in 1 bit. $|E|=n2^{n-1}$ (each edge counted at both ends).
- **Tree properties**: $|E|=|V|-1$. Exactly one path between any two vertices. Removing any edge disconnects.
- **Planar bounds**: For $|V|\ge3$, $|E|\le 3|V|-6$. Bipartite planar: $|E|\le 2|V|-4$.
- **Calculator**: `degree_sequence_is_graphical([2,2,3,3,3,3,3])` returns False (sum 19 odd). `hypercube_info(4)` returns vertices=16, edges=32, degree=4. `bipartite_degree_check([5,5,5,5], [4,4,4,4,4])` returns "Exists without multiple edges".
- **Adjacency matrix powers**: $(A^k)_{ij}$ = number of walks of length $k$ from vertex $i$ to vertex $j$. Use $A^2$ to find length-2 walks / common neighbors.
- **Digraph handshaking**: $\sum_{v}\deg^+(v) = \sum_{v}\deg^-(v) = \lvert E\rvert$; useful for consistency checks on directed degree sequences.
- **Bipartite iff no odd cycles**: A graph is bipartite exactly when it contains no cycle of odd length. Check cycles to test bipartiteness.
- **Tree characterizations**: Connected + $\lvert E\rvert = \lvert V\rvert-1$ $\Rightarrow$ tree; acyclic + $\lvert E\rvert = \lvert V\rvert-1$ $\Rightarrow$ tree.
- **Components via Laplacian**: Number of connected components = multiplicity of eigenvalue $0$ of the Laplacian $L=D-A$.

## Common exam traps

- Forgetting loop contributes 2 to degree.
- Dividing degree sum by 2 twice, or not dividing at all.
- Checking only even degree sum; sequence can still be non-graphical.
- Counting $\binom n2$ as vertices in $K_n$ instead of edges.
- Using $n^2$ for $K_{m,n}$ when $m\ne n$; edge count is $mn$.
- Applying bipartite handshaking to non-bipartite graph.
- Counting $Q_n$ edges as $n2^n$ instead of $n2^{n-1}$.
- Claiming tree has $n$ edges. Tree on $n$ vertices has $n-1$ edges.
- Forgetting connectivity for Euler criteria.
- Saying exactly two odd degrees required for any Euler path. Zero odd gives circuit (also a path).
- Treating Euler path as closed route. Non-circuit Euler path has different endpoints.
- Claiming Dirac is necessary. It is sufficient only.
- Treating equal degree sequences as proof of isomorphism. Non-isomorphic graphs can share degree sequence.
- Using undirected handshaking for directed graph. Directed has separate in/out sums.
- Allowing parallel edges when question says "simple graph".
- Confusing Euler path/trail (uses every **edge**) with Hamilton path/cycle (visits every **vertex**).
- Treating $\lvert E\rvert \le 3\lvert V\rvert-6$ as sufficient for planarity — it is only necessary; some graphs satisfy it yet are non-planar.
- Counting $K_n$ edges as $n(n-1)$ instead of $\binom n2 = n(n-1)/2$.
- Confusing cut vertex (removing a **vertex** disconnects) with bridge (removing an **edge** disconnects).
- Using Dirac's theorem to prove a graph has NO Hamilton cycle — Dirac is sufficient only, never necessary.
- Assuming adjacency matrix powers count paths; they count **walks** (vertices/edges may repeat).

## Quick self-check

1. **Handshaking**: Degree sequence $2,2,3,3,3,3,3$. Possible?  
   Answer: Sum = 19 (odd) $\to$ NO. Also 5 odd degrees (must be even).

2. **Euler**: Connected graph degrees $4,4,4,3,3$.  
   Answer: Two odd $\to$ Euler PATH (not circuit). Not necessarily Hamilton.

3. **Hypercube**: $Q_4$ vertices, edges, degree?  
   Answer: $2^4=16$, $4\cdot2^3=32$, degree 4.

4. **Bipartite**: $V_1$ degrees $[5,5,5,5]$, $V_2$ degrees $[4,4,4,4,4]$. Realizable?  
   Answer: Sums: $20=20$. Max degree 5 $\le \lvert V_2\rvert=5$; max 4 $\le \lvert V_1\rvert=4$. Gale–Ryser passes $\to$ Yes, simple bipartite exists.

5. **Calculator**: `bipartite_degree_check([5,5,5,5], [4,4,4,4,4])` returns "Exists without multiple edges".

6. **Adjacency matrix**: For graph with edges $\{(1,2),(2,3),(1,3)\}$ on vertices $\{1,2,3\}$, what is $(A^2)_{13}$?  
   Answer: Walks of length 2 from 1 to 3: $1\to2\to3$ only $\to$ $(A^2)_{13}=1$.

7. **Planar bound**: Can a simple planar graph on 5 vertices have 12 edges?  
   Answer: Bound $\lvert E\rvert \le 3\lvert V\rvert-6 = 15-6=9$. Since $12>9$, NO — not planar.

8. **Tree characterization**: Connected graph on 7 vertices with 6 edges — is it a tree?  
   Answer: Yes. Connected + $\lvert E\rvert=\lvert V\rvert-1$ $\Rightarrow$ tree.

9. **Cayley**: Number of labeled trees on 4 vertices?  
   Answer: $4^{4-2}=4^2=16$.

10. **Bipartite test**: Triangle graph $K_3$ — bipartite?  
    Answer: No. Contains odd cycle (3-cycle); bipartite iff no odd cycles.

## Related

- Topic guide: `/topics/graphs/`
- Topic: `/topics/relations/` (Hasse diagrams)
- Guide: `/guides/euclidean-algorithm/` (not directly, but good for structure)
- Exam index: `/exams/`
- Calculator: `/calculators/`
