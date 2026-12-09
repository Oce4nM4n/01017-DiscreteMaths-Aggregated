# Theory — Graphs

## Purpose

A graph is a mathematical structure that models **pairwise relationships** between objects. The objects are called **vertices** (or nodes), and the relationships are called **edges**. Graphs are everywhere: roads and cities, social networks, web pages and links, circuits, dependencies between tasks, molecules, and more.

Graphs give us a visual and formal language for asking questions like: *Can you get from here to there? What's the shortest route? Is there a cycle? Can this be drawn without crossing edges? What's the minimum number of colours needed?* They are central to discrete mathematics because they connect counting (how many edges?), logic (isomorphism), induction (tree proofs), and algorithms (shortest paths, spanning trees).

---

## Notation

| Symbol | Meaning (plain English) |
|---|---|
| `G = (V, E)` | a graph with vertex set V and edge set E |
| `n = |V|` | number of vertices (order of the graph) |
| `m = |E|` | number of edges (size of the graph) |
| `uv` or `{u,v}` | an undirected edge between vertices u and v |
| `(u,v)` or `u→v` | a directed edge (arc) from u to v |
| `deg(v)` | degree of v = number of edges incident to v (loops count twice) |
| `deg⁺(v)`, `deg⁻(v)` | out-degree and in-degree in a directed graph |
| `N(v)` | neighbourhood of v = vertices adjacent to v |
| `u ~ v` | u is adjacent to v (an edge uv exists) |
| `d(u,v)` | shortest-path distance from u to v (number of edges) |
| `Kₙ` | complete graph on n vertices (every pair joined by an edge) |
| `A` | adjacency matrix: Aᵢⱼ = 1 if edge between i and j, 0 otherwise |
| `u - v` | a path from u to v |
| `u` is a leaf | a vertex of degree 1 |

---

## Core syllabus

### Basic types of graphs

- **Undirected graph:** edges have no direction; `uv` is the same as `vu`.
- **Directed graph (digraph):** edges have direction; `(u,v)` differs from `(v,u)`.
- **Simple graph:** no loops (edge from a vertex to itself) and no multiple edges between the same pair.
- **Multigraph:** multiple edges between the same pair and/or loops are allowed.
- **Subgraph:** a graph `H = (W, F)` where `W ⊆ V` and `F ⊆ E` (restricted to edges with both endpoints in W).
- **Isomorphism:** two graphs G and H are isomorphic ("same shape") if there is a bijection `f : V(G) → V(H)` such that `uv` is an edge in G iff `f(u)f(v)` is an edge in H. Isomorphic graphs look different but have identical structure.

### Degree and the handshaking lemma

- `deg(v)` counts how many edges touch vertex v. A loop at v contributes 2 to `deg(v)` (one for each "end" of the loop).
- In a digraph, `deg⁺(v)` counts outgoing arcs and `deg⁻(v)` counts incoming arcs.
- **Handshaking lemma:** `Σ_{v∈V} deg(v) = 2m`. Every edge contributes exactly 2 to the degree sum (one at each endpoint).
- **Corollary:** the number of vertices with odd degree is even (because the sum of degrees is even, odd degrees must pair up).

### Paths, cycles, and connectedness

- **Walk:** a sequence of vertices `v₀, v₁, …, vₖ` where consecutive vertices are adjacent; vertices and edges may repeat.
- **Trail:** a walk with no repeated edges.
- **Path:** a walk with no repeated vertices.
- **Cycle:** a closed path with no repeated vertices except the first = last.
- **Connected (undirected):** every pair of vertices is joined by a path.
- **Connected component:** a maximal connected subgraph — a "piece" of the graph that's internally connected but separate from the rest.
- **Bridge:** an edge whose removal increases the number of connected components.
- **Cut-vertex (articulation point):** a vertex whose removal disconnects the graph.

### Special families of graphs

