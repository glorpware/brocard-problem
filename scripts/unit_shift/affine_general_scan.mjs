// R1.22 — compare valuation formula with independently enumerated residue sets.
// Run with Node.js. No external packages.
function run(){
 const isprime=n=>n>=2&&Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).every(d=>n%d!==0);
 const primes=Array.from({length:23},(_,i)=>i+2).filter(isprime);
 const vp=(x,p)=>{if(!x)throw Error("zero valuation");let h=0;while(x%p===0){x/=p;h++}return h};
 const leg=(n,p)=>{let e=0;while(n>=p){n=Math.floor(n/p);e+=n}return e};
 const fac=Array.from({length:25},(_,i)=>i).reduce((a,i)=>(a.push(i===0?1n:BigInt(i)*a[i-1]),a),[]);
 const valB=(x,p)=>{let h=0;const b=BigInt(p);while(x%b===0n){x/=b;h++}return h};
 const cache=new Map();
 function residues(n,p,k){
   const key=[n,p,k].join(",");if(cache.has(key))return cache.get(key);
   const e=valB(fac[n],p),q=p**k,P=p**Math.max(k,Math.min(e,k+1)),g=p**Math.min(e,k+1);
   if(P*P>Number.MAX_SAFE_INTEGER||625*P>Number.MAX_SAFE_INTEGER)throw Error("unsafe precision");
   const roots=new Set();for(let x=0;x<P;x++)if((x*x-1)%g===0)roots.add(x%q);
   const sq=new Uint8Array(q);for(let x=0;x<q;x++)sq[x*x%q]=1;
   const data=[q,[...roots],sq];cache.set(key,data);return data;
 }
 let pairs=0,checks=0,residueChecks=0,passing=0,failures=0,thresholds=[],bothEven=0;
 for(let n=4;n<=24;n++){
   let first=Infinity;
   for(let u=1;u<=25;u++)for(let v=1;v<=u;v++)if((u-v)%2===0){
     const A=(u*u-v*v)/2,B=(u*u+v*v)/2;
     let all=true;pairs++;if(u%2===0)bothEven++;
     for(const p of primes.filter(p=>p<=n)){
       const t=Math.max(vp(u,p),vp(v,p));const e=leg(n,p);
       const predicted=A===0||e-(p===2?1:0)+vp(A,p)>=2*t+(p===2?3:1);
       // Independent finite enumeration: direct factorial division, root and square residue sets.
       const tb=Math.max(valB(BigInt(u),p),valB(BigInt(v),p));
       const [q,roots,sq]=residues(n,p,2*tb+(p===2?3:2));
       let actual=true;for(const m of roots){residueChecks++;if(!sq[(A*m+B)%q])actual=false}
       if(actual!==predicted)throw Error(JSON.stringify({n,u,v,p,actual,predicted}));
       checks++;all&&=actual;
     }
     if(all)passing++;else {failures++;first=Math.min(first,u)}
   }
   if(n>=12){const q=primes.find(p=>3*p>n);if(first!==q)throw Error("height boundary "+n);thresholds.push([n,q,first]);}
 }
 return {pairs,checks,residueChecks,passing,failures,bothEven,thresholds};
}
console.log(JSON.stringify(run(), null, 2));
