# 01017 Discrete Mathematics — Exam-priority key points

Master exam-priority revision list for the 01017 Discrete Mathematics exam, organised by the 13 course weeks. It contains **54 must-know bullets** with IDs `W01-B1` … `W13-B4`, exactly matching the bullet IDs used in `docs/exam-cross-reference.md` and `.work/assignments.py`. Every bullet carries LaTeX (`$...$`), an "Exam evidence" line naming the papers and question ids that examine it (computed from `.work/assignments.py` over all 240 questions in the 8 banks: E16 20, E19 26, E20 51, E21 50, E23 38, E24 26, E25 21, Sample2011 8), and a "Red flags" list of the classic mistakes the exams exploit. Frequency tables are computed from the same source, and the file is verified by `.work/verify_key_points.py` (240/240 qids mapped exactly once).

## W01 — Logic and proofs (70 questions · 8 papers)

Week 1 covers propositional and predicate logic: formalising English statements, implications and biconditionals, quantifier order and equivalences, truth tables and validity, well-formed formulas, substitution, semantic tableau, and knights-and-knaves style puzzles. It is the largest topic on the exam (70 of 240 questions) and appears in every single paper, so it is the highest-priority revision area.

- **W01-B1** — Formalise English statements as implications $P \Rightarrow Q$ and biconditionals $P \Leftrightarrow Q$; an implication is false only when $P$ is true and $Q$ is false, and $P \Rightarrow Q$ is equivalent to its contrapositive $\neg Q \Rightarrow \neg P$ but never to its converse. Formalise quantifier statements such as $\forall x\,(P(x) \Rightarrow Q(x))$ and $\neg \exists x\,(P(x) \land \neg Q(x))$.
- **W01-B2** — Build truth tables to test validity (tautology): a formula is valid iff it is true under every valuation $v : \{p_1,\dots,p_n\} \to \{\top,\bot\}$ of its propositional variables.
- **W01-B3** — Quantifier order matters: $\exists y\,\forall x \;\Rightarrow\; \forall x\,\exists y$ is valid, but the converse swap $\forall x\,\exists y \to \exists y\,\forall x$ is not (over $\mathbb R$, $\forall x\,\exists y\,(x \ge y)$ is true while $\exists y\,\forall x\,(x \ge y)$ is false).
- **W01-B4** — Quantifiers of the same kind commute: $\forall x\,\forall y \equiv \forall y\,\forall x$ and $\exists x\,\exists y \equiv \exists y\,\exists x$; mixed quantifiers do not in general, and $\forall x\,\exists y$ is not equivalent to $\forall y\,\exists x$.
- **W01-B5** — $\forall x\,\exists y$ and $\exists y\,\forall x$ are not equivalent (check the domain: over $\mathbb R$ versus over $\mathbb N$ the truth of $x \ge y$ statements differs), and $\forall x\,\exists y \not\equiv \forall y\,\exists x$.
- **W01-B6** — Well-formed formulas: distinguish terms from predicates — a predicate cannot stand in a term position, so for a ternary predicate $R(x,y,z)$ each argument must be a variable or constant term.
- **W01-B7** — Open vs closed formulas: $P(x)$ with free $x$ is open and has no truth value until $x$ is bound ($\forall x\,P(x)$) or assigned a value.
- **W01-B8** — Substitution and variable capture: $A[y/x]$ and $A[x/y]$ differ, and substituting a term that contains a bound variable captures it — rename bound variables before substituting.
- **W01-B9** — Semantic tableau rules: a closed branch ($\times$, contradiction) means the set is unsatisfiable / the formula is a semantic consequence; an open branch means satisfiable. Know the rules $\exists F$ on $\bot$, $\leftrightarrow F$, $\forall F$, $\to T$, $\to F$, $\land F$, $\lor T$ split, and the $\exists F$/$\forall F$ freshness conditions.
- **W01-B10** — Knights and knaves: formalise each inhabitant's statement as a proposition linking their type to the truth of what they say, e.g. "$\text{knight}(A) \equiv S_A$".
- **W01-B11** — Formalise nested-quantifier English: "all who love someone love themselves" is $\forall x\,((\exists y\,L(x,y)) \Rightarrow L(x,x))$; "no human loves all humans" is $\neg\exists x\,\forall y\,L(x,y)$; "$\pi$ is not rational" is $\neg\exists p,q\in\mathbb Z\,(q\ne0 \land \pi=p/q)$; positive rationals in lowest terms use $\gcd(a,b)=1$.
- **W01-B12** — Count propositional formulas and tautologies over $n$ variables (formulas are finite strings, so the count is finite; there are $2^n$ valuations to check).
- **W01-B13** — Relatively prime: three equivalent forms — $\gcd(a,b)=1$; $\exists s,t\,(sa+tb=1)$ (Bézout); and $a\mid bc \Rightarrow a\mid c$ (Euclid's lemma consequence).

**Exam evidence:** Examined in all 8 papers — E16 q1–q14 (14), E19 q1,q2,q6–q13,q27 (11), E20 q1–q20,q27 (21), E21 q1,q2,q3,q5,q17–q25,q29,q30 (15), E23 q10 (1), E24 q24 (1), E25 q6,q9,q12 (3), Sample2011 q5–q8 (4): 70 of 240 questions.

**Red flags:**
- Treating $\forall x\,\exists y$ and $\exists y\,\forall x$ as interchangeable, or swapping mixed quantifiers without checking validity.
- Converse error: assuming $P \Rightarrow Q$ gives $Q \Rightarrow P$.
- Negating $\forall x\,\exists y\,P(x,y)$ as $\exists x\,\forall y\,\neg P(x,y)$ — correct negation is $\exists x\,\forall y\,\neg P(x,y)$ only after switching both quantifiers; don't forget to switch.
- Tableau: missing the freshness condition for $\exists F$/$\forall F$, or declaring an open branch closed.

## W02 — Logic and sets (23 questions · 3 papers)

Week 2 combines logic with sets: subset inclusion proofs, set algebra (union, intersection, difference, complement, De Morgan), cardinality of unions and products, and power sets. Set questions cluster in E20 and E21, with logical equivalence tested in E19.

- **W02-B1** — Prove $A \subseteq B$ by taking an arbitrary element $x \in A$ and deducing $x \in B$; element order matters for tuples, never for plain sets.
- **W02-B2** — Cardinality rules: $|A \cup B| = |A| + |B| - |A \cap B|$ and $|A \times B| = |A|\,|B|$.
- **W02-B3** — $A \setminus B = A \cap \overline B$; an element of $A \setminus B$ must fail membership in $B$ ($x \in A \land x \notin B$), so $(A \setminus B) \cap B = \emptyset$.
- **W02-B4** — Set identities via logic: De Morgan's laws $\overline{A \cup B} = \overline A \cap \overline B$ and $\overline{A \cap B} = \overline A \cup \overline B$, and $A \cap B = A \setminus (A \setminus B)$; test suspect identities with a counterexample.
- **W02-B5** — Power set: $\mathcal P(A)$ has $2^{|A|}$ elements; take care with "power set of intermediate sets" and with $\emptyset \in \mathcal P(A)$ versus $\emptyset \subseteq A$.

**Exam evidence:** Examined in 3 papers — E19 q4,q5 (2), E20 q21–q26 (6), E21 q4,q6–q16,q26–q28 (15): 23 of 240 questions.

**Red flags:**
- Confusing $\in$ (element of) with $\subseteq$ (subset of): $\emptyset \subseteq A$ always, but $\emptyset \in A$ only if $A$ explicitly contains the empty set.
- Assuming $A \setminus B = B \setminus A$ or distributivity where it fails — always check a suspect identity with a counterexample.
- Miscounting $|A \cup B|$ by forgetting to subtract $|A \cap B|$.

## W03 — Sets and functions (12 questions · 3 papers)

Week 3 covers functions: domain, codomain, well-definedness, injectivity, surjectivity, bijection, composition, and set expressions. Questions appear in E23, E24 and E25 — classify functions across five parts, spot non-well-defined definitions, and manipulate set expressions.

- **W03-B1** — A function $f: A \to B$ is well defined only if every input has exactly one output in the stated codomain (e.g. $f:\mathbb Z \to \mathbb N$ with $f(0) = -1$ is not well defined).
- **W03-B2** — Classification: injective ($f(x)=f(y) \Rightarrow x = y$), surjective ($\forall b\in B\,\exists a\in A\,(f(a)=b)$), bijective (both) — e.g. $f:\mathbb N\to\mathbb N$, $f(x)=x+1$ is injective not surjective; $f(x)=\lfloor x/2 \rfloor$ is surjective not injective.
- **W03-B3** — $\emptyset$ as an element vs as a subset: $\emptyset \in A$ means the empty set is a member of $A$; $\emptyset \subseteq A$ is true for every set $A$.
- **W03-B4** — Set expressions: $(B \setminus A) \cup (C \setminus A) = (B \cup C) \setminus A$ and $A \cap (B \setminus C) = A \cap B \cap \overline C$; count "elements in exactly two of $A,B,C$".

**Exam evidence:** Examined in 3 papers — E23 q11–q16 (6), E24 q3,q16 (2), E25 q2,q3,q13,q18 (4): 12 of 240 questions.

**Red flags:**
- Declaring a function surjective when some codomain element is missed, or injective when two inputs collide — check the codomain, not just the image.
- Confusing $\emptyset \in \{\emptyset\}$ (true) with $\emptyset \notin \{\{1\}\}$ even though $\emptyset \subseteq \{1\}$ — distinguish element from subset.

## W04 — Congruences (28 questions · 7 papers)

Week 4 is modular arithmetic: meaning of $a \equiv b \pmod m$, modular inverses, linear congruences, cancellation, systems of two congruences, and the Chinese remainder theorem. Congruences appear in every paper except Sample2011, with heavy blocks in E20 and E21.

- **W04-B1** — $a \equiv b \pmod m$ means $m \mid (a-b)$; the inverse of $a$ modulo $n$ exists exactly when $\gcd(a,n)=1$ (e.g. $3^{-1} \equiv 6 \pmod{17}$ since $3 \cdot 6 = 18 \equiv 1$; 4 has no inverse mod 8 since $\gcd(4,8)=4$).
- **W04-B2** — System of two congruences by substitution: solve $2x \equiv a \pmod 6$ together with $x \equiv 7 \pmod{14}$; parity can kill solubility ($a=1$ no solution, $a=2$ solution).
- **W04-B3** — Linear congruence $ax \equiv b \pmod n$: solutions exist iff $d=\gcd(a,n)$ divides $b$; then divide by $d$ and reduce the modulus to $n/d$ (e.g. $14x \equiv 2 \pmod{91}$ has no solution, $14x \equiv 35 \pmod{91}$ does). Cancellation of $c$ requires $\gcd(c,m)=1$ — factor 2 cannot be cancelled unless $\gcd(2,m)=1$.
- **W04-B4** — Chinese remainder theorem applies directly to pairwise-coprime moduli: systems such as $x \equiv 2 \pmod 5,\; x \equiv 5 \pmod 7$ or $2,5,9$ (three congruences) have a unique solution modulo the product.

**Exam evidence:** Examined in 7 papers — E16 q18 (1), E19 q19,q20 (2), E20 q40–q46 (7), E21 q39,q40,q41,q45–q48 (7), E23 q5,q6,q7,q9,q18 (5), E24 q7,q8,q15,q22 (4), E25 q11,q16 (2): 28 of 240 questions.

**Red flags:**
- Cancelling a factor that is not coprime to the modulus.
- Dividing a linear congruence without first checking $\gcd(a,n) \mid b$.
- Applying CRT to moduli that are not pairwise coprime without checking consistency.

## W05 — Number theory (26 questions · 7 papers)

Week 5: divisibility, Euclid's algorithm and the extended Euclidean algorithm (Bézout coefficients $sa+tb=\gcd(a,b)$), Euclid's lemma, $\gcd\cdot\mathrm{lcm}=ab$, Euler's totient $\phi(pq)=(p-1)(q-1)$, and $\Omega(n)$ (prime factors with multiplicity, completely additive). Number theory is a major block of E20 (10 questions).

- **W05-B1** — Divisibility facts and traps: $a\mid b \land a\mid c \not\Rightarrow (b\mid c) \lor (c\mid b)$; $n^2 > n$ for infinitely many $n$; bounds of the form $f(n) \le n$; $f(k)=17$ is not a power of 2, and $f(a+b)=f(a)+f(b)$ is generally false (e.g. $f(n)=2^{v_2(n)}$).
- **W05-B2** — Extended Euclidean algorithm: repeatedly replace $(a,b)$ by $(b, a \bmod b)$ without changing the gcd; the last non-zero remainder is $\gcd(a,b)$, and back-substitution gives Bézout coefficients $\gcd(a,b)=sa+tb$ (e.g. for 110 and 38, $\gcd=2$, so $1=r\cdot110+s\cdot38$ is impossible).
- **W05-B3** — $\Omega(n)$: number of prime factors counted with multiplicity, completely additive ($\Omega(ab)=\Omega(a)+\Omega(b)$); $\Omega(8)=3$; $\Omega(a+b) \ge \Omega(a)+\Omega(b)$ is false.
- **W05-B4** — Euclid's lemma: $\gcd(a,b)=1 \Rightarrow (a\mid bc \Rightarrow a\mid c)$; also $a\mid b \land a\mid c \Rightarrow a\mid \gcd(b,c)$; $a^2 \mid \mathrm{lcm}(b,c)$ need not hold.
- **W05-B5** — $\gcd(a,b)\,\mathrm{lcm}(a,b)=ab$ and $\phi(pq)=(p-1)(q-1)$ for distinct primes $p,q$; possible gcd values under constraints such as $d^2 \mid ab$.

**Exam evidence:** Examined in 7 papers — E16 q17 (1), E20 q30–q39 (10), E21 q31,q32,q33,q42,q43,q44 (6), E23 q17,q19,q20 (3), E24 q1,q18,q25 (3), E25 q5 (1), Sample2011 q3,q4 (2): 26 of 240 questions.

**Red flags:**
- Assuming $a\mid b$ and $a\mid c$ lets you compare or divide $b$ and $c$.
- Writing the Bézout combination with the wrong sign or coefficient from the Euclid table.
- Using $\phi(pq)=(p-1)(q-1)$ when $p$ and $q$ are not distinct primes.

## W06 — Congruences and induction (0 questions · 0 papers)

Week 6 combines CRT-style congruence systems with induction, but no exam questions sit directly in week 6 — its content is examined under W04 (congruences, including CRT) and W07 (induction proofs). Revise W04-B4 and W07-B1/B2 instead of a separate week-6 list.

**Exam evidence:** No dedicated questions (0 of 240); content examined via W04 congruences/CRT (E16–E25) and W07 induction (E16, E19, E21, E23, E24, E25).

**Red flags:**
- Treating week 6 as skippable — CRT systems and induction proof structure reappear in the W04 and W07 questions of multiple papers.

## W07 — Induction and recursion (18 questions · 6 papers)

Week 7: induction proofs (base case, precise induction hypothesis, an inductive step that actually uses the hypothesis), ordering induction proof fragments, and recursively defined functions and sequences (compute values, closed forms, recurrence steps, telescoping sums, domino-tiling Fibonacci recurrence). Strong in E21 (5 fragment-order questions) and E23 (4).

- **W07-B1** — Evaluate a recursively defined function (compute $a_5$, telescoping sums, domino tiling via $F_{n+1}=F_n+F_{n-1}$); every recursive rule must reduce the argument so evaluation terminates.
- **W07-B2** — Induction proof of a closed form: state the base case, the induction hypothesis, and one deduction that uses it; order proof fragments correctly (e.g. $\sum_{k=1}^n k^2$, $f(n)=n/(n+1)$, $\sum_{k=1}^n k\cdot k! = (n+1)!-1$, graph-edge induction).

**Exam evidence:** Examined in 6 papers — E16 q15,q16 (2), E19 q16,q17,q18 (3), E21 q34–q38 (5), E23 q1–q4 (4), E24 q23 (1), E25 q7,q10,q15 (3): 18 of 240 questions.

**Red flags:**
- Forgetting the base case, or writing an inductive step that never invokes the induction hypothesis.
- Shuffling proof fragments so the hypothesis is cited before it is stated.
- Confusing a recurrence with a closed form that fails to reproduce an initial value.

## W08 — Counting and pigeonhole (21 questions · 6 papers)

Week 8: elementary counting — product rule, combinations $\binom nk$, permutations, circular arrangements (fix one object, divide by rotational symmetry), derangements $D_n$, subsets by parity, and the pigeonhole principle. One of the largest topic blocks in E23 (8 questions) and E24 (6).

- **W08-B1** — Basic counts: choose cards by the product rule; subsets of size 20 from 80 are $\binom{80}{20}$; subsets with no element $>60$; even-sized subsets number $2^{79}$; placing $n+1$ balls into $n$ boxes with no empty box.
- **W08-B2** — Circular seating: fix one person then arrange the rest, dividing by rotational symmetry — $(n-1)!$ for $n$ people, or $\frac{(n-1)!}{2}$ if reversals are identified (20 people around a table); handle "A and B not opposite/not adjacent" by gap counting.
- **W08-B3** — Structural counting: a recurrence equal to $\binom n3$; cables to connect computers to printers; partial fractions $1/(1-4x^2)$ and the sequence coefficients they generate.
- **W08-B4** — Derangements $D_n$ (permutations with no fixed point): $D_6$; derangements of $1,\dots,7$ ending $1,2,3$ — via inclusion–exclusion.
- **W08-B5** — Pigeonhole: pairs summing to 16; no finite simple graph has all degrees distinct; a guarantee needs $|P| > |H|$ (more pigeons than holes), and sharpness means exhibiting the largest collection that still avoids the desired outcome.

**Exam evidence:** Examined in 6 papers — E19 q14 (1), E20 q28 (1), E23 q8,q25,q28,q32,q33,q34,q35,q36 (8), E24 q10,q13,q17,q19,q21,q26 (6), E25 q4,q14,q17 (3), Sample2011 q1,q2 (2): 21 of 240 questions.

**Red flags:**
- Forgetting to fix one object (or divide by $n$) in circular arrangements.
- Using $n!$ when derangements ("no fixed points") are required.
- Pigeonhole without sharpness — you must show the bound is attainable without the desired outcome.

## W09 — Binomial theorem (6 questions · 3 papers)

Week 9: the binomial theorem $(x+y)^n = \sum_k \binom nk x^{n-k}y^k$, the general term and coefficient extraction, coefficients from non-unit factors, and identities such as $n\,2^{n-1}=\sum_k k\binom nk$ and Vandermonde's identity with its summation range. Appears in E23, E24 and E25.

- **W09-B1** — Coefficient extraction: in $(2x+3y)^9$ the $x^7y^2$ term is $\binom 97\,2^7\,3^2\,x^7y^2$; solve the exponent equations for every variable, check the indices are valid, and remember the binomial coefficient factor (and the factors $2^7 3^2$) when extracting from a non-unit factor.
- **W09-B3** — Weighted identity: $n\,2^{n-1} = \sum_k k\binom nk$ (differentiate $(1+x)^n$ at $x=1$, or use $k\binom nk = n\binom{n-1}{k-1}$).
- **W09-B4** — Vandermonde identity: $\sum_k \binom rk \binom{s}{n-k} = \binom{r+s}{n}$; watch the summation range (e.g. $a=r-m$).

**Exam evidence:** Examined in 3 papers — E23 q24,q27 (2), E24 q11,q20 (2), E25 q1,q20 (2): 6 of 240 questions.

**Red flags:**
- Dropping the coefficients ($2^7 3^2$) when extracting $x^7y^2$ from $(2x+3y)^9$.
- Using the wrong index range in Vandermonde's sum.

## W10 — Inclusion–exclusion (6 questions · 4 papers)

Week 10: inclusion–exclusion for unions ("multiples of 6 or 9", union of four sets, subsets containing $R_1$ or $R_2$) and for forbidden patterns (permutations containing $ab$ or $bc$ but not $abc$): subtract singles, add pairs, subtract triples — alternating signs.

- **W10-B1** — Multiples of 6 or 9 / union of four sets: $|A \cup B| = |A| + |B| - |A \cap B|$, extended to four sets with alternating signs.
- **W10-B2** — Subsets containing $R_1$ or $R_2$: count each property, then subtract the intersection counted twice.
- **W10-B3** — Permutations with forbidden blocks: none of $AB,BC,CD$; contain $ab$ or $bc$ but not $abc$ — treat blocks as single objects and apply inclusion–exclusion over the block events.

**Exam evidence:** Examined in 4 papers — E19 q15 (1), E20 q29 (1), E23 q21–q23 (3), E24 q6 (1): 6 of 240 questions.

**Red flags:**
- Forgetting to add back the triple intersection — the signs must alternate.
- Counting "ab or bc" without excluding "abc" when the question says "but not $abc$".

## W11 — Relations (6 questions · 3 papers)

Week 11: relations on a set — reflexive, symmetric, antisymmetric, transitive; equivalence relations (exactly reflexive+symmetric+transitive) versus partial orders (reflexive+antisymmetric+transitive); partitions of $\mathbb Z\times\mathbb Z$; Hasse diagrams omit loops and every relation already implied by transitivity; well-orders. Appears in E23, E24 and E25.

- **W11-B1** — Check every property on every pair: reflexivity $\forall a\,(a\,R\,a)$ on the full set, symmetry on each related pair, transitivity on each composable pair; a relation is an equivalence iff RST and a partial order iff RAT (reflexive, antisymmetric, transitive).
- **W11-B3** — Partitions of $\mathbb Z\times\mathbb Z$; equivalence versus partial order; Hasse edges in a partial order / well-order diagram.

**Exam evidence:** Examined in 3 papers — E23 q29,q30,q31 (3), E24 q9,q14 (2), E25 q21 (1): 6 of 240 questions.

**Red flags:**
- Declaring a relation transitive after checking only one composable pair.
- Calling every equivalence relation a partial order — symmetry and antisymmetry pull in opposite directions on distinct related elements.

## W12 — Graphs and Cantor–Schröder–Bernstein (5 questions · 3 papers)

Week 12: graphs — the hypercube $Q_n$, complete graphs $K_{2n}$, degree sequences and the handshaking lemma, bipartite degree sums and existence — plus Cantor–Schröder–Bernstein: injections $f:A\to B$ and $g:B\to A$ imply a bijection $A\to B$, built constructively in layers. Appears in E23, E24 and E25.

- **W12-B1** — Hypercube $Q_n$: $2^n$ vertices, $n\,2^{n-1}$ edges, every vertex of degree $n$ (so $Q_4$ has 32 edges).
- **W12-B2** — Edges in $K_{2n}$ in three forms; handshaking: a degree sequence with odd sum cannot be the degree sequence of any graph.
- **W12-B3** — Bipartite degree sequences: degree sums must match on both sides, $\sum_{u\in U} d(u) = \sum_{v\in V} d(v) = |E|$, with degree bounds and the Gale–Ryser conditions.
- **W12-B4** — Bipartite graph existence from degree sums (e.g. $3n$ people at two tables of $n$ and $2n$); Cantor–Schröder–Bernstein: injections $f:A\to B$ and $g:B\to A$ give a bijection, constructed by layers (elements outside $g(B)$ use $f$, later layers use $g^{-1}$); verify the final map is well defined and one-to-one.

**Exam evidence:** Examined in 3 papers — E23 q26 (1), E24 q2,q4,q5 (3), E25 q19 (1): 5 of 240 questions.

**Red flags:**
- Odd sum of degrees — violates the handshaking lemma, so no such graph exists.
- Forgetting that bipartite degree sums must match on both sides.
- CSB: assuming the layer-constructed map is onto and one-to-one without checking the definition.

## W13 — Polynomials (19 questions · 7 papers)

Week 13: polynomials over a field — the polynomial Euclidean algorithm (last non-zero remainder is the gcd), Bézout $\gcd(f,g)=s\,f+t\,g$, monic normalisation, common roots iff $\gcd$ is non-constant, degree of the gcd, remainders, $x^n+1$ divisible by $x+1$ iff $n$ is odd, and multiplicity/double roots. One of the largest topics (19 questions), appearing in every paper except Sample2011.

- **W13-B1** — Polynomial Euclidean algorithm: divide repeatedly by the current remainder and keep the last non-zero remainder; track Bézout coefficients for $\gcd(f,g)=s\,f+t\,g$; normalise the gcd to be monic and scale $s,t$ consistently (e.g. $\gcd(x^3-1,\;x^3+2x^2+2x+1)$).
- **W13-B2** — $x^n+1$ is divisible by $x+1$ iff $n$ is odd (root test: $(-1)^n+1=0$).
- **W13-B3** — Common roots: $f$ and $g$ have a common root iff $\gcd(f,g)$ is non-constant; the number of common roots equals the number of distinct roots of the gcd.
- **W13-B4** — Multiplicity: a double root of $f$ is a root of both $f$ and $f'$, so shared roots of $f$ and $f'$ signal repeated factors.

**Exam evidence:** Examined in 7 papers — E16 q19,q20 (2), E19 q21–q26 (6), E20 q47–q51 (5), E21 q49,q50 (2), E23 q37,q38 (2), E24 q12 (1), E25 q8 (1): 19 of 240 questions.

**Red flags:**
- Returning a non-monic gcd or forgetting to scale $s,t$ after normalising the gcd.
- Stating "common root" when $\gcd(f,g)=1$ (a nonzero constant).
- Missing that a multiplicity-2 root appears in both $f$ and $f'$.

---

## Topic frequencies (computed)

Computed from `.work/assignments.py` over `content/exams/*.json` (240 questions, 8 banks):

| Topic | Questions | Papers |
|---|---:|---:|
| logic-and-proofs | 75 | 8 |
| congruences | 28 | 7 |
| number-theory | 26 | 7 |
| sets | 23 | 6 |
| polynomials | 19 | 7 |
| counting | 19 | 6 |
| induction-and-recursion | 18 | 6 |
| functions | 7 | 3 |
| inclusion-exclusion | 6 | 4 |
| binomial-theorem | 6 | 3 |
| relations | 6 | 3 |
| graphs | 5 | 3 |
| pigeonhole | 2 | 2 |
| **TOTAL** | **240** | **8** |

## Questions per week (computed)

| Week | Questions | Papers | Bullets | Topic(s) |
|---|---|---:|---:|---:|
| W01 | 70 | 8 | 13 | logic-and-proofs |
| W02 | 23 | 3 | 5 | logic-and-proofs, sets |
| W03 | 12 | 3 | 4 | sets, functions |
| W04 | 28 | 7 | 4 | congruences |
| W05 | 26 | 7 | 5 | number-theory |
| W06 | 0 | 0 | 0 | congruences + induction-and-recursion |
| W07 | 18 | 6 | 2 | induction-and-recursion |
| W08 | 21 | 6 | 5 | counting, pigeonhole |
| W09 | 6 | 3 | 3 | binomial-theorem |
| W10 | 6 | 4 | 3 | inclusion-exclusion |
| W11 | 6 | 3 | 2 | relations |
| W12 | 5 | 3 | 4 | graphs, cantor-schroeder-bernstein |
| W13 | 19 | 7 | 4 | polynomials |
| **TOTAL** | **240** | **8** | **54** | — |

## Top 20 for the last 24 hours

Ordered by papers covered and then by number of questions; these are the bullets with the widest exam coverage right now.

| Rank | Bullet | Questions | Papers covered | Why |
|---|---|---:|---|---|
| 1 | **W01-B1** | 21 | 8 (all papers) | Implication/iff formalisation and quantifier negation — the single most widely examined skill on the exam. |
| 2 | **W04-B1** | 14 | 6 | Modular inverse exists iff $\gcd(a,n)=1$ — needed in nearly every congruences question across six papers. |
| 3 | **W07-B2** | 13 | 6 | Induction closed-form proofs with correctly ordered fragments — six papers, incl. five fragment questions in E21. |
| 4 | **W13-B1** | 11 | 6 | Polynomial Euclidean algorithm + Bézout $\gcd(f,g)=s\,f+t\,g$ — the backbone of the polynomials topic in six papers. |
| 5 | **W08-B1** | 8 | 5 | Core counting (products, combinations, subsets) — the largest counting bullet, examined in five papers. |
| 6 | **W13-B3** | 6 | 5 | Common roots iff $\gcd$ non-constant — five papers, an instant check for root questions. |
| 7 | **W05-B2** | 8 | 4 | Extended Euclid table: last non-zero remainder + Bézout coefficients — four papers, incl. E20's table exercise. |
| 8 | **W08-B2** | 5 | 4 | Circular seating with reversal and not-opposite/not-adjacent constraints — four papers. |
| 9 | **W01-B11** | 4 | 4 | Nested-quantifier formalisation ("all who love someone love themselves", lowest-terms rationals) — four papers. |
| 10 | **W01-B9** | 25 | 3 (E19, E20, E21) | Tableau rules and open/closed branches — 25 questions concentrated in just three papers. |
| 11 | **W04-B3** | 7 | 3 | Linear congruence solvability ($\gcd\mid b$) and modulus reduction — three papers. |
| 12 | **W03-B2** | 6 | 3 | Injective/surjective/bijective classification — three papers. |
| 13 | **W05-B4** | 5 | 3 | Euclid's lemma and divisibility combinations — three papers. |
| 14 | **W07-B1** | 5 | 3 | Recursively defined functions and telescoping sums — three papers. |
| 15 | **W11-B1** | 5 | 3 | Relation properties RST/RAT and equivalence vs partial order — three papers. |
| 16 | **W03-B4** | 4 | 3 | Set-expression identities such as $(B\setminus A)\cup(C\setminus A)=(B\cup C)\setminus A$ — three papers. |
| 17 | **W04-B4** | 3 | 3 | CRT for pairwise-coprime moduli — three papers. |
| 18 | **W05-B5** | 3 | 3 | $\gcd\cdot\mathrm{lcm}=ab$ and $\phi(pq)=(p-1)(q-1)$ — three papers. |
| 19 | **W09-B1** | 3 | 3 | Coefficient extraction from $(2x+3y)^9$ — three papers. |
| 20 | **W02-B1** | 12 | 2 (E20, E21) | Subset-inclusion proofs via an arbitrary element — 12 questions across E20 and E21.
