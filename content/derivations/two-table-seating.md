# Derivation: Two-table seating

**Formulas:**
- Case A (oriented): $$\binom{3n}{n}(n-1)!(2n-1)!$$
- Case B (unoriented, reflections identified, $n\ge3$): $$\binom{3n}{n}\frac{(n-1)!}{2}\frac{(2n-1)!}{2} = \frac14\binom{3n}{n}(n-1)!(2n-1)!$$

## Statement

$3n$ distinct people are to be seated at two round tables: table 1 with $n$ seats and table 2 with $2n$ seats. Rotations within each table are identified. Count the seatings in two cases:

- **Case A (oriented):** who is the left and who is the right neighbour matters (mirror images are different).
- **Case B (unoriented):** reflections within each table are identified, as for a necklace or bracelet (mirror images are the same).

The two tables have different sizes ($n$ vs $2n$), so they are distinguishable — there is no division by $2!$ for swapping table labels.

## Derivation

### Step 1: Choose who sits at which table

Choose the $n$ people who sit at table 1; the remaining $2n$ people go to table 2:

$$\binom{3n}{n} \text{ ways.}$$

### Step 2: Seat table 1 circularly

$n$ distinct people at one round table, rotations identified: fix one person to break rotational symmetry, arrange the other $n-1$ linearly:

$$(n-1)! \text{ ways (Case A)} \qquad \frac{(n-1)!}{2} \text{ ways (Case B, }n\ge3\text{)}.$$

### Step 3: Seat table 2 circularly

The remaining $2n$ people at table 2, rotations identified:

$$(2n-1)! \text{ ways (Case A)} \qquad \frac{(2n-1)!}{2} \text{ ways (Case B, }2n\ge3\text{)}.$$

### Step 4: Multiply

The three steps are independent, so:

**Case A (oriented):**

$$\binom{3n}{n}\cdot(n-1)!\cdot(2n-1)!.$$

**Case B (unoriented):**

$$\binom{3n}{n}\cdot\frac{(n-1)!}{2}\cdot\frac{(2n-1)!}{2} = \frac14\binom{3n}{n}(n-1)!(2n-1)!,\qquad n\ge3.$$

(The reflection division applies to each table separately, hence the total factor $1/2\cdot1/2 = 1/4$.)

## The difference between the two cases

Case A distinguishes clockwise order $A,B,C$ from counterclockwise order $A,C,B$ — left and right neighbours are different people. Case B regards them as the same arrangement, like a necklace that can be flipped over, so each table's oriented count is halved.

## Worked examples

### Example: $n=2$ — 6 people, tables of 2 and 4

Choose table 1's occupants: $\binom62 = 15$.

- Case A: table of 2 seats has $(2-1)! = 1$ seating; table of 4 seats has $(4-1)! = 6$. Total: $15\cdot1\cdot6 = \mathbf{90}$.
- Case B: table of 2 is unchanged by flipping (factor 1, not $1/2$); table of 4 has $3!/2 = 3$. Total: $15\cdot1\cdot3 = \mathbf{45}$.

### Example: $n=3$ — 9 people, tables of 3 and 6

Choose table 1's occupants: $\binom93 = 84$.

- Case A: $84\cdot2!\cdot5! = 84\cdot2\cdot120 = \mathbf{20160}$.
- Case B: $84\cdot(2!/2)\cdot(5!/2) = 84\cdot1\cdot60 = \mathbf{5040}$.

Note $20160 = 4\cdot5040$, exactly the factor $1/4$ from identifying reflections at both tables.

## Edge cases

- $n=1$: tables of 1 and 2 seats. Case A: $\binom31\cdot0!\cdot1! = 3$. Case B: the reflection factor $1/2$ is invalid for the 1-person table; use factor 1, giving $\binom31\cdot1\cdot1! = 3$.
- $n=2$: the 2-person table's mirror image is itself, so its factor is 1 (as in the example above).
- Reflection identification requires $n\ge3$ at table 1 and $2n\ge3$ at table 2; combined condition $n\ge3$ for Case B in closed form.

## Condition

Rotations within each table are always identified. If seats were numbered, each table's circular factor would become its linear count ($n!$ and $(2n)!$) instead.

## Related

- Cheatsheet: [Circular permutations](../cheatsheets/circular-permutations.md)
- Derivation: [Circular arrangements](../derivations/circular-arrangement.md)
- Derivation: [Circular arrangements with reflections identified](../derivations/circular-arrangement-necklace.md)
- Guide: [Circular seating](../guides/circular-seating.md)