- **Complete graph Kₙ:** every pair of distinct vertices is joined by an edge. Has `C(n,2) = n(n−1)/2` edges; every vertex has degree `n−1`.
- **Bipartite graph:** vertices split into two parts X and Y, with edges only between X and Y (never within a part). Equivalent characterisation: a graph is bipartite iff it contains **no odd cycles**.
- **Tree:** connected and acyclic (no cycles). Key facts:
  - A tree on n vertices has exactly `n−1` edges.
  - Equivalent characterisations: (a) connected with n−1 edges; (b) acyclic with n−1 edges; (c) exactly one path between any pair of vertices.
  - Every tree with n ≥ 2 has at least two leaves (degree-1 vertices).
- **Eulerian graph:** connected graph with a closed walk using every edge exactly once (an Euler circuit). Characterisation: connected and **every vertex has even degree**.
- **Hamiltonian graph:** graph with a cycle visiting every vertex exactly once (a Hamiltonian cycle). **No simple necessary-and-sufficient test is known** — this is a hard problem.

---

## Intuition & why — building from fundamentals

**Handshaking lemma:** Imagine everyone at a party shakes hands. Count total handshakes by summing each person's handshake count: each handshake involves exactly 2 people, so it gets counted twice (once for each participant). Hence `Σ deg(v) = 2m`. The corollary about odd-degree vertices follows because if you sum an even number (2m) and all the even degrees, the remaining odd degrees must sum to an even number — and a sum of odd numbers is even only if there's an even count of them.

**Tree = n−1 edges:** Think of a tree as "minimally connected" — connected but with no redundant edges. Remove any edge and it disconnects; add any edge and you create a cycle. The `n−1` count follows by induction: every tree has a leaf (degree 1). Remove that leaf and its edge; you get a smaller tree. By induction it has `(n−1)−1 = n−2` edges, so the original had `n−1`.

**Bipartite ⇔ no odd cycles:** In a bipartite graph, walking along an edge always switches parts. To return to your starting vertex you need an even number of steps (even cycle). An odd cycle would force you to end in the opposite part from where you started — impossible if you're back at the start. So odd cycles cannot exist.

**Adjacency matrix powers:** `(Aᵏ)ᵢⱼ` counts the number of walks of length k from vertex i to vertex j. This is because each matrix multiplication extends walks by one edge, summing over all intermediate vertices. This connects graph theory to linear algebra and lets you count walks without drawing them.

**Why Eulerian needs all even degrees:** In a closed walk using every edge once, every time you enter a vertex you must leave it (using a different edge). So edges at each vertex get used in pairs (in, out) — degree must be even. The start=end vertex also pairs up (final arrival + initial departure).

---

## Worked examples

### Example 1 — Handshaking lemma

A graph has 6 vertices with degrees `3, 3, 3, 3, 2, 2`. How many edges?

Sum of degrees = `3+3+3+3+2+2 = 16`. By the handshaking lemma, `2m = 16`, so `m = 8` edges.

Check corollary: odd-degree vertices are the four degree-3 vertices — count is 4, which is even. ✓

### Example 2 — Is a degree sequence graphical?

Can a graph on 5 vertices have degrees `5, 5, 5, 5`?

Sum = 20 (even), so the handshaking lemma is satisfied. But in a simple graph on 5 vertices, the maximum degree is `n−1 = 4` (a vertex can connect to at most the other 4 vertices). Degree 5 is impossible. So **no such graph exists**.

Moral: `Σdeg` even is necessary but not sufficient — you also need `deg(v) ≤ n−1` for every v, and more refined conditions (Erdős–Gallai / Havel–Hakimi) for full verification.

### Example 3 — Tree edge count

A tree on 7 vertices has how many edges? `n−1 = 6` edges.

If you add one more edge (7 edges total), you create exactly one cycle — the graph becomes "unicyclic". If you remove any edge from the tree, it disconnects into two components.

### Example 4 — Complete graph K₄

K₄ has 4 vertices and every pair joined:
- Edges: `C(4,2) = 6`
- Every vertex degree: `n−1 = 3`

Is K₄ planar (drawable without crossings)? Yes. Using Euler's formula `v − e + f = 2` for a connected planar graph: `4 − 6 + f = 2`, so `f = 4`. Each face has at least 3 edges, and each edge borders 2 faces, so `2e ≥ 3f` → `12 ≥ 12` ✓. K₄ is planar (it can be drawn as a triangle with a central vertex connected to all three corners).

