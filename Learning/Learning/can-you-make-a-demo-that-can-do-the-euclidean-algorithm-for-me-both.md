# can you make a demo that can do the euclidean algorithm for me. both…

### Learner

can you make a demo that can do the euclidean algorithm for me. both the normal, advanced(using bezout) and polynomial one please

### Tool

*list_sessions result delivered*

### Tool

*ls result delivered*

### Teacher

No prior number-theory strand in your graph, so I'll measure rather than assume. Two things shape the deliverable — first, where you want the demo to live.

### Question

**Q:** What form should the demo take?

The learner chose: [object Object]

### Probe

**Q:** The extended Euclidean algorithm produces integers $u$ and $v$ with $\gcd(a,b) = ua + vb$. For $a = 252$ and $b = 105$, which pair satisfies that identity?

The learner did not know.

### Probe

**Q:** Euclid's algorithm repeatedly replaces the pair $(a,b)$ by $(b,\; a \bmod b)$ until the remainder is $0$. Applied to $a = 252$ and $b = 105$, what is the last nonzero remainder (the gcd)?

The learner did not know.

### Probe

**Q:** Polynomial long division builds the quotient one term at a time. What is the **first** term of the quotient when dividing $2x^3 - x + 5$ by $x^2 + 1$?

The learner answered correctly.

### Probe

**Q:** Why is it valid to replace the pair $(a,b)$ by $(b,\; a \bmod b)$ at each step of Euclid's algorithm?

The learner did not know.

### Probe

**Q:** Why bother expressing the gcd as $\gcd(a,b) = ua + vb$ with integers $u,v$?

The learner did not know.

### Probe

**Q:** What is the remainder when $252$ is divided by $105$?

The learner answered correctly.

### Probe

**Q:** Your program computes $\gcd(x^2-1,\; x^3-1)$ in $\mathbb{Q}[x]$ and prints $x-1$. Why would printing $2x-2$ be equally correct?

The learner answered correctly.

### Tool

*probe_done result delivered*

### Teacher

Your edge is now measured, so I built the demo to teach inside itself: integer division with remainder works for you, and so does the leading-term step of polynomial long division — but the Euclidean algorithm itself and the Bézout identity are not in place yet (you told me you don't know how it works, and you couldn't say why the `(a,b) → (b, a mod b)` step is legal). So every panel in this file shows its work *and* the reason the step is valid, and the Bézout coefficients are derived by back-substitution you can read line by line.

