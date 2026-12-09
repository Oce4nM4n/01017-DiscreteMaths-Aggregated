# Circular Seating

### Learner

counting principles. i have this problem: How many ways are there to seat four of a group of ten people around a circular table where two seatings are considered the same when everyone has the same immediate left and immediate right neighbor?

### Teacher

This is a circular permutation problem with a selection step. Before I probe your understanding, let me clarify the goal.

### Question

**Q:** What are you trying to achieve with this problem?

The learner chose: [object Object]

### Probe

**Q:** Suppose 4 distinct people are to be seated around a circular table. Two seatings are considered the same if each person has the same left and right neighbors. How many distinct seatings are there?

The learner answered incorrectly.

### Probe

**Q:** Take a specific seating of 4 people around a circle: A, B, C, D in clockwise order. Which of the following represents the SAME seating under the "same neighbors" rule?

The learner answered incorrectly.

### Probe

**Q:** The problem states: "two seatings are considered the same when everyone has the same immediate left and immediate right neighbor." What does this mean precisely?

The learner answered correctly.

### Probe

**Q:** Take the seating A, B, C, D in clockwise order. Under the "exact same left AND right neighbor" rule, which of these is the SAME seating?

The learner answered correctly.

### Probe

**Q:** Why does the circular permutation formula give (n-1)! instead of n! for n distinct people?

The learner answered incorrectly.

### Probe

**Q:** How many ways are there to choose 4 people from a group of 10?

The learner answered incorrectly.

### Probe

**Q:** In this problem, we first choose 4 people from 10, then seat them around a circle. Why does the choosing step use combinations (10C4) not permutations (10P4)?

The learner answered correctly.

### Probe

**Q:** Now put it together: How many ways are there to seat 4 of 10 people around a circular table (same neighbors = same seating)?

The learner answered correctly.

### Tool

*probe_done result delivered*

### Teacher

The probe is complete. You now solve the target problem correctly (1260), and I have a precise map of where each supporting concept stands — the teaching phase will build from there.

### Tool

*plan_init result delivered*

### Teacher

**The approach:** We'll build from three unconditional truths — the precise meaning of "same neighbors," the definitions of combinations vs permutations, and the multiplication principle — then derive the circular permutation formula in two equivalent ways (fix-one-person and divide-by-n) so the equivalence clicks. From there, the target problem becomes a direct application: choose 4 from 10 (combinations) × arrange 4 around a circle (3!) = 1260. We'll close with variants to lock in the structure.

The map shows the dependency graph. Each node is one reasoning step; we'll move through them one at a time, verifying each lands before building on it.

Confirm the plan, or ask for changes — then we begin at **same_neighbors**.

### Learner

i would like more information about circlular permutations. and also how combinations prevent .

### Tool

*plan_init result delivered*

### Tool

*plan_init result delivered*

### Teacher

**Revised plan** — expanded the two areas you flagged:

- **Circular permutations**: added *equivalence classes* (each circular seating = exactly n linear rotations) and *why reflections are distinct* (left vs right neighbor matters per the problem statement).
- **How combinations prevent overcounting**: added *overcount* (each k-subset appears k! times in nPk) and *divide_k* (dividing by k! removes the ordering).

The dependencies flow cleanly: same_neighbors → fix_one → equiv_classes → div_n (the two derivations now explicitly connected); comb_def + perm_def → overcount → divide_k → choose_step.

Confirm and we begin at **same_neighbors**.

### Learner

also consider the case of all possible seatings of 3n people into n seats when two seatings are same if the same left or right neigbor, and also the case when same neighbors irrespective of if its to the left or right.

### Tool

*plan_init result delivered*

### Teacher

**Updated plan** — added two generalization nodes you requested:

- **gen_ratio**: "Choose n from 3n people, seat around circle" → (3n)Cn × (n-1)! (direct generalization of the target)
- **reflection_eq**: "Same neighbors irrespective of left/right" (necklace problem) → divide by 2 for n > 2, since each arrangement pairs with its mirror image

Both branch from the target and feed into the final variants node.

