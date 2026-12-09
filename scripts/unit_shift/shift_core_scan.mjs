// R1: exact-Q sharing graphs, local-character kernels, and auxiliary square sieve.
// Node.js >= 20. No dependencies. All arithmetic (except BigInt controls) is exact.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
const N = 1800, LO = 12, W = 1536;
const sieve = new Uint8Array(2*N+W+1).fill(1); sieve[0]=sieve[1]=0;
for(let p=2;p*p<sieve.length;p++)if(sieve[p])for(let k=p*p;k<sieve.length;k+=p)sieve[k]=0;
const L = Array(N+1).fill(0);
for(let n=LO;n<=N;n++){let p=Math.floor(n/3)+1;while(!sieve[p])p++;L[n]=p-2;}
const B=L[N], cap=B*B;
assert(B>=Math.max(...L)); assert(cap*cap<Number.MAX_SAFE_INTEGER);
const prime = new Uint8Array(cap+1).fill(1);prime[0]=prime[1]=0;
for(let p=2;p*p<=cap;p++)if(prime[p])for(let k=p*p;k<=cap;k+=p)prime[k]=0;
const ps=[];for(let p=2;p<=cap;p++)if(prime[p])ps.push(p);
const lpf=new Int32Array(cap+1);for(const p of ps)for(let k=p;k<=cap;k+=p)lpf[k]=p;
const graphsA=Array.from({length:N+1},()=>[]), graphsB=Array.from({length:N+1},()=>[]);
// A: factor offset products, group pair candidates by largest prime.
const pairs=new Map();
for(let b=3;b<=B;b++)for(let a=2;a<b;a++){
 const p=lpf[a*b-1];if(p<=LO)continue;
 if(!pairs.has(p))pairs.set(p,[]);pairs.get(p).push([a,b]);
}
for(const [p,es] of pairs){
 const targets=new Map();for(const [a,b] of es){const d=(b-a)**2%p;if(!targets.has(d))targets.set(d,[]);targets.get(d).push([a,b]);}
 let f=4%p;for(let n=1;n<=Math.min(N,p-1);n++){
  f=f*n%p;if(n<LO)continue;for(const [a,b] of targets.get(f)||[])if(b<=L[n])graphsA[n].push([a,b,p]);
 }
}
// B: enumerate inverse pairs directly without factorization, check sum condition.
for(const p of ps){if(p<=LO)continue;
 const end=Math.min(B,p-1), inv=new Int32Array(end+1);inv[1]=1;
 const targets=new Map();for(let a=2;a<=end;a++){
  inv[a]=(p-(Math.floor(p/a)*inv[p%a])%p)%p;const b=inv[a];
  if(a<b&&b<=end){const s=(a+b)**2%p;if(!targets.has(s))targets.set(s,[]);targets.get(s).push([a,b]);}
 }
 if(!targets.size)continue;
 let f=1;for(let n=1;n<=Math.min(N,p-1);n++){
  f=f*n%p;if(n<LO)continue;for(const [a,b] of targets.get(4*(f+1)%p)||[])if(b<=L[n])graphsB[n].push([a,b,p]);
 }
}
const sort=(a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2];
function powmod(a,e,p){let x=1;for(a%=p;e;e=Math.floor(e/2)){if(e%2)x=x*a%p;a=a*a%p;}return x;}
function jacobi(a,n){let s=1;a%=n;while(a){while(a%2===0){a/=2;if(n%8===3||n%8===5)s=-s;}[a,n]=[n,a];if(a%4===3&&n%4===3)s=-s;a%=n;}return n===1?s:0;}
function sigma(p,n){let x=BigInt(p%4===3?1:0)|BigInt(p%8===3||p%8===5?2:0);let j=2n;
 for(const l of ps){if(l===2)continue;if(l>n)break;const z=powmod(p,(l-1)/2,l);assert(z===1||z===l-1);assert.equal(z===1?1:-1,jacobi(p,l));if(z!==1)x|=1n<<j;j++;}return x;}
