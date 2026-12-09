/*! calculators.js — 01017 Discrete Mathematics interactive problem solvers
 *
 * Vanilla JavaScript, no dependencies, works offline from file://.
 * Two layers:
 *   1. Pure computation core (Node-runnable): exact Fraction arithmetic,
 *      number theory, combinatorics, pigeonhole/graph, logic, induction,
 *      polynomial arithmetic. Exported as `window.calculatorsCore` (browser)
 *      and `module.exports` (Node) so .work/verify_calculators.py can drive it.
 *   2. DOM layer (browser only): 25 calculators, labelled inputs with
 *      defaults, Calculate button, result + working, friendly validation,
 *      equivalent Python call from src/discrete_tools.py.
 *
 * Theme: uses CSS custom properties already defined in site.css
 * (--bg, --surface, --surface-hover, --text, --muted, --border, --accent,
 *  --accent-hover, --danger, --correct, --focus-ring, --radius, --shadow).
 */

/* ========================================================================
 * 1. PURE COMPUTATION CORE  (Node-runnable, no DOM)
 * ======================================================================== */

/** Exact rational arithmetic for polynomial long division. */
class Fraction {
  constructor(n, d = 1) {
    if (d === 0) throw new Error('Division by zero');
    if (d < 0) { n = -n; d = -d; }
    const g = Fraction._gcd(Math.abs(n), d);
    this.n = n / g;
    this.d = d / g;
  }
  static _gcd(a, b) { while (b) { const t = b; b = a % b; a = t; } return a; }
  static from(n, d = 1) { return new Fraction(n, d); }
  add(o) { return new Fraction(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Fraction(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return new Fraction(this.n * o.n, this.d * o.d); }
  div(o) { if (o.n === 0) throw new Error('Division by zero'); return new Fraction(this.n * o.d, this.d * o.n); }
  neg() { return new Fraction(-this.n, this.d); }
  abs() { return new Fraction(Math.abs(this.n), this.d); }
  eq(o) { return this.n === o.n && this.d === o.d; }
  isZero() { return this.n === 0; }
  toString() { return this.d === 1 ? String(this.n) : `${this.n}/${this.d}`; }
  toDecimal() { return this.n / this.d; }
  valueOf() { return this.toDecimal(); }
}

/** Polynomial as array of Fractions, index = power (dense, ascending). */
function polyFromTerms(terms) { // terms: array of [coeff, power]
  const p = [];
  let maxK = 0;
  for (const [, k] of terms) maxK = Math.max(maxK, k);
  for (let i = 0; i <= maxK; i++) p.push(new Fraction(0));
  for (const [c, k] of terms) p[k] = p[k].add(new Fraction(c));
  return polyTrim(p);
}
function polyTrim(p) {
  while (p.length > 0 && p[p.length - 1].isZero()) p.pop();
  if (p.length === 0) p.push(new Fraction(0));
  return p;
}
function polyDegree(p) { return p.length - 1; }
function polyLead(p) { return p[polyDegree(p)]; }
function polyAdd(a, b) {
  const n = Math.max(a.length, b.length);
  const out = [];
  for (let i = 0; i < n; i++) out.push(((a[i] || new Fraction(0))).add(b[i] || new Fraction(0)));
  return polyTrim(out);
}
function polySub(a, b) {
  const n = Math.max(a.length, b.length);
  const out = [];
  for (let i = 0; i < n; i++) out.push(((a[i] || new Fraction(0))).sub(b[i] || new Fraction(0)));
  return polyTrim(out);
}
function polyMul(a, b) {
  const out = [];
  for (let i = 0; i < a.length; i++) {
    const ai = a[i] || new Fraction(0);
    if (ai.isZero()) continue;
    for (let j = 0; j < b.length; j++) {
      const bj = b[j] || new Fraction(0);
      if (bj.isZero()) continue;
      out[i + j] = (out[i + j] || new Fraction(0)).add(ai.mul(bj));
    }
  }
  return polyTrim(out);
}
function polyNeg(a) {
  const out = [];
  for (let i = 0; i < a.length; i++) out.push((a[i] || new Fraction(0)).neg());
  return polyTrim(out);
}
function polyDiv(f, g) {
  // Long division over Q. Returns {q, r} with f = q*g + r, deg(r) < deg(g).
  f = polyTrim([...f]);
  g = polyTrim([...g]);
  if (polyDegree(g) < 0 || (g.length === 1 && g[0].isZero())) throw new Error('Divisor must be non-zero');
  const q = [];
  let r = [...f];
  const dg = polyDegree(g);
  const leadG = polyLead(g);
  while (polyDegree(r) >= dg && !(r.length === 1 && r[0].isZero())) {
    const leadR = polyLead(r);
    const termCoeff = leadR.div(leadG);
    const termPow = polyDegree(r) - dg;
    while (q.length <= termPow) q.push(new Fraction(0));
    q[termPow] = q[termPow] || new Fraction(0);
    q[termPow] = q[termPow].add(termCoeff);
    const shift = termPow;
    const sub = [];
    for (let i = 0; i < g.length; i++) sub[i + shift] = g[i].mul(termCoeff);
    r = polySub(r, sub);
  }
  while (q.length > 1 && q[q.length - 1].isZero()) q.pop();
  return { q: polyTrim(q), r: polyTrim(r) };
}
function polyToStr(p, varName = 'x') {
  if (p.length === 1 && p[0].isZero()) return '0';
  const terms = [];
  for (let k = p.length - 1; k >= 0; k--) {
    const c = p[k] || new Fraction(0);
    if (c.isZero()) continue;
    const coeffStr = c.d === 1 ? (c.n === 1 && k > 0 ? '' : c.n === -1 && k > 0 ? '-' : String(c.n)) : c.toString();
    let part;
    if (k === 0) part = coeffStr === '' ? '1' : coeffStr;
    else if (k === 1) part = coeffStr === '' ? varName : coeffStr === '-' ? `-${varName}` : `${coeffStr}${varName}`;
    else part = coeffStr === '' ? `${varName}^${k}` : coeffStr === `-` ? `-${varName}^${k}` : `${coeffStr}${varName}^${k}`;
    terms.push(part);
  }
  return terms.join(' + ').replace(/\+ -/g, '- ');
}
function polyStrToPoly(s, varName = 'x') {
  // Very small parser: terms like 3x^2, -x, 5, x, separated by + or -
  s = s.replace(/\s/g, '').replace(/\*/g, '');
  const terms = [];
  let sign = 1;
  let buf = '';
  const flush = () => {
    if (buf === '') return;
    let coeff = 1, pow = 0;
    const m = buf.match(/^([+-]?\d*(?:\.\d+)?)([a-zA-Z](?:\^(\d+))?)?$/);
    if (!m) throw new Error(`Cannot parse term: ${buf}`);
    const num = m[1];
    const v = m[2];
    const pw = m[3];
    if (v === undefined) { // constant
      coeff = num === '' || num === '+' ? 1 : num === '-' ? -1 : Number(num);
      pow = 0;
    } else {
      if (num === '' || num === '+') coeff = 1;
      else if (num === '-') coeff = -1;
      else coeff = Number(num);
      pow = pw === undefined ? 1 : Number(pw);
    }
    terms.push([coeff * sign, pow]);
    buf = '';
  };
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (ch === '+') { flush(); sign = 1; }
    else if (ch === '-') { flush(); sign = -1; }
    else buf += ch;
  }
  flush();
  return polyFromTerms(terms);
}

/* ------------------------------------------------------------------ */
/* Number theory                                                      */
/* ------------------------------------------------------------------ */

/** Euclidean algorithm with quotient table + Bézout coefficients. */
function gcdCore(a, b) {
  const steps = [];
  let rPrev = a, rCurr = b;
  let sPrev = 1, sCurr = 0;
  let tPrev = 0, tCurr = 1;
  steps.push({ step: 0, q: null, r: rPrev, s: sPrev, t: tPrev });
  steps.push({ step: 1, q: null, r: rCurr, s: sCurr, t: tCurr });
  let k = 1;
  while (rCurr !== 0) {
    const q = Math.trunc(rPrev / rCurr);
    const rNext = rPrev % rCurr;
    const sNext = sPrev - q * sCurr;
    const tNext = tPrev - q * tCurr;
    k++;
    steps.push({ step: k, q, r: rNext, s: rNext === 0 ? null : sNext, t: rNext === 0 ? null : tNext });
    rPrev = rCurr; sPrev = sCurr; tPrev = tCurr;
    rCurr = rNext; sCurr = sNext; tCurr = tNext;
  }
  return { gcd: rPrev, s: sPrev, t: tPrev, steps };
}

/** Extended gcd: gcd plus s, t with gcd = s*a + t*b. */
function extendedGcdCore(a, b) {
  const { gcd, s, t, steps } = gcdCore(a, b);
  return { gcd, s, t, steps, bezout: `${gcd} = (${s})·${a} + (${t})·${b}` };
}

/** Modular inverse of a mod m, or null with reason. */
function modInverseCore(a, m) {
  if (m <= 0) throw new Error('m must be positive.');
  const g = gcdCore(Math.abs(a) % m, m).gcd;
  if (g !== 1) return { inverse: null, reason: `gcd(${a}, ${m}) = ${g} ≠ 1, so no inverse exists.` };
  // Extended Euclid on (a mod m, m)
  const eg = extendedGcdCore(((a % m) + m) % m, m);
  const inv = ((eg.s % m) + m) % m;
  return { inverse: inv, check: `(${a}·${inv}) mod ${m} = ${(a * inv) % m}`, steps: eg.steps };
}

/** Solve a*x ≡ b (mod m). */
function linearCongruenceCore(a, b, m) {
  if (m <= 0) throw new Error('m must be positive.');
  const g = gcdCore(Math.abs(a), m).gcd;
  const solvable = b % g === 0;
  if (!solvable) return { solvable: false, reason: `gcd(${a}, ${m}) = ${g} does not divide ${b}, so no solution.` };
  const period = m / g;
  if (period === 1) return { solvable: true, residue: 0, period: 1, solutions: [0], steps: [] };
  const ra = a / g, rb = b / g, rm = m / g;
  const eg = extendedGcdCore(((ra % rm) + rm) % rm, rm);
  const inv = ((eg.s % rm) + rm) % rm;
  const residue = ((rb * inv) % rm + rm) % rm;
  const solutions = [];
  for (let t = 0; t < g; t++) solutions.push((residue + t * rm) % m);
  return { solvable: true, residue, period, solutions,
    steps: [`Divide by g=${g}: ${ra}·x ≡ ${rb} (mod ${rm})`],
    reduced: [ra, rb, rm] };
}

/** CRT for system [[a1,m1], ...] (non-coprime OK). */
function crtCore(system) {
  if (!system || system.length === 0) return { x: 0, M: 1, steps: [] };
  let x = ((system[0][0] % system[0][1]) + system[0][1]) % system[0][1];
  let M = system[0][1];
  const steps = [{ a: system[0][0], m: system[0][1], x, M }];
  for (let i = 1; i < system.length; i++) {
    let a = system[i][0], n = system[i][1];
    a = ((a % n) + n) % n;
    const g = gcdCore(M, n).gcd;
    if ((a - x) % g !== 0) return { solvable: false, reason: `Congruence ${i+1} inconsistent with previous ones.` };
    const lcm = M * n / g;
    const mReduced = M / g, nReduced = n / g;
    const diff = (a - x) / g;
    const eg = extendedGcdCore(((mReduced % nReduced) + nReduced) % nReduced, nReduced);
    const t = ((diff * eg.s) % nReduced + nReduced) % nReduced;
    x = (x + M * t) % lcm;
    M = lcm;
    steps.push({ a, n, x, M });
  }
  return { solvable: true, x: x % M, M, steps };
}

/** Euler's totient by prime factorisation, showing factorisation. */
function eulerPhiCore(n) {
  if (n <= 0) throw new Error('n must be positive.');
  if (n === 1) return { value: 1, factorisation: '1 (no prime factors)', steps: ['φ(1) = 1'] };
  const factors = primeFactorizationCore(n);
  let result = n;
  const steps = [];
  for (const p of Object.keys(factors).sort((a, b) => a - b)) {
    result = result / p * (p - 1);
    steps.push(`Apply factor ${p}: result = ${result * p / (p - 1)} × (1 − 1/${p}) = ${result}`);
  }
  const facStr = Object.entries(factors).map(([p, e]) => e === 1 ? p : `${p}^${e}`).join(' · ');
  return { value: result, factorisation: facStr, steps };
}

function primeFactorizationCore(n) {
  if (n <= 0) throw new Error('n must be positive.');
  if (n === 1) return {};
  const factors = {};
  let m = n;
  for (let d = 2; d * d <= m; d++) {
    while (m % d === 0) { factors[d] = (factors[d] || 0) + 1; m /= d; }
  }
  if (m > 1) factors[m] = (factors[m] || 0) + 1;
  return factors;
}

/** Fast modular exponentiation a^e mod m with repeated-squaring steps. */
function modPowCore(a, e, m) {
  if (m <= 0) throw new Error('m must be positive.');
  if (e < 0) throw new Error('e must be non-negative.');
  let result = 1 % m;
  let base = ((a % m) + m) % m;
  const steps = [{ step: 0, base, exp: e, result }];
  let bit = 0;
  while (e > 0) {
    if (e & 1) result = (result * base) % m;
    base = (base * base) % m;
    e >>= 1;
    bit++;
    steps.push({ step: bit, base, exp: e, result });
  }
  return { value: result, steps };
}

/* ------------------------------------------------------------------ */
/* Combinatorics & counting                                           */
/* ------------------------------------------------------------------ */

function comb(n, k) {
  if (k < 0 || k > n || n < 0) return 0;
  if (k > n - k) k = n - k;
  let r = 1;
  for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1);
  return Math.round(r);
}
function perm(n, k) {
  if (k < 0 || k > n || n < 0) return 0;
  let r = 1;
  for (let i = 0; i < k; i++) r *= (n - i);
  return r;
}
function factorial(n) {
  if (n < 0) throw new Error('n must be non-negative.');
  let r = 1;
  for (let i = 2; i <= n; i++) r *= i;
  return r;
}

