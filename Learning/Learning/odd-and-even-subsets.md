# Odd and even subsets

### Learner

counting principles: consider the set of all 99 positive integers not exceeding 99;
how many subsets have an odd number of odd numbers?
how many subsets have 49 elements?
how many subsets have an odd number of odd numbers and an even number of even numbers?
how many subsets have an odd number of even numbers and an even number of odd numbers?

### Tool

*list_sessions result delivered*

### Question

**Q:** What do you want out of these four problems?

The learner chose: [object Object]

### Tool

*list_propositions result delivered*

### Probe

**Q:** Let $S=\{1,2,3,\dots,99\}$. How many subsets of $S$ contain an odd number of even elements and an even number of odd elements?

The learner did not know.

### Probe

**Q:** Let $S=\{1,2,3,\dots,99\}$. How many subsets of $S$ contain an odd number of odd elements (the even elements are unrestricted)?

The learner did not know.

### Probe

**Q:** A set has $12$ elements. How many subsets does it have (counting the empty set and the whole set)?

The learner did not know.

### Probe

**Q:** A committee of $5$ people is chosen from $10$ candidates. Order of selection does not matter. How many different committees are possible?

The learner answered correctly.

### Probe

**Q:** Let $T=\{1,2,3,4\}$. How many subsets of $T$ contain an odd number of even elements and an even number of odd elements?

The learner answered correctly.

### Tool

*probe_done result delivered*

### Teacher

Probing complete — the assessment above is the handoff for the teaching phase.

### Teacher

Here's the reasoning behind the plan before the map.

**Where your edge actually sits.** Two things are already yours: the binomial coefficient (the committee question was solid), and the idea that a subset is a per-element decision (you built "one slot per element, in / not-in" yourself). Two things are missing or shaky: the *count* that follows from that idea ($2^n$ — you built the right structure and then counted it as $\binom{24}{12}$, which treats labeled slots as interchangeable), and any symmetry argument (in the parity question you fell back on $49!$, which counts orderings rather than subsets). The parity questions themselves are untouched: no pairing idea surfaced, and on a 4-element version of the two-condition question you landed the right number with reasoning that broke your own conditions.

**The path, and why it's this path.**

1. **Rebuild the primitives from the definition.** A subset *is* a yes/no answer per element — that's a definition, so it can be taken as-is. From it: independent decisions multiply, so an $n$-element set has $2^n$ subsets; and if the size is pinned to $k$, the count is $\binom{n}{k}$ (you have this; we'll derive it so it's connected rather than quoted). Problem 2 lands here.

2. **The move that makes the parity questions trivial.** Adding or removing one fixed element changes the subset's size by exactly $1$ — so it flips even/odd. That single observation pairs every subset with a partner of the opposite parity, with no leftovers and no subset paired with itself. "Exactly half" becomes something you *see*, not something you compute. Problem 1 lands here.

3. **The two-condition problems need a structural repair.** Every subset splits into an odd part and an even part, and those two parts are chosen independently. Each parity condition then halves one factor, and the two factors multiply. This is the step your small-instance reasoning failed at, and it's where problems 3 and 4 land.

4. **The symmetry view that ties it together.** Toggle one odd element *and* one even element: all subsets fall into groups of four containing one of each parity combination. That is *why* problems 3 and 4 come out equal, and it generalizes to any set with both parities present — the four counts are always equal.

The map below is the live plan; each edge means "must be understood before".

### Tool

*plan_init result delivered*

### Teacher

Does this path look right, or do you want something moved, dropped, or added before we start?

### Learner

continue

### Teacher

## The foundation: what a subset is

> [!IMPORTANT]
> A **subset** $A$ of a set $S$ is a yes/no answer for each element of $S$: is this element in $A$, or not? That is the whole definition.

Three consequences come straight out of it:

- $|A|$, the size of $A$, is just the number of "yes" answers.
- Two subsets are different exactly when they disagree on some element. That is what makes counting subsets possible at all.
- **Order plays no role.** $\{2,4\}$ and $\{4,2\}$ are the same subset.

That third point is where your $49!$ came from. $49!$ counts *orderings* of all $49$ even numbers — a list, in which $2,4,6,\dots$ and $4,2,6,\dots$ are different things. A subset forgets order, so no factorial factor of that kind shows up. It's the same distinction as "committee of 5 from 10" (order irrelevant → $\binom{10}{5}$) versus "president, VP, and three secretaries" (order matters → factorial).

Your slot picture was this definition in disguise: one slot per element, filled with "in" or "not in". Hold onto it — the structure is right, and the counting of it is the next step.

### Quiz

**Q:** How many subsets of $\{1,2,3\}$ have exactly two elements?

The learner answered correctly.

### Teacher

Foundation confirmed. Now the first derived count — the one your slot construction was reaching for.

### Quiz

**Q:** Your picture for a 12-element set: twelve slots, one per element, each filled with "in" or "not in". Now the labels matter — slot 1 belongs to element 1, slot 2 to element 2 — so "element 1 in, element 2 out" and "element 1 out, element 2 in" are different outcomes, and the slots cannot be swapped freely. How many subsets does a 12-element set have?

The learner answered correctly.

### Teacher

## The count, and why it's a product

You predicted $2^{12}$ — correct. Here's the general reason.

A subset of $S=\{s_1,\dots,s_n\}$ is a **labeled** list of independent two-way decisions: decision $i$ is "$s_i$ is in / $s_i$ is not in," and decision $i$ cannot be swapped with decision $j$. When an outcome is built from independent labeled choices, the count is the *product* of the numbers of choices:

$$
\underbrace{2\cdot 2\cdot \cdots\cdot 2}_{n\ \text{decisions}} = 2^n
$$

So any $n$-element set has exactly $2^n$ subsets (the set of all subsets is the **power set** $\mathcal{P}(S)$).

Your $\binom{24}{12}$ died at one specific point: it divided by the number of ways to permute the slots. But the slots can't be permuted — swapping slot 1 and slot 2 changes *which element is included*, producing a different subset. There is nothing to divide out, so the product stands.

Applied to your problem: $S=\{1,\dots,99\}$ has $99$ elements, so it has $2^{99}$ subsets in total.

Now every parity question you've asked is a question about **how those $2^{99}$ subsets split up** — how many land in each parity class. We know the total. What's missing is the split.

### Quiz

**Q:** A set $S$ has $5$ elements, one of which is $x$. How many subsets of $S$ contain $x$?

The learner answered correctly.

### Teacher

That's the right model — "$2^5$ subsets, then fix $x$, then the other 4 are free" is exactly it.

Now the one question of yours that isn't about parity: **how many subsets have 49 elements**. You already have the tool for this (the committee was $\binom{10}{5}$), but let's rebuild it from the machinery we now have, so the answer is derived rather than quoted.

### Quiz

**Q:** Counting subsets of a fixed size is a different job from counting all subsets: the size has to be imposed. Here is a route to it — first count **ordered** selections of $49$ distinct elements from $\{1,\dots,99\}$ (so $3,7,1$ and $7,1,3$ count as different). How many ordered selections are there?

The learner answered incorrectly.

### Teacher

## Ordered vs. unordered: where the $k!$ belongs

That miss is worth the detour. $\binom{99}{49}$ counts *subsets*, and a subset has no order — so it can't be the count of ordered lists. Look at the difference on a tiny case.

Pick $2$ distinct elements from $\{1,2,3\}$:

- **Order matters:** $(1,2),(1,3),(2,1),(2,3),(3,1),(3,2)$ — $3\cdot 2 = 6$ lists.
- **Order doesn't:** $\{1,2\},\{1,3\},\{2,3\}$ — $3 = \binom{3}{2}$ subsets.
- Each subset appears in exactly $2! = 2$ of those lists (swap the two entries).

So the two counts are related by a factorial:

$$
\text{ordered count} = \binom{n}{k}\cdot k!, \qquad \binom{n}{k} = \frac{\text{ordered count}}{k!}
$$

And notice what that $2!$ is: **the number of ways to arrange one fixed chosen pair**. Which is exactly what your $49!$ was in the parity question — $49!$ counts the ways to arrange *one chosen set* of 49 elements, not the ways to pick subsets of the 49 even numbers (that number is $2^{49}$).

Now back to $99$ and $49$. An ordered list of $49$ distinct elements is built by filling $49$ slots in turn: $99$ choices for the first, $98$ for the second, down to $51$ for the last:

$$
99\cdot 98\cdot \ldots\cdot 51 = \frac{99!}{50!}
$$

Each $49$-element subset appears in exactly $49!$ of those lists, so the number of subsets is

$$
\frac{99!/50!}{49!} = \frac{99!}{49!\,50!} = \binom{99}{49}
$$

> **Problem 2:** $\boxed{\binom{99}{49}}$ — the number of subsets with $49$ elements. (By the symmetry $\binom{n}{k}=\binom{n}{n-k}$, this is also $\binom{99}{50}$.)

### Quiz

**Q:** A set has $7$ elements. How many **ordered** lists of $4$ distinct elements can you build from it?

The learner did not know.

### Teacher

## Where the extra $4!$ crept in

Your structure was right — ordered lists $= (\text{subsets})\cdot 4!$ — and your arithmetic $7\cdot6\cdot5\cdot4$ was right too. The slip: $\frac{7!}{3!}$ **is already** the ordered count, so multiplying by $4!$ again applied the same factor twice.

Here is where the $4!$ belongs. Take one fixed subset, $\{1,2,3,4\}$ of $\{1,\dots,7\}$. How many ordered lists produce exactly that subset? Its four elements can be written in $4\cdot3\cdot2\cdot1=24$ orders. And $840/24=35$. So:

$$
\underbrace{7\cdot6\cdot5\cdot4}_{840\ \text{ordered lists}} \ \div\ \underbrace{4!}_{24\ \text{orders per subset}} \ = \ 35\ \text{subsets}
$$

Read the two formulas side by side and they're different objects:

| | formula | what it counts |
|---|---|---|
| ordered selections | $\dfrac{n!}{(n-k)!}$ | lists — $P(n,k)$ |
| subsets | $\dfrac{n!}{k!(n-k)!}$ | unordered choices — $\binom{n}{k}$ |

So $\binom{n}{k}$ is *the ordered count divided by $k!$*, and $k!$ is precisely "the number of ways to arrange one chosen $k$-set". Two sanity checks on the binomial formula: it must be symmetric ($\binom{n}{k}=\binom{n}{n-k}$, since a $k$-subset and its complement correspond), and it must come out smaller than the ordered count whenever $k\ge2$.

This confirms your side question: $\binom{99}{49}$ is indeed the number of subsets with exactly $49$ elements, and $\binom{99}{49}\cdot 49! = \frac{99!}{50!}$ is the number of ordered $49$-lists.

### Quiz

**Q:** A set has $7$ elements. How many of its subsets have exactly $4$ elements?

The learner answered correctly.

### Teacher

That landed — and your side reasoning shows the $4!$ now sits in exactly one place.