function rank(cols){const basis=new Map();for(let x of cols)while(x){const h=x.toString(2).length;if(!basis.has(h)){basis.set(h,x);break;}x^=basis.get(h);}return basis.size;}
function peel(E,k){let es=E.slice();for(;;){const d=new Map();for(const [a,b] of es){d.set(a,(d.get(a)||0)+1);d.set(b,(d.get(b)||0)+1);}const next=es.filter(([a,b])=>d.get(a)>=k&&d.get(b)>=k);if(next.length===es.length)return next;es=next;}}
function coreB(E,k){const adj=new Map();for(let i=0;i<E.length;i++)for(const a of E[i].slice(0,2)){if(!adj.has(a))adj.set(a,new Set());adj.get(a).add(i);}const alive=new Set(E.map((_,i)=>i));let q=[...adj.keys()].filter(a=>adj.get(a).size<k);while(q.length){const a=q.pop();for(const i of [...adj.get(a)]){if(!alive.delete(i))continue;for(const b of E[i].slice(0,2)){adj.get(b).delete(i);if(adj.get(b).size<k)q.push(b);}}}return E.filter((_,i)=>alive.has(i));}
function kernel(E,n){const bits=BigInt(ps.filter(p=>p<=n).length+1);const labels=E.map(e=>sigma(e[2],n));assert(labels.every(x=>x!==0n));
 const cols=E.map(([a,b],i)=>(labels[i]<<(BigInt(a)*bits))|(labels[i]<<(BigInt(b)*bits)));return E.length-rank(cols);}
// B: independent local elimination of forced zero edges. For each vertex,
// enumerate every subset of its incident edges and test the integer product
// mod 8 and all odd primes via the Jacobi symbol. Repeat to a fixed point.
function localPrune(E,n){let es=E.slice();for(;;){const adj=new Map();for(let i=0;i<es.length;i++)for(const a of es[i].slice(0,2)){if(!adj.has(a))adj.set(a,[]);adj.get(a).push(i);}const kill=new Set();for(const ids of adj.values()){
 assert(ids.length<24);let support=0;for(let s=1;s<2**ids.length;s++){
  let d=1n;for(let j=0;j<ids.length;j++)if((s>>j)&1)d*=BigInt(es[ids[j]][2]);if(d%8n!==1n)continue;
  let ok=true;for(const l of ps){if(l===2)continue;if(l>n)break;if(jacobi(Number(d%BigInt(l)),l)!==1){ok=false;break;}}if(ok)support|=s;
 }for(let j=0;j<ids.length;j++)if(!((support>>j)&1))kill.add(ids[j]);
 }if(!kill.size)return es;es=es.filter((_,i)=>!kill.has(i));}}
// Synthetic cycle controls exercise nonzero and zero local-character kernels.
const signatures=new Map();let equal=[];for(const p of ps){if(p<=12||p>5000)continue;
 const z=sigma(p,12);if(z===0n)continue;if(!signatures.has(z))signatures.set(z,[]);
 signatures.get(z).push(p);if(signatures.get(z).length===3){equal=signatures.get(z);break;}}
assert.equal(equal.length,3);const synthetic=[[2,3,equal[0]],[2,4,equal[1]],[3,4,equal[2]]];
assert.equal(kernel(synthetic,12),1);assert.equal(localPrune(synthetic,12).length,3);
const other=ps.find(p=>p>12&&p<=5000&&sigma(p,12)!==0n&&sigma(p,12)!==sigma(equal[0],12));
const broken=[[2,3,equal[0]],[2,4,equal[1]],[3,4,other]];
assert.equal(kernel(broken,12),0);assert.equal(localPrune(broken,12).length,0);
// Exhaustive small-field identity checks, including double roots and zero.
let smallFields=0;for(const p of ps){if(p===2)continue;if(p>43)break;
 const sq=new Set(Array.from({length:p},(_,x)=>x*x%p));for(let a=1;a<p;a++){
  const values=new Set();for(let t=0;t<p;t++)values.add(4*t*(t+1)*(t+a)*(t+a+1)%p);
  for(let f=0;f<p;f++){let ok=false;for(let m=0;m<p;m++)if(m*m%p===(f+1)%p&&sq.has((a*a+2*a*m+1)%p)){ok=true;break;}
   assert.equal(ok,values.has(a*a*f%p));smallFields++;}
 }}
