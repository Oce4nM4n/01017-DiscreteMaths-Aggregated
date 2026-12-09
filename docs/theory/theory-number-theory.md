# Theory — Number theory

## Purpose
Number theory studies divisibility, primes, gcd, lcm, and congruences. The central
tools are Euclid's algorithm, Bézout's identity, and the gcd–lcm relationship.

## Notation

| Symbol | Meaning |
|---|---|
| `a | b` | a divides b |
| `gcd(a,b)` or `sfd(a,b)` | greatest common divisor |
| `lcm(a,b)` | least common multiple |
| `≡ (mod m)` | congruent modulo m |
| `φ(n)` | Euler's totient |

## Core syllabus

### Divisibility & primes
- `a|b` means b = a·k for some integer k.
- Prime p: only positive divisors 1 and p.
- Euclid's lemma: prime p|ab ⇒ p|a or p|b.
- General form: gcd(a,b)=1 and a|bc ⇒ a|c.

### Euclidean algorithm
Repeatedly replace (a,b) with (b, a mod b) until remainder 0; last non-zero remainder is gcd. Extended version tracks Bézout coefficients.

### Bézout's identity
`gcd(a,b) = s·a + t·b` for integers s, t (found by back-substitution). Every linear combination s·a+t·b is a multiple of gcd(a,b).

### gcd–lcm identity
`a·b = gcd(a,b)·lcm(a,b)` for positive integers.

## Why it works

- **gcd–lcm:** prime by prime, gcd takes min exponent, lcm takes max; min+max = sum of exponents.
- **Bézout:** each remainder in Euclid's algorithm is a linear combination of a,b; the last (gcd) inherits this.
- **Euclid's lemma:** if p∤a then gcd(p,a)=1, Bézout gives 1=s·p+t·a, multiply by b → p|b.

## Worked examples

**Example.** gcd(343,105) and s,t with s·343+t·105 = gcd.
343=3·105+28; 105=3·28+21; 28=1·21+7; 21=3·7+0 → gcd=7.
Back-substitute: 7=28−21=28−(105−3·28)=4·28−105=4·(343−3·105)−105=4·343−13·105 → s=4, t=−13.
Check: 4·343+(−13)·105 = 1372−1365 = 7. ✓

**Example.** lcm(343,105) = 343·105/7 = 5145.

**Example.** If 6|2·3, does 6|2 or 6|3? Neither — because 6 is not prime. Euclid's lemma needs primality (or coprimality).

## Connections
- Bézout coefficients give modular inverses (s·a ≡ 1 mod b when gcd(a,b)=1).
- gcd–lcm lets you find lcm from gcd without prime factorization.
- Coprimality is the condition for CRT and for Euclid's general lemma.

## Common traps
- `a|bc` alone does NOT imply `a|b` or `a|c` (need gcd(a,b)=1 or p prime).
- gcd(d,m)=1 is false in general for d=gcd(a,b), m=lcm(a,b).
- lcm/gcd need not be a multiple of gcd.

## Core vs extension
**Core:** divisibility, Euclid's algorithm, Bézout, gcd–lcm, Euclid's lemma, primes.
**Extension:** Euler's totient φ(n), Fermat's little theorem, modular inverses, primitive roots.

## Links
- Derivation: `../derivations/gcd-lcm-bezout.md`
- Formula explorer: `../formula-explorer/number-theory.md`
- Simulation: `../../content/simulations/sim-euclid.html` (euclidean algorithm)
- Topic guide: `../../content/topics/number-theory.md`