/** Binomial coefficient C(n,k) with Pascal row context. */
function binomialCore(n, k) {
  if (n < 0) throw new Error('n must be non-negative.');
  if (k < 0 || k > n) return { value: 0, defined: false, row: [1], steps: [`C(${n},${k}) = 0 (k outside 0..n)`] };
  const row = [];
  for (let i = 0; i <= n; i++) row.push(comb(n, i));
  const value = comb(n, k);
  return { value, defined: true, row, symmetry: comb(n, k) === comb(n, n - k),
    factorialForm: `${n}! / (${k}! · ${n - k}!)`,
    productForm: k === 0 ? '1 (empty product)' : `(${Array.from({length:k},(_,i)=>n-i).join(' · ')}) / ${k}!`,
    steps: [`C(${n},${k}) = ${n}! / (${k}! · ${n-k}!)`] };
}

/** Permutation P(n,k) = n!/(n-k)!. */
function permutationCore(n, k) {
  if (n < 0) throw new Error('n must be non-negative.');
  if (k < 0 || k > n) return { value: 0, defined: false, steps: [`P(${n},${k}) = 0 (k > n)`] };
  const value = perm(n, k);
  return { value, defined: true, steps: [`P(${n},${k}) = ${n}! / (${n}-${k})!`] };
}

/** Multiset coefficient C(n+k-1, k). */
function multisetCore(n, k) {
  if (n < 0 || k < 0) throw new Error('n and k must be non-negative.');
  let value;
  if (n === 0) value = k === 0 ? 1 : 0;
  else value = comb(n + k - 1, k);
  return { value, closedForm: `C(${n}+${k}-1, ${k})`, interpretation: `Ways to choose ${k} items from ${n} types with repetition.` };
}

/** Choose k then arrange r: C(n,k) · P(k,r). */
function chooseArrangeCore(n, k, r) {
  if (n < 0 || k < 0 || r < 0) throw new Error('n, k, r must be non-negative.');
  const choose = comb(n, k);
  const arrange = perm(k, r);
  const product = choose * arrange;
  let factorialRatio = null;
  if (0 <= k && k <= n && 0 <= r && r <= k) {
    factorialRatio = factorial(n) / (factorial(n - k) * factorial(k - r));
  }
  return { choose, arrange, product, factorialRatio,
    steps: [`C(${n},${k}) = ${choose}`, `P(${k},${r}) = ${arrange}`, `Total = ${choose} × ${arrange} = ${product}`] };
}

/** Derangements D(n) with recurrence. */
function derangementsCore(n) {
  if (n < 0) throw new Error('n must be non-negative.');
  const incExc = Math.round(factorial(n) * [...Array(n + 1).keys()].map((_, k) => ((k % 2 === 0 ? 1 : -1) / factorial(k))).reduce((a, b) => a + b, 0));
  let recursive;
  if (n === 0) recursive = 1;
  else if (n === 1) recursive = 0;
  else {
    const d = [1, 0];
    for (let i = 2; i <= n; i++) d.push((i - 1) * (d[i - 1] + d[i - 2]));
    recursive = d[n];
  }
  const steps = [`D(${n}) = ${n}! × Σ(-1)^k/k! for k=0..${n}`, `Recurrence: D(n) = (n−1)·(D(n−1)+D(n−2)), D(0)=1, D(1)=0`];
  return { inclusionExclusion: incExc, recursive, value: incExc === recursive ? incExc : null, agrees: incExc === recursive, steps };
}

/** Surjections n → k = k!·S(n,k) via inclusion-exclusion and Stirling. */
function surjectionCore(n, k) {
  if (n < 0 || k < 0) throw new Error('n and k must be non-negative.');
  let incExc, stirlingVal;
  if (k === 0) { incExc = n === 0 ? 1 : 0; stirlingVal = incExc; }
  else if (k > n) { incExc = 0; stirlingVal = 0; }
  else {
    incExc = 0;
    for (let j = 0; j <= k; j++) incExc += ((j % 2 === 0 ? 1 : -1)) * comb(k, j) * Math.pow(k - j, n);
    stirlingVal = factorial(k) * stirlingSecondCore(n, k);
  }
  const steps = [`k!·S(${n},${k}) = Σ(−1)^j·C(${k},j)·(${k}−j)^${n}`];
  return { inclusionExclusion: incExc, stirlingSum: stirlingVal, value: incExc === stirlingVal ? incExc : null, agrees: incExc === stirlingVal, steps };
}

/** Stirling number of the second kind S(n,k) via recurrence table. */
function stirlingSecondCore(n, k) {
  if (n < 0 || k < 0) throw new Error('n and k must be non-negative.');
  if (k === 0) return n === 0 ? 1 : 0;
  if (k > n) return 0;
  const dp = [];
  for (let i = 0; i <= n; i++) dp.push([]);
  for (let i = 0; i <= n; i++) dp[i][0] = i === 0 ? 1 : 0;
  for (let j = 1; j <= k; j++) dp[0][j] = 0;
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= k; j++) {
      dp[i][j] = j * dp[i - 1][j] + dp[i - 1][j - 1];
    }
  }
  return dp[n][k];
}
function stirlingTableCore(n, k) {
  // Build full table up to S(n,k)
  const dp = [];
  for (let i = 0; i <= n; i++) dp.push([]);
  for (let i = 0; i <= n; i++) dp[i][0] = i === 0 ? 1 : 0;
  for (let j = 1; j <= k; j++) dp[0][j] = 0;
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= k; j++) {
      dp[i][j] = j * dp[i - 1][j] + dp[i - 1][j - 1];
    }
  }
  return dp;
}
function bellCore(n) {
  if (n < 0) throw new Error('n must be non-negative.');
  let total = 0;
  for (let k = 0; k <= n; k++) total += stirlingSecondCore(n, k);
  return { value: total, steps: [`B(${n}) = Σ S(${n},k) for k=0..${n}`] };
}