Confirm and we begin at **same_neighbors**.

### Learner

continue

### Teacher

**Node: same_neighbors — The rule, precisely**

"Two seatings are considered the same when everyone has the same immediate left and immediate right neighbor."

This means: a seating is fully defined by, for each person, **who sits on their left** and **who sits on their right**. If two seatings give every person the exact same left neighbor AND the exact same right neighbor, they are the same seating — period.

Consequences:
- **Rotations are identical**: shifting everyone one seat clockwise preserves every person's left and right neighbors.
- **Reflections are distinct**: reversing the circle (mirror image) swaps each person's left and right neighbors — so it's a *different* seating under this rule.

This is our unconditional foundation. Everything else builds on it.

---

### Quiz

**Q:** Four people A, B, C, D sit around a table. Seating X: A, B, C, D clockwise. Seating Y: A, D, C, B clockwise (the mirror image). Are X and Y the same seating under the "same left AND right neighbor" rule?

The learner answered correctly.

### Learner

okay

### Teacher

**Node: fix_one — Fix one person, arrange the rest**

Now that rotations are identified as identical (same neighbors), we need a way to count distinct circular arrangements of *n* distinct people.

**Idea**: Since rotations don't create new seatings, we can **break the rotational symmetry by fixing one person's position arbitrarily**. Say we nail person A to the "north" seat. The remaining *n-1* people can now be arranged in the remaining seats *in order around the circle* — and every such linear arrangement of the remaining people gives a distinct circular seating (because A's position is fixed, no rotation can map one to another).

Number of ways to arrange *n-1* distinct people in a line: **(n-1)!**

That's the circular permutation formula.

For *n = 4*: fix A → arrange B, C, D in 3! = 6 ways around the circle.

---

### Quiz

**Q:** Using the "fix one person" method: how many distinct circular seatings of 5 distinct people are there?

The learner answered correctly.

### Teacher

**Node: equiv_classes — The equivalence-class view**

The "fix one person" method works, but there's a second, equally valid perspective that explains *why* the formula is (n-1)!.

Take all **n! linear arrangements** of n people in a row (seat 1, seat 2, ..., seat n). Now wrap the row into a circle by joining the ends. Every **rotation** of a given linear arrangement produces the *same* circular seating (same neighbors).

**Key fact**: Each distinct circular seating corresponds to **exactly n linear arrangements** — the n rotations of any one of them. No more, no less (assuming n > 1 and all people are distinct).

So the n! linear arrangements partition into equivalence classes of size n. Number of classes = n! / n = **(n-1)!**

This is the same result, derived by *dividing out* the overcount instead of *fixing* a reference point.

---

### Quiz

**Q:** For 4 distinct people around a circle, the 4! = 24 linear arrangements group into equivalence classes under rotation. How many linear arrangements are in each equivalence class?

The learner answered incorrectly.

### Quiz

**Q:** Same setup: 4 people, 24 linear arrangements grouped by rotation. Each equivalence class contains the rotations of one circular seating. How many linear arrangements are in ONE equivalence class? (Not the number of classes.)

The learner answered correctly.

### Teacher

**Node: div_n — The two derivations are equivalent**

We now have two paths to (n-1)!:

1. **Fix one person**: Anchor one person → arrange remaining n-1 linearly → **(n-1)!**
2. **Divide by n**: n! linear arrangements → each circular seating appears n times (rotations) → **n!/n = (n-1)!**

They are the same counting, just organized differently:
- Fixing a person *chooses one representative* from each equivalence class (the one where that person is in the "first" seat).
- Dividing by n *counts the classes* directly by quotient.

Both are unconditional once you accept: rotations = identical, and all n rotations of a distinct arrangement are distinct linear arrangements.

---

### Quiz

**Q:** Which statement best captures why "fix one person" and "divide by n" give the same result?

The learner answered correctly.

### Teacher

**Node: reflection — Why reflections are distinct (left ≠ right)**

The problem states: "two seatings are considered the same when everyone has the same immediate left **and** immediate right neighbor."

A reflection (mirror image) reverses the circle: clockwise becomes counterclockwise. This **swaps** each person's left and right neighbors.

- Original: A has left = D, right = B
- Reflected: A has left = B, right = D

Since the rule requires **both** left **and** right to match exactly, the reflection is a **different** seating. (If the problem said "same neighbors regardless of left/right," we'd divide by 2 for n > 2 — that's the *necklace* variant we'll cover later.)

This is why the circular permutation formula is (n-1)!, not (n-1)!/2.

---

### Quiz

**Q:** For n = 4 distinct people, how many circular seatings are there if reflections ARE considered the same (necklace problem)? If reflections are NOT considered the same (our problem)?

The learner did not know.

### Quiz

**Q:** Recap: For 4 distinct people, our problem (reflections distinct) gives (4-1)! = 6 seatings. If reflections are considered the same, each seating pairs with its mirror image. How many distinct seatings in the reflection-equivalent case?

The learner answered correctly.

### Teacher

**Node: comb_def — Combinations: unordered subsets**

A **combination** chooses a subset of k items from n distinct items where **order does not matter**. The set {A, B, C} is the same as {B, A, C} — it's just the collection.

Number of k-subsets from n:  
**nCk = n! / (k! (n-k)!) = (n × (n-1) × ... × (n-k+1)) / k!**

For our problem: choose 4 people from 10 → 10C4 = 10!/(4!6!) = (10×9×8×7)/(4×3×2×1) = 210.

This is an unconditional definition — it's what "choose" means when order is irrelevant.

---

### Learner

continue

### Teacher

**Node: perm_def — Permutations: order matters**

A **permutation** is a selection of $k$ objects from $n$ in which **order matters**.

Count it by building it left to right: $n$ choices for the first position, $n-1$ for the second, ... down to $n-k+1$ for the last.

$$nPk = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}$$

For $n=10, k=4$: $10P4 = 10 \cdot 9 \cdot 8 \cdot 7 = 5040$.

Note what the formula *does not* say: it never mentions $k!$. The ordering is already built into the product — each of the $k$ positions was filled independently. The formula is just "how many ordered rows can I build."

---

### Quiz

**Q:** How many ordered rows of length 4 can be built from 10 distinct people? And which formula gives that count?

The learner answered correctly.

### Teacher

**Node: comb_def — Combinations: order does not matter**

A **combination** is a selection of $k$ objects from $n$ in which **order does not matter**. The selection $\{A, B, C, D\}$ is the same selection no matter what order you wrote it down.

$$nCk = \frac{n!}{k!(n-k)!}$$

Where does the $k!$ come from? That's exactly the question you're asking, and it's the next node. For now, lock the definition and formula.

For $n=10, k=4$: $10C4 = \dfrac{10!}{4! \cdot 6!} = \dfrac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = \dfrac{5040}{24} = 210$.

---

### Quiz

**Q:** Which formula counts unordered selections of 4 people from 10, and what does it give?

The learner answered correctly.

### Teacher

**Node: overcount — Why permutations overcount subsets**

Here's the mechanism, concretely. Suppose the group of 4 people is $\{A, B, C, D\}$. How many of the 5040 ordered rows have *these exact four people* in them?

Every ordering of these four people in a row counts as one such row:

| | | | |
|---|---|---|---|
| A B C D | A B D C | A C B D | A C D B |
| A D B C | A D C B | B A C D | B A D C |
| B C A D | B C D A | B D A C | B D C A |
| C A B D | C A D B | C B A D | C B D A |
| C D A B | C D B A | D A B C | D A C B |
| D B A C | D B C A | D C A B | D C B A |

That's $4! = 24$ rows, and **all 24 describe the same selection**.

So: $10P4 = 5040$ counts each group of 4 people exactly **24 times**. That's the overcount. The number of *distinct* groups is $5040/24 = 210$.

The structure is now visible:

$$nCk = \frac{nPk}{k!}$$

Every unordered group was counted $k!$ times — once per ordering of its members. The $k!$ in the denominator of $nCk = n!/(k!(n-k)!)$ **is** that overcount factor, divided out.

---

### Quiz

**Q:** Suppose we count ordered selections of 4 people from 10 and get 5040. Exactly how many of those 5040 ordered selections correspond to one and the same group of 4 people, and why?

The learner answered correctly.

### Teacher

**Node: divide_k — The division removes exactly the duplicates**

Now watch the algebra of the correction:

$$nCk = \frac{nPk}{k!} = \frac{\dfrac{n!}{(n-k)!}}{k!} = \frac{n!}{k!(n-k)!}$$

The $k!$ sits there for a reason: it is the **size of the overcount** for each unordered group. Divide it out and each group is counted exactly once.

This is the same structural idea as the circular case, just transposed:

| | Count the wrong thing | Overcount factor | Corrected count |
|---|---|---|---|
| **Circular** | $n!$ linear arrangements | $n$ rotations per circle | $n!/n = (n-1)!$ |
| **Unordered selection** | $nPk$ ordered rows | $k!$ orderings per group | $nPk/k! = nCk$ |

In both cases: **you counted a bigger object than the one you wanted, and exactly k copies of each wanted object; divide by k.**

---

### Quiz

**Q:** Why does the combination formula $nCk = n!/(k!(n-k)!)$ contain a $k!$ in the denominator?

The learner answered correctly.

### Teacher

**Node: choose_step — Does order matter *at this step*?**

Now the decision procedure, which is what will keep you from defaulting to permutations.

When you hit a counting problem, split it into **steps**, and ask at each step: *does order matter here?*

For our problem, the two steps are:

1. **Choose 4 people from 10.** The seatings don't depend on *which order you chose them in* — $\{A,B,C,D\}$ and $\{D,C,B,A\}$ are the same pool of people to seat. → order does **not** matter → **$10C4 = 210$**.

2. **Seat those 4 around the table.** Now order matters *completely* — where each person sits determines their neighbors. → order matters → **circular permutation** → $3! = 6$.

The trap: "seat these people" contains the word *seat*, which smells like ordering, so you pull $10P4$ for the *selection* step. But the selection step isn't seating — the seating happens in step 2. The ordering lives entirely in step 2.

Equivalently: if you use $10P4$ for step 1, you're ordering people *twice* — once in the selection (pointlessly) and once in the seating (where it counts). The pointless first ordering is exactly the $k!$ overcount.

---

### Quiz

**Q:** Problem: In how many ways can you choose 2 books from a shelf of 8, if the order you pick them in doesn't matter, and then arrange both chosen books on a desk where left-to-right position DOES matter?

The learner answered correctly.

### Teacher

**Node: mult_principle — The multiplication principle**

When a task is done in **stages**, and every way of doing stage 1 can be paired with every way of doing stage 2, the total is the **product**:

$$\text{total} = (\text{ways for stage 1}) \times (\text{ways for stage 2})$$

The reasoning is a simple double count: list the outcomes as a grid — rows are stage-1 choices, columns are stage-2 choices — and every cell is one complete outcome.

For our problem the grid is:
- **Rows**: the 210 possible groups of 4 people ($10C4$)
- **Columns**: the 6 circular arrangements of 4 people ($3!$)
- **Cells**: $210 \times 6 = 1260$

Each complete outcome is a (group of 4, arrangement of that group) pair — and that's exactly what a seating is.

One warning about where multiplication fails: if the number of stage-2 options *depends on* the stage-1 choice, you don't get a plain product — you sum. (E.g., "seat 4 people at a table where some seats are already taken." We'll meet that in the variants.)