### Example 5 — Bipartite check

A graph has vertices `{1,2,3,4}` and edges `{(1,2),(2,3),(3,4),(4,1)}` — a 4-cycle.

Is it bipartite? Split into parts `{1,3}` and `{2,4}`. Edges go `1-2` (across), `2-3` (across), `3-4` (across), `4-1` (across). No edge within a part. ✓ Bipartite. The cycle has length 4 (even) — consistent with "no odd cycles".

A triangle (3-cycle) is **not** bipartite — you can't 2-colour it without two adjacent vertices sharing a colour.

---

## Connections — how this topic links to the rest of the course

- **Counting:** `C(n,2)` edges in Kₙ; counting trees (Cayley's formula: `n^(n−2)` labelled trees on n vertices — extension).
- **Relations:** a graph is a relation on its vertex set; adjacency is symmetric for undirected graphs.
- **Induction & recursion:** tree proofs use induction (remove a leaf); recursion appears in tree traversals.
- **Matrices:** adjacency matrix powers count walks — connects to linear algebra.
- **Algorithms (extension):** shortest paths (Dijkstra), minimum spanning trees (Kruskal/Prim), graph colouring, maximum flow.
- **Euler formula (extension):** `v − e + f = 2` for connected planar graphs — planarity and the four-colour theorem.

---

## Common traps — mistakes and how to avoid them

| Trap | Why it's wrong | How to avoid |
|---|---|---|
| Assuming `Σdeg` even ⇒ graph exists | Even sum is necessary, not sufficient (degree 5 on 5 vertices example). | Also check `deg(v) ≤ n−1`; use Erdős–Gallai for full check. |
| Confusing Eulerian with Hamiltonian | Eulerian = every **edge** once; Hamiltonian = every **vertex** once. | Remember: Eulerian = edges (all even degrees); Hamiltonian = vertices (no simple test). |
| Forgetting loops count twice | A loop contributes 2 to degree, not 1. | Count each loop as 2 at its vertex. |
| Assuming connected + n−1 edges ⇒ tree | True, but you must verify both conditions; either connected-with-n−1 OR acyclic-with-n−1 suffices, but don't assume one from the other without checking. | Verify the graph is connected AND has n−1 edges (or acyclic AND n−1). |
| Thinking all cycles make a graph non-bipartite | Only **odd** cycles break bipartiteness; even cycles are fine. | Check for odd cycles specifically. |
| Misapplying handshaking lemma to digraphs | In digraphs, `Σ deg⁺ = Σ deg⁻ = m` (each edge contributes 1 out and 1 in). | Use the digraph version for directed graphs. |

---

## Core vs extension

**Core syllabus (examined):**
- Vertices, edges, undirected vs directed
- Simple graphs, multigraphs, subgraphs, isomorphism
- Degree; handshaking lemma; odd-degree corollary
- Walks, paths, trails, cycles; connectedness; components
- Complete graphs Kₙ; bipartite graphs (no odd cycles)
- Trees: connected + acyclic, n−1 edges, equivalent characterisations
- Eulerian graphs (all degrees even, connected)
- Hamiltonian graphs (definition only; no simple test)

**Extension (useful, not usually examined in depth):**
- Planarity and Euler's formula `v − e + f = 2`
- Graph colouring and the four-colour theorem
- Matchings and Hall's theorem
- Shortest paths (Dijkstra); minimum spanning trees (Kruskal, Prim)
- Network flow (max-flow min-cut)
- Cayley's formula for counting labelled trees
- Adjacency matrix eigenvalues and spectral graph theory

---

## Links

- Topic guide: `../../content/topics/graphs.md`
- Induction & recursion: `theory-induction-recursion.md`
- Counting: `theory-counting.md` (C(n,2) edges in Kₙ)
- Relations: `theory-relations.md` (graphs as relations)
- Simulation: `../../content/simulations/sim-adjacency.html`