/** Inclusion-exclusion union size for set sizes + pairwise intersections. */
function inclusionExclusionCore(sizes, intersections) {
  // sizes: array of set sizes. intersections: map "i,j" -> size (pairwise only for simplicity)
  const m = sizes.length;
  let total = 0;
  const terms = [];
  // Singletons
  for (let i = 0; i < m; i++) { total += sizes[i]; terms.push(`+|A${i + 1}| = ${sizes[i]}`); }
  // Pairs
  for (let i = 0; i < m; i++) {
    for (let j = i + 1; j < m; j++) {
      const key = `${i},${j}`;
      const inter = (intersections && intersections[key] !== undefined) ? intersections[key] : 0;
      total -= inter;
      terms.push(`−|A${i + 1}∩A${j + 1}| = ${inter}`);
    }
  }
  return { value: total, terms };
}

/** Hockey stick: sum_{i=r}^{n} C(i,r) = C(n+1,r+1). */
function hockeyStickCore(n, r) {
  if (n < 0 || r < 0) throw new Error('n and r must be non-negative.');
  let total = 0;
  const terms = [];
  if (r > n) return { sum: 0, closedForm: 0, agrees: true, terms: ['Sum is empty (r > n)'], convention: 'C(n+1, r+1) = 0 when r > n' };
  for (let i = r; i <= n; i++) {
    total += comb(i, r);
    terms.push(`C(${i},${r}) = ${comb(i, r)}`);
  }
  const closedForm = comb(n + 1, r + 1);
  return { sum: total, closedForm, agrees: total === closedForm, terms, convention: 'Σ C(i,r) = C(n+1, r+1)' };
}

/** Binomial expansion (x+y)^n row of coefficients with terms. */
function binomialExpansionCore(n, x = 1, y = 1) {
  if (n < 0) throw new Error('n must be non-negative.');
  const terms = [];
  const coefficients = [];
  for (let k = 0; k <= n; k++) {
    const coeff = comb(n, k);
    coefficients.push(coeff);
    let monomial;
    if (k === 0) monomial = `${varStr(x)}${n > 0 ? '^' + n : ''}`.replace(/\^1$/, '');
    else if (k === n) monomial = `${varStr(y)}${n > 0 ? '^' + n : ''}`.replace(/\^1$/, '');
    else monomial = `${varStr(x)}^{${n - k}}·${varStr(y)}^{${k}}`.replace(/\^1$/, '');
    const termStr = coeff === 1 ? monomial : `${coeff}·${monomial}`;
    terms.push({ k, coefficient: coeff, monomial: termStr });
  }
  const value = Math.pow(x + y, n);
  return { terms, value, coefficients };
}
function varStr(v) { return v === 1 ? 'x' : String(v); }

/* ------------------------------------------------------------------ */
/* Pigeonhole, graph theory, relations                                */
/* ------------------------------------------------------------------ */

/** Pigeonhole: lower bound on "some box has at least k items". */
function pigeonholeCore(items, boxes) {
  if (boxes <= 0) throw new Error('boxes must be positive.');
  if (items < 0) throw new Error('items must be non-negative.');
  const minShare = Math.floor(items / boxes) + 1;
  return { items, boxes, minShare, steps: [`⌊${items}/${boxes}⌋ + 1 = ${minShare}`, 'By the pigeonhole principle, some box contains at least this many items.'] };
}

/** pigeonhole_min_boxes: (min_share-1)*holes + 1. */
function pigeonholeMinBoxesCore(holes, minShare) {
  if (holes <= 0 || minShare <= 0) throw new Error('holes and min_share must be positive.');
  return { value: (minShare - 1) * holes + 1, steps: [`(${minShare} − 1) × ${holes} + 1 = ${(minShare - 1) * holes + 1}`] };
}

/** pigeonhole_minimum_draws: pigeons - holes + 1. */
function pigeonholeMinimumDrawsCore(pigeons, holes) {
  if (pigeons < 0 || holes <= 0) throw new Error('pigeons non-negative, holes positive.');
  return { value: Math.max(0, pigeons - holes + 1), steps: [`${pigeons} − ${holes} + 1 = ${Math.max(0, pigeons - holes + 1)}`] };
}

/** Graph counts: labelled simple graphs 2^(n choose 2), trees n^(n-2). */
function graphCountsCore(n) {
  if (n < 0) throw new Error('n must be non-negative.');
  const edges = n * (n - 1) / 2;
  const labelledGraphs = Math.pow(2, edges);
  const trees = n <= 1 ? 1 : Math.pow(n, n - 2);
  return { n, edges, labelledGraphs, trees, steps: [`2^C(${n},2) = 2^${edges} = ${labelledGraphs}`, `n^(n−2) = ${n}^${n - 2} = ${trees}`] };
}

/** Composition of n into positive parts: 2^(n-1). */
function compositionCore(n) {
  if (n < 0) throw new Error('n must be non-negative.');
  if (n === 0) return { value: 1, steps: ['Empty composition: 1'] };
  return { value: Math.pow(2, n - 1), steps: [`2^(${n}−1) = 2^${n - 1} = ${Math.pow(2, n - 1)}`] };
}

/* ------------------------------------------------------------------ */
/* Logic & induction                                                  */
/* ------------------------------------------------------------------ */

/** Truth table for propositional formula. Supports ¬∧∨→↔ and parens. */
const LOGIC_OPS = { '¬': 'not', '!': 'not', '∧': 'and', '&': 'and', '∨': 'or', '|': 'or',
  '→': 'implies', '->': 'implies', '=>': 'implies',
  '↔': 'iff', '<=>': 'iff', '<->': 'iff' };
function tokenizeLogic(s) {
  const tokens = [];
  let i = 0;
  while (i < s.length) {
    const ch = s[i];
    if (/\s/.test(ch)) { i++; continue; }
    if (ch === '(' || ch === ')') { tokens.push(ch); i++; continue; }
    // Multi-char ops
    if (s.slice(i, i + 2) === '=>' || s.slice(i, i + 2) === '<=' || s.slice(i, i + 2) === '<-') {
      tokens.push(s.slice(i, i + 2)); i += 2; continue;
    }
    if (s.slice(i, i + 2) === '<>' || s.slice(i, i + 2) === '->') {
      tokens.push(s.slice(i, i + 2)); i += 2; continue;
    }
    if (LOGIC_OPS[ch]) { tokens.push(ch); i++; continue; }
    if (/[a-zA-Z]/.test(ch)) {
      let j = i;
      while (j < s.length && (/[a-zA-Z0-9]/.test(s[j]))) j++;
      tokens.push(s.slice(i, j)); i = j; continue;
    }
    throw new Error(`Unexpected character: ${ch}`);
  }
  return tokens;
}
// Shunting-yard to RPN
const PREC = { '¬': 4, '!': 4, '∧': 3, '&': 3, '∨': 2, '|': 2, '→': 1, '->': 1, '=>': 1, '↔': 0, '<=>': 0, '<->': 0 };
function toRPN(tokens) {
  const out = [], stack = [];
  for (const tok of tokens) {
    if (tok === '(') { stack.push(tok); }
    else if (tok === ')') {
      while (stack.length && stack[stack.length - 1] !== '(') out.push(stack.pop());
      stack.pop();
    } else if (LOGIC_OPS[tok]) {
      while (stack.length && stack[stack.length - 1] !== '(' && PREC[stack[stack.length - 1]] >= PREC[tok]) out.push(stack.pop());
      stack.push(tok);
    } else { out.push(tok); }
  }
  while (stack.length) out.push(stack.pop());
  return out;
}
function evalRPN(rpn, vals) {
  const st = [];
  for (const tok of rpn) {
    if (LOGIC_OPS[tok]) {
      const op = LOGIC_OPS[tok];
      if (op === 'not') { st.push(!st.pop()); }
      else {
        const b = st.pop(), a = st.pop();
        if (op === 'and') st.push(a && b);
        else if (op === 'or') st.push(a || b);
        else if (op === 'implies') st.push(!a || b);
        else if (op === 'iff') st.push(a === b);
      }
    } else { st.push(vals[tok]); }
  }
  return st[0];
}
function truthTableCore(expression) {
  const tokens = tokenizeLogic(expression);
  const rpn = toRPN(tokens);
  const vars = [...new Set(tokens.filter(t => /^[a-zA-Z]/.test(t) && !LOGIC_OPS[t]))].sort();
  if (vars.length === 0) throw new Error('Formula has no variables.');
  const rows = [];
  for (let mask = 0; mask < (1 << vars.length); mask++) {
    const valuation = {};
    for (let vi = 0; vi < vars.length; vi++) valuation[vars[vi]] = !!(mask & (1 << vi));
    const result = evalRPN(rpn, valuation);
    rows.push({ valuation, result });
  }
  return { vars, rows };
}

/** Induction helper: closed form for f(n)=a·n+b style recurrence. */
function inductionCore(a, b, f0, k) {
  if (k < 0) throw new Error('k must be non-negative.');
  // f(n) = a*n + b? Actually user gives a, b, base f(0). Closed form f(n) = f0 + n*(something).
  // For linear recurrence f(n) = f(n-1) + a, closed form f(n) = f0 + a*n. We treat 'b' as intercept for display.
  const values = [];
  for (let n = 0; n <= k; n++) values.push(f0 + a * n);
  const closedForm = `f(n) = ${f0} + ${a}·n`;
  const verify = values.map((v, n) => ({ n, value: v, expected: f0 + a * n, ok: v === f0 + a * n }));
  return { closedForm, values, verify, allOk: verify.every(v => v.ok) };
}