Now the parity questions, which are the bulk of what you asked. Your route to the first one is the natural one: for each odd $k$, pick $k$ of the $50$ odd elements ($\binom{50}{k}$ ways), then handle the even elements separately — 25 terms of huge numbers, summed. There's a route with **no sum at all**. It starts with one tool.

### Quiz

**Q:** Let $A=\{1,2,3,4\}$. Compare $A$ with $A'$ (element $1$ toggled: removed) and $A''$ (element $2$ toggled: removed). Which statement is true?

The learner answered correctly.

### Teacher

## The tool, named

**Toggling** element $s$ of a subset $A$ means: remove $s$ if it's there, add it if it isn't. Three properties, all immediate:

1. **It changes the size by exactly $1$.** $|A'| = |A| \pm 1$, so even-size and odd-size swap.
2. **It is its own inverse, and it never fixes a subset.** Toggle $s$ twice and you're back at $A$; and $A' \neq A$ always, since $A$ contains $s$ or it doesn't and the toggle flips that.
3. **What changes depends on $s$'s parity.** Toggling an *odd* element changes the number of odd elements by exactly $1$ and leaves the even count alone. Toggling an *even* element changes the number of even elements by exactly $1$ and leaves the odd count alone.

Your answer above is this distinction in action: removing odd $1$ cost one element and one odd element; removing even $2$ cost one element and no odd element.

Property 3 is the lever for your questions. Toggling a fixed **odd** element flips the parity of the odd-count; toggling a fixed **even** element flips the parity of the even-count.

### Quiz

**Q:** Here is the problem the tool was built for: **how many subsets of $S=\{1,\dots,99\}$ contain an odd number of odd elements?** The brute-force route is a 25-term sum over the possible counts of odd elements. The tool suggests something much simpler. What do you say the answer is?

The learner did not know.

### Teacher

## The pairing

You've got the ingredients — $2^{99}$ subsets, and a fixed odd element to work with. The missing move is the one that makes the sum disappear.

See the mechanism on a small set first. $T=\{1,2,3\}$ has $8$ subsets; pair each with the one you get by toggling element $1$:

| pair | odd-element count |
|---|---|
| $\varnothing \leftrightarrow \{1\}$ | $0 \leftrightarrow 1$ |
| $\{2\} \leftrightarrow \{1,2\}$ | $0 \leftrightarrow 1$ |
| $\{3\} \leftrightarrow \{1,3\}$ | $1 \leftrightarrow 2$ |
| $\{2,3\} \leftrightarrow \{1,2,3\}$ | $1 \leftrightarrow 2$ |

Eight subsets, four pairs, and in every pair the two members sit on opposite sides of "odd number of odd elements". Nothing was counted — you can *see* it.

Now do the same for $S=\{1,\dots,99\}$, where the subsets can't be listed. Three facts do all the work:

1. Toggling element $1$ (odd) changes the number of odd elements by exactly $1$, so each pair holds one odd count and one even count.
2. Toggling twice returns you to the start, so every subset has exactly one partner and the pairs are disjoint.
3. No subset is its own partner — $A$ contains $1$ or it doesn't, and toggling flips that. So there are no leftovers.

So the $2^{99}$ subsets fall into $2^{98}$ disjoint pairs, with exactly one member of each pair having an odd number of odd elements:

$$2^{98}$$

> [!IMPORTANT]
> **The half-parity principle.** Fix an element $s$ of a finite set $S$, and pair each subset with the one obtained by toggling $s$. The $2^{|S|}$ subsets fall into $2^{|S|-1}$ disjoint pairs, each pair's members differing by exactly one element. Therefore: exactly half the subsets have odd size; and if you toggle an *odd* element, exactly half have an odd number of odd elements; if you toggle an *even* element, exactly half have an odd number of even elements.

> **Problem 1:** $\boxed{2^{98}}$.

Note what was *not* needed: we never used that there are $50$ odd elements — one odd element to toggle was enough. And the same number also reads $2^{49}\cdot 2^{49}$: half of the $2^{50}$ subsets of the odd elements, times all $2^{49}$ subsets of the even elements. That second view is what generalizes to your last two questions.

I'm also having a small interactive built where you can watch the pairing happen — it lands while we continue.

### Tool

*demo result delivered*

### Quiz

**Q:** A set $S$ has $20$ elements, $10$ of them odd. How many subsets of $S$ contain an odd number of odd elements?

The learner skipped this check.

### Learner

try demo again

### Teacher

The demo build failed — no file was produced. Retrying with a simpler, implementation-level brief (no connector-line drawing, pairs marked by tags instead).

The check after the half-parity principle also went unanswered; here it is again.

### Tool

*demo result delivered*

### Quiz

**Q:** A set $S$ has $20$ elements, $10$ of them odd. How many subsets of $S$ contain an odd number of odd elements?

The learner did not know.

### Teacher

The demo is live above. Let's read the proof off the board.

## Watching the pairing

Put **n = 4**, set **toggle element s = 1**, and pick the radio button **"# of odd elements"**. Two things to look at:

- Every **pair #p** tag appears exactly twice, and its two cards have opposite shading — one light blue (odd tracked count), one light gray (even). Click any card and its partner lights up with it.
- The status line reads: `odd: 8 | even: 8 | odd = even = 2^(n-1) = 8`.

That's "exactly half" with nothing hidden inside it: 8 pairs, one blue card in each, 8 blue cards.

Now change one control: set **s = 2** (an even element) while still tracking **"# of odd elements"**. The pair tags and border colors re-form — a different pairing — and now the two cards of a pair carry the *same* shade, because toggling an even element doesn't change the odd count. The status line still reads `odd: 8 | even: 8`. Switch the radio to **"# of even elements"** and each pair is one blue, one gray again. Which element you toggle decides which count the pairing separates; the half-and-half result is the same either way.