// A known square probe with Q>1 from R1.27, and the three Brown pairs at a=2.
for(const [n,m,a,z,Q] of [[4n,5n,2n,5n,1n],[5n,11n,2n,7n,1n],[7n,71n,2n,17n,1n],[13n,10119155201n,3n,246404n,16444027613n]]){
 let f=1n;for(let j=2n;j<=n;j++)f*=j;assert.equal(m*m-1n,Q*f);assert.equal(a*a+2n*a*m+1n,z*z);
 const t=(z-a-1n)/2n;assert.equal(2n*t,z-a-1n);assert.equal(4n*t*(t+1n)*(t+a)*(t+a+1n),a*a*Q*f);
}
const rows=[];let total=0, max=0,maxn=[], empty=0,coreNonempty=0,coreMax=0,core4Nonempty=0,kernelNonzero=0,pruneNonempty=0,maxDegree=0;
for(let n=LO;n<=N;n++){
 const a=graphsA[n].sort(sort),b=graphsB[n].sort(sort);assert.deepEqual(a,b);assert(2*L[n]<n);assert.equal(new Set(a.map(e=>e[2])).size,a.length);
 const c=peel(a,2),c4=peel(a,4);assert.deepEqual(c,coreB(a,2));assert.deepEqual(c4,coreB(a,4));const k=kernel(a,n),pr=localPrune(a,n);if(k)assert(pr.length>0);
 total+=a.length;if(!a.length)empty++;if(a.length>max){max=a.length;maxn=[n];}else if(a.length===max)maxn.push(n);
 if(c.length)coreNonempty++;coreMax=Math.max(coreMax,c.length);if(c4.length)core4Nonempty++;if(k)kernelNonzero++;if(pr.length)pruneNonempty++;
 const d=new Map();for(const [x,y] of a){d.set(x,(d.get(x)||0)+1);d.set(y,(d.get(y)||0)+1);}maxDegree=Math.max(maxDegree,...d.values());
 rows.push([n,L[n],a,c.length,c4.length,k,pr.length]);
}
// Auxiliary sieve: only consider primes where the original root equation
// has a solution. Method A: enumerate square roots of N by a residue lookup;
// use Euler criterion on both H values. B: explicitly evaluate quartic
// images for each recorded witness, and verify root-existence by Jacobi.
// For efficiency method B checks the witness list, not minimality.
const witnessRows=[];let offsets=0,certified=0,maxGap=0,remaining=[],usedPrimes=0,checkedWitnesses=0;
const pList=ps.filter(p=>p<=N+W);const tables=new Map();
for(const p of pList){if(p<LO)continue;const roots=new Int32Array(p).fill(-1);for(let x=0;x<p;x++)roots[x*x%p]=x;tables.set(p,roots);}
let factorial=1n;
for(let n=1;n<=N;n++){
 factorial*=BigInt(n);if(n<LO)continue;
 const aList=Array.from({length:L[n]-1},(_,i)=>i+2);offsets+=aList.length;
 const unresolved=new Set(aList), ws=[];
 for(const p of pList){if(p<=n)continue;if(p>n+W||!unresolved.size)break;const f=Number(factorial%BigInt(p)),v=(f+1)%p,x=tables.get(p)[v];if(x<0)continue;
  usedPrimes++;for(const a of [...unresolved]){const h1=(a*a+1+2*a*x)%p,h2=((a*a+1-2*a*x)%p+p)%p;
   if(powmod(h1,(p-1)/2,p)===p-1&&powmod(h2,(p-1)/2,p)===p-1){ws.push([a,p]);unresolved.delete(a);maxGap=Math.max(maxGap,p-n);}
  }
 }
 // Independently verify existence of a root of F+1 and absence of any
 // t with 4 t(t+1)(t+a)(t+a+1) = a^2 F (mod p), by direct enumeration.
 for(const [a,p] of ws){const f=Number(factorial%BigInt(p));assert(jacobi((f+1)%p,p)>=0);const rhs=a*a*f%p;let hit=false;for(let t=0;t<p;t++){let z=4*t%p;z=z*(t+1)%p;z=z*(t+a)%p;z=z*(t+a+1)%p;if(z===rhs){hit=true;break;}}assert(!hit);checkedWitnesses++;}
 certified+=ws.length;if(unresolved.size)remaining.push([n,[...unresolved]]);witnessRows.push([n,ws]);
}
const digest=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
const out={range:[LO,N],controls:{smallFields,syntheticLabels:equal,otherLabel:other,knownSquares:4},graph:{edges:total,empty,max,maxn,maxDegree,coreNonempty,coreMax,core4Nonempty,kernelNonzero,pruneNonempty,sha256:digest(rows),coreRows:rows.filter(r=>r[3]>0).map(r=>[r[0],r[3],r[4],r[5],r[6]])},sieve:{width:W,offsets,certified,remaining,checkedWitnesses,maxGap,usedPrimes,sha256:digest(witnessRows)}};
assert.equal(rows.filter(r=>r[0]<=600).reduce((s,r)=>s+r[2].length,0),1441);
if(process.argv.includes('--records'))console.log(JSON.stringify({rows,witnessRows}));
else console.log(JSON.stringify(out,null,2));
