# 01017 Discrete Mathematics Sample Exam 1 — Worked Solutions

Source: `Sample Exam 1 for Discrete Mathematics (Course 01017) - Dec 2011.pdf`. Free-response sample exam with official solutions ("LØSNINGER").

---
## Question 1 — Counting

**Statement.** 1. Skriv 1/(1 − 4x^2) på formen A/(1 − 2x) + B/(1 + 2x) for visse tal A og B.

**Answer.** A = 1/2, B = 1/2

**Worked solution.**
1. 1 - 4x^2 = (1 - 2x)(1 + 2x). Set 1/((1-2x)(1+2x)) = A/(1-2x) + B/(1+2x).
2. Multiplying: 1 = A(1+2x) + B(1-2x). x = 1/2 gives A = 1/2; x = -1/2 gives B = 1/2.
3. A = 1/2, B = 1/2. $A = 1/2, B = 1/2$

**Calculator.** None

---
## Question 2 — Counting

**Statement.** 2. Bestem en talfølge a0, a1, a2, ... således at $1/(1-4x^2) = \sum_{i=0}^{\infty} a_i x^i$.

**Answer.** $a_i = \frac{1}{2}(2^i + (-2)^i)$

**Worked solution.**
1. From part 1: 1/(1-4x^2) = 1/2 * 1/(1-2x) + 1/2 * 1/(1+2x).
2. Using $1/(1-2x) = \sum 2^i x^i$ and $1/(1+2x) = \sum (-2x)^i$.
3. So $a_i = \frac{1}{2}(2^i + (-2)^i)$.

**Calculator.** None

---
## Question 3 — Number theory

**Statement.** 1. Udfør Euklids udvidede algoritme på tallene 110 og 38. Find sfd(110, 38) og tal r og s så sfd(110, 38) = r $\cdot$ 110 + s $\cdot$ 38.

**Answer.** sfd(110, 38) = 2, r = 9, s = -26

**Worked solution.**
1. Euclid: 110 = 2 $\cdot$ 38 + 34, 38 = 1 $\cdot$ 34 + 4, 34 = 8 $\cdot$ 4 + 2, so gcd(110, 38) = 2.
2. Back-substitution: 2 = 34 - 8 $\cdot$ 4 = ... = 9 $\cdot$ 110 - 26 $\cdot$ 38.
3. sfd(110, 38) = 2, r = 9, s = -26. sfd(110, 38) = 2, r = 9, s = -26

**Calculator.** `extended_euclidean_table`

---
## Question 4 — Number theory

**Statement.** 2. Findes der heltal r og s så 1 = r $\cdot$ 110 + s $\cdot$ 38?

**Answer.** Nej

**Worked solution.**
1. Any integer combination $r\cdot110 + s\cdot38$ is a multiple of gcd(110, 38) = 2.
2. Since 1 is not divisible by 2, no such integers r, s exist.
3. Equivalently, $r\cdot110 + s\cdot38 = 2(r\cdot55 + s\cdot19)$ is always even, while 1 is odd.
4. Final answer: Nej

**Calculator.** None

---
## Question 5 — Logic and proofs

**Statement.** Formalisér slutningen i udsagnslogik og afgør om den er logisk korrekt:

Hvis Peter studerer hårdt og er klog vil han gå på universitetet.
Hvis Peter ikke studerer hårdt vil han ikke få et godt job.
Hvis Peter er klog, så vil han gå på universitetet eller han vil ikke få et godt job.

**Answer.** Gyldig (konklusionen er en logisk konsekvens af præmisserne).

**Worked solution.**
1. Symbols: s = Peter studies hard, k = Peter is clever, u = Peter goes to university, j = Peter gets a good job.
2. Premises: s $\land$ k $\to$ u, and $\lnot$ s $\to$ $\lnot$ j.
3. Conclusion: k $\to$ u $\lor$ $\lnot$ j.
4. Assume premises true and conclusion false: k $\to$ u $\lor$ $\lnot$ j false means k=T, u=F, j=T.
5. Then s $\land$ k $\to$ u with k=T, u=F forces s=F.
6. So $\lnot$ s = T.
7. But $\lnot$ s $\to$ $\lnot$ j with $\lnot$ s=T forces $\lnot$ j=T, i.e. j=F — contradicting j=T.
8. So premises cannot be true while conclusion false; the argument is valid.
9. Final answer: Gyldig (konklusionen er en logisk konsekvens af præmisserne).

**Calculator.** None

---
## Question 6 — Logic and proofs

**Statement.** 1. Oversæt $\forall x$ $\exists y$ (x $\cdot$ y > 0 $\to$ x < 0) til naturligt sprog og afgør hvorvidt den er sand i fortolkningen R.

**Answer.** Sand / True.

**Worked solution.**
1. Translation: "For every real x there exists a real y such that if x$\cdot$ y > 0 then x < 0."
Choose y = 0 for any x; then x$\cdot$ y > 0 is false, so the implication x$\cdot$ y > 0 $\to$ x < 0 is true (vacuously).
2. Hence the statement is true.
3. Final answer: Sand / True.

**Calculator.** None

---
## Question 7 — Logic and proofs

**Statement.** 2. Oversæt "π er ikke et rationelt tal" til en formel i prædikatlogik.

**Answer.** $\lnot \exists x \exists y (I(x) \land I(y) \land x \neq 0 \land \pi \cdot x = y)$

**Worked solution.**
1. A rational number is m/n for integers m, n with n $\neq$ 0. "$\pi$ is not rational" means there are no integers x, y with x $\neq$ 0 such that $\pi$ $\cdot$ x = y (i.e. $\pi$ = y/x).
2. I(x) means x is an integer.
3. So the formula is $\lnot$ $\exists x$ $\exists y$ (I(x) $\land$ I(y) $\land$ x $\neq$ 0 $\land$ $\pi$ $\cdot$ x = y).

**Calculator.** None

---
## Question 8 — Logic and proofs

**Statement.** Brug tableau-metoden til at vise at $\forall x$ $\forall y$ P(x, y) $\equiv$ $\forall y$ $\forall x$ P(x, y).

**Answer.** Gyldig (den logiske ækvivalens holder).

**Worked solution.**
1. Equivalence reduces to validity of $\forall x$ $\forall y$ P(x, y) $\leftrightarrow$ $\forall y$ $\forall x$ P(x, y).
2. Tableau with root ... : F closes on both branches (as shown in the official solution), so the formula is valid and the equivalence holds.
3. Final answer: Gyldig (den logiske ækvivalens holder).

**Calculator.** None

---