---

### Quiz

**Q:** Problem: In how many ways can you choose 2 people from 5 and then seat them at a round table with 2 fixed seats (so seatings are circular, rotations equivalent)?

The learner answered correctly.

### Teacher

**Node: target — The full solution**

Everything is now assembled. Two stages, one multiplication.

**Stage 1 — Choose the people.** Which 4 of the 10 will be seated? The order of choosing is irrelevant (the seating stage imposes its own order). Count = $\binom{10}{4} = \dfrac{10!}{4!\,6!} = 210$.

**Stage 2 — Arrange them around the table.** For a chosen set of 4, the distinct circular seatings (same left and right neighbors ⇒ rotations identified, reflections distinct) = $(4-1)! = 3! = 6$.

**Multiply:**
$$210 \times 6 = \boxed{1260}$$

Two ways to see why the circular reduction is $3!$ and not $4!$, both now yours: fix one of the 4 people to break the rotational symmetry and permute the other 3; or take all $4! = 24$ linear arrangements and divide by the 4 rotations of each circular seating.

---

### Quiz

**Q:** Problem: How many ways are there to seat 4 of a group of 10 people around a circular table, where two seatings are the same when everyone has the same immediate left and immediate right neighbor?

The learner answered correctly.

### Teacher

**Node: gen_ratio — The generalization: choose n from 3n**

