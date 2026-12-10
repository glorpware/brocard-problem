// Character-only kernel and dyadic-sign syndrome audit (N4).
import { pathToFileURL } from "node:url";
function check(b,m){if(!b)throw Error(m)}
function parity(x){let t=0;for(let ch of x.toString(16))t^=parseInt(ch,16);return (0x6996>>t)&1}
function popcount(x){let t=0;while(x){x&=x-1n;t++}return t}
function solve(rows,active,R){
  const piv=new Map();let ok=true;
  for(let a of rows){let r=a;while(r&&r!==R){let b=r&-r,t=piv.get(b);if(t===undefined){piv.set(b,r);break}r^=t}if(r===R)ok=false}
  let pm=0n;for(let b of piv.keys())pm|=b;let free=active^pm;
  check(popcount(free)<=16,"explicit nullity guard");
  let words=[0n];while(free){let b=free&-free;free^=b;words.push(...words.map(x=>x|b))}
  let entries=[...piv].sort((a,b)=>a[0]>b[0]?-1:1);
  function back(w,aff){let x=w;for(let [b,r] of entries)if(parity(x&r)^(aff&&r&R?1:0))x|=b;return x}
  // Only one particular solution is necessary, rather than a second enumeration.
  return {K:words.map(x=>back(x,false)),z:ok?back(0n,true):null,rank:piv.size}
}
function syndromeAudit(from,N){
  const spf=new Int32Array(N+1),ps=[];
  for(let p=2;p<=N;p++)if(!spf[p]){spf[p]=p;if(p>2)ps.push(p);for(let j=p*p;j<=N;j+=p)if(!spf[j])spf[j]=p}
  const bits=ps.map((_,j)=>1n<<BigInt(j)),R=1n<<BigInt(ps.length),idx=new Map(ps.map((p,j)=>[p,j]));
  let C=0n,L=0n,char=[],cols=Array(ps.length).fill(0n);
  for(let i=0;i<ps.length;i++){
    let p=ps[i],sq=new Uint8Array(p),a=0n;
    for(let j=1;j<p;j++)sq[j*j%p]=1;
    if(p%4===3)C|=bits[i];if(p%8===3||p%8===5)L|=bits[i];
    for(let j=0;j<ps.length;j++)if(i!==j&&!sq[ps[j]%p]){a|=bits[j];cols[j]|=bits[i]}
    char.push(a);
  }
  let odd=0n,op=0n,e2=0,len=0,rows=[];
  for(let n=2;n<=N;n++){
    let t=n;while(t>1){let p=spf[t],a=0;while(t%p===0){t/=p;a++}if(p===2)e2+=a;else if(a%2){let i=idx.get(p);odd^=bits[i];op^=cols[i]}}
    if(n<from)continue;
    while(len<ps.length&&ps[len]<=n)len++;
    let e=e2-2,diag=op^(e%2?L:0n)^C,eq=[],forced=[];
    for(let i=0;i<len;i++){
      let off=char[i]&odd,di=diag&bits[i],r=off|di;
      if((odd&bits[i])||!di){
        let ell=L&bits[i]?1:0,c=C&bits[i]?1:0;
        check(parity(r&odd)===(c^((e%2)*ell)),"P1 identity");
        eq.push(r|(ell?R:0n));
      }else forced.push([i,off]);
    }
    const {K,z,rank}=solve(eq,odd,R),q0=popcount(odd)-rank;
    check(K.length===2**q0,"kernel size");
    const J=x=>(e>=2?parity(x&C):0)+2*(e>=3?parity(x&L):0),target=e>=2?1:0;
    let W=new Set(K.map(J)),q=q0-Math.log2(W.size);
    check(Number.isInteger(q),"signature image rank");
    let positive=K.filter(x=>J(x)===0),negative=[];
    if(e%2===0||z!==null){
      let base=odd^(e%2?z:0n);
      negative=K.map(x=>x^base).filter(x=>J(x)===target);
    }
    let canonicalNegative=0;
    for(let x of negative)if(x===odd){
      // All fixed even-exponent odd blocks must also lie in D.
      let good=forced.every(([i,r])=>(parity(x&r)^+(Boolean(C&bits[i])))===1);
      if(good)canonicalNegative++;
    }
    check(positive.length===2**q,"signature count");
    let mask=0;for(let j of W)mask|=1<<j;
    rows.push([n,e,q0,mask,z!==null?1:0,J(odd),q,positive.length,negative.length,canonicalNegative]);
  }
  return {from,through:N,rows};
}
export {syndromeAudit};
if(typeof process!=="undefined"&&process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)
  console.log(JSON.stringify(syndromeAudit(Number(process.argv[2]||4),Number(process.argv[3]||8000)),null,2));
