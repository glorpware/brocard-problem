// Exact finite checks for E3.30–E3.35. Node.js 18+; no dependencies.
function verify() {
  function check(x,msg){if(!x)throw Error(msg)}
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
  function factors(m){let f=[];for(let p=2;p*p<=m;p++)if(m%p===0){let a=1;while(m%p===0){m/=p;a*=p}f.push([p,a])}if(m>1)f.push([m,m]);return f}
  function mod(x,m){return ((x%m)+m)%m}
  function inv(x,m){for(let y=1;y<m;y++)if(mod(x*y,m)===1)return y;throw Error("nonunit")}
  function normPair(x,y,m,p){x=mod(x,m);y=mod(y,m);return y%p!==0?[mod(x*inv(y,m),m),1]:[1,mod(y*inv(x,m),m)]}
  function histChart(p,m) {
    const h=new Map([[1,m]]);
    for(let b=0;b<m;b+=p){const g=gcd(b,m);h.set(g,(h.get(g)||0)+1)}
    return h
  }
  function histAll(m) {
    const f=factors(m), phi=f.reduce((a,[p,q])=>a*(q-q/p),1), h=new Map();
    for(let a=0;a<m;a++)for(let b=0;b<m;b++)if(gcd(gcd(a,b),m)===1){const g=gcd(b,m);h.set(g,(h.get(g)||0)+1)}
    for(let [g,c] of h){check(c%phi===0,"nonintegral orbit count");h.set(g,c/phi)}
    return h
  }
  function histCRT(m){let h=new Map([[1,1]]);for(const [p,q] of factors(m)){const out=new Map();for(const [a,i] of h)for(const [b,j] of histChart(p,q))out.set(a*b,(out.get(a*b)||0)+i*j);h=out}return h}
  const moduli=[3,5,7,9,11,13,15,21,25,27,35,45,49,63,75,81,105,121,125,135,147,175,189,225,243,315,385,441,625,729];
  let total=0, primitiveVectors=0;
  let rows=[];
  for(const m of moduli){
    const h=histAll(m), g=histCRT(m), f=factors(m);
    check(h.size===g.size&&[...h].every(([v,c])=>g.get(v)===c),"hist mismatch "+m);
    const psi=f.reduce((a,[p,q])=>a*(q+q/p),1), phi=f.reduce((a,[p,q])=>a*(q-q/p),1);
    check([...h.values()].reduce((a,c)=>a+c,0)===psi,"psi mismatch");
    check([...h].reduce((a,[v,c])=>a+c*v*v,0)===m*psi,"weighted sum mismatch");
    total+=psi;primitiveVectors+=psi*phi;
    rows.push([m,psi,[...h].sort((a,b)=>a[0]-b[0])])
  }
  // CRT-isolated U(t), L(t) actions; the 2-coordinate remains fixed.
  let orbits=[];
  for(const N of [3,9,27,5,25,7,49,11,121,15,45,63,105,225,315]){
    const q2=16, all=[[2,q2],...factors(N)], M=q2*N;
    let gens=[];
    for(const [p,q] of all.slice(1)){
      const t=mod((M/q)*inv(M/q,q),M);
      check(t%q===1 && all.filter(([_,v])=>v!==q).every(([_,v])=>t%v===0),"CRT isolation");
      gens.push([t,0],[t,1])
    }
    const start=all.map(()=>[1,1]), key=v=>v.map(x=>x.join(",")).join(";");
    const queue=[start], seen=new Set([key(start)]);
    for(let i=0;i<queue.length;i++)for(const [t,dir] of gens){
      const v=queue[i].map(([x,y],j)=>{
        const [p,q]=all[j];
        return dir===0?normPair(x+t*y,y,q,p):normPair(x,y+t*x,q,p)
      });
      check(v[0][0]===1&&v[0][1]===1,"2-primary coordinate changed");
      const k=key(v);if(!seen.has(k)){seen.add(k);queue.push(v)}
    }
    const psi=all.slice(1).reduce((a,[p,q])=>a*(q+q/p),1);
    check(queue.length===psi,"nontransitive pure odd action");
    orbits.push([N,psi])
  }
  // Independent raw Weierstrass j-denominator checks in the square-only stratum.
  function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a}
  function denJ(b,c){const c4=16n*(b*b-3n*c), delta=16n*c*c*(b*b-4n*c);check(delta!==0n,"singular");const ad=delta<0n?-delta:delta;return ad/bgcd(c4**3n,ad)}
  let sqCases=0, sqRows=0, even=0, odd=0, controls=[];
  for(let ti=2;ti<=4096;ti++){
    if(Math.floor(Math.sqrt(ti))**2===ti)continue;
    const t=BigInt(ti), a=t*t-1n,b=t*t;
    if(a*b%32n!==0n)continue;
    const A=a%2n===0n?a/16n:a, B=b%2n===0n?b/16n:b;
    const z=ti%2===0?t/4n:t;
    const u=ti%2===0?t-1n:(t-1n)%16n===0n?(t-1n)/8n:(t-1n)/2n;
    const v=ti%2===0?t+1n:(t+1n)%16n===0n?(t+1n)/8n:(t+1n)/2n;
    check(u*v===A&&z*z===B&&bgcd(u,v)===1n&&bgcd(u*v,z)===1n,"normalization");
    const ds=[denJ(2n*(t*t-6n*t+1n),(t+1n)**4n),denJ(2n*(t*t+6n*t+1n),(t-1n)**4n)].sort((x,y)=>x<y?-1:x>y?1:0);
    const expect=[z*u**8n*v**2n,z*v**8n*u**2n].sort((x,y)=>x<y?-1:x>y?1:0);
    check(ds[0]===expect[0]&&ds[1]===expect[1],"square quotient mismatch "+ti);
    const F=4n*a*b;
    for(const h of [A**4n*B,B**4n*A, ...expect, B**6n,u**12n,v**12n])check(h<F**3n,"F^3 bound");
    if(controls.length<8)controls.push([ti,String(u),String(v),String(z),ds.map(String)]);
    sqCases++;sqRows+=2;if(ti%2===0)even++;else odd++;
  }
  // Two independent counts for the factorial inertia witness range.
  let primes=new Uint8Array(10001);primes.fill(1,2);
  for(let i=2;i*i<=10000;i++)if(primes[i])for(let j=i*i;j<=10000;j+=i)primes[j]=0;
  let p=0,e=0,ni=0;
  for(let n=1;n<=10000;n++){
    if(primes[n])p=n;
    let k=n;while(k%3===0){e++;k/=3}
    if(n<8)continue;
    let q=n,e3=0;while(q>=3){q=Math.floor(q/3);e3+=q}
    check(e===e3&&2*p>n&&p>3&&e>0&&e<p&&p*p>n,"factorial witness");
    ni++;
  }
  // Recheck the 12 E3.28 scalar rows using exact integers.
  let bounds=[];
  for(const [n,hs] of [[100000,[709,822,878,907,921,928]],[1000000000,[1709,1922,2028,2082,2108,2122]]]){
    for(let r=0;r<hs.length;r++){
      const d=2n**BigInt(r+1), a=3n*d-1n,h=BigInt(hs[r]);
      check(BigInt(n)**(100n*a)>3n**(100n*a)*4n**(700n*d)*10n**(h*d),"E3.28 integer benchmark");
      check(10+7*r<=n/100,"dyadic loss");
      bounds.push([n,r,hs[r]])
    }
  }
  return {odd_moduli:moduli.length,primitive_vectors:primitiveVectors,cyclic_kernels:total,histograms:rows,isolated_odd_orbits:orbits,square_upper_nonfourth:{parameters:sqCases,even,odd,quotient_rows:sqRows,controls},factorial_witness_indices:ni,prior_scalar_rows:bounds};
}
console.log(JSON.stringify(verify(), null, 2));