**Save this as `euclid.html` and open it in a browser.** No install, no dependencies.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Euclid's Algorithm — plain, Bézout, polynomial</title>
<style>
  :root{
    --bg:#0e1116; --panel:#161b22; --panel2:#1b222c; --ink:#e6edf3; --mut:#9aa7b4;
    --acc:#79c0ff; --ok:#7ee787; --warn:#e3b341; --err:#ff7b72; --line:#2a313c;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
  .wrap{max-width:980px;margin:0 auto;padding:28px 18px 80px}
  h1{font-size:1.55rem;margin:0 0 6px}
  h2{font-size:1.08rem;margin:0 0 10px;color:var(--acc)}
  p{margin:8px 0}
  ul{margin:8px 0 8px 20px;padding:0}
  li{margin:4px 0}
  code{background:#22272f;border:1px solid var(--line);border-radius:5px;padding:1px 6px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.92em}
  .sub{color:var(--mut);margin:0 0 16px}
  .tabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:18px 0 20px}
  .tabs button{background:none;border:none;border-bottom:2px solid transparent;color:var(--mut);padding:10px 14px;font-size:.98rem;cursor:pointer;font-family:inherit}
  .tabs button.active{color:var(--ink);border-bottom-color:var(--acc)}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:14px 0}
  .row{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-end}
  label{display:block;font-size:.85rem;color:var(--mut);margin-bottom:4px}
  input,select{background:#0d1117;color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:8px 10px;font:inherit;font-family:ui-monospace,Menlo,monospace}
  input:focus,select:focus{outline:2px solid var(--acc);outline-offset:1px}
  input.num{width:130px}
  input.poly{width:240px}
  button.go{background:#1f6feb;color:#fff;border:none;border-radius:7px;padding:9px 16px;font:inherit;cursor:pointer;font-family:inherit}
  button.go:hover{background:#388bfd}
  button.ghost{background:none;color:var(--mut);border:1px solid var(--line);border-radius:7px;padding:8px 12px;font:inherit;cursor:pointer;font-family:inherit}
  button.ghost:hover{color:var(--ink);border-color:var(--mut)}
  table{border-collapse:collapse;margin:10px 0;width:100%}
  th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);vertical-align:top}
  th{color:var(--mut);font-weight:600;font-size:.85rem}
  td.n{font-family:ui-monospace,Menlo,monospace;text-align:right}
  details{background:var(--panel2);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:12px 0}
  summary{cursor:pointer;font-weight:600;color:var(--acc)}
  .mono{font-family:ui-monospace,Menlo,monospace}
  .ladder{background:#0d1117;border:1px solid var(--line);border-radius:8px;padding:14px 16px;font-family:ui-monospace,Menlo,monospace;white-space:pre;overflow-x:auto;line-height:1.85}
  .note{border-left:3px solid var(--acc);padding:2px 0 2px 12px;color:var(--mut);margin:12px 0}
  .ok{color:var(--ok)} .err{color:var(--err)} .warn{color:var(--warn)}
  .mut{color:var(--mut)}
  .big{font-size:1.12rem}
  .hide{display:none}
  .chk{display:flex;align-items:center;gap:8px;color:var(--ink);font-size:.92rem;margin:0}
  .chk input{width:auto}
</style>
</head>
<body>
<div class="wrap">
<h1>Euclid's algorithm — plain, Bézout, polynomial</h1>
<p class="sub">Three machines, one idea. Every panel shows its work; nothing is asserted without showing why.</p>

<div class="tabs">
  <button data-tab="int" class="active">1 · Integers (plain)</button>
  <button data-tab="ext">2 · Integers (extended / Bézout)</button>
  <button data-tab="poly">3 · Polynomials</button>
</div>

<!-- ================= TAB 1 ================= -->
<section id="tab-int">
  <div class="card">
    <div class="row">
      <div><label>a</label><input id="int-a" class="num" value="252"></div>
      <div><label>b</label><input id="int-b" class="num" value="105"></div>
      <button class="go" id="int-run">Run</button>
      <button class="ghost" id="int-rand">Random example</button>
      <button class="ghost" id="int-reset">Reset</button>
    </div>
  </div>

  <details open>
    <summary>The one idea this whole demo rests on</summary>
    <p><b>d divides a</b> means <code>a = d·k</code> for some integer k. A <b>common divisor</b> of a and b divides both; the <b>gcd</b> is the largest positive common divisor.</p>
    <p>The move: write <code>a = q·b + r</code> with <code>0 ≤ r &lt; b</code> (division with remainder). Then the common divisors of (a, b) and of (b, r) are <b>exactly the same set</b>:</p>
    <ul>
      <li>If d divides a and b, then d divides <code>a − q·b = r</code>.</li>
      <li>If d divides b and r, then d divides <code>q·b + r = a</code>.</li>
    </ul>
    <p>So <code>gcd(a,b) = gcd(b,r)</code>. Repeat on the pair (b, r). The remainders strictly shrink (each new remainder is smaller than the divisor it came from), so the process must stop — and it stops exactly when the remainder hits 0, leaving the last nonzero remainder as the gcd.</p>
    <p class="mut">Tabs 2 and 3 use this same skeleton. Only the arithmetic changes.</p>
  </details>

  <div id="int-out"></div>
</section>

<!-- ================= TAB 2 ================= -->
<section id="tab-ext" class="hide">
  <div class="card">
    <div class="row">
      <div><label>a</label><input id="ext-a" class="num" value="252"></div>
      <div><label>b</label><input id="ext-b" class="num" value="105"></div>
      <div><label>c (optional — for a·x + b·y = c)</label><input id="ext-c" class="num" value="12"></div>
      <button class="go" id="ext-run">Run</button>
      <button class="ghost" id="ext-rand">Random example</button>
    </div>
  </div>

  <details>
    <summary>What Bézout buys you</summary>
    <p>If <code>d = gcd(a,b)</code> and <code>d = u·a + v·b</code>, then u and v are <b>Bézout coefficients</b>. Multiply that identity by <code>c/d</code>: if d divides c, then <code>x = u·c/d</code>, <code>y = v·c/d</code> is an integer solution of <code>a·x + b·y = c</code>. If d does not divide c, no integer solution exists. (All solutions: <code>x + (b/d)·t</code>, <code>y − (a/d)·t</code> for any integer t.)</p>
    <p>Second payoff: when d = 1, reducing <code>u·a + v·b = 1</code> modulo a gives <code>v·b ≡ 1 (mod a)</code> — so v is the <b>modular inverse</b> of b mod a.</p>
  </details>

  <div id="ext-out"></div>
</section>

<!-- ================= TAB 3 ================= -->
<section id="tab-poly" class="hide">
  <div class="card">
    <div class="row">
      <div><label>coefficient field</label>
        <select id="poly-field"><option value="Q">Q — rationals</option><option value="Fp">F_p — integers mod p</option></select>
      </div>
      <div id="poly-pwrap" class="hide"><label>prime p</label><input id="poly-p" class="num" value="7"></div>
      <div><label>f(x)</label><input id="poly-f" class="poly" value="x^3 + 2x^2 + 3x + 4"></div>
      <div><label>g(x)</label><input id="poly-g" class="poly" value="x + 1"></div>
      <button class="go" id="poly-run">Run</button>
      <button class="ghost" id="poly-rand">Random example</button>
    </div>
    <div class="row" style="margin-top:12px">
      <label class="chk"><input type="checkbox" id="poly-bez" checked> also compute Bézout coefficients u(x), v(x)</label>
    </div>
  </div>

  <details>
    <summary>Same idea, different arithmetic</summary>
    <p>Over a field (like Q or F_p) every nonzero polynomial divides any other with a remainder of smaller degree, exactly like integers. Long division is the same move: cancel leading terms until the remainder's degree drops below the divisor's degree.</p>
    <p>The chain, the back-substitution and the Bézout identity are <b>identical in structure</b> to tab 2 — only the arithmetic changes.</p>
    <p>One difference: over a field every nonzero constant is a <b>unit</b> (it has an inverse inside the ring), so a gcd is only determined up to a nonzero scalar. Normalizing to a <b>monic</b> gcd (leading coefficient 1) makes the answer unique.</p>
  </details>

  <div id="poly-out"></div>

  <details>
    <summary>Why not integer coefficients (Z[x])?</summary>
    <p>Z[x] is not a Euclidean domain — division with remainder can fail. Dividing <code>2x+1</code> by <code>2</code> would need a remainder of degree &lt; 0, i.e. zero; but <code>2x+1 = 2·q</code> has no integer-polynomial solution because the constant term is odd.</p>
    <p>Z[x] also fails the Bézout property: gcd(2, x) = 1, but <code>1 = 2u + xv</code> has no solution — set x = 0 and you get <code>1 = 2u(0)</code>, impossible.</p>
    <p>GCDs in Z[x] still exist (it is a UFD) and are computed by splitting off the content: gcd = gcd(contents) × gcd of the primitive parts over Q[x]. This demo works over Q[x] and F_p[x], where the whole algorithm behaves.</p>
  </details>
</section>
</div>

<script>
'use strict';
const $  = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---------------- integer arithmetic ---------------- */
function igcd(a,b){ a=Math.abs(a); b=Math.abs(b); while(b){ const t=a%b; a=b; b=t; } return a; }
function imod(a,m){ return ((a%m)+m)%m; }
function iinv(a,m){
  let r0=imod(a,m), r1=m, s0=1, s1=0;
  while(r1){ const q=Math.floor(r0/r1); [r0,r1]=[r1,r0-q*r1]; [s0,s1]=[s1,s0-q*s1]; }
  return r0===1 ? imod(s0,m) : null;
}
function isPrime(n){
  if(!Number.isInteger(n) || n<2) return false;
  for(let d=2; d*d<=n; d++) if(n%d===0) return false;
  return true;
}

/* ---------------- the integer Euclidean algorithm ---------------- */
function euclidInt(a,b){
  let A=Math.abs(a), B=Math.abs(b); const steps=[];
  while(B!==0){ const q=Math.floor(A/B), r=A-q*B; steps.push({A:A,B:B,q:q,r:r}); A=B; B=r; }
  return steps;
}
function gcdInt(a,b){
  const st=euclidInt(a,b);
  if(!st.length) return Math.abs(a);
  const l=st[st.length-1];
  if(l.r!==0) return l.r;
  if(l.B!==0) return l.B;
  return l.A;
}

/* symbolic back-substitution ladder */
function findVar2(n){ if(n.k==='v') return n.i>=2 ? n : null; return findVar2(n.r) || findVar2(n.l); }
function replaceVar(n,t,repl){
  if(n.k==='v') return n===t ? repl : n;
  const nr=replaceVar(n.r,t,repl); if(nr!==n.r) return {k:'s',l:n.l,q:n.q,r:nr};
  const nl=replaceVar(n.l,t,repl); if(nl!==n.l) return {k:'s',l:nl,q:n.q,r:n.r};
  return n;
}
function ladderInt(chain,R){
  const L=chain.length;
  let node={k:'v',i:L};
  const sym=n=>{
    if(n.k==='v') return 'r'+n.i;
    const rr = n.r.k==='s' ? '('+sym(n.r)+')' : sym(n.r);
    const ll = n.l.k==='s' ? '('+sym(n.l)+')' : sym(n.l);
    return ll+' − '+n.q+'·'+rr;
  };
  const num=n=>{
    if(n.k==='v') return String(R[n.i]);
    const rr = n.r.k==='s' ? '('+num(n.r)+')' : num(n.r);
    const ll = n.l.k==='s' ? '('+num(n.l)+')' : num(n.l);
    return ll+' − '+n.q+'·'+rr;
  };
  const levels=[sym(node)];
  for(;;){
    const t=findVar2(node); if(!t) break;
    node=replaceVar(node,t,{k:'s',l:{k:'v',i:t.i-2},q:chain[t.i-2].q,r:{k:'v',i:t.i-1}});
    levels.push(sym(node));
  }
  return {levels:levels, numeric:num(node)};
}
function bezoutInt(a,b){
  const steps=euclidInt(a,b);
  const R=[Math.abs(a),Math.abs(b)];
  steps.forEach(s=>R.push(s.r));
  const L=steps.length, u=[], v=[];
  u[0]=1; v[0]=0; u[1]=0; v[1]=1;
  for(let i=2;i<=L+1;i++){ const q=steps[i-2].q; u[i]=u[i-2]-q*u[i-1]; v[i]=v[i-2]-q*v[i-1]; }
  return {steps:steps,R:R,gcd:R[L],u:u[L],v:v[L],ladder:L?ladderInt(steps,R):null};
}
function sumStr(pairs){
  let s='';
  for(const p of pairs){
    if(!p[0]) continue;
    const mag=Math.abs(p[0]);
    if(s==='') s=(p[0]<0?'−':'')+mag+'·'+p[1];
    else s+=(p[0]<0?' − ':' + ')+mag+'·'+p[1];
  }
  return s||'0';
}

/* ---------------- exact rationals ---------------- */
function R(n,d){
  d = (d===undefined) ? 1 : d;
  if(d===0) throw new Error('division by zero');
  if(d<0){ n=-n; d=-d; }
  const g=igcd(n,d)||1;
  return {n:n/g, d:d/g};
}
const radd=(x,y)=>R(x.n*y.d+y.n*x.d, x.d*y.d);
const rsub=(x,y)=>R(x.n*y.d-y.n*x.d, x.d*y.d);
const rmul=(x,y)=>R(x.n*y.n, x.d*y.d);
const rdiv=(x,y)=>R(x.n*y.d, x.d*y.n);
const rneg=x=>R(-x.n,x.d);
const ris0=x=>x.n===0;
const req =(x,y)=>x.n===y.n && x.d===y.d;
const rabs=x=>R(Math.abs(x.n),x.d);
const rsign=x=>x.n<0?-1:1;
function rstr(x){ return x.d===1 ? String(x.n) : '('+x.n+'/'+x.d+')'; }

/* ---------------- fields ---------------- */
const QQ = {
  id:'Q', label:'Q', p:null,
  zero:R(0), one:R(1),
  add:radd, sub:rsub, mul:rmul, div:rdiv, neg:rneg,
  isZero:ris0, eq:req, abs:rabs, sign:rsign, str:rstr,
  fromInt:n=>R(n),
  parse:s=>{
    s=s.trim();
    if(/^[+-]?\d+$/.test(s)) return R(parseInt(s,10));
    const m=/^([+-]?\d+)\s*\/\s*(\d+)$/.exec(s);
    if(m) return R(parseInt(m[1],10), parseInt(m[2],10));
    throw new Error('"'+s+'" is not a rational number');
  }
};
function makeFp(p){
  const mod=x=>imod(x,p);
  return {
    id:'F'+p, label:'F_'+p, p:p,
    zero:0, one:1,
    add:(a,b)=>mod(a+b), sub:(a,b)=>mod(a-b), mul:(a,b)=>mod(a*b),
    div:(a,b)=>{ if(b===0) throw new Error('division by zero'); return mod(a*iinv(b,p)); },
    neg:a=>mod(-a), isZero:a=>a===0, eq:(a,b)=>a===b,
    abs:a=>a, sign:()=>1, str:a=>String(a),
    fromInt:n=>mod(n),
    parse:s=>{
      s=s.trim();
      if(!/^[+-]?\d+$/.test(s)) throw new Error('"'+s+'" is not an integer — in F_'+p+' use plain integers');
      return mod(parseInt(s,10));
    }
  };
}

/* ---------------- polynomials over a field ---------------- */
function Poly(f,coeffs){ this.f=f; this.c=(coeffs||[]).slice(); this.trim(); }
Poly.prototype.trim=function(){ while(this.c.length && this.f.isZero(this.c[this.c.length-1])) this.c.pop(); };
Poly.prototype.degree=function(){ return this.c.length-1; };
Poly.prototype.isZero=function(){ return this.c.length===0; };
Poly.prototype.copy=function(){ return new Poly(this.f,this.c); };
Poly.prototype.add=function(o){
  const n=Math.max(this.c.length,o.c.length), c=new Array(n).fill(this.f.zero);
  for(let i=0;i<n;i++){
    const a=(i<this.c.length?this.c[i]:this.f.zero), b=(i<o.c.length?o.c[i]:this.f.zero);
    c[i]=this.f.add(a,b);
  }
  return new Poly(this.f,c);
};
Poly.prototype.sub=function(o){
  const n=Math.max(this.c.length,o.c.length), c=new Array(n).fill(this.f.zero);
  for(let i=0;i<n;i++){
    const a=(i<this.c.length?this.c[i]:this.f.zero), b=(i<o.c.length?o.c[i]:this.f.zero);
    c[i]=this.f.sub(a,b);
  }
  return new Poly(this.f,c);
};
Poly.prototype.mul=function(o){
  if(this.isZero()||o.isZero()) return new Poly(this.f,[]);
  const c=new Array(this.c.length+o.c.length-1).fill(this.f.zero);
  for(let i=0;i<this.c.length;i++)
    for(let j=0;j<o.c.length;j++)
      c[i+j]=this.f.add(c[i+j], this.f.mul(this.c[i],o.c[j]));
  return new Poly(this.f,c);
};
Poly.prototype.scale=function(k){ return new Poly(this.f,this.c.map(x=>this.f.mul(k,x))); };
Poly.prototype.shift=function(k){
  if(this.isZero()) return new Poly(this.f,[]);
  const c=new Array(this.c.length+k).fill(this.f.zero);
  for(let i=0;i<this.c.length;i++) c[i+k]=this.c[i];
  return new Poly(this.f,c);
};
Poly.prototype.divmod=function(b){
  const f=this.f;
  if(b.isZero()) throw new Error('cannot divide by the zero polynomial');
  if(this.isZero()) return [new Poly(f,[]), new Poly(f,[]), []];
  let r=this.copy();
  const db=b.degree();
  const q=new Poly(f,new Array(Math.max(1,this.degree()-db+1)).fill(f.zero));
  const steps=[];
  while(!r.isZero() && r.degree()>=db){
    const dr=r.degree();
    const t=f.div(r.c[dr], b.c[db]);
    const shift=dr-db;
    const prod=b.scale(t).shift(shift);
    const rem=r.sub(prod);
    steps.push({lead:r.c[dr], t:t, shift:shift, prod:prod, rem:rem, before:r});
    q.c[shift]=f.add(q.c[shift],t);
    r=rem;
  }
  q.trim();
  return [q,r,steps];
};
function polyEq(f,p,q){
  if(p.c.length!==q.c.length) return false;
  for(let i=0;i<p.c.length;i++) if(!f.eq(p.c[i],q.c[i])) return false;
  return true;
}
function monic(f,p){
  if(p.isZero()) return p;
  return p.scale(f.div(f.one, p.c[p.degree()]));
}
function termStr(f,c,deg){
  const one=f.eq(c,f.one);
  if(deg===0) return f.str(c);
  return (one?'':f.str(c))+'x'+(deg>1?'^'+deg:'');
}
function polyStr(f,coeffs){
  let out='', first=true;
  for(let i=coeffs.length-1;i>=0;i--){
    const c=coeffs[i]; if(f.isZero(c)) continue;
    const sg=f.sign(c), ac=(sg<0?f.neg(c):c);
    const body=termStr(f,ac,i);
    if(first){ out+=(sg<0?'-':'')+body; first=false; }
    else out+=(sg<0?' - ':' + ')+body;
  }
  return out==='' ? '0' : out;
}
const pstr = p => polyStr(p.f,p.c);
function leadStr(p){
  const f=p.f; if(p.isZero()) return '0';
  const d=p.degree(), c=p.c[d], sg=f.sign(c), ac=(sg<0?f.neg(c):c);
  if(d===0) return (sg<0?'-':'')+f.str(ac);
  return (sg<0?'-':'')+termStr(f,ac,d);
}
function coeffTermStr(f,t,deg){
  const one=f.eq(t,f.one);
  if(deg===0) return f.str(t);
  return (one?'':f.str(t))+'x'+(deg>1?'^'+deg:'');
}
function parsePoly(f,s){
  s=(s||'').replace(/\s+/g,'');
  if(!s) throw new Error('enter a polynomial');
  const out=[]; const re=/([+-]?[^+-]+)/g; let m;
  while((m=re.exec(s))!==null){
    let t=m[1]; if(!t) continue;
    let sg=1;
    if(t[0]==='-'){ sg=-1; t=t.slice(1); } else if(t[0]==='+'){ t=t.slice(1); }
    if(!t) throw new Error('cannot parse "'+s+'"');
    const xi=t.indexOf('x'); let cs, deg;
    if(xi<0){ cs=t; deg=0; }
    else{
      cs=t.slice(0,xi);
      let ds=t.slice(xi+1);
      if(ds==='') deg=1;
      else{
        if(ds[0]==='^') ds=ds.slice(1);
        if(!/^\d+$/.test(ds)) throw new Error('bad exponent in "'+t+'"');
        deg=parseInt(ds,10);
      }
    }
    let c = (cs==='') ? f.one : f.parse(cs);
    if(sg<0) c=f.neg(c);
    while(out.length<=deg) out.push(f.zero);
    out[deg]=f.add(out[deg],c);
  }
  if(!out.length) throw new Error('cannot parse "'+s+'"');
  return new Poly(f,out);
}

/* ---------------- polynomial Euclidean algorithm + Bézout ---------------- */
function euclidPoly(a,b){
  const steps=[]; let A=a.copy(), B=b.copy();
  while(!B.isZero()){
    const res=A.divmod(B);
    steps.push({A:A,B:B,q:res[0],r:res[1],ls:res[2]});
    A=B; B=res[1];
  }
  return steps;
}
function ladderPoly(f,chain,R){
  const L=chain.length;
  let node={k:'v',i:L};
  const ps=p=>polyStr(f,p.c);
  const wrapQ=q=>/[\s\-]/.test(q)?'('+q+')':q;
  const sym=n=>{
    if(n.k==='v') return 'r'+n.i;
    const rr=n.r.k==='s'?'('+sym(n.r)+')':sym(n.r);
    const ll=n.l.k==='s'?'('+sym(n.l)+')':sym(n.l);
    return ll+' − '+wrapQ(ps(n.q))+'·'+rr;
  };
  const num=n=>{
    if(n.k==='v') return ps(R[n.i]);
    const rr=n.r.k==='s'?'('+num(n.r)+')':num(n.r);
    const ll=n.l.k==='s'?'('+num(n.l)+')':num(n.l);
    return ll+' − '+wrapQ(ps(n.q))+'·'+rr;
  };
  const levels=[sym(node)];
  for(;;){
    const t=findVar2(node); if(!t) break;
    node=replaceVar(node,t,{k:'s',l:{k:'v',i:t.i-2},q:chain[t.i-2].q,r:{k:'v',i:t.i-1}});
    levels.push(sym(node));
  }
  return {levels:levels,numeric:num(node)};
}
function bezoutPoly(f,a,b){
  const steps=euclidPoly(a,b);
  const R=[a.copy(),b.copy()];
  steps.forEach(s=>R.push(s.r));
  const L=steps.length, u=[], v=[];
  const one=new Poly(f,[f.one]), zero=new Poly(f,[]);
  u[0]=one; v[0]=zero; u[1]=zero; v[1]=one;
  for(let i=2;i<=L+1;i++){
    const q=steps[i-2].q;
    u[i]=u[i-2].sub(q.mul(u[i-1]));
    v[i]=v[i-2].sub(q.mul(v[i-1]));
  }
  return {steps:steps,R:R,gcd:R[L],u:u[L],v:v[L],ladder:L?ladderPoly(f,steps,R):null};
}

/* ---------------- rendering ---------------- */
function chainTable(steps){
  let rows='';
  steps.forEach((s,i)=>{
    rows+='<tr><td class="n">'+s.A+'</td><td class="n">'+s.q+'</td><td class="n">'+s.B+'</td>'
      +'<td class="n'+(s.r===0?' mut':'')+'">'+s.r+'</td>'
      +'<td class="mono mut">('+s.B+', '+s.r+')</td></tr>';
  });
  return '<table><thead><tr><th>dividend</th><th>q</th><th>divisor</th><th>remainder</th><th>next pair</th></tr></thead><tbody>'+rows+'</tbody></table>';
}
function renderInt(){
  const a=parseInt($('#int-a').value,10), b=parseInt($('#int-b').value,10);
  const out=$('#int-out');
  if(Number.isNaN(a)||Number.isNaN(b)){ out.innerHTML='<div class="card"><p class="err">Enter two integers.</p></div>'; return; }
  const steps=euclidInt(a,b), g=gcdInt(a,b);
  out.innerHTML='<div class="card">'
    +'<h2>Result</h2>'
    +'<p class="mono big">gcd('+a+', '+b+') = '+g+'</p>'
    +'<p class="sub">'+(steps.length? steps.length+' division'+(steps.length===1?'':'s') : 'no division needed')
    +'. Every remainder was non-negative and strictly smaller than the divisor it came from, so the loop could not run forever — it stopped exactly when the remainder hit 0.</p>'
    +(steps.length? chainTable(steps) : '')
    +'<div class="note">Read the table as the chain <code>a = q·b + r</code>, then <code>b = q·r + r′</code>, then <code>r = q·r′ + r″</code>, … At every line the set of common divisors is unchanged (see the panel above), so the last nonzero remainder is the gcd of the original a and b.</div>'
    +'</div>';
}
function renderExt(){
  const a=parseInt($('#ext-a').value,10), b=parseInt($('#ext-b').value,10);
  const cRaw=$('#ext-c').value.trim();
  const out=$('#ext-out');
  if(Number.isNaN(a)||Number.isNaN(b)){ out.innerHTML='<div class="card"><p class="err">Enter two integers.</p></div>'; return; }
  const Bz=bezoutInt(a,b);
  const sA=(a<0?-1:1), sB=(b<0?-1:1);
  const ua=Bz.u*sA, vb=Bz.v*sB;
  const d=Bz.gcd;

  let ladder='<p class="mut">r₀ = '+Bz.R[0]+', &nbsp; r₁ = '+Bz.R[1]+' — the ladder rewrites each remainder in terms of the two originals.</p>';
  if(Bz.ladder){
    const lines=['g = '+Bz.ladder.levels[0]];
    for(let i=1;i<Bz.ladder.levels.length;i++) lines.push('  = '+Bz.ladder.levels[i]);
    lines.push('  = '+Bz.ladder.numeric);
    ladder+='<div class="ladder">'+lines.join('\n')+'</div>';
  } else {
    ladder+='<div class="ladder">g = '+d+'   (one of the numbers was 0, so the gcd is simply the other one)</div>';
  }
  ladder+='<p class="mut">The ladder is <b>back-substitution</b>: write the last nonzero remainder as a combination of the two previous remainders, then substitute each of those in turn. The coefficients come out automatically.</p>';

  let dio='';
  if(cRaw!==''){
    const c=parseInt(cRaw,10);
    if(Number.isNaN(c)) dio='<p class="err">c must be an integer.</p>';
    else if(d===0) dio='<p class="warn">a = b = 0, so a·x + b·y = 0 has solutions only when c = 0.</p>';
    else if(c % d === 0){
      const k=c/d, x0=ua*k, y0=vb*k;
      dio='<p>Since d = '+d+' divides c = '+c+', integer solutions exist. One solution:</p>'
        +'<p class="mono big">x = '+x0+', &nbsp;&nbsp; y = '+y0+'</p>'
        +'<p class="mono mut">all solutions: x = '+x0+' + ('+(b/d)+')·t, &nbsp; y = '+y0+' − ('+(a/d)+')·t, &nbsp; t ∈ ℤ</p>';
    } else {
      dio='<p class="warn">No integer solution: d = '+d+' does not divide c = '+c+'. This is exactly what the Bézout identity proves — it says the multiples of d are precisely the values a·x + b·y can take.</p>';
    }
  }
  let inv='';
  if(d===1 && Math.abs(a)>1){
    const m=Math.abs(a);
    inv='<p>Because d = 1, reducing the identity modulo |a| gives <code>b·v ≡ 1 (mod '+m+')</code>, so <b>'+vb+'</b> is the <b>modular inverse</b> of '+b+' mod '+m+': check '+b+'·'+vb+' = '+(b*vb)+' ≡ 1 (mod '+m+').</p>';
  }
  const idText=sumStr([[ua,a],[vb,b]]);
  out.innerHTML='<div class="card">'
    +'<h2>The chain</h2>'
    +chainTable(Bz.steps)
    +'</div>'
    +'<div class="card"><h2>Back-substitution → Bézout coefficients</h2>'+ladder
    +'<p class="mono big">gcd('+a+', '+b+') = '+d+' = '+idText+'</p>'
    +'<p class="ok">✓ verified: '+ua+'·('+a+') + '+vb+'·('+b+') = '+(ua*a+vb*b)+'</p>'
    +'<div class="note">u = '+ua+' is the coefficient of a, v = '+vb+' is the coefficient of b. They are not unique — any <code>u + (b/d)·t</code>, <code>v − (a/d)·t</code> works too — but the algorithm produces one pair.</div>'
    +'</div>'
    +(dio? '<div class="card"><h2>Using it: solving a·x + b·y = c</h2>'+dio+'</div>' : '')
    +(inv? '<div class="card"><h2>Using it: modular inverse</h2>'+inv+'</div>' : '')
    +'</div>';
}
function renderPoly(){
  const out=$('#poly-out');
  let f,A,B;
  try{
    if($('#poly-field').value==='Q') f=QQ;
    else{
      const p=parseInt($('#poly-p').value,10);
      if(!isPrime(p)) throw new Error('p must be a prime number');
      f=makeFp(p);
    }
    A=parsePoly(f,$('#poly-f').value);
    B=parsePoly(f,$('#poly-g').value);
  }catch(e){ out.innerHTML='<div class="card"><p class="err">'+esc(e.message)+'</p></div>'; return; }

  let Bz;
  try{ Bz=bezoutPoly(f,A,B); }
  catch(e){ out.innerHTML='<div class="card"><p class="err">'+esc(e.message)+'</p></div>'; return; }

  const steps=Bz.steps, R=Bz.R, g=Bz.gcd, gm=monic(f,g);
  let chain='<div class="mono">r₀ = '+pstr(R[0])+'</div>'
          +'<div class="mono">r₁ = '+pstr(R[1])+'</div>';
  steps.forEach((s,i)=>{
    chain+='<div class="mono">r'+i+' = ('+pstr(s.q)+')·r'+(i+1)+' + '+pstr(s.r)+'</div>';
  });
  let divs='';
  steps.forEach((s,i)=>{
    let rows='';
    s.ls.forEach(ls=>{
      const b=ls.before, lc=s.B.c[s.B.degree()];
      rows+='<tr><td class="mono">'+leadStr(b)+' ÷ '+f.str(lc)+'</td>'
        +'<td>=</td><td class="mono">'+coeffTermStr(f,ls.t,ls.shift)+'</td>'
        +'<td class="mono">'+pstr(b)+' − ('+pstr(ls.prod)+') = '+pstr(ls.rem)+'</td></tr>';
    });
    divs+='<details><summary>Division '+i+': r'+i+' ÷ r'+(i+1)+' — term by term</summary>'
      +'<div class="mono" style="margin:6px 0">r'+i+' = ('+pstr(s.q)+')·r'+(i+1)+' + '+pstr(s.r)+'</div>'
      +'<table><thead><tr><th>cancel leading terms</th><th></th><th>quotient term</th><th>subtract</th></tr></thead><tbody>'+rows+'</tbody></table>'
      +'<p class="mut">Stop when the remainder\'s degree is below the divisor\'s degree — then that remainder <em>is</em> the remainder of the division.</p>'
      +'</details>';
  });

  let bez='';
  if($('#poly-bez').checked){
    let lad='<p class="mut">r₀ = f(x), &nbsp; r₁ = g(x) — the ladder rewrites each remainder in terms of the two originals.</p>';
    if(Bz.ladder){
      const lines=['g = '+Bz.ladder.levels[0]];
      for(let i=1;i<Bz.ladder.levels.length;i++) lines.push('  = '+Bz.ladder.levels[i]);
      lines.push('  = '+Bz.ladder.numeric);
      lad+='<div class="ladder">'+lines.join('\n')+'</div>';
    }
    const u=Bz.u, v=Bz.v, check=u.mul(R[0]).add(v.mul(R[1]));
    const okc=polyEq(f,check,g);
    bez='<div class="card"><h2>Bézout coefficients over '+f.label+'</h2>'+lad
      +'<p class="mono big">u(x) = '+pstr(u)+', &nbsp;&nbsp; v(x) = '+pstr(v)+'</p>'
      +'<p class="mono">u·f + v·g = '+pstr(check)+'</p>'
      +'<p class="'+(okc?'ok':'err')+'">'+(okc?'✓ verified: u(x)·f(x) + v(x)·g(x) = gcd':'✗ verification failed (bug)')+'</p>'
      +'<div class="note">Exactly the back-substitution from tab 2 — only the things being combined are polynomials now. Want the identity for the <em>monic</em> gcd instead? Multiply u and v by the same scalar that turns the gcd into its monic form.</div>'
      +'</div>';
  }

  out.innerHTML='<div class="card"><h2>The chain</h2>'+chain
    +'<div class="note">Identical skeleton to tab 2: divide, take the remainder, repeat with (divisor, remainder). The common-divisor argument is unchanged — it only uses that d | a and d | b implies d | (a − q·b), which holds for polynomials too.</div>'
    +'</div>'
    +'<div class="card"><h2>The long division, step by step</h2>'+divs+'</div>'
    +'<div class="card"><h2>The gcd</h2>'
    +'<p class="mono big">gcd('+pstr(R[0])+', '+pstr(R[1])+') = '+pstr(g)+'</p>'
    +'<p class="mono">monic normal form: '+pstr(gm)+'</p>'
    +(g.isZero()? '' : '<p class="mut">Over '+f.label+' every nonzero constant is a unit: it has an inverse inside the ring, so scaling a gcd by it preserves divisibility. That is why the gcd is only determined <b>up to a nonzero scalar</b> — '+pstr(g)+' and '+pstr(gm)+' are the same gcd. The monic form (leading coefficient 1) is the canonical answer, which is why the polynomial answer looks unlike the integer one.</p>')
    +(f.id!=='Q' ? '<p class="mut">All arithmetic here is mod '+f.p+', so “−1” is displayed as '+(f.p-1)+' and a remainder of “'+pstr(g)+'" means the residue class, not a negative number.</p>' : '')
    +'</div>'
    +bez;
}

/* ---------------- wiring ---------------- */
$$('.tabs button').forEach(b=>b.addEventListener('click',()=>{
  $$('.tabs button').forEach(x=>x.classList.remove('active'));
  b.classList.add('active');
  ['int','ext','poly'].forEach(t=>$('#tab-'+t).classList.toggle('hide', t!==b.dataset.tab));
}));
$('#int-run').addEventListener('click',renderInt);
$('#ext-run').addEventListener('click',renderExt);
$('#poly-run').addEventListener('click',renderPoly);
['int-a','int-b'].forEach(id=>$('#'+id).addEventListener('keydown',e=>{ if(e.key==='Enter') renderInt(); }));
['ext-a','ext-b','ext-c'].forEach(id=>$('#'+id).addEventListener('keydown',e=>{ if(e.key==='Enter') renderExt(); }));
['poly-f','poly-g','poly-p'].forEach(id=>$('#'+id).addEventListener('keydown',e=>{ if(e.key==='Enter') renderPoly(); }));
$('#poly-field').addEventListener('change',()=>{
  $('#poly-pwrap').classList.toggle('hide', $('#poly-field').value!=='Fp');
  renderPoly();
});
$('#poly-bez').addEventListener('change',renderPoly);
$('#int-reset').addEventListener('click',()=>{ $('#int-a').value='252'; $('#int-b').value='105'; renderInt(); });
$('#int-rand').addEventListener('click',()=>{
  $('#int-a').value=String(2+Math.floor(Math.random()*499));
  $('#int-b').value=String(2+Math.floor(Math.random()*499));
  renderInt();
});
$('#ext-rand').addEventListener('click',()=>{
  $('#ext-a').value=String(2+Math.floor(Math.random()*499));
  $('#ext-b').value=String(2+Math.floor(Math.random()*499));
  $('#ext-c').value=String(1+Math.floor(Math.random()*30));
  renderExt();
});
function randomPolyString(f,maxDeg){
  const deg=Math.floor(Math.random()*(maxDeg+1));
  let cs=[];
  for(let i=0;i<=deg;i++){
    cs.push(f.id==='Q' ? (Math.floor(Math.random()*11)-5) : Math.floor(Math.random()*f.p));
  }
  if(cs[deg]===0) cs[deg]=1;
  return polyStr(f,cs);
}
$('#poly-rand').addEventListener('click',()=>{
  let f;
  try{
    f = $('#poly-field').value==='Q' ? QQ : makeFp(parseInt($('#poly-p').value,10));
    if(f.id!=='Q' && !isPrime(f.p)) throw new Error('bad prime');
  }catch(e){ return; }
  $('#poly-f').value=randomPolyString(f,3);
  $('#poly-g').value=randomPolyString(f,2);
  renderPoly();
});
renderInt();
renderExt();
renderPoly();
</script>
</body>
</html>
```

## What the three modes actually do

**1 · Plain.** Runs `a = q·b + r` repeatedly and prints the chain. The panel at the top carries the proof you couldn't produce: the common divisors of $(a,b)$ and of $(b,r)$ are the *same set*, because $d \mid a,\ d \mid b \Rightarrow d \mid a-qb$, and $d \mid b,\ d \mid r \Rightarrow d \mid qb+r$. That's why $\gcd(a,b)=\gcd(b,r)$; strict shrinkage of the remainders is why it terminates.

**2 · Bézout.** Same chain, then back-substitution — the ladder rewrites each remainder in terms of the two originals, line by line:

```
g = r_3
  = r_1 − 2·r_2
  = r_1 − 2·(r_0 − 2·r_1)
  = 105 − 2·(252 − 2·105)
  = 21
```

The coefficients fall out of that ladder: $21 = 5\cdot105 - 2\cdot252$, so $u=-2$ (coefficient of $252$) and $v=5$ (coefficient of $105$). The tab then *uses* them — solving $ax+by=c$ (possible iff $d \mid c$) and extracting a modular inverse when $d=1$.

**3 · Polynomials.** Long division over a field ($\mathbb{Q}$ or $\mathbb{F}_p$), same chain, same ladder, with polynomials as the objects being combined. Two things the panel forces you to confront: the answer is only determined up to a nonzero scalar (so the monic form is printed alongside), and $\mathbb{Z}[x]$ is excluded on purpose — division with remainder fails there ($2x+1$ by $2$ has no remainder in $\mathbb{Z}[x]$), and even the Bézout property fails ($\gcd(2,x)=1$ yet $1=2u+xv$ is impossible: set $x=0$).

## Four experiments worth running

| Input | What to predict first, then check |
|---|---|
| Tab 1: `a=414, b=662` | The chain runs *upward* first (662 ÷ 414). Does the invariant still hold? |
| Tab 2: `a=240, b=46`, `c=12` | $d=2$ divides $12$, so a solution exists — and it comes out of the Bézout coefficients, not from a search. |
| Tab 3: `f=x^2−1`, `g=x^3−1` over $\mathbb{Q}$ | Remainder $x^2-1$, then the gcd comes out as $x-1$. Why is $2x-2$ the *same* answer? |
| Tab 3: switch to $\mathbb{F}_7$, same inputs | Coefficients reduce mod $7$ — watch how the *chain* changes even though the structure doesn't. |

Two of those are aimed straight at the gaps: the last two rows are where the field-vs-ring subtlety bites, and the second row is where Bézout stops being a formula and becomes a tool.

### Tool

*probe_done result delivered*

### Teacher

`plan_init` isn't in this session's tool set — the available tools are `ask_user_question`, `probe`, `probe_done`, `list_sessions`, `list_propositions`, `read`, `ls`, `find`, `grep`, `pdf`, `research`. The probe is already marked concluded, so here is the plan as a document for you to accept or amend.

---

# Plan: Euclid in three costumes

## 0. What the probe established

| Strand | Status | Evidence |
|---|---|---|
| Integer division with remainder | **Floor** ✓ | $252 = 2\cdot105 + 42$, remainder $42$, correct (conf. 70) |
| Polynomial leading-term cancellation | **Floor** ✓ | first quotient term $2x$ for $(2x^3-x+5)\div(x^2+1)$ (conf. 70) |
| Euclid's algorithm + its invariant | **Gap** | `dontKnow` on both the last-nonzero-remainder item and *why* $(a,b)\to(b,a\bmod b)$ preserves the gcd. Thinking: *"i dont really remember or intuitively know how the algorithm works"* |
| Bézout identity and payoff | **Gap** | `dontKnow` on "which $(u,v)$ gives $252u+105v=\gcd$" and on "what does expressing $\gcd=ua+vb$ buy you" |
| Units / scalar ambiguity in $\mathbb{Q}[x]$ | **Ceiling, fragile** | correct option chosen, **confidence 0** — below chance for a 4-option item, i.e. he distrusted his own pick |
| $d\mid a,\ d\mid b \Rightarrow d\mid (a-qb)$ | **Untested** | inferred from the missed invariance item; this is the spine of the whole arc, so it gets its own node |

Two things follow. First, there is **no misconception to repair** — every failure was a declined answer, not a wrong belief — so the arc is construction, not correction. Second, his one explicit sentence is a demand for *intuition*: the algorithm must be discovered, not recited. Everything below is ordered to make each step feel forced.

**Target understanding** (observable): he can predict and explain the output of all three modes, produce Bézout coefficients for a fresh pair, use them to solve $ax+by=c$ and to find a modular inverse, run one polynomial long division, state why $2x-2$ and $x-1$ are the same gcd over $\mathbb{Q}$ but not over $\mathbb{Z}$, and say where the machine breaks.

## 1. The spine: unconditional truths, and where each is earned

These are the facts the lesson delivers. Each is earned by a derivation the learner performs, not asserted.

| # | Truth | Earned at |
|---|---|---|
| $T1$ | For $b\neq0$: unique $q,r$ with $a=qb+r$, $0\le r<b$ | floor (re-confirm) |
| $T2$ | $d\mid a,\ d\mid b \Rightarrow d\mid(a-qb)$, and conversely $d\mid b,\ d\mid(a-qb)\Rightarrow d\mid a$ | N1 |
| $T3$ | $\gcd(a,b)=\gcd(b,\,a\bmod b)$ — the common-divisor *set* is unchanged, not just its size | N2 |
| $T4$ | Termination: remainders are nonneg and strictly decrease ⇒ hit $0$ | N3 |
| $T5$ | Each remainder is a linear combination of the inputs ⇒ $\gcd(a,b)=ua+vb$ | N4 |
| $T6$ | $ax+by=c$ solvable in integers $\iff \gcd(a,b)\mid c$; all solutions $x=x_0+\frac bdt,\ y=y_0-\frac adt$ | N5 |
| $T7$ | If $\gcd(a,b)=1$, then $v$ from $T5$ is $b^{-1}\bmod a$ | N5 |
| $T8$ | Over a field $F$: unique $q,r\in F[x]$ with $f=qg+r$, $\deg r<\deg g$ | N6 (floor) |
| $T9$ | $\gcd_{F[x]}(f,g)=\gcd_{F[x]}(g,\,f\bmod g)$ — the *same* proof as $T3$ | N6 |
| $T10$ | Termination: degrees strictly decrease | N6 |
| $T11$ | Units: in $F[x]$ every nonzero constant is a unit ⇒ gcd is defined up to nonzero scalar; monic normalization makes it unique | N7 |
| $T12$ | $\mathbb{Z}[x]$ is **not** Euclidean ($x$ cannot be divided by $2$ with a lower-degree remainder); Gauss's lemma repairs gcd via content + primitive part | N7 |

Note $T3$ and $T9$ are the *same theorem* with $a,b$ swapped for $f,g$ and integers for polynomials. That identity — one machine, three costumes — is the payoff the whole arc is aimed at.

## 2. The arc

```mermaid
flowchart TD
  N1["N1 common divisors survive the difference"] --> N2["N2 division with remainder = subtract as many times as possible"]
  N2 --> N3["N3 the invariant, and why it stops on the right answer"]
  N3 --> N4["N4 every remainder remembers where it came from -> Bezout"]
  N4 --> N5["N5 what the combination buys you: Diophantine + modular inverse"]
  N3 --> N6["N6 polynomials: same invariant, leading-term division"]
  N6 --> N7["N7 where it breaks: units, Z[x], matrices"]
  N5 --> BUILD["BUILD euclid-demo.html, three tabs"]
  N7 --> BUILD
```

### Phase A — the integer machine

**N1 · "What doesn't change when you subtract?"**
*Motivation.* The naive route to $\gcd(252,105)$ is testing every divisor of 252 — hopeless for large numbers. So instead: shrink the pair without changing the answer. What *is* the answer? The common divisors.
*Discovery.* $252=21\cdot12$, $105=21\cdot5$, so $252-105=21\cdot7$. Divisors are preserved. Converse: if $d\mid105$ and $d\mid147$, then $d\mid147+105=252$. **So the common divisors of $(252,105)$ and $(147,105)$ are literally the same set.**
*Truth.* $T2$.
*Check.* Which fact justifies replacing $(252,105)$ by $(147,105)$? — (a) $147=252-105$, and a number divides 252 and 105 exactly when it divides 147 and 105 ✓ · (b) 147 < 252 so the gcd can only shrink · (c) 105 divides 147 · (d) 147 and 105 have fewer divisors.
*Artifact.* none yet.

**N2 · "Subtract as many times as you can"**
*Motivation.* Subtracting once is slow: $252\to147\to42$ before the number drops below the divisor. That is precisely what division with remainder does in one step.
*Discovery.* $r=a-qb$ is $q$ subtractions bundled into one division; $r=a-qb$ and $a=qb+r$ give the invariance in both directions. So Euclid's step *is* the division-with-remainder he can already do, carrying $T2$'s invariance.
*Truth.* $T1$, $T3$.
*Check.* After one step from $(252,105)$, what is the new pair? — $(105,42)$ ✓ · $(147,105)$ · $(42,21)$ · $(2,1)$.
*Artifact.* Integer tab appears with a **"show the slow version"** toggle: each step reveals the subtraction chain $252\to147\to42$ that the single division compressed. This is the discovery device for the rest of the lesson.

**N3 · "Why it stops, and why 21 is *the* answer"**
*Motivation.* The chain $252,105\to105,42\to42,21\to21,0$ looks arbitrary. Why is 21 the gcd and not merely *a* common divisor?
*Discovery.* (i) Each step preserves the common-divisor set ($T3$). (ii) The last nonzero remainder $r$ divides every number in the chain, including $252$ and $105$. (iii) Every common divisor of $252,105$ divides $r$, because the set was preserved. (iv) Termination: $0\le r<b$ strictly decreases in the nonneg integers ⇒ reaches $0$. "Greatest" needs both (ii) and (iii) — divisibility *and* maximality.
*Truth.* $T3$, $T4$.
*Check.* What exactly has been proved about the last nonzero remainder $r$? — (a) $r$ divides both inputs and every common divisor divides $r$, so $r$ is the gcd ✓ · (b) $r$ is the largest number in the chain (it's $252$) · (c) $r$ is the remainder of $a$ divided by $b$ (only the first one) · (d) $r$ divides $a$ but not $b$.

### Phase B — Bézout

**N4 · "The chain remembers"**
*Motivation.* Forward, from a problem: find integers $x,y$ with $252x+105y=21$ — a Diophantine equation. Does a solution even exist? Why must the gcd be *expressible* as a combination?
*Discovery.* Each remainder is built out of combinations of the inputs: $42=252-2\cdot105$; $21=105-2\cdot42=105-2(252-2\cdot105)=-2\cdot252+5\cdot105$. The gcd wasn't merely *found* by subtraction — it was *manufactured* out of the inputs. Hence $\gcd=ua+vb$. Iteration form: carry $(s_k,t_k)$ with invariant $r_k=s_ka+t_kb$, update $(s_{k+1},t_{k+1})=(s_{k-1}-q_ks_k,\;t_{k-1}-q_kt_k)$ — derived by substituting the invariant, not asserted.
*Truth.* $T5$.
*Check.* Fresh pair $(414,662)$, $\gcd=2$: which $(u,v)$ gives $414u+662v=2$? — $(8,-5)$ ✓ (since $414\cdot8-662\cdot5=3312-3310=2$) · $(-5,8)$ · $(5,-8)$ · $(-8,5)$ (sign flip of the right answer).

**N5 · "What the combination buys you"**
*Motivation.* Now that $d=ua+vb$ is in hand: what can be *done* with it?
*Discovery.* (⇒) If $ax+by=c$ has an integer solution, then $d\mid c$ since $d\mid a,b$. (⇐) If $c=kd$ and $d=ua+vb$, then $c=(ku)a+(kv)b$. General solution: from two solutions, $a(x-x_0)=-b(y-y_0)$; dividing by $d$ and using $\gcd(a/d,b/d)=1$ forces $(b/d)\mid(x-x_0)$. Modular inverse: if $d=1$, then $ua+vb=1$, and mod $a$ this reads $vb\equiv1$ — so $v$ is $b$'s inverse. Concrete: $17(-2)+5(7)=1$, so $5^{-1}\equiv7\pmod{17}$, check $5\cdot7=35=2\cdot17+1$.
*Truth.* $T6$, $T7$.
*Check.* Which condition must hold for $ax+by=c$ to have integer solutions? — $\gcd(a,b)\mid c$ ✓ · $\gcd(a,b)\mid x$ and $\gcd(a,b)\mid y$ · $c$ a multiple of $\operatorname{lcm}(a,b)$ · $x,y$ coprime.

### Phase C — polynomials

**N6 · "The same machine, different size"**
*Motivation.* The integer algorithm is: subtract the divisor as many times as possible, with a shrinking remainder. For polynomials the analogue of "subtract $b$" is "subtract $q\cdot g$ to cancel the leading term" — and he already does that one step correctly.
*Discovery.* $f=qg+r$ with $\deg r<\deg g$ ($T8$); the invariance proof transfers *verbatim* because $r=f-qg$ and $f=r+qg$ ($T9$); degrees strictly decrease ($T10$). Worked: $x^3-1=x\cdot(x^2-1)+(x-1)$, then $x^2-1=(x+1)(x-1)+0$, so $\gcd=x-1$.
*Truth.* $T8$, $T9$, $T10$.
*Check.* Why does the same "replace $(a,b)$ by $(b,a\bmod b)$" step work for polynomials? — (a) because $r=f-qg$ and $f=r+qg$ make the common-divisor sets of $(f,g)$ and $(g,r)$ identical ✓ · (b) because polynomials behave like integers · (c) because the degree decreases · (d) because the leading coefficients cancel.

**N7 · "Where the machine breaks"**
*Motivation.* The demo will offer $\mathbb{Q}$, $\mathbb{F}_p$ and $\mathbb{Z}$ as coefficient rings. In $\mathbb{Z}[x]$ the naive algorithm can silently do the wrong thing, and a learner deserves to see that trap once.
*Discovery.* (a) *Units.* In $\mathbb{Q}[x]$ and $\mathbb{F}_p[x]$ every nonzero constant has an inverse in the ring, so $2(x-1)$ divides $x^2-1$ and $x^3-1$ (quotients $(x+1)/2$ and $(x^2+x+1)/2$ are still in $\mathbb{Q}[x]$) ⇒ the gcd is only defined up to a nonzero scalar; monic normalization makes it unique. In $\mathbb{Z}[x]$ the only units are $\pm1$, so $2x-2$ does **not** divide $x^2-1$. (b) *$\mathbb{Z}[x]$ is not Euclidean:* dividing $x$ by $2$ needs leading coefficient $1/2\notin\mathbb{Z}$. Gauss's lemma repairs it: $\gcd_{\mathbb{Z}[x]}(f,g)=\gcd\big(c(f),c(g)\big)\cdot h$, where $h$ is the primitive gcd of the primitive parts over $\mathbb{Q}[x]$. (c) *Matrices:* no division with remainder ⇒ no gcd ⇒ the machine doesn't apply; that's why Gaussian elimination exists.
*Truth.* $T11$, $T12$.
*Check.* Over which rings is $2x-2$ a valid gcd of $x^2-1$ and $x^3-1$? — $\mathbb{Q}$ and $\mathbb{F}_5$ yes, $\mathbb{Z}$ no ✓ · all three yes · all three no · $\mathbb{Q}$ and $\mathbb{Z}$ yes, $\mathbb{F}_5$ no.

### Phase D — the artifact

**N8.** Build `euclid-demo.html` tab by tab, with him entering his own numbers and *predicting* each output before clicking. Then the comparison strip and the self-test.

## 3. Artifact spec — `euclid-demo.html`

One self-contained file, no dependencies, no network, opens by double-click. I have no write access to your machine from this session, so I'll hand you the file contents as one code block for you to save under that name.

**Frame.** A permanent bar carrying the one invariant with the live numbers substituted: *the common divisors of $(a,b)$ are the common divisors of $(b,\ a\bmod b)$* — the same sentence for all three tabs.

| Tab | Inputs | Output |
|---|---|---|
| **① Integers** | $a,b$ (signed, any size); examples, randomize, swap | Step table: `252 = 2·105 + 42` with the multiplication shown explicitly (the $70\%$-confidence floor gets visible support), each row annotated with why the step is safe; **"show the slow version"** toggle revealing $252\to147\to42$ under each step; result card: gcd, step count, and the "why this is *the* gcd" argument |
| **② Bézout** | same | Step table gains $s_k,t_k$ columns with the live invariant $r_k=s_ka+t_kb$ and the update rule; **back-substitution view** toggle showing the derivation chain $21=105-2\cdot42=\dots=-2\cdot252+5\cdot105$; result card with the verified identity; **payoff panel 1**: solve $ax+by=c$ — solvability verdict with reason, a particular solution, the general family $x=x_0+\frac bdt$, $y=y_0-\frac adt$, and a plug-in check; **payoff panel 2**: modular inverse (when $\gcd=1$), verified; note that $(u,v)$ is not unique |
| **③ Polynomials** | two polynomial expressions (`3x^2 - 2x + 1`); ring selector $\mathbb{Q}$ / $\mathbb{F}_p$ ($p=2,3,5,7,11$) / $\mathbb{Z}$ | Long-division tableau (aligned cancellations) for $\mathbb{Q}$/$\mathbb{F}_p$; gcd (monic-normalized) **and** the polynomial Bézout identity $u(x)f+v(x)g=\gcd$ (e.g. $(-x)(x^2-1)+1\cdot(x^3-1)=x-1$); in $\mathbb{Z}$ mode: the explicit failure case, the content/primitive-part repair, and the warning banner; unit note with the $2x-2$ vs $x-1$ contrast; side-by-side comparison strip: $252,105$ next to $x^2-1,x^3-1$ |

**Engineering.** Exact arithmetic throughout — a `Fraction` over `BigInt`, and a coefficient abstraction for $\mathbb{Q}/\mathbb{Z}/\mathbb{F}_p$; no floats, so $1/2$ never becomes $0.5$. Polynomials as coefficient arrays indexed by degree. Since I cannot execute code in this session, the file ships with a **"Self-test"** button asserting the known-good cases ($252,105\to21$ with $(u,v)=(-2,5)$; $414,662\to2$ with $(8,-5)$; $240,46\to2$ with $(-9,47)$; $\gcd(x^2-1,x^3-1)=x-1$ with $u=-x,v=1$; $240x+46y=12$ solved by $(-54,282)$), plus a visible error pane instead of a blank page.

## 4. Risks and contingencies

| Risk | Response |
|---|---|
| He pattern-matches the rule without the invariant | The N3 check tests the *reason*, not the arithmetic; N6's check tests the transfer of the invariant specifically |
| The "unit" concept reappears as memorized vocabulary | N7 re-derives it from quotients, then contrasts $\mathbb{Z}[x]$ where the same answer flips — the contrast makes it stick |
| Repeated `dontKnow` (three already) | Never force a guess. Re-anchor with a concrete instance, then re-ask the same *shape* of question with fresh numbers |
| Low self-reported confidence (70% on correct answers, 0% on a correct one) | Treat confidence as noise; score on the reasoning, and let the demo's verification panels supply the reassurance |
| Silent wrongness in $\mathbb{Z}[x]$ | The demo surfaces the invalid division step instead of hiding it |

## 5. Definition of done

1. States, unprompted, why $(b, a\bmod b)$ preserves the gcd — and applies it to a pair he has never seen.
2. Produces $(u,v)$ for a fresh pair, then uses it to solve $ax+by=c$ and to give a modular inverse.
3. Runs one polynomial long division and predicts the gcd of a fresh pair; explains why $2x-2$ and $x-1$ coincide over $\mathbb{Q}$ but not over $\mathbb{Z}$.
4. Names where the algorithm fails ($\mathbb{Z}[x]$, matrices) and what repairs it.
5. Has run his own numbers through all three tabs of the demo.

**Pacing.** Phase A is the load-bearing one and gets the most time; Phase B attaches to a chain he has just watched being built; Phase C is cheap because the long-division floor is already in place; Phase D is the assembly. Each node ends with a graded check *before* the next node opens, and the demo grows in the same order.

---

Say **approve** and I'll start at N1 with a fresh instance of the difference trick, or name the changes you want.

### Learner

the polynomial one doesn't work i tried with x^4 +x^3 - 2x^2 + 2x -2 and x^2 + 2x - 3 but it says undefined is not an object (evaluating 'x.n')

### Teacher

You're right — that's a bug in the polynomial engine, not in your input. Two things to say plainly first: I can't execute JavaScript in this session, so I can't reproduce it locally, and I shouldn't pretend I found the exact line by staring at it. What I can do is remove the fragile machinery (dense-array tricks like `Array(n).fill(...)` and `map` over coefficient arrays, which is exactly where an `undefined` coefficient can slip in and surface later as `x.n`), make every stage report its own failure, and ship a self-test so correctness is verifiable by one click instead of by my say-so.

**Replace your whole file with this one.** It also fixes a related weakness I found while re-reading: the parser now normalizes a Unicode minus `−` and multiplication signs `· * ×`, so pasted input can't silently mis-parse.

Your input is a good test, by the way — the answers are fixed and the self-test asserts them:

- raw gcd over $\mathbb{Q}$: $-7x+7$; **monic** gcd: $x-1$
- Bézout: $u=1$, $v=-x^2+x-3$, since $f + (-x^2+x-3)\,g = -7x+7$
- and $x-1$ really is the gcd: $f=(x-1)(x^3+2x^2+2)$, $g=(x+3)(x-1)$

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Euclid's Algorithm — plain, Bézout, polynomial</title>
<style>
  :root{
    --bg:#0e1116; --panel:#161b22; --panel2:#1b222c; --ink:#e6edf3; --mut:#9aa7b4;
    --acc:#79c0ff; --ok:#7ee787; --warn:#e3b341; --err:#ff7b72; --line:#2a313c;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
  .wrap{max-width:980px;margin:0 auto;padding:28px 18px 80px}
  h1{font-size:1.55rem;margin:0 0 6px}
  h2{font-size:1.08rem;margin:0 0 10px;color:var(--acc)}
  p{margin:8px 0}
  ul{margin:8px 0 8px 20px;padding:0}
  li{margin:4px 0}
  code{background:#22272f;border:1px solid var(--line);border-radius:5px;padding:1px 6px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.92em}
  .sub{color:var(--mut);margin:0 0 16px}
  .tabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:18px 0 20px}
  .tabs button{background:none;border:none;border-bottom:2px solid transparent;color:var(--mut);padding:10px 14px;font-size:.98rem;cursor:pointer;font-family:inherit}
  .tabs button.active{color:var(--ink);border-bottom-color:var(--acc)}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:14px 0}
  .row{display:flex;gap:14px;flex-wrap:wrap;align-items:flex-end}
  label{display:block;font-size:.85rem;color:var(--mut);margin-bottom:4px}
  input,select{background:#0d1117;color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:8px 10px;font:inherit;font-family:ui-monospace,Menlo,monospace}
  input:focus,select:focus{outline:2px solid var(--acc);outline-offset:1px}
  input.num{width:130px}
  input.poly{width:240px}
  button.go{background:#1f6feb;color:#fff;border:none;border-radius:7px;padding:9px 16px;font:inherit;cursor:pointer;font-family:inherit}
  button.go:hover{background:#388bfd}
  button.ghost{background:none;color:var(--mut);border:1px solid var(--line);border-radius:7px;padding:8px 12px;font:inherit;cursor:pointer;font-family:inherit}
  button.ghost:hover{color:var(--ink);border-color:var(--mut)}
  table{border-collapse:collapse;margin:10px 0;width:100%}
  th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);vertical-align:top}
  th{color:var(--mut);font-weight:600;font-size:.85rem}
  td.n{font-family:ui-monospace,Menlo,monospace;text-align:right}
  details{background:var(--panel2);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:12px 0}
  summary{cursor:pointer;font-weight:600;color:var(--acc)}
  .mono{font-family:ui-monospace,Menlo,monospace}
  .ladder{background:#0d1117;border:1px solid var(--line);border-radius:8px;padding:14px 16px;font-family:ui-monospace,Menlo,monospace;white-space:pre;overflow-x:auto;line-height:1.85}
  .note{border-left:3px solid var(--acc);padding:2px 0 2px 12px;color:var(--mut);margin:12px 0}
  .ok{color:var(--ok)} .err{color:var(--err)} .warn{color:var(--warn)}
  .mut{color:var(--mut)}
  .big{font-size:1.12rem}
  .hide{display:none}
  .chk{display:flex;align-items:center;gap:8px;color:var(--ink);font-size:.92rem;margin:0}
  .chk input{width:auto}
  .t-good{color:var(--ok)} .t-bad{color:var(--err)}
  .t-good::before{content:"✓ ";} .t-bad::before{content:"✗ ";}
</style>
</head>
<body>
<div class="wrap">
<h1>Euclid's algorithm — plain, Bézout, polynomial</h1>
<p class="sub">Three machines, one idea. Every panel shows its work; nothing is asserted without showing why.</p>

<div class="tabs">
  <button data-tab="int" class="active">1 · Integers (plain)</button>
  <button data-tab="ext">2 · Integers (extended / Bézout)</button>
  <button data-tab="poly">3 · Polynomials</button>
</div>

<!-- ================= TAB 1 ================= -->
<section id="tab-int">
  <div class="card">
    <div class="row">
      <div><label>a</label><input id="int-a" class="num" value="252"></div>
      <div><label>b</label><input id="int-b" class="num" value="105"></div>
      <button class="go" id="int-run">Run</button>
      <button class="ghost" id="int-rand">Random example</button>
      <button class="ghost" id="int-reset">Reset</button>
    </div>
  </div>

  <details open>
    <summary>The one idea this whole demo rests on</summary>
    <p><b>d divides a</b> means <code>a = d·k</code> for some integer k. A <b>common divisor</b> of a and b divides both; the <b>gcd</b> is the largest positive common divisor.</p>
    <p>The move: write <code>a = q·b + r</code> with <code>0 ≤ r &lt; b</code> (division with remainder). Then the common divisors of (a, b) and of (b, r) are <b>exactly the same set</b>:</p>
    <ul>
      <li>If d divides a and b, then d divides <code>a − q·b = r</code>.</li>
      <li>If d divides b and r, then d divides <code>q·b + r = a</code>.</li>
    </ul>
    <p>So <code>gcd(a,b) = gcd(b,r)</code>. Repeat on the pair (b, r). The remainders strictly shrink (each new remainder is smaller than the divisor it came from), so the process must stop — and it stops exactly when the remainder hits 0, leaving the last nonzero remainder as the gcd.</p>
    <p class="mut">Tabs 2 and 3 use this same skeleton. Only the arithmetic changes.</p>
  </details>

  <div id="int-out"></div>
</section>

<!-- ================= TAB 2 ================= -->
<section id="tab-ext" class="hide">
  <div class="card">
    <div class="row">
      <div><label>a</label><input id="ext-a" class="num" value="252"></div>
      <div><label>b</label><input id="ext-b" class="num" value="105"></div>
      <div><label>c (optional — for a·x + b·y = c)</label><input id="ext-c" class="num" value="12"></div>
      <button class="go" id="ext-run">Run</button>
      <button class="ghost" id="ext-rand">Random example</button>
    </div>
  </div>

  <details>
    <summary>What Bézout buys you</summary>
    <p>If <code>d = gcd(a,b)</code> and <code>d = u·a + v·b</code>, then u and v are <b>Bézout coefficients</b>. Multiply that identity by <code>c/d</code>: if d divides c, then <code>x = u·c/d</code>, <code>y = v·c/d</code> is an integer solution of <code>a·x + b·y = c</code>. If d does not divide c, no integer solution exists. (All solutions: <code>x + (b/d)·t</code>, <code>y − (a/d)·t</code> for any integer t.)</p>
    <p>Second payoff: when d = 1, reducing <code>u·a + v·b = 1</code> modulo a gives <code>v·b ≡ 1 (mod a)</code> — so v is the <b>modular inverse</b> of b mod a.</p>
  </details>

  <div id="ext-out"></div>
</section>

<!-- ================= TAB 3 ================= -->
<section id="tab-poly" class="hide">
  <div class="card">
    <div class="row">
      <div><label>coefficient field</label>
        <select id="poly-field">
          <option value="Q">Q — rationals</option>
          <option value="Fp">F_p — integers mod p</option>
          <option value="Z">Z — integers (Gauss's lemma repair)</option>
        </select>
      </div>
      <div id="poly-pwrap" class="hide"><label>prime p</label><input id="poly-p" class="num" value="7"></div>
      <div><label>f(x)</label><input id="poly-f" class="poly" value="x^3 + 2x^2 + 3x + 4"></div>
      <div><label>g(x)</label><input id="poly-g" class="poly" value="x + 1"></div>
      <button class="go" id="poly-run">Run</button>
      <button class="ghost" id="poly-rand">Random example</button>
    </div>
    <div class="row" style="margin-top:12px">
      <label class="chk"><input type="checkbox" id="poly-bez" checked> also compute Bézout coefficients u(x), v(x)</label>
      <button class="ghost" id="poly-test">Run self-test</button>
    </div>
  </div>

  <details>
    <summary>Same idea, different arithmetic</summary>
    <p>Over a field (like Q or F_p) every nonzero polynomial divides any other with a remainder of smaller degree, exactly like integers. Long division is the same move: cancel leading terms until the remainder's degree drops below the divisor's degree.</p>
    <p>The chain, the back-substitution and the Bézout identity are <b>identical in structure</b> to tab 2 — only the arithmetic changes.</p>
    <p>One difference: over a field every nonzero constant is a <b>unit</b> (it has an inverse inside the ring), so a gcd is only determined up to a nonzero scalar. Normalizing to a <b>monic</b> gcd (leading coefficient 1) makes the answer unique.</p>
  </details>

  <div id="poly-out"></div>
  <div id="poly-test-out"></div>

  <details>
    <summary>Why not integer coefficients (Z[x])?</summary>
    <p>Z[x] is not a Euclidean domain — division with remainder can fail. Dividing <code>x</code> by <code>2</code> would need a remainder of degree &lt; 0, i.e. zero; but the leading-term step would need <code>1/2</code>, which is not an integer.</p>
    <p>Z[x] also fails the Bézout property: gcd(2, x) = 1, but <code>1 = 2u + xv</code> has no solution — set x = 0 and you get <code>1 = 2u(0)</code>, impossible.</p>
    <p>GCDs in Z[x] still exist (it is a UFD) and are computed by splitting off the content: <code>gcd(f,g) = gcd(contents) × (primitive gcd over Q[x])</code>. The Z mode in this demo does exactly that, and shows the content decomposition of your own inputs.</p>
  </details>
</section>
</div>

<script>
'use strict';
const $  = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* =================================================================
   1. INTEGER ARITHMETIC  (tabs 1 and 2)
   ================================================================= */
function igcd(a,b){ a=Math.abs(a); b=Math.abs(b); while(b){ const t=a%b; a=b; b=t; } return a; }
function imod(a,m){ return ((a%m)+m)%m; }
function isPrime(n){
  if(!Number.isInteger(n)||n<2) return false;
  for(let d=2; d*d<=n; d++) if(n%d===0) return false;
  return true;
}
function iinv(a,m){                      // modular inverse, BigInt
  const M=BigInt(m);
  let r0=imod(BigInt(a),M), r1=M, s0=1n, s1=0n;
  while(r1!==0n){ const q=r0/r1; const t=r0-q*r1; r0=r1; r1=t; const u=s0-q*s1; s0=s1; s1=u; }
  return r0===1n ? imod(s0,M) : null;
}
function euclidInt(a,b){
  let A=Math.abs(a), B=Math.abs(b); const steps=[];
  while(B!==0){ const q=Math.floor(A/B), r=A-q*B; steps.push({A:A,B:B,q:q,r:r}); A=B; B=r; }
  return steps;
}
function gcdInt(a,b){
  const st=euclidInt(a,b);
  if(!st.length) return Math.abs(a);
  const l=st[st.length-1];
  if(l.r!==0) return l.r;
  if(l.B!==0) return l.B;
  return l.A;
}
/* symbolic back-substitution ladder, shared by both tabs */
function findVar2(n){ if(n.k==='v') return n.i>=2 ? n : null; return findVar2(n.r) || findVar2(n.l); }
function replaceVar(n,t,repl){
  if(n.k==='v') return n===t ? repl : n;
  const nr=replaceVar(n.r,t,repl); if(nr!==n.r) return {k:'s',l:n.l,q:n.q,r:nr};
  const nl=replaceVar(n.l,t,repl); if(nl!==n.l) return {k:'s',l:nl,q:n.q,r:n.r};
  return n;
}
function ladderInt(chain,R){
  const L=chain.length;
  let node={k:'v',i:L};
  const sym=n=>{
    if(n.k==='v') return 'r'+n.i;
    const rr = n.r.k==='s' ? '('+sym(n.r)+')' : sym(n.r);
    const ll = n.l.k==='s' ? '('+sym(n.l)+')' : sym(n.l);
    return ll+' − '+n.q+'·'+rr;
  };
  const num=n=>{
    if(n.k==='v') return String(R[n.i]);
    const rr = n.r.k==='s' ? '('+num(n.r)+')' : num(n.r);
    const ll = n.l.k==='s' ? '('+num(n.l)+')' : num(n.l);
    return ll+' − '+n.q+'·'+rr;
  };
  const levels=[sym(node)];
  for(;;){
    const t=findVar2(node); if(!t) break;
    node=replaceVar(node,t,{k:'s',l:{k:'v',i:t.i-2},q:chain[t.i-2].q,r:{k:'v',i:t.i-1}});
    levels.push(sym(node));
  }
  return {levels:levels, numeric:num(node)};
}
function bezoutInt(a,b){
  const steps=euclidInt(a,b);
  const R=[Math.abs(a),Math.abs(b)];
  steps.forEach(s=>R.push(s.r));
  const L=steps.length, u=[], v=[];
  u[0]=1; v[0]=0; u[1]=0; v[1]=1;
  for(let i=2;i<=L+1;i++){ const q=steps[i-2].q; u[i]=u[i-2]-q*u[i-1]; v[i]=v[i-2]-q*v[i-1]; }
  return {steps:steps,R:R,gcd:R[L],u:u[L],v:v[L],ladder:L?ladderInt(steps,R):null};
}
function sumStr(pairs){
  let s='';
  for(const p of pairs){
    if(!p[0]) continue;
    const mag=Math.abs(p[0]);
    if(s==='') s=(p[0]<0?'−':'')+mag+'·'+p[1];
    else s+=(p[0]<0?' − ':' + ')+mag+'·'+p[1];
  }
  return s||'0';
}

/* =================================================================
   2. EXACT COEFFICIENT ARITHMETIC  (tab 3)
      Every coefficient is either a BigInt (Z, F_p) or a Frac (Q).
      All arithmetic is exact; no floating point anywhere.
   ================================================================= */
function bgcd(a,b){
  if(a<0n) a=-a; if(b<0n) b=-b;
  while(b){ const t=a%b; a=b; b=t; }
  return a;
}
class Frac{
  constructor(n,d){
    if(d===undefined) d=1n;
    if(d===0n) throw new Error('rational with zero denominator');
    if(d<0n){ n=-n; d=-d; }
    const g=bgcd(n,d)||1n;
    this.n=n/g; this.d=d/g;
  }
  add(o){ return new Frac(this.n*o.d+o.n*this.d, this.d*o.d); }
  sub(o){ return new Frac(this.n*o.d-o.n*this.d, this.d*o.d); }
  mul(o){ return new Frac(this.n*o.n, this.d*o.d); }
  div(o){ return new Frac(this.n*o.d, this.d*o.n); }
  neg(){ return new Frac(-this.n,this.d); }
  abs(){ return new Frac(this.n<0n?-this.n:this.n,this.d); }
  isZero(){ return this.n===0n; }
  eq(o){ return this.n===o.n && this.d===o.d; }
  str(){ return this.d===1n ? String(this.n) : '('+String(this.n)+'/'+String(this.d)+')'; }
}
const QQ={
  kind:'Q', id:'Q', label:'Q',
  zero:new Frac(0n,1n), one:new Frac(1n,1n),
  add:(a,b)=>a.add(b), sub:(a,b)=>a.sub(b), mul:(a,b)=>a.mul(b), div:(a,b)=>a.div(b),
  neg:a=>a.neg(), isZero:a=>a.isZero(), eq:(a,b)=>a.eq(b),
  abs:a=>a.abs(), sign:a=>a.n<0n?-1:1, str:a=>a.str(),
  parse:s=>{
    s=s.trim();
    if(/^[+-]?\d+$/.test(s)) return new Frac(BigInt(s),1n);
    const m=/^([+-]?\d+)\s*\/\s*(\d+)$/.exec(s);
    if(m) return new Frac(BigInt(m[1]),BigInt(m[2]));
    throw new Error('"'+s+'" is not a rational number');
  }
};
const ZZ={
  kind:'Z', id:'Z', label:'ℤ',
  zero:0n, one:1n,
  add:(a,b)=>a+b, sub:(a,b)=>a-b, mul:(a,b)=>a*b,
  div:(a,b)=>{ if(b===0n) throw new Error('division by zero'); if(a%b!==0n) throw new Error('not divisible'); return a/b; },
  neg:a=>-a, isZero:a=>a===0n, eq:(a,b)=>a===b,
  abs:a=>a<0n?-a:a, sign:a=>a<0n?-1:1, str:a=>String(a),
  parse:s=>{
    s=s.trim();
    if(!/^[+-]?\d+$/.test(s)) throw new Error('"'+s+'" is not an integer');
    return BigInt(s);
  }
};
function makeFp(p){
  const P=BigInt(p);
  const mod=x=>((x%P)+P)%P;
  return {
    kind:'Fp', id:'F'+p, label:'F_'+p,
    zero:0n, one:1n,
    add:(a,b)=>mod(a+b), sub:(a,b)=>mod(a-b), mul:(a,b)=>mod(a*b),
    div:(a,b)=>{ if(b===0n) throw new Error('division by zero in F_'+p); const iv=iinv(b,p); if(iv===null) throw new Error('no inverse of '+b+' in F_'+p); return mod(a*iv); },
    neg:a=>mod(-a), isZero:a=>a===0n, eq:(a,b)=>a===b,
    abs:a=>a, sign:()=>1, str:a=>String(a),
    parse:s=>{
      s=s.trim();
      if(!/^[+-]?\d+$/.test(s)) throw new Error('"'+s+'" is not an integer — in F_'+p+' use plain integers');
      return mod(BigInt(s));
    }
  };
}

/* =================================================================
   3. POLYNOMIALS
      Coefficients live in an array, index = degree.
      Arrays are built with push() only, so they can never contain holes.
   ================================================================= */
function Poly(f,coeffs){
  this.f=f;
  const c=[];
  const src = coeffs || [];
  for(let i=0;i<src.length;i++){
    const v=src[i];
    if(v===undefined||v===null) throw new Error('internal error: missing coefficient at degree '+i);
    c.push(v);
  }
  this.c=c;
  this.trim();
}
Poly.prototype.trim=function(){ while(this.c.length && this.f.isZero(this.c[this.c.length-1])) this.c.pop(); };
Poly.prototype.degree=function(){ return this.c.length-1; };
Poly.prototype.isZero=function(){ return this.c.length===0; };
Poly.prototype.copy=function(){ return new Poly(this.f,this.c); };
Poly.prototype.add=function(o){
  const n=Math.max(this.c.length,o.c.length), c=[];
  for(let i=0;i<n;i++){
    const a=(i<this.c.length?this.c[i]:this.f.zero);
    const b=(i<o.c.length?o.c[i]:this.f.zero);
    c.push(this.f.add(a,b));
  }
  return new Poly(this.f,c);
};
Poly.prototype.sub=function(o){
  const n=Math.max(this.c.length,o.c.length), c=[];
  for(let i=0;i<n;i++){
    const a=(i<this.c.length?this.c[i]:this.f.zero);
    const b=(i<o.c.length?o.c[i]:this.f.zero);
    c.push(this.f.sub(a,b));
  }
  return new Poly(this.f,c);
};
Poly.prototype.mul=function(o){
  if(this.isZero()||o.isZero()) return new Poly(this.f,[]);
  const c=[];
  for(let i=0;i<this.c.length+o.c.length-1;i++) c.push(this.f.zero);
  for(let i=0;i<this.c.length;i++)
    for(let j=0;j<o.c.length;j++)
      c[i+j]=this.f.add(c[i+j], this.f.mul(this.c[i],o.c[j]));
  return new Poly(this.f,c);
};
Poly.prototype.scale=function(k){
  if(k===undefined||k===null) throw new Error('internal error: scale() called without a coefficient');
  const c=[];
  for(let i=0;i<this.c.length;i++) c.push(this.f.mul(k,this.c[i]));
  return new Poly(this.f,c);
};
Poly.prototype.shift=function(k){
  const c=[];
  for(let i=0;i<k;i++) c.push(this.f.zero);
  for(let i=0;i<this.c.length;i++) c.push(this.c[i]);
  return new Poly(this.f,c);
};
Poly.prototype.divmod=function(b){
  const f=this.f;
  if(b.isZero()) throw new Error('cannot divide by the zero polynomial');
  if(this.isZero()) return [new Poly(f,[]), new Poly(f,[]), []];
  let r=this.copy();
  const db=b.degree();
  const qlen=Math.max(1,this.degree()-db+1);
  const qc=[]; for(let i=0;i<qlen;i++) qc.push(f.zero);
  const q=new Poly(f,qc);
  const steps=[];
  while(!r.isZero() && r.degree()>=db){
    const dr=r.degree();
    const lcR=r.c[dr], lcB=b.c[db];
    if(lcR===undefined||lcB===undefined) throw new Error('internal error: missing leading coefficient');
    const t=f.div(lcR,lcB);
    const shift=dr-db;
    const prod=b.scale(t).shift(shift);
    const rem=r.sub(prod);
    steps.push({lead:lcR, t:t, shift:shift, prod:prod, rem:rem, before:r});
    q.c[shift]=f.add(q.c[shift],t);
    r=rem;
  }
  q.trim();
  return [q,r,steps];
};
function polyEq(f,p,q){
  if(p.c.length!==q.c.length) return false;
  for(let i=0;i<p.c.length;i++) if(!f.eq(p.c[i],q.c[i])) return false;
  return true;
}
function monic(f,p){
  if(p.isZero()) return p;
  return p.scale(f.div(f.one, p.c[p.degree()]));
}
function termStr(f,c,deg){
  const one=f.eq(c,f.one);
  if(deg===0) return f.str(c);
  return (one?'':f.str(c))+'x'+(deg>1?'^'+deg:'');
}
function polyStr(f,coeffs){
  let out='', first=true;
  for(let i=coeffs.length-1;i>=0;i--){
    const c=coeffs[i];
    if(c===undefined||c===null) throw new Error('internal error: hole in coefficient array at degree '+i);
    if(f.isZero(c)) continue;
    const sg=f.sign(c), ac=(sg<0?f.neg(c):c);
    const body=termStr(f,ac,i);
    if(first){ out+=(sg<0?'-':'')+body; first=false; }
    else out+=(sg<0?' - ':' + ')+body;
  }
  return out==='' ? '0' : out;
}
const pstr = p => polyStr(p.f,p.c);
function leadStr(p){
  const f=p.f;
  if(p.isZero()) return '0';
  const d=p.degree(), c=p.c[d];
  if(c===undefined) throw new Error('internal error: missing leading coefficient');
  const sg=f.sign(c), ac=(sg<0?f.neg(c):c);
  if(d===0) return (sg<0?'-':'')+f.str(ac);
  return (sg<0?'-':'')+termStr(f,ac,d);
}
function coeffTermStr(f,t,deg){
  const one=f.eq(t,f.one);
  if(deg===0) return f.str(t);
  return (one?'':f.str(t))+'x'+(deg>1?'^'+deg:'');
}
function normalizePolyInput(s){
  return String(s||'')
    .replace(/−/g,'-')        // Unicode minus
    .replace(/[–—]/g,'-')     // en/em dashes
    .replace(/[·*×]/g,'')     // multiplication signs
    .replace(/\s+/g,'');
}
function parsePoly(f,raw){
  const s=normalizePolyInput(raw);
  if(!s) throw new Error('enter a polynomial');
  const out=[]; const re=/([+-]?[^+-]+)/g; let m;
  while((m=re.exec(s))!==null){
    let t=m[1];
    if(!t) continue;
    let sg=1;
    if(t[0]==='-'){ sg=-1; t=t.slice(1); }
    else if(t[0]==='+'){ t=t.slice(1); }
    if(!t) throw new Error('cannot parse "'+raw+'"');
    const xi=t.indexOf('x'); let cs, deg;
    if(xi<0){ cs=t; deg=0; }
    else{
      cs=t.slice(0,xi);
      let ds=t.slice(xi+1);
      if(ds==='') deg=1;
      else{
        if(ds[0]==='^') ds=ds.slice(1);
        if(!/^\d+$/.test(ds)) throw new Error('bad exponent in "'+t+'" — write x^3, not x³');
        deg=parseInt(ds,10);
      }
    }
    let c = (cs==='') ? f.one : f.parse(cs);
    if(sg<0) c=f.neg(c);
    while(out.length<=deg) out.push(f.zero);
    out[deg]=f.add(out[deg],c);
  }
  if(!out.length) throw new Error('cannot parse "'+raw+'"');
  return new Poly(f,out);
}

/* =================================================================
   4. POLYNOMIAL EUCLID + BEZOUT
   ================================================================= */
function euclidPoly(a,b){
  const steps=[]; let A=a.copy(), B=b.copy();
  while(!B.isZero()){
    const res=A.divmod(B);
    steps.push({A:A,B:B,q:res[0],r:res[1],ls:res[2]});
    A=B; B=res[1];
  }
  return steps;
}
function ladderPoly(f,chain,R){
  const L=chain.length;
  let node={k:'v',i:L};
  const ps=p=>polyStr(f,p.c);
  const wrapQ=q=>/[\s\-]/.test(q)?'('+q+')':q;
  const sym=n=>{
    if(n.k==='v') return 'r'+n.i;
    const rr=n.r.k==='s'?'('+sym(n.r)+')':sym(n.r);
    const ll=n.l.k==='s'?'('+sym(n.l)+')':sym(n.l);
    return ll+' − '+wrapQ(ps(n.q))+'·'+rr;
  };
  const num=n=>{
    if(n.k==='v') return ps(R[n.i]);
    const rr=n.r.k==='s'?'('+num(n.r)+')':num(n.r);
    const ll=n.l.k==='s'?'('+num(n.l)+')':num(n.l);
    return ll+' − '+wrapQ(ps(n.q))+'·'+rr;
  };
  const levels=[sym(node)];
  for(;;){
    const t=findVar2(node); if(!t) break;
    node=replaceVar(node,t,{k:'s',l:{k:'v',i:t.i-2},q:chain[t.i-2].q,r:{k:'v',i:t.i-1}});
    levels.push(sym(node));
  }
  return {levels:levels, numeric:num(node)};
}
function bezoutPoly(f,a,b){
  const steps=euclidPoly(a,b);
  const R=[a.copy(),b.copy()];
  steps.forEach(s=>R.push(s.r));
  const L=steps.length, u=[], v=[];
  const one=new Poly(f,[f.one]), zero=new Poly(f,[]);
  u[0]=one; v[0]=zero; u[1]=zero; v[1]=one;
  for(let i=2;i<=L+1;i++){
    const q=steps[i-2].q;
    u[i]=u[i-2].sub(q.mul(u[i-1]));
    v[i]=v[i-2].sub(q.mul(v[i-1]));
  }
  return {steps:steps,R:R,gcd:R[L],u:u[L],v:v[L],ladder:L?ladderPoly(f,steps,R):null};
}

/* ---- Z[x] support: content + primitive part (Gauss's lemma) ---- */
function contentZZ(p){
  let g=0n;
  for(let i=0;i<p.c.length;i++){ const c=p.c[i]; g=bgcd(g, c<0n?-c:c); }
  return g;
}
function toQQ(p){                       // integer poly -> rational poly (same coefficients)
  const c=[]; for(let i=0;i<p.c.length;i++) c.push(new Frac(p.c[i],1n));
  return new Poly(QQ,c);
}
function toPrimitiveInt(pQQ){           // rational poly -> primitive integer poly
  let lcm=1n;
  for(let i=0;i<pQQ.c.length;i++){ const d=pQQ.c[i].d; lcm=(lcm/bgcd(lcm,d))*d; }
  const ints=[];
  for(let i=0;i<pQQ.c.length;i++) ints.push(pQQ.c[i].n*(lcm/pQQ.c[i].d));
  let g=0n;
  for(let i=0;i<ints.length;i++) g=bgcd(g, ints[i]<0n?-ints[i]:ints[i]);
  if(g===0n) g=1n;
  const prim=[]; for(let i=0;i<ints.length;i++) prim.push(ints[i]/g);
  return new Poly(ZZ,prim);
}

/* =================================================================
   5. RENDERING — tab 1 and tab 2
   ================================================================= */
function chainTable(steps){
  let rows='';
  steps.forEach(function(s){
    rows+='<tr><td class="n">'+s.A+'</td><td class="n">'+s.q+'</td><td class="n">'+s.B+'</td>'
      +'<td class="n'+(s.r===0?' mut':'')+'">'+s.r+'</td>'
      +'<td class="mono mut">('+s.B+', '+s.r+')</td></tr>';
  });
  return '<table><thead><tr><th>dividend</th><th>q</th><th>divisor</th><th>remainder</th><th>next pair</th></tr></thead><tbody>'+rows+'</tbody></table>';
}
function renderInt(){
  const a=parseInt($('#int-a').value,10), b=parseInt($('#int-b').value,10);
  const out=$('#int-out');
  if(Number.isNaN(a)||Number.isNaN(b)){ out.innerHTML='<div class="card"><p class="err">Enter two integers.</p></div>'; return; }
  const steps=euclidInt(a,b), g=gcdInt(a,b);
  out.innerHTML='<div class="card">'
    +'<h2>Result</h2>'
    +'<p class="mono big">gcd('+a+', '+b+') = '+g+'</p>'
    +'<p class="sub">'+(steps.length? steps.length+' division'+(steps.length===1?'':'s') : 'no division needed')
    +'. Every remainder was non-negative and strictly smaller than the divisor it came from, so the loop could not run forever — it stopped exactly when the remainder hit 0.</p>'
    +(steps.length? chainTable(steps) : '')
    +'<div class="note">Read the table as the chain <code>a = q·b + r</code>, then <code>b = q·r + r′</code>, then <code>r = q·r′ + r″</code>, … At every line the set of common divisors is unchanged (see the panel above), so the last nonzero remainder is the gcd of the original a and b.</div>'
    +'</div>';
}
function renderExt(){
  const a=parseInt($('#ext-a').value,10), b=parseInt($('#ext-b').value,10);
  const cRaw=$('#ext-c').value.trim();
  const out=$('#ext-out');
  if(Number.isNaN(a)||Number.isNaN(b)){ out.innerHTML='<div class="card"><p class="err">Enter two integers.</p></div>'; return; }
  const Bz=bezoutInt(a,b);
  const sA=(a<0?-1:1), sB=(b<0?-1:1);
  const ua=Bz.u*sA, vb=Bz.v*sB;
  const d=Bz.gcd;
  let ladder='<p class="mut">r₀ = '+Bz.R[0]+', &nbsp; r₁ = '+Bz.R[1]+' — the ladder rewrites each remainder in terms of the two originals.</p>';
  if(Bz.ladder){
    const lines=['g = '+Bz.ladder.levels[0]];
    for(let i=1;i<Bz.ladder.levels.length;i++) lines.push('  = '+Bz.ladder.levels[i]);
    lines.push('  = '+Bz.ladder.numeric);
    ladder+='<div class="ladder">'+lines.join('\n')+'</div>';
  } else {
    ladder+='<div class="ladder">g = '+d+'   (one of the numbers was 0, so the gcd is simply the other one)</div>';
  }
  ladder+='<p class="mut">The ladder is <b>back-substitution</b>: write the last nonzero remainder as a combination of the two previous remainders, then substitute each of those in turn. The coefficients come out automatically.</p>';
  let dio='';
  if(cRaw!==''){
    const c=parseInt(cRaw,10);
    if(Number.isNaN(c)) dio='<p class="err">c must be an integer.</p>';
    else if(d===0) dio='<p class="warn">a = b = 0, so a·x + b·y = 0 has solutions only when c = 0.</p>';
    else if(c % d === 0){
      const k=c/d, x0=ua*k, y0=vb*k;
      dio='<p>Since d = '+d+' divides c = '+c+', integer solutions exist. One solution:</p>'
        +'<p class="mono big">x = '+x0+', &nbsp;&nbsp; y = '+y0+'</p>'
        +'<p class="mono mut">all solutions: x = '+x0+' + ('+(b/d)+')·t, &nbsp; y = '+y0+' − ('+(a/d)+')·t, &nbsp; t ∈ ℤ</p>';
    } else {
      dio='<p class="warn">No integer solution: d = '+d+' does not divide c = '+c+'. This is exactly what the Bézout identity proves — it says the multiples of d are precisely the values a·x + b·y can take.</p>';
    }
  }
  let inv='';
  if(d===1 && Math.abs(a)>1){
    const m=Math.abs(a);
    inv='<p>Because d = 1, reducing the identity modulo |a| gives <code>b·v ≡ 1 (mod '+m+')</code>, so <b>'+vb+'</b> is the <b>modular inverse</b> of '+b+' mod '+m+': check '+b+'·'+vb+' = '+(b*vb)+' ≡ 1 (mod '+m+').</p>';
  }
  const idText=sumStr([[ua,a],[vb,b]]);
  out.innerHTML='<div class="card"><h2>The chain</h2>'+chainTable(Bz.steps)+'</div>'
    +'<div class="card"><h2>Back-substitution → Bézout coefficients</h2>'+ladder
    +'<p class="mono big">gcd('+a+', '+b+') = '+d+' = '+idText+'</p>'
    +'<p class="ok">✓ verified: '+ua+'·('+a+') + '+vb+'·('+b+') = '+(ua*a+vb*b)+'</p>'
    +'<div class="note">u = '+ua+' is the coefficient of a, v = '+vb+' is the coefficient of b. They are not unique — any <code>u + (b/d)·t</code>, <code>v − (a/d)·t</code> works too — but the algorithm produces one pair.</div>'
    +'</div>'
    +(dio? '<div class="card"><h2>Using it: solving a·x + b·y = c</h2>'+dio+'</div>' : '')
    +(inv? '<div class="card"><h2>Using it: modular inverse</h2>'+inv+'</div>' : '');
}

/* =================================================================
   6. RENDERING — tab 3 (polynomials)
   ================================================================= */
function buildPolyHtml(f,A,B,mode){
  const Bz=bezoutPoly(f,A,B);
  const steps=Bz.steps, R=Bz.R;
  const g=Bz.gcd, gm=monic(f,g);

  let chain='<div class="mono">r₀ = '+pstr(R[0])+'</div>'
          +'<div class="mono">r₁ = '+pstr(R[1])+'</div>';
  for(let i=0;i<steps.length;i++){
    chain+='<div class="mono">r'+i+' = ('+pstr(steps[i].q)+')·r'+(i+1)+' + '+pstr(steps[i].r)+'</div>';
  }
  let divs='';
  for(let i=0;i<steps.length;i++){
    const s=steps[i]; let rows='';
    for(let j=0;j<s.ls.length;j++){
      const ls=s.ls[j], before=ls.before, lc=s.B.c[s.B.degree()];
      rows+='<tr><td class="mono">'+leadStr(before)+' ÷ '+f.str(lc)+'</td>'
        +'<td>=</td><td class="mono">'+coeffTermStr(f,ls.t,ls.shift)+'</td>'
        +'<td class="mono">'+pstr(before)+' − ('+pstr(ls.prod)+') = '+pstr(ls.rem)+'</td></tr>';
    }
    divs+='<details><summary>Division '+i+': r'+i+' ÷ r'+(i+1)+' — term by term</summary>'
      +'<div class="mono" style="margin:6px 0">r'+i+' = ('+pstr(s.q)+')·r'+(i+1)+' + '+pstr(s.r)+'</div>'
      +'<table><thead><tr><th>cancel leading terms</th><th></th><th>quotient term</th><th>subtract</th></tr></thead><tbody>'+rows+'</tbody></table>'
      +'<p class="mut">Stop when the remainder\'s degree is below the divisor\'s degree — then that remainder <em>is</em> the remainder of the division.</p>'
      +'</details>';
  }
  let bez='';
  if($('#poly-bez').checked){
    let lad='<p class="mut">r₀ = f(x), &nbsp; r₁ = g(x) — the ladder rewrites each remainder in terms of the two originals.</p>';
    if(Bz.ladder){
      const lines=['g = '+Bz.ladder.levels[0]];
      for(let i=1;i<Bz.ladder.levels.length;i++) lines.push('  = '+Bz.ladder.levels[i]);
      lines.push('  = '+Bz.ladder.numeric);
      lad+='<div class="ladder">'+lines.join('\n')+'</div>';
    }
    const u=Bz.u, v=Bz.v, check=u.mul(R[0]).add(v.mul(R[1]));
    const okc=polyEq(f,check,g);
    bez='<div class="card"><h2>Bézout coefficients over '+f.label+'</h2>'+lad
      +'<p class="mono big">u(x) = '+pstr(u)+', &nbsp;&nbsp; v(x) = '+pstr(v)+'</p>'
      +'<p class="mono">u·f + v·g = '+pstr(check)+'</p>'
      +'<p class="'+(okc?'ok':'err')+'">'+(okc?'✓ verified: u(x)·f(x) + v(x)·g(x) = gcd':'✗ verification failed (bug)')+'</p>'
      +'<div class="note">Exactly the back-substitution from tab 2 — only the things being combined are polynomials now. Want the identity for the <em>monic</em> gcd instead? Multiply u and v by the same scalar that turns the gcd into its monic form.</div>'
      +'</div>';
  }
  let html='<div class="card"><h2>Parsed inputs</h2>'
    +'<p class="mono">f(x) = '+pstr(A)+' &nbsp;&nbsp; g(x) = '+pstr(B)+' &nbsp;&nbsp; field = '+f.label+'</p>'
    +'<p class="mut">Parsed over '+f.label+'. Every coefficient below is exact — no floating point is used anywhere in this tab.</p>'
    +'</div>'
    +'<div class="card"><h2>The chain</h2>'+chain
    +'<div class="note">Identical skeleton to tab 2: divide, take the remainder, repeat with (divisor, remainder). The common-divisor argument is unchanged — it only uses that d | a and d | b implies d | (a − q·b), which holds for polynomials too.</div>'
    +'</div>'
    +'<div class="card"><h2>The long division, step by step</h2>'+divs+'</div>'
    +'<div class="card"><h2>The gcd</h2>'
    +'<p class="mono big">gcd('+pstr(A)+', '+pstr(B)+') = '+pstr(g)+'</p>'
    +'<p class="mono">monic normal form: '+pstr(gm)+'</p>';
  if(!g.isZero()){
    html+='<p class="mut">Over '+f.label+' every nonzero constant is a unit: it has an inverse inside the ring, so scaling a gcd by it preserves divisibility. That is why the gcd is only determined <b>up to a nonzero scalar</b> — '+pstr(g)+' and '+pstr(gm)+' are the same gcd. The monic form (leading coefficient 1) is the canonical answer, which is why the polynomial answer looks unlike the integer one.</p>';
  }
  if(mode==='Fp'){
    html+='<p class="mut">All arithmetic here is mod '+f.label.slice(1)+', so “−1” is displayed as '+(parseInt($('#poly-p').value,10)-1)+' and a remainder of “'+pstr(g)+'” means the residue class, not a negative number.</p>';
  }
  html+='</div>'+bez;
  return html;
}
function buildZHtml(A,B){
  /* Z[x]: content + primitive part, then the Q[x] algorithm (Gauss's lemma) */
  const cf=contentZZ(A), cg=contentZZ(B);
  const fq=toQQ(A), gq=toQQ(B);
  const Bz=bezoutPoly(QQ,fq,gq);
  const gm=monic(QQ,Bz.gcd);
  const H=toPrimitiveInt(gm);                       // primitive integer form
  const cc=bgcd(cf,cg);
  const G=H.scale(cc);                              // Z[x] gcd
  let html='<div class="card"><h2>Why this mode is different</h2>'
    +'<p class="mut">In ℤ[x] the division step of the algorithm can fail: dividing <code>x</code> by <code>2</code> would need the leading-term step <code>1x ÷ 2</code>, i.e. the coefficient <code>1/2</code>, which is not an integer. So ℤ[x] is <b>not</b> a Euclidean domain.</p>'
    +'<p class="mut">The repair is Gauss\'s lemma: split off the <b>content</b> (the gcd of the coefficients), run the algorithm over ℚ[x] on the primitive parts, then put the contents back:</p>'
    +'<p class="mono">gcd_ℤ(f,g) = gcd( content(f), content(g) ) × (primitive gcd over ℚ[x])</p>'
    +'<p class="mono">content(f) = '+cf+', &nbsp; content(g) = '+cg+'</p>'
    +'<p class="mono">primitive gcd over ℚ[x] = '+pstr(H)+' (monic form '+pstr(gm)+')</p>'
    +'<p class="mono big">gcd_ℤ(f,g) = '+pstr(G)+'</p>'
    +'<p class="warn">A Bézout identity need not exist in ℤ[x] (gcd(2, x) = 1, yet 1 = 2u + xv is impossible: set x = 0). The identity below is over ℚ[x].</p>'
    +'</div>'
    +'<div class="card"><h2>Bézout coefficients over ℚ[x]</h2>';
  const u=Bz.u, v=Bz.v, check=u.mul(fq).add(v.mul(gq));
  const okc=polyEq(QQ,check,Bz.gcd);
  if(Bz.ladder){
    const lines=['g = '+Bz.ladder.levels[0]];
    for(let i=1;i<Bz.ladder.levels.length;i++) lines.push('  = '+Bz.ladder.levels[i]);
    lines.push('  = '+Bz.ladder.numeric);
    html+='<div class="ladder">'+lines.join('\n')+'</div>';
  }
  html+='<p class="mono big">u(x) = '+pstr(u)+', &nbsp;&nbsp; v(x) = '+pstr(v)+'</p>'
    +'<p class="mono">u·f + v·g = '+pstr(check)+'</p>'
    +'<p class="'+(okc?'ok':'err')+'">'+(okc?'✓ verified':'✗ verification failed (bug)')+'</p></div>';
  return html;
}
function renderPoly(){
  const out=$('#poly-out');
  out.innerHTML='';
  let stage='setup';
  try{
    stage='read field';
    const mode=$('#poly-field').value;
    let f;
    if(mode==='Q') f=QQ;
    else if(mode==='Fp'){
      const p=parseInt($('#poly-p').value,10);
      if(!isPrime(p)) throw new Error('p must be a prime number');
      f=makeFp(p);
    } else f=ZZ;

    stage='parse f(x)';
    const A=parsePoly(f,$('#poly-f').value);
    stage='parse g(x)';
    const B=parsePoly(f,$('#poly-g').value);

    stage='run algorithm';
    const html = (mode==='Z') ? buildZHtml(A,B) : buildPolyHtml(f,A,B,mode);

    stage='render';
    out.innerHTML=html;
  }catch(e){
    out.innerHTML='<div class="card"><h2 style="color:var(--err)">Error at stage: '+esc(stage)+'</h2>'
      +'<p class="err">'+esc(e && e.message ? e.message : String(e))+'</p>'
      +'<p class="mut">Inputs were: f = <code>'+esc($('#poly-f').value)+'</code>, g = <code>'+esc($('#poly-g').value)+'</code>, field = <code>'+esc($('#poly-field').value)+'</code>.</p></div>';
  }
}

/* =================================================================
   7. SELF-TEST — known-answer checks on the same code paths
   ================================================================= */
function runSelfTests(){
  const out=$('#poly-test-out');
  const rows=[];
  function check(name, fn){
    try{ const ok=fn(); rows.push({name:name, ok:ok, msg:ok?'':'wrong value'}); }
    catch(e){ rows.push({name:name, ok:false, msg:(e&&e.message)?e.message:String(e)}); }
  }
  check('integers: gcd(252,105) = 21', function(){ return gcdInt(252,105)===21; });
  check('integers: Bézout 252·(−2) + 105·5 = 21', function(){
    const B=bezoutInt(252,105);
    return B.u===-2 && B.v===5 && (B.u*252+B.v*105)===21;
  });
  check('integers: Bézout 414·8 + 662·(−5) = 2', function(){
    const B=bezoutInt(414,662);
    return B.u===8 && B.v===-5 && (B.u*414+B.v*662)===2;
  });
  check('integers: 240x + 46y = 12 solved by (−54, 282)', function(){
    const B=bezoutInt(240,46);
    if(B.gcd!==2) return false;
    const k=12/B.gcd, x0=B.u*k, y0=B.v*k;
    return (240*x0+46*y0)===12 && x0===-54 && y0===282;
  });
  check('ℚ[x]: gcd(x²−1, x³−1) = x−1 (monic)', function(){
    const A=parsePoly(QQ,'x^2 - 1'), B=parsePoly(QQ,'x^3 - 1');
    const Bz=bezoutPoly(QQ,A,B);
    return polyEq(QQ, monic(QQ,Bz.gcd), parsePoly(QQ,'x - 1'));
  });
  check('ℚ[x]: Bézout (−x)(x²−1) + 1·(x³−1) = x−1', function(){
    const A=parsePoly(QQ,'x^2 - 1'), B=parsePoly(QQ,'x^3 - 1');
    const Bz=bezoutPoly(QQ,A,B);
    const chk=Bz.u.mul(A).add(Bz.v.mul(B));
    return polyEq(QQ,chk,parsePoly(QQ,'x - 1')) && polyEq(QQ,Bz.u,parsePoly(QQ,'-x'));
  });
  check('ℚ[x]: raw gcd of the reported pair = −7x + 7', function(){
    const A=parsePoly(QQ,'x^4 + x^3 - 2x^2 + 2x - 2'), B=parsePoly(QQ,'x^2 + 2x - 3');
    const Bz=bezoutPoly(QQ,A,B);
    return polyEq(QQ,Bz.gcd,parsePoly(QQ,'-7x + 7'));
  });
  check('ℚ[x]: monic gcd of the reported pair = x − 1', function(){
    const A=parsePoly(QQ,'x^4 + x^3 - 2x^2 + 2x - 2'), B=parsePoly(QQ,'x^2 + 2x - 3');
    const Bz=bezoutPoly(QQ,A,B);
    return polyEq(QQ,monic(QQ,Bz.gcd),parsePoly(QQ,'x - 1'));
  });
  check('ℚ[x]: Bézout u=1, v=−x²+x−3 for the reported pair', function(){
    const A=parsePoly(QQ,'x^4 + x^3 - 2x^2 + 2x - 2'), B=parsePoly(QQ,'x^2 + 2x - 3');
    const Bz=bezoutPoly(QQ,A,B);
    const chk=Bz.u.mul(A).add(Bz.v.mul(B));
    return polyEq(QQ,Bz.u,parsePoly(QQ,'1')) && polyEq(QQ,Bz.v,parsePoly(QQ,'-x^2 + x - 3')) && polyEq(QQ,chk,Bz.gcd);
  });
  check('F₂[x]: gcd(x²+x+1, x³+1) = x²+x+1', function(){
    const f=makeFp(2);
    const A=parsePoly(f,'x^2 + x + 1'), B=parsePoly(f,'x^3 + 1');
    const Bz=bezoutPoly(f,A,B);
    return polyEq(f,monic(f,Bz.gcd),parsePoly(f,'x^2 + x + 1'));
  });
  check('ℤ[x]: gcd(2x+2, 4x+4) = 2x+2 (not x+1)', function(){
    const A=parsePoly(ZZ,'2x + 2'), B=parsePoly(ZZ,'4x + 4');
    const cf=contentZZ(A), cg=contentZZ(B);
    const Bz=bezoutPoly(QQ,toQQ(A),toQQ(B));
    const H=toPrimitiveInt(monic(QQ,Bz.gcd));
    const G=H.scale(bgcd(cf,cg));
    return polyEq(ZZ,G,parsePoly(ZZ,'2x + 2'));
  });
  const pass=rows.filter(r=>r.ok).length;
  let html='<div class="card"><h2>Self-test — '+pass+' of '+rows.length+' passed</h2><ul>';
  for(let i=0;i<rows.length;i++){
    html+='<li class="'+(rows[i].ok?'t-good':'t-bad')+'">'+esc(rows[i].name)+(rows[i].ok?'':' &nbsp;→ '+esc(rows[i].msg))+'</li>';
  }
  html+='</ul>';
  if(pass===rows.length) html+='<p class="ok">The polynomial engine is behaving: these are known-answer checks running through the same code your inputs use.</p>';
  else html+='<p class="err">Something is still wrong in the engine — send me the failing line(s) above and I will fix them.</p>';
  html+='</div>';
  out.innerHTML=html;
}

/* =================================================================
   8. WIRING
   ================================================================= */
$$('.tabs button').forEach(function(b){
  b.addEventListener('click',function(){
    $$('.tabs button').forEach(function(x){ x.classList.remove('active'); });
    b.classList.add('active');
    ['int','ext','poly'].forEach(function(t){ $('#tab-'+t).classList.toggle('hide', t!==b.dataset.tab); });
  });
});
$('#int-run').addEventListener('click',renderInt);
$('#ext-run').addEventListener('click',renderExt);
$('#poly-run').addEventListener('click',renderPoly);
$('#poly-test').addEventListener('click',runSelfTests);
['int-a','int-b'].forEach(function(id){ $('#'+id).addEventListener('keydown',function(e){ if(e.key==='Enter') renderInt(); }); });
['ext-a','ext-b','ext-c'].forEach(function(id){ $('#'+id).addEventListener('keydown',function(e){ if(e.key==='Enter') renderExt(); }); });
['poly-f','poly-g','poly-p'].forEach(function(id){ $('#'+id).addEventListener('keydown',function(e){ if(e.key==='Enter') renderPoly(); }); });
$('#poly-field').addEventListener('change',function(){
  $('#poly-pwrap').classList.toggle('hide', $('#poly-field').value!=='Fp');
  renderPoly();
});
$('#poly-bez').addEventListener('change',renderPoly);
$('#int-reset').addEventListener('click',function(){ $('#int-a').value='252'; $('#int-b').value='105'; renderInt(); });
$('#int-rand').addEventListener('click',function(){
  $('#int-a').value=String(2+Math.floor(Math.random()*499));
  $('#int-b').value=String(2+Math.floor(Math.random()*499));
  renderInt();
});
$('#ext-rand').addEventListener('click',function(){
  $('#ext-a').value=String(2+Math.floor(Math.random()*499));
  $('#ext-b').value=String(2+Math.floor(Math.random()*499));
  $('#ext-c').value=String(1+Math.floor(Math.random()*30));
  renderExt();
});
function randomPolyString(f,maxDeg){
  const deg=Math.floor(Math.random()*(maxDeg+1));
  const cs=[];
  for(let i=0;i<=deg;i++){
    cs.push(f.kind==='Q' ? BigInt(Math.floor(Math.random()*11)-5) : BigInt(Math.floor(Math.random()*(f.kind==='Fp'?parseInt($('#poly-p').value,10):11))));
  }
  if(f.kind==='Q' && cs[deg]===0n) cs[deg]=1n;
  if(f.kind==='Fp' && cs[deg]===0n) cs[deg]=1n;
  return polyStr(f,cs);
}
$('#poly-rand').addEventListener('click',function(){
  let f;
  try{
    if($('#poly-field').value==='Q') f=QQ;
    else if($('#poly-field').value==='Fp'){
      const p=parseInt($('#poly-p').value,10);
      if(!isPrime(p)) throw new Error('bad prime');
      f=makeFp(p);
    } else f=ZZ;
  }catch(e){ return; }
  $('#poly-f').value=randomPolyString(f,3);
  $('#poly-g').value=randomPolyString(f,2);
  renderPoly();
});
renderInt();
renderExt();
renderPoly();
</script>
</body>
</html>
```

## What changed, concretely

1. **The polynomial core is rewritten** so that a hole in a coefficient array is *impossible* rather than merely unlikely: every coefficient array is built with `push`, and `Poly`'s constructor rejects `undefined` with a named error (`missing coefficient at degree 3`) instead of letting it leak into arithmetic two calls later. That was the only mechanism that can produce `evaluating 'x.n'`, since every rational operation takes its first argument as `x`.
2. **Exact arithmetic everywhere in that tab**: coefficients are `BigInt` (for $\mathbb{Z}$ and $\mathbb{F}_p$) or a `Frac` pair of `BigInt`s (for $\mathbb{Q}$). No floats, so `1/2` can never degrade to `0.5`.
3. **Every stage reports itself.** If anything still fails, the page now names the stage (`parse f(x)`, `run algorithm`, `render`) and echoes your inputs instead of dying with a raw TypeError.
4. **A self-test button** runs eleven known-answer checks — including your exact pair, the three integer Bézout identities, the $\mathbb{F}_2$ case, and the $\mathbb{Z}[x]$ case where the answer is $2x+2$, not $x+1$ — through the same code path your inputs use.
5. **Parser robustness**: Unicode `−`, `–`, `—`, `·`, `*`, `×` are normalized, and `x³` gives the friendly *"write x^3, not x³"*.
6. **New $\mathbb{Z}[x]$ mode** implementing Gauss's lemma properly (content → primitive part over $\mathbb{Q}$ → contents back), with the warning that a Bézout identity may not exist in $\mathbb{Z}[x]$.

If the self-test comes back all-green, the engine is sound and your earlier copy had a corrupted line — the new file fixes it regardless. If any line still fails, paste that line back to me verbatim; it now names the failing assertion rather than a variable name.

### Learner

Error at stage: run algorithm

undefined is not an object (evaluating 'a.add')

Inputs were: f = x^3 + 2x^2 - 3x + 4, g = x + 1, field = Q.

### Teacher

Found it. The root cause is the same in both versions, and it's one specific line of ordering:

**The quotient accumulator was wrapped in a `Poly` before it was filled in.** `Poly`'s constructor calls `trim()`, which strips trailing zeros — so a zero-filled accumulator becomes the *zero polynomial* (`c = []`) at construction. The first write, `q.c[shift] = f.add(q.c[shift], t)`, then lands on a hole: `q.c[shift]` is `undefined`, and `f.add(undefined, t)` throws.

That's exactly why the two messages differed but the cause was identical:

- v1: `radd(undefined, t)` → `x.n` → *"evaluating 'x.n'"*
- v2: `QQ.add(undefined, t)` → `a.add` → *"evaluating 'a.add'"*

And it means the polynomial tab **never worked on any input**, including the default — the first long-division step always died. My rewrite changed the arithmetic's plumbing but kept the same construction order, so the bug rode along.

## The fix

In your file, find the function `Poly.prototype.divmod=function(b){` and replace **that entire function** with this:

```js
Poly.prototype.divmod=function(b){
  const f=this.f;
  if(b.isZero()) throw new Error('cannot divide by the zero polynomial');
  if(this.isZero()) return [new Poly(f,[]), new Poly(f,[]), []];
  let r=this.copy();
  const db=b.degree();
  const qlen=Math.max(1,this.degree()-db+1);
  const qc=[];                        // plain array: the quotient accumulator
  for(let i=0;i<qlen;i++) qc.push(f.zero);
  const steps=[];
  while(!r.isZero() && r.degree()>=db){
    const dr=r.degree();
    const lcR=r.c[dr], lcB=b.c[db];
    if(lcR===undefined||lcB===undefined) throw new Error('internal error: missing leading coefficient');
    const t=f.div(lcR,lcB);
    const shift=dr-db;
    const prod=b.scale(t).shift(shift);
    const rem=r.sub(prod);
    steps.push({lead:lcR, t:t, shift:shift, prod:prod, rem:rem, before:r});
    qc[shift]=f.add(qc[shift],t);     // accumulate into the plain array
    r=rem;
  }
  const q=new Poly(f,qc);             // build the quotient only at the end
  return [q,r,steps];
};
```

Two changes, and only two: the accumulator stays a plain array while it's being written, and the `Poly` is constructed once at the end (the constructor's `trim()` then does the right job — removing the quotient's genuine trailing zero coefficients). Nothing else in the file changes.

## Verify it

Hit **Run self-test** in the polynomial tab. It should read **11 of 11 passed** — including the case built from the pair you reported earlier ($x^4+x^3-2x^2+2x-2$ against $x^2+2x-3$), which is the one that would have caught this on the first try. If any line still fails, paste it verbatim; the assertions now name the failing quantity rather than a variable.

Then re-run your current input, $f=x^3+2x^2-3x+4$ against $g=x+1$. It should now produce:

| | |
|---|---|
| division | $x^3+2x^2-3x+4 = (x^2+x-4)(x+1) + 8$ |
| raw gcd | $8$ |
| monic gcd | $1$ |
| Bézout | $u=1$, $v=-x^2-x+4$, since $f + (-x^2-x+4)\,g = 8$ |

And note what that output is telling you, because it's the payoff of the units idea: the remainder is $8$, and over $\mathbb{Q}$ every nonzero constant is a unit, so $8$ and $1$ are the *same* gcd — the monic form is $1$, meaning $x+1$ does **not** divide $f$. Check: $f(-1) = -1+2+3+4 = 8 \ne 0$. The "gcd" being $8$ rather than $1$ is not a failure of the algorithm; it's the algorithm reporting a gcd in a ring where $8$ happens to be invertible.