## Two corrections to your reasoning

Your skeleton was right — half of the $2^{50}$ odd-part subsets, times $2^{49}$ for the even part. Two fixes:

1. **One fixed element, not any of the 50.** You added a factor of $50$ for "which odd element to remove". The pairing must use the *same* element for every subset — that's what the dropdown does. If you let yourself remove a different odd element for each subset, then $\{3\}$ would pair with $\{1,3\}$ *and* with $\{2,3\}$, so every subset would sit in several pairs and nothing would be counted exactly once.

2. **Nothing gets "got rid of".** Toggling $1$ doesn't delete element $1$ from half the subsets; it pairs each subset with a *different* one. All $2^{50}$ odd-part subsets are present, in $2^{49}$ pairs, and each pair contributes one member to each class.

And "some will have an even number of odd elements" is exactly **half** of them — $2^{49}$ of the $2^{50}$ — which is precisely the blue/gray count on the board. The even elements are genuinely free here (all $2^{49}$ choices count), so:

$$
\frac{2^{50}}{2}\cdot 2^{49} = 2^{49}\cdot 2^{49} = 2^{98}
$$

### Quiz

**Q:** A set $S$ has $12$ elements, $6$ of them odd. How many subsets of $S$ contain an odd number of odd elements?

The learner answered correctly.

### Teacher

That's the right factorization, and the follow-up question in your margin is the right one to ask.

**Does the 50–50 split depend on how many odd vs even elements there are? No.** The pairing only needs *one* element of the relevant kind to toggle. As long as the set contains at least one odd element, exactly half of its subsets have an odd number of odd elements — regardless of how odds and evens are distributed. (The only degenerate case: a set with *no* odd elements has zero odd elements in every subset, so the split collapses to $0$ vs $2^n$. Same story for evens. In $\{1,\dots,99\}$ we have $50$ odds and $49$ evens, so both conditions are available.)

Now the last two questions. You have each half separately. What hasn't been settled is whether the two facts can be **combined**:

- **Problem 3:** subsets with an odd number of odd elements **and** an even number of even elements.
- **Problem 4:** subsets with an odd number of even elements **and** an even number of odd elements.

### Quiz

**Q:** Problem 3: how many subsets of $S=\{1,\dots,99\}$ contain an odd number of odd elements **and** an even number of even elements?

The learner answered correctly.

### Teacher

## What made the multiplication legal

You predicted $2^{97}$ — and you got there by the route that will keep working: *half of the $2^{50}$ odd-part subsets have an odd number of odds; same logic on the even part gives $2^{48}$; multiply.*

The multiplication is legal because of a structural fact about subsets:

> [!IMPORTANT]
> **Independence of the parts.** A subset of $S$ is completely determined by two separate choices: **which odd elements** of $S$ it contains, and **which even elements** it contains. Neither choice constrains the other. So the number of subsets satisfying a condition on the odd part *and* a condition on the even part is the **product** of the number of odd-parts satisfying the first and the number of even-parts satisfying the second.