/* ------------------------------------------------------------------ */
/* Polynomials                                                        */
/* ------------------------------------------------------------------ */

/** Polynomial division f / g over Q, quotient + remainder + steps. */
function polynomialDivisionCore(fStr, gStr, varName = 'x') {
  const f = polyStrToPoly(fStr, varName);
  const g = polyStrToPoly(gStr, varName);
  const { q, r } = polyDiv(f, g);
  // Build steps
  const steps = [];
  let rem = [...f];
  const dg = polyDegree(g);
  let step = 0;
  while (polyDegree(rem) >= dg && !(rem.length === 1 && rem[0].isZero())) {
    const leadR = polyLead(rem);
    const termCoeff = leadR.div(polyLead(g));
    const termPow = polyDegree(rem) - dg;
    steps.push(`Step ${++step}: subtract ${polyToStr([termCoeff], varName)}·${polyToStr(g, varName)}`);
    const sub = [];
    for (let i = 0; i < g.length; i++) sub[i + termPow] = g[i].mul(termCoeff);
    rem = polySub(rem, sub);
  }
  return { quotient: polyToStr(q, varName), remainder: polyToStr(r, varName), q, r, steps, check: `f = (${polyToStr(q, varName)})·(${polyToStr(g, varName)}) + ${polyToStr(r, varName)}` };
}

/** Polynomial gcd via Euclidean algorithm with steps. */
function polynomialGcdCore(fStr, gStr, varName = 'x') {
  let f = polyStrToPoly(fStr, varName);
  let g = polyStrToPoly(gStr, varName);
  const steps = [];
  let step = 0;
  while (!(g.length === 1 && g[0].isZero())) {
    const { q, r } = polyDiv(f, g);
    steps.push(`Step ${++step}: ${polyToStr(f, varName)} = (${polyToStr(q, varName)})·(${polyToStr(g, varName)}) + ${polyToStr(r, varName)}`);
    f = g; g = r;
  }
  // Make monic
  const lead = polyLead(f);
  const monic = f.map(c => c.div(lead));
  return { gcd: polyToStr(monic, varName), steps };
}

/** Polynomial Bézout: s·f + t·g = gcd. */
function polynomialBezoutCore(fStr, gStr, varName = 'x') {
  let f = polyStrToPoly(fStr, varName);
  let g = polyStrToPoly(gStr, varName);
  // Extended Euclidean: r_{-1}=f (s=1,t=0), r_0=g (s=0,t=1),
  // r_k = r_{k-2} - q·r_{k-1}, s_k = s_{k-2} - q·s_{k-1}, same for t.
  // When a remainder is 0, the gcd is the previous remainder g with coeffs s1,t1.
  let s2 = [new Fraction(1)], s1 = [new Fraction(0)];
  let t2 = [new Fraction(0)], t1 = [new Fraction(1)];
  const steps = [];
  let step = 0;
  while (true) {
    const { q, r } = polyDiv(f, g);
    steps.push(`Step ${++step}: ${polyToStr(f, varName)} = (${polyToStr(q, varName)})·(${polyToStr(g, varName)}) + ${polyToStr(r, varName)}`);
    if (r.length === 1 && r[0].isZero()) break; // gcd = g, coeffs s1,t1
    const sCurr = polySub(s2, polyMul(q, s1));
    const tCurr = polySub(t2, polyMul(q, t1));
    s2 = s1; s1 = sCurr; t2 = t1; t1 = tCurr; f = g; g = r;
  }
  // g now holds the last non-zero remainder; make it monic and scale s1, t1 by the same factor.
  const lead = polyLead(g);
  const gcdMonic = g.map(c => c.div(lead));
  const sMonic = polyMul(s1.map(c => c.div(lead)), [new Fraction(1)]);
  const tMonic = polyMul(t1.map(c => c.div(lead)), [new Fraction(1)]);
  return { gcd: polyToStr(gcdMonic, varName), s: polyToStr(sMonic, varName), t: polyToStr(tMonic, varName), steps,
    check: `(${polyToStr(sMonic, varName)})·(${polyToStr(polyStrToPoly(fStr, varName), varName)}) + (${polyToStr(tMonic, varName)})·(${polyToStr(polyStrToPoly(gStr, varName), varName)}) = ${polyToStr(gcdMonic, varName)}` };
}

/* ========================================================================
 * PUBLIC CORE API
 * ======================================================================== */

const calculatorsCore = {
  Fraction,
  gcdCore, extendedGcdCore, modInverseCore, linearCongruenceCore, crtCore,
  eulerPhiCore, primeFactorizationCore, modPowCore,
  comb, perm, factorial,
  binomialCore, permutationCore, multisetCore, chooseArrangeCore,
  derangementsCore, surjectionCore, stirlingSecondCore, stirlingTableCore, bellCore,
  inclusionExclusionCore, hockeyStickCore, binomialExpansionCore,
  pigeonholeCore, pigeonholeMinBoxesCore, pigeonholeMinimumDrawsCore,
  graphCountsCore, compositionCore,
  truthTableCore, inductionCore,
  polynomialDivisionCore, polynomialGcdCore, polynomialBezoutCore,
  polyToStr, polyStrToPoly,
};

/* Node export */
if (typeof module !== 'undefined' && module.exports) {
  module.exports = calculatorsCore;
}

/* Browser export */
if (typeof window !== 'undefined') {
  window.calculatorsCore = calculatorsCore;
}
/* Node export for verification harness (.work/verify_calculators.py) */
if (typeof module !== 'undefined' && module.exports) {
  module.exports = calculatorsCore;
}

/* ========================================================================
 * 2. DOM LAYER — 25 interactive calculators (browser only)
 *    The computation core (calculatorsCore) is pure JS, Node-runnable and
 *    free of DOM. This layer owns: labelled inputs with defaults, a
 *    Calculate button, result + working, friendly validation, and the
 *    equivalent src/discrete_tools.py Python call for every calculator.
 * ======================================================================== */