Your added case: seat **3n** people, choosing **n** of them, around a circular table, same left/right neighbor rule.

The structure is identical — nothing in the reasoning changes, only the symbols:

- **Stage 1**: choose $n$ people from $3n$, order irrelevant → $\binom{3n}{n} = \dfrac{(3n)!}{n!(2n)!}$
- **Stage 2**: circular arrangement of those $n$ people → $(n-1)!$

$$\text{Answer} = \binom{3n}{n} \cdot (n-1)! = \frac{(3n)!}{n!(2n)!} \cdot (n-1)!$$

One simplification worth noticing: $(n-1)! = n!/n$, so

$$\binom{3n}{n}(n-1)! = \frac{(3n)!}{n!(2n)!}\cdot\frac{n!}{n} = \frac{(3n)!}{n\,(2n)!}$$

The $n!$ cancels — nice, but keep the two-stage form as your working method; it's easier to reason about and to adapt when conditions change.

**Check it against the original**: with 10 people choosing 4, the "3n choose n" pattern corresponds to $3n = 10$? Not exactly — the original isn't a 3n/n problem. But if we take $n = 4$, then $3n = 12$: choosing 4 of 12 → $\binom{12}{4} \times 3! = 495 \times 6 = 2970$.

---

### Quiz

**Q:** Problem: In how many ways can you choose $n$ people from a group of $3n$ and seat them around a circular table, where two seatings are the same when everyone has the same immediate left and immediate right neighbor?

