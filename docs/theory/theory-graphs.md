# Theory — Graphs

## Purpose

Graphs model pairwise relationships between objects: vertices are objects, edges
are relationships. They underlie network, scheduling, routing and connectivity
questions, and give a visual language for many discrete-structures arguments.

## Notation

| Symbol | Meaning |
|---|---|
| `G = (V, E)` | graph with vertex set V and edge set E |
| `n = |V|`, `m = |E|` | number of vertices and edges |
| `uv` or `{u,v}` | undirected edge between u and v |
| `(u,v)` | directed edge from u to v |
| `deg(v)` | degree of v = number of incident edges (loops count twice) |
| `Kₙ` | complete graph on n vertices (every pair joined) |
| `N(v)` | neighbourhood of v = vertices adjacent to v |
| `u ~ v` | u adjacent to v (edge uv exists) |
| `d(u,v)` | shortest-path distance from u to v |
| `A` | adjacency matrix: Aᵢⱼ = 1 if edge, 0 otherwise |

## Core syllabus

### Basic graph concepts

- **Undirected vs directed (digraph):** edges have no direction, or a direction.
- **Simple graph:** no loops, no multiple edges between the same pair.
- **Multigraph:** multiple edges / loops allowed.
- **Subgraph:** graph contained in another (subset of vertices and edges).
- **Isomorphism:** two graphs "the same shape" — a bijection of vertices preserving edges.

### Degree and the handshaking lemma

- `deg(v)` counts incident edges. In a digraph: in-degree and out-degree.
- **Handshaking lemma:** Σᵥ deg(v) = 2m. Hence the number of odd-degree vertices is even.

### Paths, cycles, connectedness

- **Walk / path / trail:** sequence of vertices/edges; path = no repeated vertices.
- **Cycle:** closed path with no repeated vertices except start=end.
- **Connected:** every pair of vertices joined by a path. **Connected component:** maximal connected subgraph.
- **Bridge / cut-vertex:** edge/vertex whose removal disconnects the graph.

### Special families

- **Complete graph Kₙ:** all C(n,2) edges; every vertex degree n−1.
- **Bipartite graph:** vertices split into two parts, edges only across parts. Equivalent: no odd cycles.
- **Tree:** connected, acyclic, with n−1 edges for n vertices. Equivalent characterisations: connected with n−1 edges; acyclic with n−1 edges; exactly one path between any pair.
- **Eulerian:** closed walk using every edge exactly once (all degrees even, connected). **Hamiltonian:** cycle visiting every vertex exactly once (no simple necessary-and-sufficient test).

## Intuition & why

- **Handshaking lemma:** each edge contributes 2 to the degree sum (one at each endpoint), so Σdeg = 2m. Corollary: odd-degree vertices come in pairs.
- **Tree = n−1 edges:** a tree is "minimally connected" — remove any edge and it disconnects; add any edge and it creates a cycle. The n−1 count follows by induction: a leaf (degree 1) exists; remove it, apply induction.
- **Bipartite ⇔ no odd cycles:** walking alternates parts; an odd cycle would force a vertex to be in both parts.
- **Adjacency matrix powers:** (Aᵏ)ᵢⱼ = number of walks of length k from i to j. Good for counting paths/walks.

## Worked examples

**Example.** Handshaking lemma: a graph has 6 vertices of degrees 3,3,3,3,2,2. Find m.
- Σdeg = 3+3+3+3+2+2 = 16 = 2m → m = 8 edges. Number of odd-degree vertices = 4 (even) ✓.

**Example.** Is K₄ planar? Euler: v−e+f=2. K₄ has v=4, e=6 → f=4. Each face ≥3 edges → 2e ≥ 3f → 12 ≥ 12 ✓, so possible (K₄ is planar).

**Example.** Tree on 7 vertices has how many edges? n−1 = 6. Add one edge → exactly one cycle (unicyclic, 7 edges).

**Example.** Is a graph with degrees 5,5,5,5 on 5 vertices possible? Sum=20 even, but max degree on 5 vertices is 4 → impossible (degree 5 exceeds n−1=4).

## Connections

- Trees connect to recursion and induction (tree traversals, structural induction).
- Bipartite graphs connect to matchings and Hall's theorem.
- Adjacency matrices connect to linear algebra and counting walks.
- Graph colouring connects to scheduling and the four-colour theorem (extension).
- Isomorphism connects to canonical forms and automorphism groups.

## Common traps

- Assuming Σdeg even is sufficient for a graph to exist (need Erdős–Gallai / Havel–Hakimi for graphical sequences).
- Confusing Eulerian (edges exactly once) with Hamiltonian (vertices exactly once).
- Forgetting loops count twice in degree.
- Assuming a connected graph with n−1 edges is a tree — true, but must verify both connected AND acyclic (either one plus n−1 implies the other).

## Core vs extension

**Core:** vertices/edges, degree, handshaking lemma, paths/cycles, connectedness,
complete graphs, bipartite, trees (n−1 edges), Eulerian, isomorphism.
**Extension:** planarity & Euler formula, graph colouring, matchings/Hall,
Hamiltonian cycles, shortest paths (Dijkstra), minimum spanning trees (Kruskal/Prim),
network flow.

## Links
- Topic guide: `../../content/topics/graphs.md`
- Induction & recursion: `theory-induction-recursion.md`
- Counting: `theory-counting.md` (C(n,2) edges in Kₙ)