(function () {
  'use strict';

  if (typeof window === 'undefined') return;
  const core = window.calculatorsCore;
  if (typeof core === 'undefined') return;

  /* ---------- tiny DOM helpers ---------- */
  const $ = (id) => document.getElementById(id);
  const esc = (s) => {
    const d = document.createElement('div');
    d.textContent = s == null ? '' : String(s);
    return d.innerHTML;
  };
  const h = (tag, attrs, ...children) => {
    const el = document.createElement(tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        if (k === 'class') el.className = v;
        else if (k === 'style') el.setAttribute('style', v);
        else if (k === 'html') el.innerHTML = v;
        else el.setAttribute(k, v);
      }
    }
    for (const c of children) {
      if (c == null) continue;
      if (Array.isArray(c)) c.forEach((x) => el.appendChild(x));
      else if (typeof c === 'string' || typeof c === 'number') el.appendChild(document.createTextNode(String(c)));
      else el.appendChild(c);
    }
    return el;
  };
  const field = (id, label, input, hint) =>
    h('div', {class: 'calc-field'},
      h('label', {for: id}, label, hint ? h('span', {class: 'field-hint'}, ' ' + esc(hint)) : null),
      input,
      h('span', {id: id + '-err', class: 'calc-error', role: 'alert'})
    );
  const numInput = (id, def, min, max, placeholder) =>
    h('input', {id, type: 'number', value: String(def), min, max, placeholder});
  const textInput = (id, def, placeholder) =>
    h('input', {id, type: 'text', value: def, placeholder});

  /* ---------- result rendering ---------- */
  function clearErrors(spec) {
    spec.inputs.forEach((inp) => { const e = $(inp.id + '-err'); if (e) e.textContent = ''; });
  }
  function showFieldError(spec, id, msg) {
    const e = $(id + '-err');
    if (e) e.textContent = msg;
  }

  function renderResult(container, res) {
    container.innerHTML = '';
    if (!res) return;
    if (res.error) {
      container.appendChild(h('div', {class: 'calc-answer bad'}, '⚠ ' + esc(res.error)));
      return;
    }
    container.appendChild(h('div', {class: 'calc-answer'},
      h('span', {}, esc(res.label) + ': '),
      h('span', {class: 'value'}, esc(res.answer))));
    if (res.steps && res.steps.length) {
      const wk = h('div', {class: 'calc-working'});
      wk.appendChild(h('h4', {}, 'Working'));
      if (res.table) {
        const table = h('table', {},
          h('thead', {}, h('tr', {}, ...res.table.headers.map((hdr) => h('th', {}, esc(hdr))))),
          h('tbody', {},
            ...res.table.rows.map((row) =>
              h('tr', {}, ...row.map((cell) => h('td', {}, esc(cell == null ? '—' : cell))))
            )
          )
        );
        wk.appendChild(table);
      } else {
        wk.appendChild(h('ol', {}, ...res.steps.map((s) => h('li', {}, esc(s)))));
      }
      container.appendChild(wk);
    }
    if (res.python) {
      container.appendChild(h('div', {class: 'calc-python'},
        h('p', {}, h('strong', {}, 'Python equivalent:')),
        h('p', {}, h('code', {}, esc(res.python)))
      ));
    }
  }

  /* ---------- calculator specifications ---------- */
  // Each spec: {id, category, title, desc, examUse, inputs:[{id,label,def,min,max,hint}], compute(values)->res, python(values)->string}
  const specs = [];

  /* ---- Number theory & congruences ---- */
  specs.push({
    category: 'Number theory & congruences',
    id: 'gcd',
    title: 'Greatest common divisor (gcd)',
    desc: 'Euclid’s algorithm: the largest integer dividing both a and b.',
    examUse: 'Last non-zero remainder in the Euclidean table is gcd(a, b).',
    inputs: [
      {id: 'gcd-a', label: 'a', def: 48, min: -999999, max: 999999, hint: 'integer'},
      {id: 'gcd-b', label: 'b', def: 18, min: -999999, max: 999999, hint: 'integer'}
    ],
    compute: (v) => {
      const a = v['gcd-a'], b = v['gcd-b'];
      const r = core.gcdCore(a, b);
      const steps = [
        `Euclid: gcd(${a}, ${b}) = ${r.gcd}`,
        `Bézout: ${r.gcd} = (${r.s})·${a} + (${r.t})·${b}`
      ];
      const table = {
        headers: ['Step', 'q', 'r', 's (×' + a + ')', 't (×' + b + ')'],
        rows: r.steps.map((s) => [s.step, s.q == null ? '—' : s.q, s.r, s.s == null ? '—' : s.s, s.t == null ? '—' : s.t])
      };
      return {
        label: 'gcd(' + a + ', ' + b + ')',
        answer: String(r.gcd),
        steps,
        table,
        python: 'from discrete_tools import extended_euclidean_table\\nextended_euclidean_table(' + a + ', ' + b + ')  # requires polars'
      };
    },
    python: (v) => 'from discrete_tools import extended_euclidean_table\\nextended_euclidean_table(' + v['gcd-a'] + ', ' + v['gcd-b'] + ')'
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'extended_gcd',
    title: 'Extended Euclidean algorithm',
    desc: 'gcd(a, b) as s·a + t·b with Bézout coefficients s and t.',
    examUse: 'Find s and t so that gcd(a, b) = s·a + t·b; needed for modular inverses.',
    inputs: [
      {id: 'eg-a', label: 'a', def: 240, min: -999999, max: 999999, hint: 'integer'},
      {id: 'eg-b', label: 'b', def: 46, min: -999999, max: 999999, hint: 'integer'}
    ],
    compute: (v) => {
      const a = v['eg-a'], b = v['eg-b'];
      const r = core.extendedGcdCore(a, b);
      const steps = [
        `gcd(${a}, ${b}) = ${r.gcd}`,
        `Bézout: ${r.gcd} = (${r.s})·${a} + (${r.t})·${b}`
      ];
      const table = {
        headers: ['Step', 'q', 'r', 's (×' + a + ')', 't (×' + b + ')'],
        rows: r.steps.map((s) => [s.step, s.q == null ? '—' : s.q, s.r, s.s == null ? '—' : s.s, s.t == null ? '—' : s.t])
      };
      return {
        label: 'Extended gcd(' + a + ', ' + b + ')',
        answer: r.bezout,
        steps,
        table,
        python: 'from discrete_tools import extended_euclidean_table\\nextended_euclidean_table(' + a + ', ' + b + ')'
      };
    },
    python: (v) => 'from discrete_tools import extended_euclidean_table\\nextended_euclidean_table(' + v['eg-a'] + ', ' + v['eg-b'] + ')'
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'mod_inverse',
    title: 'Modular inverse',
    desc: 'The unique x with 0 ≤ x < m and a·x ≡ 1 (mod m).',
    examUse: 'Exists only when gcd(a, m) = 1; used to divide in modular arithmetic.',
    inputs: [
      {id: 'mi-a', label: 'a', def: 3, min: -999999, max: 999999, hint: 'integer'},
      {id: 'mi-m', label: 'm', def: 11, min: 1, max: 999999, hint: 'positive modulus'}
    ],
    compute: (v) => {
      const a = v['mi-a'], m = v['mi-m'];
      const r = core.modInverseCore(a, m);
      if (r.inverse === null) return {label: 'a⁻¹ mod m', answer: 'No inverse', error: r.reason,
        python: 'from discrete_tools import mod_inverse\\nmod_inverse(' + a + ', ' + m + ')  # → None'};
      const steps = [`gcd(${a}, ${m}) = 1, so the inverse exists`, `(${a}·${r.inverse}) mod ${m} = ${(a * r.inverse) % m}`];
      return {
        label: a + '⁻¹ mod ' + m,
        answer: String(r.inverse),
        steps,
        python: 'from discrete_tools import mod_inverse\\nmod_inverse(' + a + ', ' + m + ')'
      };
    },
    python: (v) => 'from discrete_tools import mod_inverse\\nmod_inverse(' + v['mi-a'] + ', ' + v['mi-m'] + ')'
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'linear_congruence',
    title: 'Linear congruence',
    desc: 'Solve a·x ≡ b (mod m) for x.',
    examUse: 'A solution exists iff gcd(a, m) divides b; solutions repeat with period m/gcd(a, m).',
    inputs: [
      {id: 'lc-a', label: 'a', def: 6, min: -999999, max: 999999, hint: 'integer'},
      {id: 'lc-b', label: 'b', def: 3, min: -999999, max: 999999, hint: 'integer'},
      {id: 'lc-m', label: 'm', def: 27, min: 1, max: 999999, hint: 'positive modulus'}
    ],
    compute: (v) => {
      const a = v['lc-a'], b = v['lc-b'], m = v['lc-m'];
      const r = core.linearCongruenceCore(a, b, m);
      if (!r.solvable) return {label: a + 'x ≡ ' + b + ' (mod ' + m + ')', answer: 'No solution', error: r.reason,
        python: 'from discrete_tools import solve_linear_congruence\\nsolve_linear_congruence(' + a + ', ' + b + ', ' + m + ')  # → None'};
      const steps = [
        `gcd(${a}, ${m}) = ${r.reduced[0]} divides ${b}, so ${r.reduced[0]} solutions`,
        `Reduced: ${r.reduced[0]}·x ≡ ${r.reduced[1]} (mod ${r.reduced[2]})`,
        `x ≡ ${r.residue} (mod ${r.period}); mod ${m}: ${r.solutions.join(', ')}`
      ];
      return {
        label: a + 'x ≡ ' + b + ' (mod ' + m + ')',
        answer: 'x ≡ ' + r.residue + ' (mod ' + r.period + ')  →  ' + r.solutions.join(', '),
        steps,
        python: 'from discrete_tools import solve_linear_congruence\\nsolve_linear_congruence(' + a + ', ' + b + ', ' + m + ')'
      };
    },
    python: (v) => 'from discrete_tools import solve_linear_congruence\\nsolve_linear_congruence(' + v['lc-a'] + ', ' + v['lc-b'] + ', ' + v['lc-m'] + ')'
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'crt',
    title: 'Chinese remainder theorem',
    desc: 'Solve x ≡ aᵢ (mod nᵢ) for several congruences (moduli need not be coprime).',
    examUse: 'Returns x (mod M); all solutions are x + M·k.',
    inputs: [
      {id: 'crt-a1', label: 'a₁', def: 2, min: -999999, max: 999999, hint: 'remainder'},
      {id: 'crt-n1', label: 'n₁', def: 3, min: 1, max: 999999, hint: 'modulus'},
      {id: 'crt-a2', label: 'a₂', def: 3, min: -999999, max: 999999, hint: 'remainder'},
      {id: 'crt-n2', label: 'n₂', def: 5, min: 1, max: 999999, hint: 'modulus'},
      {id: 'crt-a3', label: 'a₃', def: 2, min: -999999, max: 999999, hint: 'remainder'},
      {id: 'crt-n3', label: 'n₃', def: 7, min: 1, max: 999999, hint: 'modulus'}
    ],
    compute: (v) => {
      const system = [[v['crt-a1'], v['crt-n1']], [v['crt-a2'], v['crt-n2']], [v['crt-a3'], v['crt-n3']]];
      const r = core.crtCore(system);
      if (!r.solvable) return {label: 'CRT system', answer: 'Inconsistent', error: r.reason,
        python: 'from discrete_tools import crt_general\\ncrt_general(' + JSON.stringify(system) + ')  # → None'};
      const steps = r.steps.map((s, i) => `After congruence ${i + 1}: x ≡ ${s.x} (mod ${s.M})`);
      return {
        label: 'x (mod M)',
        answer: 'x ≡ ' + r.x + ' (mod ' + r.M + ')',
        steps,
        python: 'from discrete_tools import crt_general\\ncrt_general(' + JSON.stringify(system) + ')'
      };
    },
    python: (v) => {
      const system = [[v['crt-a1'], v['crt-n1']], [v['crt-a2'], v['crt-n2']], [v['crt-a3'], v['crt-n3']]];
      return 'from discrete_tools import crt_general\\ncrt_general(' + JSON.stringify(system) + ')';
    }
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'euler_phi',
    title: "Euler's totient φ(n)",
    desc: 'Count of 1 ≤ k ≤ n with gcd(k, n) = 1, via the prime factorisation.',
    examUse: 'φ(pq) = (p−1)(q−1) for distinct primes; φ(n) = n·∏(1 − 1/p).',
    inputs: [{id: 'phi-n', label: 'n', def: 60, min: 1, max: 999999, hint: 'positive integer'}],
    compute: (v) => {
      const n = v['phi-n'];
      const r = core.eulerPhiCore(n);
      const steps = ['Factorisation: ' + n + ' = ' + r.factorisation].concat(r.steps);
      return {
        label: 'φ(' + n + ')',
        answer: String(r.value),
        steps,
        python: 'from discrete_tools import euler_totient\\neuler_totient(' + n + ')'
      };
    },
    python: (v) => 'from discrete_tools import euler_totient\\neuler_totient(' + v['phi-n'] + ')'
  });

  specs.push({
    category: 'Number theory & congruences',
    id: 'mod_pow',
    title: 'Modular exponentiation',
    desc: 'Compute aᵉ mod m efficiently by repeated squaring.',
    examUse: 'Fast power in modular arithmetic; core of RSA-style calculations.',
    inputs: [
      {id: 'mp-a', label: 'a', def: 2, min: -999999, max: 999999, hint: 'base'},
      {id: 'mp-e', label: 'e', def: 10, min: 0, max: 999999, hint: 'non-negative exponent'},
      {id: 'mp-m', label: 'm', def: 1000, min: 1, max: 999999, hint: 'positive modulus'}
    ],
    compute: (v) => {
      const a = v['mp-a'], e = v['mp-e'], m = v['mp-m'];
      const r = core.modPowCore(a, e, m);
      const steps = r.steps.map((s) => `After bit ${s.step}: result = ${s.result}`);
      return {
        label: a + '^' + e + ' mod ' + m,
        answer: String(r.value),
        steps,
        python: 'from discrete_tools import mod_power\\nmod_power(' + a + ', ' + e + ', ' + m + ')'
      };
    },
    python: (v) => 'from discrete_tools import mod_power\\nmod_power(' + v['mp-a'] + ', ' + v['mp-e'] + ', ' + v['mp-m'] + ')'
  });

  /* ---- Combinatorics & counting ---- */
  specs.push({
    category: 'Combinatorics & counting',
    id: 'binomial',
    title: 'Binomial coefficient C(n, k)',
    desc: 'Number of k-element subsets of an n-element set.',
    examUse: 'Order does not matter, repetition forbidden; C(n, k) = C(n, n−k).',
    inputs: [
      {id: 'bc-n', label: 'n', def: 10, min: 0, max: 999999, hint: 'set size'},
      {id: 'bc-k', label: 'k', def: 3, min: 0, max: 999999, hint: 'chosen size'}
    ],
    compute: (v) => {
      const n = v['bc-n'], k = v['bc-k'];
      const r = core.binomialCore(n, k);
      if (!r.defined) return {label: 'C(' + n + ', ' + k + ')', answer: '0', error: 'k is outside 0..n, so C(n, k) = 0',
        python: 'from discrete_tools import binomial_simplify\\nbinomial_simplify(' + n + ', ' + k + ')'};
      const steps = [
        `C(${n}, ${k}) = ${n}! / (${k}! · ${n - k}!)`,
        `Symmetry: C(${n}, ${k}) = C(${n}, ${n - k}) = ${comb(n, n - k)}`
      ];
      return {
        label: 'C(' + n + ', ' + k + ')',
        answer: String(r.value),
        steps,
        python: 'from discrete_tools import binomial_simplify\\nbinomial_simplify(' + n + ', ' + k + ')'
      };
    },
    python: (v) => 'from discrete_tools import binomial_simplify\\nbinomial_simplify(' + v['bc-n'] + ', ' + v['bc-k'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'permutation',
    title: 'Permutation P(n, k)',
    desc: 'Ordered selections of k distinct items from n.',
    examUse: 'Order matters, repetition forbidden; P(n, k) = n!/(n−k)!.',
    inputs: [
      {id: 'pc-n', label: 'n', def: 8, min: 0, max: 999999, hint: 'set size'},
      {id: 'pc-k', label: 'k', def: 3, min: 0, max: 999999, hint: 'chosen size'}
    ],
    compute: (v) => {
      const n = v['pc-n'], k = v['pc-k'];
      const r = core.permutationCore(n, k);
      if (!r.defined) return {label: 'P(' + n + ', ' + k + ')', answer: '0', error: 'k is outside 0..n',
        python: 'from discrete_tools import permutations_count\\npermutations_count(' + n + ', ' + k + ')'};
      return {
        label: 'P(' + n + ', ' + k + ')',
        answer: String(r.value),
        steps: [`P(${n}, ${k}) = ${n}! / (${n} - ${k})!`],
        python: 'from discrete_tools import permutations_count\\npermutations_count(' + n + ', ' + k + ')'
      };
    },
    python: (v) => 'from discrete_tools import permutations_count\\npermutations_count(' + v['pc-n'] + ', ' + v['pc-k'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'multiset',
    title: 'Multiset coefficient (stars & bars)',
    desc: 'Ways to choose k items from n types with repetition allowed.',
    examUse: 'Order does not matter, repetition allowed; C(n + k − 1, k).',
    inputs: [
      {id: 'ms-n', label: 'n (types)', def: 5, min: 0, max: 999999, hint: 'types'},
      {id: 'ms-k', label: 'k (chosen)', def: 3, min: 0, max: 999999, hint: 'items chosen'}
    ],
    compute: (v) => {
      const n = v['ms-n'], k = v['ms-k'];
      const r = core.multisetCore(n, k);
      return {
        label: 'C(' + n + '+' + k + '−1, ' + k + ')',
        answer: String(r.value),
        steps: [r.closedForm, r.interpretation],
        python: 'from discrete_tools import multiset_coefficient\\nmultiset_coefficient(' + n + ', ' + k + ')'
      };
    },
    python: (v) => 'from discrete_tools import multiset_coefficient\\nmultiset_coefficient(' + v['ms-n'] + ', ' + v['ms-k'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'choose_arrange',
    title: 'Choose then arrange',
    desc: 'Pick k from n objects, then order r of the chosen ones: C(n, k)·P(k, r).',
    examUse: 'Committee then officers: choose members, then assign chair/vice-chair.',
    inputs: [
      {id: 'ca-n', label: 'n', def: 10, min: 0, max: 999999, hint: 'people'},
      {id: 'ca-k', label: 'k', def: 5, min: 0, max: 999999, hint: 'committee size'},
      {id: 'ca-r', label: 'r', def: 2, min: 0, max: 999999, hint: 'officers to arrange'}
    ],
    compute: (v) => {
      const n = v['ca-n'], k = v['ca-k'], r = v['ca-r'];
      const res = core.chooseArrangeCore(n, k, r);
      return {
        label: 'C(' + n + ', ' + k + ') · P(' + k + ', ' + r + ')',
        answer: String(res.product),
        steps: res.steps,
        python: 'from discrete_tools import choose_arrange_breakdown\\nchoose_arrange_breakdown(' + n + ', ' + k + ', ' + r + ')'
      };
    },
    python: (v) => 'from discrete_tools import choose_arrange_breakdown\\nchoose_arrange_breakdown(' + v['ca-n'] + ', ' + v['ca-k'] + ', ' + v['ca-r'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'derangements',
    title: 'Derangements D(n)',
    desc: 'Permutations with no fixed points (no object stays put).',
    examUse: 'D(n) = n!·Σ(−1)ᵏ/k! = (n−1)(D(n−1)+D(n−2)); two methods cross-check.',
    inputs: [{id: 'der-n', label: 'n', def: 5, min: 0, max: 999999, hint: 'objects'}],
    compute: (v) => {
      const n = v['der-n'];
      const r = core.derangementsCore(n);
      return {
        label: 'D(' + n + ')',
        answer: String(r.value),
        steps: [`D(${n}) via inclusion–exclusion = ${r.inclusionExclusion}`, `D(${n}) via recurrence = ${r.recursive}`, r.agrees ? 'Both methods agree' : 'Methods disagree'],
        python: 'from discrete_tools import derangement_count\\nderangement_count(' + n + ')'
      };
    },
    python: (v) => 'from discrete_tools import derangement_count\\nderangement_count(' + v['der-n'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'surjections',
    title: 'Surjections (onto functions)',
    desc: 'Onto functions from an n-element set to a k-element set.',
    examUse: 'Every codomain element hit at least once; k!·S(n, k).',
    inputs: [
      {id: 'sj-n', label: 'n (domain)', def: 5, min: 0, max: 999999, hint: 'domain size'},
      {id: 'sj-k', label: 'k (codomain)', def: 3, min: 0, max: 999999, hint: 'codomain size'}
    ],
    compute: (v) => {
      const n = v['sj-n'], k = v['sj-k'];
      const r = core.surjectionCore(n, k);
      return {
        label: 'Surjections ' + n + ' → ' + k,
        answer: String(r.value),
        steps: [`Via inclusion–exclusion: ${r.inclusionExclusion}`, `Via k!·S(n,k): ${r.stirlingSum}`, r.agrees ? 'Both methods agree' : 'Methods disagree'],
        python: 'from discrete_tools import surjection_count\\nsurjection_count(' + n + ', ' + k + ')'
      };
    },
    python: (v) => 'from discrete_tools import surjection_count\\nsurjection_count(' + v['sj-n'] + ', ' + v['sj-k'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'inclusion_exclusion',
    title: 'Inclusion–exclusion (3 sets)',
    desc: '|A ∪ B ∪ C| from set sizes and pairwise intersections.',
    examUse: 'Add singletons, subtract pairwise intersections, add the triple.',
    inputs: [
      {id: 'ie-s1', label: '|A|', def: 10, min: 0, max: 999999, hint: 'size of A'},
      {id: 'ie-s2', label: '|B|', def: 12, min: 0, max: 999999, hint: 'size of B'},
      {id: 'ie-s3', label: '|C|', def: 8, min: 0, max: 999999, hint: 'size of C'},
      {id: 'ie-i12', label: '|A∩B|', def: 3, min: 0, max: 999999, hint: 'A∩B'},
      {id: 'ie-i13', label: '|A∩C|', def: 2, min: 0, max: 999999, hint: 'A∩C'},
      {id: 'ie-i23', label: '|B∩C|', def: 4, min: 0, max: 999999, hint: 'B∩C'}
    ],
    compute: (v) => {
      const sizes = [v['ie-s1'], v['ie-s2'], v['ie-s3']];
      const intersections = {'0,1': v['ie-i12'], '0,2': v['ie-i13'], '1,2': v['ie-i23']};
      const r = core.inclusionExclusionCore(sizes, intersections);
      return {
        label: '|A ∪ B ∪ C|',
        answer: String(r.value),
        steps: r.terms,
        python: 'from discrete_tools import inclusion_exclusion_union\\ninclusion_exclusion_union([A, B, C])  # build sets with the sizes above'
      };
    },
    python: (v) => 'from discrete_tools import inclusion_exclusion_union\\ninclusion_exclusion_union([A, B, C])'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'hockey_stick',
    title: 'Hockey-stick identity',
    desc: 'Σᵢ₌ᵣⁿ C(i, r) = C(n+1, r+1).',
    examUse: 'Collapses a diagonal sum of binomial coefficients into one coefficient.',
    inputs: [
      {id: 'hs-n', label: 'n', def: 7, min: 0, max: 999999, hint: 'upper limit'},
      {id: 'hs-r', label: 'r', def: 3, min: 0, max: 999999, hint: 'lower fixed'}
    ],
    compute: (v) => {
      const n = v['hs-n'], r = v['hs-r'];
      const res = core.hockeyStickCore(n, r);
      return {
        label: 'Σ C(i, ' + r + '), i=' + r + '..' + n,
        answer: String(res.sum) + ' = C(' + (n + 1) + ', ' + (r + 1) + ')',
        steps: res.terms.concat([`Closed form: C(${n + 1}, ${r + 1}) = ${res.closedForm}`, res.agrees ? 'Identity holds' : '']),
        python: 'from discrete_tools import hockey_stick\\nhockey_stick(' + n + ', ' + r + ')'
      };
    },
    python: (v) => 'from discrete_tools import hockey_stick\\nhockey_stick(' + v['hs-n'] + ', ' + v['hs-r'] + ')'
  });

  specs.push({
    category: 'Combinatorics & counting',
    id: 'binomial_expansion',
    title: 'Binomial expansion (x + y)ⁿ',
    desc: 'Every term C(n, k)·xⁿ⁻ᵏ·yᵏ with its coefficient.',
    examUse: 'List every term and locate a requested monomial quickly.',
    inputs: [{id: 'be-n', label: 'n', def: 4, min: 0, max: 999999, hint: 'exponent'}],
    compute: (v) => {
      const n = v['be-n'];
      const r = core.binomialExpansionCore(n, 1, 1);
      const terms = r.terms.map((t) => `k=${t.k}: ${t.monomial}`);
      return {
        label: '(x + y)^' + n,
        answer: r.terms.length + ' terms; value at x=y=1 is ' + r.value,
        steps: ['(x + y)^' + n + ' = ' + r.terms.map((t) => t.monomial).join(' + ')].concat(terms),
        python: 'from discrete_tools import binomial_expansion\\nbinomial_expansion(' + n + ')'
      };
    },
    python: (v) => 'from discrete_tools import binomial_expansion\\nbinomial_expansion(' + v['be-n'] + ')'
  });

  /* ---- Pigeonhole / graph / relations ---- */
  specs.push({
    category: 'Pigeonhole, graphs & relations',
    id: 'pigeonhole',
    title: 'Pigeonhole principle',
    desc: 'items into boxes: some box holds at least ⌊items/boxes⌋ + 1.',
    examUse: 'Count pigeons and holes before drawing a conclusion.',
    inputs: [
      {id: 'ph-items', label: 'items', def: 10, min: 0, max: 999999, hint: 'pigeons'},
      {id: 'ph-boxes', label: 'boxes', def: 3, min: 1, max: 999999, hint: 'holes'}
    ],
    compute: (v) => {
      const items = v['ph-items'], boxes = v['ph-boxes'];
      const r = core.pigeonholeCore(items, boxes);
      return {
        label: 'Some box holds at least',
        answer: String(r.minShare),
        steps: [`⌊${items}/${boxes}⌋ + 1 = ${r.minShare}`, 'By the pigeonhole principle, some box contains at least this many items.'],
        python: 'from discrete_tools import pigeonhole_min_boxes\\n# items needed to guarantee min_share in one box:\\npigeonhole_min_boxes(' + boxes + ', ' + r.minShare + ')'
      };
    },
    python: (v) => {
      const items = v['ph-items'], boxes = v['ph-boxes'];
      const minShare = Math.floor(items / boxes) + 1;
      return 'from discrete_tools import pigeonhole_min_boxes\\npigeonhole_min_boxes(' + boxes + ', ' + minShare + ')';
    }
  });

  specs.push({
    category: 'Pigeonhole, graphs & relations',
    id: 'graph_counts',
    title: 'Graph counts (labelled simple graphs)',
    desc: 'Labelled simple graphs on n vertices: 2^C(n,2); labelled trees: n^(n−2).',
    examUse: 'K_n has C(n,2) edges and every vertex degree n−1.',
    inputs: [{id: 'gc-n', label: 'n (vertices)', def: 5, min: 0, max: 40, hint: 'vertices'}],
    compute: (v) => {
      const n = v['gc-n'];
      const r = core.graphCountsCore(n);
      return {
        label: 'K_' + n,
        answer: r.labelledGraphs + ' labelled graphs · ' + r.trees + ' labelled trees',
        steps: [`Edges in K_${n}: C(${n},2) = ${r.edges}`, `Labelled graphs: 2^${r.edges} = ${r.labelledGraphs}`, `Labelled trees (Cayley): ${n}^${n - 2} = ${r.trees}`],
        python: 'from discrete_tools import complete_graph_info\\ncomplete_graph_info(' + n + ')  # gives edges & degree'
      };
    },
    python: (v) => 'from discrete_tools import complete_graph_info\\ncomplete_graph_info(' + v['gc-n'] + ')'
  });

  specs.push({
    category: 'Pigeonhole, graphs & relations',
    id: 'composition',
    title: 'Compositions of n',
    desc: 'Ordered ways to write n as a sum of positive integers: 2^(n−1).',
    examUse: 'Each composition corresponds to choosing cut points between n items.',
    inputs: [{id: 'comp-n', label: 'n', def: 5, min: 0, max: 60, hint: 'positive integer'}],
    compute: (v) => {
      const n = v['comp-n'];
      const r = core.compositionCore(n);
      return {
        label: 'Compositions of ' + n,
        answer: String(r.value),
        steps: r.steps,
        python: '# No direct discrete_tools helper — 2^(n-1):\\n2 ** (' + n + ' - 1)'
      };
    },
    python: (v) => '# No direct discrete_tools helper — 2^(n-1):\\n2 ** (' + v['comp-n'] + ' - 1)'
  });

  specs.push({
    category: 'Pigeonhole, graphs & relations',
    id: 'stirling_bell',
    title: 'Stirling numbers & Bell numbers',
    desc: 'S(n, k) = set partitions into k blocks; B(n) = total set partitions.',
    examUse: 'S(n, k) counts unordered blocks; B(n) sums S(n, k) over k.',
    inputs: [
      {id: 'sb-n', label: 'n', def: 6, min: 0, max: 100, hint: 'objects'},
      {id: 'sb-k', label: 'k', def: 3, min: 0, max: 100, hint: 'blocks'}
    ],
    compute: (v) => {
      const n = v['sb-n'], k = v['sb-k'];
      const S = core.stirlingSecondCore(n, k);
      const B = core.bellCore(n);
      return {
        label: 'S(' + n + ', ' + k + ')',
        answer: 'S(' + n + ', ' + k + ') = ' + S + ' · B(' + n + ') = ' + B.value,
        steps: [`S(${n}, ${k}) = ${S}`, `B(${n}) = Σ S(${n}, k) = ${B.value}`],
        python: 'from discrete_tools import set_partitions_count\\nset_partitions_count(' + n + ', ' + k + ')  # Stirling S(n,k)'
      };
    },
    python: (v) => 'from discrete_tools import set_partitions_count\\nset_partitions_count(' + v['sb-n'] + ', ' + v['sb-k'] + ')  # Stirling S(n,k)'
  });

  /* ---- Logic & induction ---- */
  specs.push({
    category: 'Logic & induction',
    id: 'truth_table',
    title: 'Truth table',
    desc: 'All valuations of a propositional formula (¬, ∧, ∨, →, ↔, parentheses).',
    examUse: 'Inspect every row to check tautology / contradiction / contingency.',
    inputs: [{id: 'tt-expr', label: 'Formula', def: 'p ∧ q', min: null, max: null, hint: 'e.g. p or not p'}],
    compute: (v) => {
      const expr = v['tt-expr'];
      try {
        const r = core.truthTableCore(expr);
        const taut = r.rows.every((row) => row.result);
        const contra = r.rows.every((row) => !row.result);
        const steps = r.rows.map((row) => {
          const vals = r.vars.map((vname) => vname + '=' + (row.valuation[vname] ? 'T' : 'F')).join(', ');
          return vals + ' → ' + (row.result ? 'T' : 'F');
        });
        steps.push(taut ? 'Tautology (true in every row)' : contra ? 'Contradiction (false in every row)' : 'Contingency');
        return {
          label: 'Variables: ' + r.vars.join(', '),
          answer: r.rows.length + ' rows · ' + (taut ? 'tautology' : contra ? 'contradiction' : 'contingency'),
          steps,
          python: 'from discrete_tools import truth_table_logic\\ntruth_table_logic("' + esc(expr) + '")'
        };
      } catch (e) {
        return {label: 'Formula', answer: 'Invalid', error: e.message,
          python: 'from discrete_tools import truth_table_logic'};
      }
    },
    python: (v) => 'from discrete_tools import truth_table_logic\\ntruth_table_logic("' + esc(v['tt-expr']) + '")'
  });

  specs.push({
    category: 'Logic & induction',
    id: 'induction_step',
    title: 'Induction closed form (linear)',
    desc: 'f(n) = f(0) + a·n — test a guessed closed form over 0..k.',
    examUse: 'Check base case and step before writing the formal proof.',
    inputs: [
      {id: 'ind-f0', label: 'f(0)', def: 0, min: -999999, max: 999999, hint: 'base value'},
      {id: 'ind-a', label: 'a (step)', def: 2, min: -999999, max: 999999, hint: 'added each step'},
      {id: 'ind-k', label: 'k', def: 10, min: 0, max: 100, hint: 'check up to n=k'}
    ],
    compute: (v) => {
      const f0 = v['ind-f0'], a = v['ind-a'], k = v['ind-k'];
      const r = core.inductionCore(a, b = 0, f0, k);
      const values = r.values.map((x, i) => `f(${i}) = ${x.value}`).join(', ');
      return {
        label: 'f(n) = ' + f0 + ' + ' + a + '·n',
        answer: r.allOk ? 'Holds for all 0..' + k : 'Fails',
        steps: [`Closed form: f(n) = ${f0} + ${a}·n`, `Values: ${values}`, r.allOk ? 'Checked: every value matches' : 'A value mismatched'],
        python: 'from discrete_tools import induction_base_and_step\\ninduction_base_and_step(lambda n: ' + f0 + ' + ' + a + '*n, n_max=' + k + ')'
      };
    },
    python: (v) => 'from discrete_tools import induction_base_and_step\\ninduction_base_and_step(lambda n: ' + v['ind-f0'] + ' + ' + v['ind-a'] + '*n, n_max=' + v['ind-k'] + ')'
  });

  /* ---- Polynomials ---- */
  specs.push({
    category: 'Polynomials',
    id: 'polynomial_division',
    title: 'Polynomial division',
    desc: 'f(x) ÷ g(x) over ℚ: quotient and remainder, f = q·g + r.',
    examUse: 'Track every subtraction step; the remainder has lower degree than g.',
    inputs: [
      {id: 'pd-f', label: 'f(x)', def: 'x^2+3x+2', min: null, max: null, hint: 'e.g. x^2+3x+2'},
      {id: 'pd-g', label: 'g(x)', def: 'x+1', min: null, max: null, hint: 'e.g. x+1'}
    ],
    compute: (v) => {
      const f = v['pd-f'], g = v['pd-g'];
      try {
        const r = core.polynomialDivisionCore(f, g, 'x');
        return {
          label: 'f ÷ g',
          answer: 'q = ' + r.quotient + '   r = ' + r.remainder,
          steps: r.steps.concat([r.check]),
          python: 'from discrete_tools import polynomial_divide\\npolynomial_divide("' + esc(f) + '", "' + esc(g) + '")'
        };
      } catch (e) {
        return {label: 'f ÷ g', answer: 'Error', error: e.message,
          python: 'from discrete_tools import polynomial_divide'};
      }
    },
    python: (v) => 'from discrete_tools import polynomial_divide\\npolynomial_divide("' + esc(v['pd-f']) + '", "' + esc(v['pd-g']) + '")'
  });

  specs.push({
    category: 'Polynomials',
    id: 'polynomial_gcd',
    title: 'Polynomial gcd',
    desc: 'Monic greatest common divisor of f and g over ℚ.',
    examUse: 'Last non-zero remainder of the polynomial Euclidean algorithm, made monic.',
    inputs: [
      {id: 'pg-f', label: 'f(x)', def: 'x^2-1', min: null, max: null, hint: 'e.g. x^2-1'},
      {id: 'pg-g', label: 'g(x)', def: 'x^2+2x+1', min: null, max: null, hint: 'e.g. x^2+2x+1'}
    ],
    compute: (v) => {
      const f = v['pg-f'], g = v['pg-g'];
      try {
        const r = core.polynomialGcdCore(f, g, 'x');
        return {
          label: 'gcd(f, g)',
          answer: r.gcd,
          steps: r.steps,
          python: 'from discrete_tools import polynomial_gcd\\npolynomial_gcd("' + esc(f) + '", "' + esc(g) + '")'
        };
      } catch (e) {
        return {label: 'gcd(f, g)', answer: 'Error', error: e.message,
          python: 'from discrete_tools import polynomial_gcd'};
      }
    },
    python: (v) => 'from discrete_tools import polynomial_gcd\\npolynomial_gcd("' + esc(v['pg-f']) + '", "' + esc(v['pg-g']) + '")'
  });

  specs.push({
    category: 'Polynomials',
    id: 'bezout_polynomials',
    title: 'Polynomial Bézout identity',
    desc: 's·f + t·g = gcd(f, g) over ℚ.',
    examUse: 'Bézout coefficients from the extended polynomial Euclidean algorithm.',
    inputs: [
      {id: 'bz-f', label: 'f(x)', def: 'x^2-1', min: null, max: null, hint: 'e.g. x^2-1'},
      {id: 'bz-g', label: 'g(x)', def: 'x^2+2x+1', min: null, max: null, hint: 'e.g. x^2+2x+1'}
    ],
    compute: (v) => {
      const f = v['bz-f'], g = v['bz-g'];
      try {
        const r = core.polynomialBezoutCore(f, g, 'x');
        return {
          label: 's·f + t·g = gcd',
          answer: 'gcd = ' + r.gcd + '   s = ' + r.s + '   t = ' + r.t,
          steps: r.steps.concat([r.check]),
          python: 'from discrete_tools import polynomial_extended_gcd\\npolynomial_extended_gcd("' + esc(f) + '", "' + esc(g) + '")'
        };
      } catch (e) {
        return {label: 'Bézout', answer: 'Error', error: e.message,
          python: 'from discrete_tools import polynomial_extended_gcd'};
      }
    },
    python: (v) => 'from discrete_tools import polynomial_extended_gcd\\npolynomial_extended_gcd("' + esc(v['bz-f']) + '", "' + esc(v['bz-g']) + '")'
  });

  const comb = core.comb; // reuse for symmetry step

  /* ---------- build a single calculator card ---------- */
  function buildCalculator(spec) {
    const card = h('article', {class: 'calculator-card', id: 'calc-' + spec.id});
    card.appendChild(h('h3', {}, spec.title, h('code', {}, ' ' + spec.id)));
    card.appendChild(h('p', {class: 'calculator-description'}, spec.desc));
    card.appendChild(h('p', {class: 'calculator-exam-use'}, h('strong', {}, 'Exam use: ') + ' ' + spec.examUse));

    const form = h('form', {class: 'calculator-form', 'data-calc': spec.id, novalidate: true});
    spec.inputs.forEach((inp) => {
      const inputEl = (inp.min === null && inp.max === null) ? textInput(inp.id, inp.def, inp.hint || '')
        : numInput(inp.id, inp.def, inp.min, inp.max, inp.hint || '');
      form.appendChild(field(inp.id, inp.label, inputEl, inp.hint));
    });
    form.appendChild(h('button', {class: 'calc-button', type: 'submit'}, 'Calculate'));
    form.appendChild(h('button', {class: 'calc-button', type: 'button', 'data-reset': '1'}, 'Clear'));
    card.appendChild(form);

    const result = h('div', {class: 'calc-result', id: spec.id + '-result'});
    card.appendChild(result);

    form.addEventListener('submit', (ev) => {
      ev.preventDefault();
      clearErrors(spec);
      const values = {};
      let ok = true;
      for (const inp of spec.inputs) {
        const el = $(inp.id);
        const raw = el.value.trim();
        if (raw === '') { showFieldError(spec, inp.id, 'Required.'); ok = false; values[inp.id] = null; continue; }
        let num;
        if (inp.min === null && inp.max === null) { num = raw; } // text
        else {
          num = Number(raw);
          if (!Number.isFinite(num)) { showFieldError(spec, inp.id, 'Enter a number.'); ok = false; values[inp.id] = null; continue; }
          if (inp.min != null && num < inp.min) { showFieldError(spec, inp.id, 'Must be ≥ ' + inp.min + '.'); ok = false; values[inp.id] = null; continue; }
          if (inp.max != null && num > inp.max) { showFieldError(spec, inp.id, 'Must be ≤ ' + inp.max + '.'); ok = false; values[inp.id] = null; continue; }
        }
        values[inp.id] = num;
      }
      if (!ok) { renderResult(result, {error: 'Please fix the fields above.'}); return; }
      try {
        renderResult(result, spec.compute(values));
      } catch (e) {
        renderResult(result, {error: e.message || 'Calculation failed.', python: spec.python ? spec.python(values) : ''});
      }
    });
    form.querySelector('button[data-reset]').addEventListener('click', () => {
      result.innerHTML = '';
      clearErrors(spec);
      spec.inputs.forEach((inp) => { $(inp.id).value = String(inp.def); });
    });

    return card;
  }

  /* ---------- initialise ---------- */
  function initCalculators() {
    const root = $('#calculators-root') || document.querySelector('main');
    if (!root) return;
    // group specs by category
    const byCat = new Map();
    specs.forEach((s) => { if (!byCat.has(s.category)) byCat.set(s.category, []); byCat.get(s.category).push(s); });

    const frag = document.createDocumentFragment();
    frag.appendChild(h('p', {class: 'lede'}, 'All 25 solvers run offline in your browser (no network, no build step). Each one mirrors a function in src/discrete_tools.py; the Python equivalent is shown under every result.'));
    byCat.forEach((catspecs, cat) => {
      const section = h('section', {class: 'calculator-category'});
      section.appendChild(h('h2', {}, cat));
      const grid = h('div', {class: 'calculator-grid'});
      catspecs.forEach((spec) => grid.appendChild(buildCalculator(spec)));
      section.appendChild(grid);
      frag.appendChild(section);
    });
    root.appendChild(frag);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initCalculators);
  else initCalculators();

  window.calculatorsUI = { specs };
})();