The learner answered correctly.

### Teacher

**Node: reflection_eq — The variant: same neighbors regardless of left/right**

Now the second variant you asked about: seatings are the same if each person has the same **neighbors**, without caring which is on the left and which is on the right.

**What changes.** The rule now identifies an arrangement with its **mirror image**, on top of rotations. Each seating has $2n$ representatives among linear arrangements ($n$ rotations $\times$ 2 orientations) instead of $n$.

**The count:**
$$nCk \times \frac{n!}{2n} = \binom{n}{k} \times \frac{(n-1)!}{2} \quad (n > 2)$$

For a circle of $n$ people with reflections identified: $\dfrac{(n-1)!}{2}$.

**The caveat that matters**: this requires $n > 2$. 
- $n = 1$: one arrangement; $(1-1)!/2 = 1/2$ is nonsense.
- $n = 2$: two people on a circle — A's left and right neighbor are *both* B. The arrangement has no distinct mirror image (reflecting gives the same arrangement), so you must not divide by 2.

The reason: dividing by 2 assumes each arrangement has a *distinct* partner under reflection. That fails when the arrangement is its own mirror image. On a circle of $n \ge 3$ distinct people, no arrangement is its own mirror image (that would require the clockwise and counterclockwise neighbor of some person to coincide — only possible with $n \le 2$).

So the full answer for the reflection-equivalent variant of your $3n$-choose-$n$ problem:

$$\binom{3n}{n} \times \frac{(n-1)!}{2} \quad \text{for } n > 2$$

---

### Quiz

**Q:** Problem: In how many ways can you choose $n$ people from a group of $3n$ and arrange them around a circular table, where two seatings are the same if each person has the same neighbors *irrespective of left or right*? (Assume $n > 2$.)

The learner answered correctly.

### Teacher