Mind which number you're multiplying. You don't multiply "subsets with an odd number of odds" (that's $2^{98}$, since the even part is free) by another subset count — that would double-count, because a subset with a given odd part and a given even part is one object, and you'd be counting it again for every extra even-part choice. You multiply *odd-parts* by *even-parts*.

With $o$ odd elements and $e$ even elements (both present), the four parity classes come out like this:

| | even # of evens | odd # of evens |
|---|---|---|
| **odd # of odds** | $2^{o-1}\cdot 2^{e-1}$ | $2^{o-1}\cdot 2^{e-1}$ |
| **even # of odds** | $2^{o-1}\cdot 2^{e-1}$ | $2^{o-1}\cdot 2^{e-1}$ |

Every cell holds $2^{o-1}\cdot 2^{e-1} = 2^{n-2}$ subsets — all four are equal, and nothing about $50$ versus $49$ enters.

For $S=\{1,\dots,99}$: $o=50$, $e=49$, so each cell is $2^{49}\cdot 2^{48} = 2^{97}$.

> **Problem 3** (odd # of odds, even # of evens): $\boxed{2^{97}}$
> **Problem 4** (odd # of evens, even # of odds): $\boxed{2^{97}}$

### Quiz

**Q:** A set $S$ has $8$ odd elements and $6$ even elements. How many subsets of $S$ contain an odd number of odd elements and an even number of even elements?

The learner answered correctly.

### Teacher

## The structure underneath: four equal classes

The table in the last step said every cell was $2^{o-1}\cdot 2^{e-1}$ — but that was a computation. Here's *why* the four classes must be the same size, with no arithmetic at all.

Fix an odd element $o$ and an even element $e$ of $S$. Write $A\triangle\{o\}$ for "toggle $o$ in $A$". Take any subset $A$ and look at four subsets:

| subset | # odd elements | # even elements |
|---|---|---|
| $A$ | $k$ | $m$ |
| $A\triangle\{o\}$ | $k\pm 1$ | $m$ |
| $A\triangle\{e\}$ | $k$ | $m\pm 1$ |
| $A\triangle\{o,e\}$ | $k\pm 1$ | $m\pm 1$ |

Toggling an odd element flips the parity of $k$ and leaves $m$ alone; toggling an even element flips the parity of $m$ and leaves $k$ alone. So the four corners sit in four *different* parity classes:

```mermaid
graph LR
  A["A"] -->|"toggle o — flips odd-count"| B["A △ {o}"]
  B -->|"toggle e — flips even-count"| C["A △ {o,e}"]
  C -->|"toggle o — flips odd-count"| D["A △ {e}"]
  D -->|"toggle e — flips even-count"| A
```

Two further facts make this a partition rather than just a sample: no subset appears twice inside a group (toggling $o$ and toggling $e$ are different operations), and two groups that share a subset are the same group (a subset's group is determined by it). So the $2^{99}$ subsets split into groups of four, and each group contributes **exactly one** subset to each of the four classes. Hence all four classes have the same size, and since they fill up the entire power set:

$$
4\cdot(\text{class size}) = 2^{99} \quad\Longrightarrow\quad \text{class size} = 2^{97}
$$

This is your margin question answered in its strongest form: the split into quarters doesn't depend on how many odds and evens there are, or on the total size at all — it needs only one odd element and one even element to exist. And problems 3 and 4 come out equal because they are two cells of the same square, not because of any accident about $50$ and $49$.

### Quiz

**Q:** A set $S$ has $1$ odd element and $5$ even elements. How many subsets of $S$ contain an odd number of odd elements and an even number of even elements?

The learner answered correctly.

### Teacher

## The whole thing is one square

$S=\{1,\dots,99\}$: $50$ odd elements, $49$ even elements, $2^{99}$ subsets in total. Every parity answer lives in one $2\times2$ square:

| | **even # of evens** | **odd # of evens** |
|---|---|---|
| **odd # of odds** | $2^{97}$ — Problem 3 | $2^{97}$ |
| **even # of odds** | $2^{97}$ | $2^{97}$ — Problem 4 |

Each cell holds $2^{99}/4 = 2^{97}$, and $4\cdot 2^{97} = 2^{99}$ ✓ — the square accounts for every subset exactly once.

- **Problem 1** (odd # of odds, evens unconstrained) is the whole top **row**: $2^{97}+2^{97} = 2^{98}$ ✓ — the same number the toggle-pairing gave you, seen from the square.
- **Problem 2** is not a parity question at all: it fixes the *size*, so it cuts diagonally across the square. A $49$-element subset has an odd number of odds and an even number of evens **or** an even number of odds and an odd number of evens, so the $49$-element subsets split between two opposite cells, and their count is $\binom{99}{49}$ — a size count, which the square can't give you.

**The toolkit, in one place**

| | |
|---|---|
| All subsets of an $n$-element set | $2^n$ — independent in/out decisions, one per element |
| Subsets of size exactly $k$ | $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$ — ordered selections, divided by the $k!$ reorderings |
| Any count that changes by $1$ under a toggle | exactly half the subsets have it odd, half even — pair up by toggling one element |
| Two parity conditions at once | all four parity classes are equal, each $2^{n-2}$ — toggle one odd and one even element |
| Combining odd-part and even-part conditions | multiply: $2^{o-1}\cdot 2^{e-1}$ |

**Your four answers:** $2^{98}$, $\binom{99}{49}$, $2^{97}$, $2^{97}$.

### Quiz

**Q:** A set $S$ has $12$ elements: $7$ odd and $5$ even. How many subsets of $S$ have an **even number of elements** and an **odd number of even elements**?

The learner answered correctly.

### Teacher

That's the square read off the square: $2^4\cdot 2^6 = 2^{10} = 1024$, with the even-size condition landing you in the right cell.

## Where the session landed

All four questions are answered, and each answer is now a consequence of one structure rather than a fact to remember:

| | answer | what derives it |
|---|---|---|
| 1. odd # of odd elements | $2^{98}$ | half of $2^{99}$, by toggling one odd element — or the top row of the square |
| 2. exactly 49 elements | $\binom{99}{49}$ | size count: ordered selections $\div 49!$ |
| 3. odd # of odds **and** even # of evens | $2^{97}$ | one cell of the square: $2^{49}\cdot 2^{48}$ |
| 4. odd # of evens **and** even # of odds | $2^{97}$ | the diagonally opposite cell — same size, because the four cells are equal |

Two things changed under the hood during the session, and they're the ones to keep: the **slot count** ($2^n$, not $\binom{2n}{n}$) and the **ordered/unordered split** ($\binom{n}{k}$ vs $\frac{n!}{(n-k)!}$). Every parity answer then came from one primitive — *toggling a fixed element partitions the subsets, and any count that changes by $1$ across a toggle splits evenly*.

The demo above is still live if you want to replay the pairing: set **n = 4**, toggle **s = 1**, and watch the pair tags re-form as you change **s**.

If you want a next step, good candidates are: a fresh batch of variants to self-test on (different parity mixes, "at least one" conditions, $n$ odd vs even), or the generalization one level up — for a set with $o$ odd and $e$ even elements, the whole square in terms of $o$ and $e$, and what happens when one of the two parities is absent.

### Learner

give me the generalization

### Teacher

Good — here's the generalization. Let me put it on the map first, since it adds three new stations.

### Tool

*plan_init result delivered*

### Teacher

Three layers, in order:

1. **The general square** — the same picture for any set with $o$ odd and $e$ even elements, in symbols.
2. **The degenerate cases** — what the square does when one parity is *absent*, i.e. when the element you'd need to toggle doesn't exist.
3. **The $r$-types result** — the square is one instance of a bigger pattern: $r$ types of elements give $2^r$ equal classes.

Layer 2 is where the interesting failure is, so let's start there.

### Quiz

**Q:** A set $S$ has $12$ elements and every one of them is even. The rule you've built says: exactly half of a set's subsets have an odd number of odd elements — the proof being that you toggle one fixed odd element. What happens in this case? How many subsets of $S$ have an odd number of odd elements?

The learner answered correctly.

### Teacher

## Layer 1: the general square

Let $S$ be a finite set with $o$ odd elements and $e$ even elements, $n = o+e$, and assume $o\ge 1$, $e\ge 1$ for now.

- The **odd part** of a subset is one of $2^o$ subsets of the odd elements; exactly $2^{o-1}$ have an odd number of odds (toggle one fixed odd element), and $2^{o-1}$ have an even number.
- The **even part** is one of $2^e$; exactly $2^{e-1}$ have an odd number of evens, $2^{e-1}$ an even number.

Multiplying cell by cell:

| | **even # of evens** | **odd # of evens** |
|---|---|---|
| **odd # of odds** | $2^{o-1}\cdot 2^{e-1}$ | $2^{o-1}\cdot 2^{e-1}$ |
| **even # of odds** | $2^{o-1}\cdot 2^{e-1}$ | $2^{o-1}\cdot 2^{e-1}$ |

Every cell is $2^{o+e-2} = 2^{n-2}$.

> [!IMPORTANT]
> **General square theorem.** If $S$ has $n$ elements, of which $o$ are odd and $e$ are even, with $o\ge1$ and $e\ge1$, then each of the four parity classes contains exactly $2^{n-2}$ subsets. The numbers $o$ and $e$ **cancel out of the answer** — only $n$ and the *presence* of both kinds matter.

Two corollaries of the same table: the **marginals** — exactly $2^{n-1}$ subsets have an odd number of odd elements (the top row) and $2^{n-1}$ an even number (bottom row), the "half" rule needing only one odd element. And **size parity**: since $|A| = (\#\text{odds})+(\#\text{evens})$, $A$ has even size exactly when the two parities *agree* — the two diagonal cells — so even size and odd size each take $2^{n-2}+2^{n-2} = 2^{n-1}$.

## Layer 2: the degenerate cases

You predicted $0$ — correct. Here is the whole edge-case story in one sentence:

> [!IMPORTANT]
> **Per-type rule.** For each type separately: if the set contains at least one element of that type, toggling one fixed element of that type splits that type's count evenly; if the set contains **no** element of that type, that type's count is always $0$ (which is even), so "odd # of that type" is impossible ($0$ subsets) and "even # of that type" is automatic (no halving).

Concretely, for the all-even set ($o=0$, $e=n$):

| | **even # of evens** | **odd # of evens** |
|---|---|---|
| **odd # of odds** | $0$ | $0$ |
| **even # of odds** | $2^{n-1}$ | $2^{n-1}$ |

The square is no longer uniform — but look at *why* it failed: there was no odd element to toggle, so that row is **empty** rather than half-full. Everything else is untouched, and the cells still add up: $0+0+2^{n-1}+2^{n-1} = 2^n$ ✓. Symmetrically, for an all-odd set the "odd # of evens" *column* is empty and the other two cells hold $2^{n-1}$ each.

So the uniform $2^{n-2}$ is the generic case, and the degenerate cases are precisely: **the row or column you cannot toggle is empty.**

### Quiz

**Q:** A set $S$ has $10$ elements: $4$ odd and $6$ even. How many subsets of $S$ have an odd number of odd elements and an even number of even elements?

The learner answered correctly.

### Teacher

## Layer 3: $r$ types

The square is one instance of a bigger pattern. Replace "odd / even" by *any* partition of $S$ into $r$ non-empty types $T_1,\dots,T_r$.

> [!IMPORTANT]
> **$r$-types theorem.** If $S$ has $n$ elements partitioned into $r$ non-empty types, and you track the parity of the number of elements of each type in a subset, then all $2^r$ parity classes have the same size: $2^{n-r}$ each.

The proof is the square's proof with more corners. Fix one element $s_i$ of each type and toggle them independently. Each group of subsets is $\{A \triangle S' : S' \subseteq \{s_1,\dots,s_r\}\}$ — $2^r$ subsets — and toggling $s_i$ flips the parity of type $i$'s count while leaving the other types' counts alone. So each group contains exactly one subset in each of the $2^r$ parity classes, and the groups partition the $2^n$ subsets. Hence each class holds $2^n/2^r = 2^{n-r}$.

**What this buys you**

1. **Halving has no limit.** Every extra parity condition — one per type — halves the count again, and the type sizes never enter. One condition: $2^{n-1}$. Two: $2^{n-2}$. $r$: $2^{n-r}$.
2. **A binomial coefficient from inside the parity story.** The number of subsets whose type-counts are odd in *exactly* $j$ of the $r$ types is $\binom{r}{j}\cdot 2^{n-r}$ — pick which $j$ types are odd, and that's one class. For $r=2$: $1, 2, 1$ classes of $2^{n-2}$ each, so the number with an odd number of odd elements and an even number of even elements is $1\cdot 2^{n-2}$, while the number with *either* an odd number of odds or an odd number of evens is $2\cdot 2^{n-2} = 2^{n-1}$.
3. **A concrete example.** For $S=\{1,\dots,99\}$, split by residue mod $4$ — four non-empty types of sizes $24,25,25,25$. Tracking the four parities gives $2^4 = 16$ classes, each holding $2^{99-4} = 2^{95}$ subsets.
4. **The endpoint.** If every element is its own type ($r=n$), the theorem says $2^n$ classes of size $1$ — the trivial fact that each subset is its own thing. The square sits between "all subsets look alike" and "every subset stands alone".
5. **Empty types behave as before.** If a type has no elements, its count is always $0$: the classes where it's "odd" are empty, the others don't get halved by it.

### Quiz

**Q:** A set $S$ has $12$ elements, partitioned into three non-empty types of sizes $2$, $3$, and $7$. How many subsets of $S$ have an odd number of elements of type 1, an odd number of type 2, and an odd number of type 3?

The learner answered correctly.

### Teacher

Correct — $2^9 = 512$, three conditions, three halvings, type sizes irrelevant.

## The generalized toolkit

Everything from the session, stated once:

> [!IMPORTANT]
> **Parity classification theorem.** Let $S$ be a finite set of $n$ elements, partitioned into $r$ non-empty types.
>
> - There are $2^n$ subsets (one independent in/out decision per element).
> - Tracking the parity of each type's count partitions the subsets into $2^r$ classes, **all of size $2^{n-r}$**. An empty type breaks the pattern: its "odd" classes are empty and it contributes no halving.
> - Any count that changes by exactly $1$ when you toggle a fixed element splits evenly across odd/even — that is the engine behind all of it.
> - Subsets of a fixed size $k$ number $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$, the ordered count divided by the $k!$ reorderings.

Your four answers are special cases: $2^{98}$ is one type tracked (odd) with the other free; $2^{97}$ is two types tracked (r=2, n=99); $\binom{99}{49}$ is a size count, which the parity theorem can't produce because it fixes size rather than parities.

For $S=\{1,\dots,99\}$ ($n=99$, $o=50$, $e=49$): the $2\times2$ square has all four cells at $2^{97}$; the top row is $2^{98}$; the two diagonals (even size / odd size) are each $2^{98}$. Add residue classes mod 4 and you get 16 classes of $2^{95}$.

If you want to go further, two natural directions: the **same theorem over a different group** — e.g. tracking the count modulo $3$ instead of parity, where the classes need not be equal and the structure is richer — or the **counting of subsets by size and type together** (how many $k$-element subsets have an odd number of odds: $\binom{n}{k}\cdot\frac{k}{?}$... which has its own clean answer via the Vandermonde identity).

### Learner

Make a cheatsheet and a comprehensive demo, that allows me to plugin whether it should be odd or even or both and set size, or elements in a range and it calculates the number of subsets with different properties for me.

### Teacher

Two artifacts: the cheatsheet below (as a document you can keep), and the calculator — I'm having it built now with your exact spec (range, size constraint, and an odd/even/either switch per type, with the full breakdown by parity class rather than just one number).

# Subset counting: cheatsheet

## 0. The ground set

$S=\{1,\dots,N\}$, or integers from $\text{lo}$ to $\text{hi}$. Write $n=|S|$, and for a parity split $o$ = # odd elements, $e$ = # even elements, $n=o+e$.

## 1. The primitives (always start here)

| Fact | Formula | One-line reason |
|---|---|---|
| A subset | one in/out decision per element | definition; **no order** ever |
| All subsets of an $n$-element set | $2^n$ | independent labeled decisions — *multiply*, never choose |
| Subsets of size exactly $k$ | $\binom{n}{k}=\dfrac{n!}{k!(n-k)!}$ | ordered selections $\div$ the $k!$ reorderings |
| Ordered $k$-selections | $P(n,k)=\dfrac{n!}{(n-k)!}=\binom{n}{k}\cdot k!$ | each subset has exactly $k!$ orderings |
| Toggling element $s$ | size changes by exactly $1$ | add or remove one element |
| Toggling an **odd** $s$ | # odds changes by exactly $1$ | | 
| Toggling an **even** $s$ | # evens changes by exactly $1$ | |

## 2. The four original answers

| | Answer | Derivation |
|---|---|---|
| 1. odd # of odds | $2^{98}$ | half of $2^{99}$ (toggle a fixed odd element); or $2^{49}\cdot2^{49}$ |
| 2. exactly 49 elements | $\binom{99}{49}$ | size count: $\dfrac{99!/50!}{49!}$ |
| 3. odd # of odds **and** even # of evens | $2^{97}$ | $2^{49}\cdot2^{48}$ — one cell of the square |
| 4. odd # of evens **and** even # of odds | $2^{97}$ | $2^{49}\cdot2^{48}$ — the opposite cell |

## 3. The square ($o,e\ge1$)

| | **even # of evens** | **odd # of evens** |
|---|---|---|
| **odd # of odds** | $2^{n-2}$ | $2^{n-2}$ |
| **even # of odds** | $2^{n-2}$ | $2^{n-2}$ |

- Marginals: $2^{n-1}$ subsets have an odd # of odds (top row); $2^{n-1}$ an even #.
- Diagonals: size is even exactly when the two parities *agree*, since $|A|=\#\text{odds}+\#\text{evens}$ — so even size and odd size each take $2^{n-1}$.
- Degenerate: if a type is **empty**, its count is always $0$ (even) → its "odd" classes are $0$, its "even" classes are un-halved.

## 4. $r$ types

Partition $S$ into $r$ non-empty types (e.g. residues mod $d$). Tracking each type's count parity gives $2^r$ classes, **all of size $2^{n-r}$**.

- Exactly $j$ types odd: $\binom{r}{j}\cdot 2^{n-r}$.
- Empty type $\Rightarrow$ no halving from it, and its "odd" classes vanish.
- Endpoint: $r=n$ singleton types $\Rightarrow 2^n$ classes of size $1$.

## 5. Size **and** parity together

For a $k$-element subset with prescribed parity $p_t$ in each type (type sizes $n_t$):

$$
N(p_1,\dots,p_r)=\sum_{\substack{j_1+\cdots+j_r=k\\ j_t\equiv p_t\;(\mathrm{mod}\;2)}}\;\prod_{t=1}^{r}\binom{n_t}{j_t}
$$

For the odd/even split specifically, the count of $k$-subsets with an **odd** number of odds is

$$
\frac12\left[\binom{n}{k}-[x^k](1-x)^{o}(1+x)^{e}\right]
$$

so it is exactly $\binom{n}{k}/2$ when $o=e$ and $k$ is odd — but **not** in general. The calculator does this sum exactly (BigInt dynamic programming).

## 6. Traps, each one hit this session

| Trap | Truth |
|---|---|
| $\binom{2n}{n}$ for "all subsets" | $2^n$ — slots are labeled by element |
| $49!$ for "subsets of 49 elements" | $2^{49}$; $49!$ is the orderings of *one* chosen set |
| $\binom{n}{k}$ counting ordered lists | $\binom{n}{k}$ is unordered; ordered is $\binom{n}{k}k!$ |
| "half" without an element to toggle | you need at least one element of that type |
| multiplying "subsets with X" by "subsets with Y" | multiply *parts* (odd-parts × even-parts), or you double-count |

## 7. The calculator

Ground set from–to, a size constraint (any / exactly $k$ / odd / even), and an odd–even–either switch per type; it returns the exact count (arbitrary precision), every parity class with its own count, and the closed form for cross-checking.

### Tool

*demo result delivered*

### Teacher

The calculator is being built now and will appear above shortly. When it does, the fastest way in is the four preset buttons — they reproduce your original questions exactly ($2^{98}$, $\binom{99}{49}$, $2^{97}$, $2^{97}$), and the **breakdown table** under the headline is the point of the tool: it shows all four cells of the square at once, so you can watch the class you want light up while the others sit at the same size.

Two things in the tool worth poking at once it lands:

- **Change "from/to"** and watch the type counts change (e.g. $1..99$ gives 50 odds and 49 evens; $2..99$ gives 49 and 49 — and the class sizes don't move, since only $n$ enters). This is the general square theorem in the form you'll use.
- **Set a size constraint** — that's section 5 of the cheatsheet, the one case where the clean halves stop being clean: a $k$-element subset with a prescribed parity in each type is a sum over compositions of $k$, not a product of halves. The tool computes it exactly with arbitrary-precision integers, so you can compare its output against $\binom{n}{k}$ and see when the answer really is half of $\binom{n}{k}$ (it is when $o=e$ and $k$ is odd) and when it isn't.

### Teacher

It's live. Here's the tour — and first, a correction to something I said last turn.

**Correction:** I claimed that changing the range wouldn't move the class sizes. Wrong: each class is $2^{n-2}$, so changing $n$ *does* change them. What doesn't change is that all four classes stay equal and that the odd/even split itself never enters the formula. Range $2..99$ gives $n=98$, $o=49$, $e=49$ — each class becomes $2^{96}$, and every class moves together.

## What to do with it

**1. The presets.** Click **Problem 1** through **Problem 4**. Each one sets the whole board and re-derives your original answer: $2^{98}$, then $\binom{99}{49}$ (computed in-page with a BigInt binomial routine, not a stored constant), then $2^{97}$ and $2^{97}$. Watch which rows of the breakdown table carry **MATCH** — for Problem 3 it's one cell, and the other three cells sit at the same size with no MATCH.

**2. The cross-check column.** The table shows the theorem's closed-form value next to the computed count at every setting. If they ever disagree, something is wrong with your input assumptions — the column is the theorem being re-verified numerically each time you move a control.

**3. The size constraint.** Set **"exactly k"** with $k=49$. The headline is $\binom{99}{49}$ and the sanity line switches to $\Sigma = \binom{n}{k}$. Now the interesting experiment: set the parity dropdowns to **odd count** for the odd type and **even count** for the even type, keeping "exactly k" = 49. The 49-element subsets must land *entirely* in the two diagonal cells (because $49$ is odd, the two parities must differ — wait: $49 = \#\text{odds}+\#\text{evens}$ odd, so exactly one of them is odd; the "odd odds, even evens" cell and the "even odds, odd evens" cell). The two diagonal counts must add to $\binom{99}{49}$. That's the square doing real work, and it uses the tool's DP path against the binomial — if they disagree, one of them is wrong.

**4. Modulus.** Switch **"classify elements by"** to mod 3, 4, or 6. The type list grows to 3, 4, or 6 dropdowns and the table to $2^3$, $2^4$, $2^6$ classes — each of size $2^{n-r}$, the $r$-types theorem with $r=d$. For mod 4 over $1..99$ that's 16 classes of $2^{95}$, and the type counts ($24,25,25,25$) visibly don't affect it.

**5. The empty type.** Set the ground set to **3 to 3** with mod 2. The "even elements" type is empty, both "odd count of even elements" classes collapse to **0**, and the note about empty types appears. That's the degenerate case from the generalization, live.

**6. "Odd size" / "even size".** Set both parity dropdowns to **either** and the size constraint to **odd size**: the headline is $2^{98}$, and the MATCH rows are the two off-diagonal cells — because size is odd exactly when the two parities disagree. Switch to "even size" and you get the other two cells, also $2^{98}$.

If you want a test run, try this: set the ground set to **1 to 20** with mod 2, put the odd type on **odd count** and the even type on **either**, then set "exactly k" to **10**. Work out by hand what the answer should be ($2^{10}/2 \cdot 2^{10} = 2^{19}$ — the size constraint and the parity constraint interact here, so check what the tool says and whether the naive product is right). Bring me the number and I'll tell you what it means.