Note on that last check: options A and C were mathematically the same number written two ways ($n!/(2n) = (n-1)!/2$), so that question was poorly built — a bad option set, not a bad answer. The answer was correct.

**Node: variants — Changing the conditions**

The method doesn't change when the conditions change; only the counts do. Three things you now know how to adjust:

**1. Drop the circular table → divide by nothing, use $n!$.**
Linear arrangements of 4 chosen people: $\binom{10}{4} \times 4! = 210 \times 24 = 5040$.
All 10 around the circle (no selection step): $(10-1)! = 9! = 362880$.

**2. Restrictions → the block method.**
If two particular people must sit next to each other, glue them into one unit. Then count units around the circle, and multiply by the internal orders of the block.

For $n$ people with $A$ and $B$ adjacent: the block $\{AB\}$ plus $n-2$ others = $n-1$ units around a circle → $(n-2)!$ arrangements; the block has 2 internal orders ($AB$ or $BA$) → $2(n-2)!$.

**3. Multiple tables → the tables themselves may be interchangeable.**
Seat 10 people at 2 round tables of 5 each. Split: $\binom{10}{5}$ ways to pick who goes to the first table. Arrange each table: $4!$ each. Then: if the two tables are *distinguishable* (Table 1 and Table 2), stop there; if they're *identical* round tables, divide by $2!$ because swapping the two tables' populations gives the same configuration.

$$\binom{10}{5} \times 4! \times 4! \div 2! = 252 \times 576 \div 2 = 72576$$

---

### Quiz

**Q:** Problem: In how many ways can 6 distinct people be seated around a circular table such that two specific people, A and B, sit next to each other? (Two seatings are the same when everyone has the same left and right neighbor.)

The learner answered correctly.

### Quiz

**Q:** Problem: In how many ways can 10 distinct people be seated at two round tables of 5 each, where the tables are indistinguishable (i.e. swapping the two tables' populations gives the same configuration)? Rotations within a table are equivalent; reflections are not.

The learner answered correctly.

### Teacher

**The structure, assembled**

Every problem in this family is the same two-stage skeleton with the counts swapped around:

```
1. Choose k from n        → order irrelevant → C(n,k) = nPk / k!
2. Arrange them           → order matters     → circular: (k-1)!  |  linear: k!
                             (rotations identified, reflections distinct)
3. Multiply               → C(n,k) × (k-1)!
```

And the two corrections you'll meet again and again have the *same* shape:

| Situation | You counted | Overcount factor | Corrected |
|---|---|---|---|
| Circular seating | $k!$ linear orders | $k$ rotations per circle | $k!/k = (k-1)!$ |
| Unordered selection | $nPk$ ordered rows | $k!$ orders per group | $nPk/k! = \binom{n}{k}$ |
| Reflections identified | $(k-1)!$ arrangements | $2$ mirrors per arrangement | $(k-1)!/2$ (only $k>2$) |
| Indistinguishable tables | $\binom{n}{k}\cdot(\cdot)^2$ | $2!$ swaps | divide by $2!$ |

**One diagnostic habit.** When a count comes out too big, ask: *what did I count twice?* The overcount factor is always some factorial of a symmetry group — rotations, orderings, mirrors, table swaps — and you divide it out.

Two things to flag from this session: your first instinct on the selection step was $10P4$ (permutations), and the fix is the question *"does order matter at THIS step?"* — the selection is a set; the seating is where order lives. Also, the block method now has a second application: it doesn't only handle "must sit together," it's the general tool for "these $r$ objects travel together."

Where to go next: **stars and bars** (distributing people into tables/rooms when tables are *not* fixed-size) and **inclusion-exclusion** (counting arrangements where nobody sits next to their ex) both extend exactly the machinery above. Say the word and I'll build a plan for either.

### Learner

Make a cheatsheet and a comprehensive demo, that allows me to plugin whether it should be circular or unordered or reflections being the same or indistinguishable tables and vizualizes and also shows the solution

### Teacher

I'll have the interactive workbench built — you'll get it as a live demo. Meanwhile, here's the cheat sheet.

### Tool

*demo result delivered*

### Teacher

# Counting Principles Cheatsheet

## 1. The two-stage skeleton

Nearly every problem in this family has the same shape:

$$\underbrace{\text{Choose}}_{\text{order irrelevant}} \times \underbrace{\text{Arrange}}_{\text{order matters}}$$

**Stage 1 — Choose $k$ from $n$.** Almost always $\binom{n}{k}$. The *only* reason to use $nPk$ is if the order of picking itself is part of the outcome (rare; if so, you're usually picking a lineup, not a group).

**Stage 2 — Arrange the $k$.** The count depends on the seating geometry.

**Stage 3 — Multiply.**

---

## 2. Stage 1: selection formulas

| | Formula | $n=10, k=4$ |
|---|---|---|
| Unordered (default) | $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$ | $210$ |
| Ordered | $nPk = \dfrac{n!}{(n-k)!}$ | $5040$ |

**Why the $k!$:** ordered selection counts each group $k!$ times (once per ordering). Divide it out.

---

## 3. Stage 2: arrangement formulas

| Setting | Count | Notes |
|---|---|---|
| Row / line | $k!$ | every seat is distinct |
| Circle, reflections distinct | $(k-1)!$ | fix one person; rotations identical |
| Circle, reflections identical (necklace) | $\dfrac{(k-1)!}{2}$, $k>2$ | mirror image is the same |
| $m$ round tables, $s$ seats each, distinguishable | $\dfrac{k!}{s^{\,m}}$ | $k = m s$ |
| $m$ round tables, indistinguishable | $\dfrac{k!}{m!\, s^{\,m}}$ | divide by $m!$ for table swaps |
| $m$ row tables, distinguishable | $\dfrac{k!}{(s!)^{m}}$ | |
| $m$ row tables, indistinguishable | $\dfrac{k!}{(s!)^{m} m!}$ | |

**Edge cases:** $k=1 \Rightarrow 1$. $k=2$ on a circle $\Rightarrow 1$ (and *don't* divide by 2 for reflections — the seating is its own mirror image).

---

## 4. The symmetry-correction principle

This is the single idea that generates the whole table above.

> **Count the bigger thing, then divide by the overcount factor.**

| Situation | You counted | Overcount factor | Result |
|---|---|---|---|
| Circle | $k!$ linear orders | $k$ rotations per circle | $k!/k = (k-1)!$ |
| Unordered selection | $nPk$ ordered rows | $k!$ orderings per group | $nPk/k! = \binom{n}{k}$ |
| Reflections identical | $(k-1)!$ arrangements | $2$ mirrors per arrangement | $(k-1)!/2$ |
| $m$ identical tables | $k!/\ldots$ | $m!$ table swaps | divide by $m!$ |

**Diagnostic habit:** when a count comes out too big, ask *what did I count twice?* The overcount factor is always a factorial of a symmetry group.

---

## 5. Decision tree

```mermaid
graph TD
  start["Start: choose k from n"] --> sel{"Does order of PICKING matter?"}
  sel -->|"No (usual)"| c["Stage 1: C(n,k) = n!/(k!(n-k)!)"]
  sel -->|"Yes"| p["Stage 1: nPk = n!/(n-k)!"]
  c --> geom{"Seating geometry?"}
  p --> geom
  geom -->|"Row"| row["k!"]
  geom -->|"Circle"| circ{"Mirror image = same?"}
  circ -->|"No"| circA["(k-1)!"]
  circ -->|"Yes, k>2"| circB["(k-1)!/2"]
  geom -->|"m tables of s"| tbl{"Tables distinguishable?"}
  tbl -->|"Yes"| tblA["k!/s^m (round) or k!/(s!)^m (row)"]
  tbl -->|"No"| tblB["divide by m!"]
```

---

## 6. Restrictions: the block method

If two specific people must sit **adjacent**, glue them into one unit and multiply by the block's internal orders.

| Setting | With A,B adjacent |
|---|---|
| Row | $2(k-1)!$ |
| Circle, reflections distinct | $2(k-2)!$ |
| Circle, reflections identical | $(k-2)!$ |

Generalizes: $r$ objects that must travel together → $(r-1)!$ internal orders.

---

## 7. Common traps

1. **Using $nPk$ for the selection step** because the problem mentions seating. The seating is Stage 2; Stage 1 is a *set*. Fix: ask *"does order matter at THIS step?"*
2. **Forgetting the circular reduction** → use $(k-1)!$, not $k!$.
3. **Dividing by 2** when the problem says "same left **and** right neighbor." That phrase means reflections are **distinct**.
4. **Forgetting to divide by $m!$** for indistinguishable tables.
5. **Dividing by 2 for reflections when $k \le 2$** — the arrangement is its own mirror image.

---

## 8. Worked examples

**Original:** 4 of 10 around a circle, same left and right neighbor.
$$\binom{10}{4}\times 3! = 210 \times 6 = \boxed{1260}$$

**Reflections identical:** $\binom{10}{4}\times 3!/2 = 210 \times 3 = \boxed{630}$

**$n$ of $3n$ around a circle:** $\binom{3n}{n}(n-1)!$

**$n$ of $3n$, reflections identical ($n>2$):** $\binom{3n}{n}(n-1)!/2$

**10 people, 2 round tables of 5, tables indistinguishable:** $\binom{10}{5}\times 4!\times 4!/2! = 252 \times 576/2 = \boxed{72576}$

**6 people, A and B adjacent, circle:** $2(6-2)! = 2 \times 24 = \boxed{48}$

**Linear vs circular, all 10 at a circle:** $(10-1)! = 9! = \boxed{362880}$

### Teacher

**The Counting Workbench** is live above. It's the whole cheatsheet as an instrument: every formula in it is a control you can flip, and the brute-force verifier independently enumerates the case and tells you whether the formula agrees.

Let me point you at the sequence that makes the symmetry corrections *visible* rather than just stated.

### First: watch one class collapse

Keep **n = 10, k = 4**, mode **Circle**, reflections off. The seat diagram shows four seated people. Hit **Rotate ⟳** — everyone shifts one seat clockwise, and the whole arrangement is still labeled the same seating. Keep rotating: after 4 rotations you're back to the start, and the equivalence class viewer shows exactly 4 members. That *4* is the overcount factor: among the $4! = 24$ linear orders, each circle appears 4 times, so $24/4 = 6$. The callout says it, but seeing the class is why it lands.

### Second: flip the mirror

Hit **Reflect ⇄**. Now look at the two panels: the mirror image sits in the *contrasted* panel, labeled as a **different seating** — because it swapped everyone's left and right neighbors. Now check **"Reflections are the same seating (necklace)"** and watch that same mirror image jump *into* the same-class group. The count drops 1260 → 630 because the class doubled from 4 members to 8. The mirror didn't vanish; it merged.

### Third: see the $k!$ overcount for yourself

Flip the selection toggle to **"Ordered selection (nPk)"**. The answer jumps 1260 → 30240, and the callout reports the overcount factor: $4! = 24$. That's the same $24$ you saw in the circle case — one is rotations, one is orderings, and they're the same kind of object: a symmetry group acting on a bigger set, whose orbits you divide out.

### Fourth: tables

Set mode **Tables**, m = 2, s = 5 (k locks to 10). Undistinguished gives 72576; check **"Tables are distinguishable"** → 145152, exactly double, because swapping the populations is now a different configuration. Hit **"Swap two tables' populations"** in the diagram and watch the equivalence class viewer show both configurations as the same seating.

### Finally: trust but verify

Scroll to the bottom. The **brute-force verifier** enumerates every ordered selection, groups them into equivalence classes, and compares to the formula. On n = 6, k = 6 it should report MATCH ✓ with 720 classes for Row, 120 for Circle, 60 for Circle+reflections. Try to *break* it: find a control combination where the badge turns red. If you find one, tell me — that's a bug in the tool, not in your understanding.

One specific thing to test that exercises the edge cases: set **k = 2** with necklace on. The answer should be $\binom{10}{2} = 45$, with the note explaining why you must *not* divide by 2 — a two-person circle is its own mirror image.