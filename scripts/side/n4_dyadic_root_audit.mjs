// N4 dyadic root compression; no external dependencies. Node 22+.
import { pathToFileURL } from "node:url";

function check(b,m){if(!b)throw Error(m)}
function mod(a,m){return (a%m+m)%m}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function inv(a,m){if(m===1n)return 0n;let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}check(a===1n,"nonunit");return mod(x,m)}
function inv2(a,m){check(a%2n===1n&&m>=2n,"dyadic inverse input");let x=1n,t=2n;while(t<m){t=t*t>m?m:t*t;x=mod(x*(2n-a*x),t)}check(mod(a*x,m)===1n,"inverse check");return x}
function crt(x,a,y,b){if(a===1n)return mod(y,b);if(b===1n)return mod(x,a);return x+a*mod((y-x)*inv(a,b),b)}
function powmod(a,d,m){let x=1n;a=mod(a,m);while(d>0n){if(d&1n)x=x*a%m;a=a*a%m;d>>=1n}return x}
function mpow(a,k,p){let r=1;while(k){if(k%2)r=r*a%p;a=a*a%p;k=Math.floor(k/2)}return r}
function leg(n,p){let a=0;while(n){n=Math.floor(n/p);a+=n}return a}
function bitlen(x){return x.toString(2).length}
function popcount(x){let z=0;while(x){x&=x-1n;z++}return z}
function parity(x){let t=0;for(let ch of x.toString(16))t^=parseInt(ch,16);return (0x6996>>t)&1}
function isqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(bitlen(n)/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
function same(a,b){return JSON.stringify(a)===JSON.stringify(b)}
function sorted(s){return [...s].sort((a,b)=>a<b?-1:a>b?1:0).map(String)}
function primes(N){let t=new Int32Array(N+1),p=[];for(let i=2;i<=N;i++)if(!t[i]){p.push(i);t[i]=i;for(let j=i*i;j<=N;j+=i)if(!t[j])t[j]=i}return {p,t}}
function powerRootNewton(r,e,k){
  // Unique root 1 mod 4 modulo 2^(e-k), or null.
  let E=1n<<BigInt(e);r=mod(r,E);
  if(r%(1n<<BigInt(k+2))!==1n)return null;
  for(let j=0;j<k;j++){
    // (1+4t)^2=1+8(t+2t^2); derivative 1+4t is odd.
    const Q=1n<<BigInt(e-j-3),a=(r-1n)/8n;
    let t=0n,m=1n;
    while(m<Q){m=m===1n?2n:m*m;if(m>Q)m=Q;t=mod(t-(t+2n*t*t-a)*inv2(1n+4n*t,m),m)}
    r=1n+4n*t;
  }
  return r;
}
function powerRootBits(r,e,k){
  const E=1n<<BigInt(e),d=1n<<BigInt(k);r=mod(r,E);
  if(r%(1n<<BigInt(k+2))!==1n)return null;
  let x=1n;
  if(k===1){
    // Track the exact square while lifting, rather than doing Newton.
    let z=1n;
    for(let j=2;j<e-k;j++){
      const b=1n<<BigInt(j);
      if(((r-z)&(b<<1n))!==0n){z+=(x<<BigInt(j+1))+(b*b);x+=b}
    }
    check(z===x*x,"bit square");
  }else{
    for(let j=2;j<e-k;j++)if(((r-powmod(x,d,E))&(1n<<BigInt(j+k)))!==0n)x+=1n<<BigInt(j);
  }
  check(powmod(x,d,E)===r,"bit root");
  return x;
}
function dyadic(A,W,e,k,s,independent=true){
  const d=1n<<BigInt(k),V=W**d,E=1n<<BigInt(e);
  if(e<k+2)return {eligible:false};
  const M=E>>BigInt(k);
  if(M*M<=W)return {eligible:false};
  const ru=mod(s*inv2(A,E),E),rv=mod(s*A*V,E);
  let x=powerRootNewton(ru,e,k);
  let y=x===null?null:mod(W*inv2(x,M),M);
  check((x===null)===(rv%(1n<<BigInt(k+2))!==1n),"paired existence");
  if(x===null){if(independent)check(powerRootBits(ru,e,k)===null&&powerRootBits(rv,e,k)===null,"nonpower");return {eligible:true,nonpower:true,roots:0,small:0,hits:new Set()}}
  check(powmod(x,d,E)===ru&&powmod(y,d,E)===rv,"newton roots");
  function reconstruct(a,b){
    let out=new Set(),small=0;
    for(let [i,z] of [[0,a],[1,b]])for(let r of [z,M-z])if(r>0n&&r*r<=W){
      small++;
      if(W%r===0n&&gcd(r,W/r)===1n)out.add((i===0?r:W/r)**d);
    }
    return {out,small}
  }
  const {out,small}=reconstruct(x,y);
  if(independent){
    // For a known root r=1 or W (empty positive core), independent
    // reduction of that known root avoids a costly redundant bit lift.
    let a,b;
    if(A===1n&&s===1n){a=1n;b=mod(W,M);if(b%4n!==1n)b=M-b}
    else{a=powerRootBits(ru,e,k);b=powerRootBits(rv,e,k)}
    check(a!==null&&b!==null,"independent root");
    check(powmod(a,d,E)===ru&&powmod(b,d,E)===rv,"independent root congruence");
    let z=reconstruct(a,b);
    check(same(sorted(out),sorted(z.out))&&small===z.small,"root assignments differ");
  }
  for(let u of out)check(V%u===0n&&gcd(u,V/u)===1n&&mod(A*u-s,E)===0n,"dyadic reconstruction");
  check(out.size<=4,"four bound");
  return {eligible:true,nonpower:false,roots:4,small,hits:out};
}
function prefixCandidates(A,B,V,s,m){
  const a=gcd(A,m),b=m/a;
  const u=crt(mod(-s*B*V,a),a,mod(s*inv(A,b),b),b);
  const v=crt(mod(-s*inv(B,a),a),a,mod(s*A*V,b),b);
  let out=new Set();
  for(let [i,r] of [[0,u],[1,v]])if(r>0n&&r*r<=V&&V%r===0n&&gcd(r,V/r)===1n)out.add(i===0?r:V/r);
  return out;
}
function subsets(bs){let u=[1n];for(let b of bs)u.push(...u.map(x=>x*b));return u}
function solve(rows,active,RHS){
  // Lowest-pivot elimination of an augmented system; the RHS is the
  // highest bit. A contradictory row invalidates only the negative sign.
  let piv=new Map(),ok=true;
  for(let r0 of rows){
    let r=r0;
    while(r!==0n&&r!==RHS){
      let b=r&-r,t=piv.get(b);
      if(t===undefined){piv.set(b,r);break}
      r^=t;
    }
    if(r===RHS)ok=false;
  }
  let pm=0n;for(let b of piv.keys())pm|=b;
  let free=active^pm,words=[0n];
  check(popcount(free)<=16,"core enumeration exceeds explicit nullity guard");
  while(free){let b=free&-free;free^=b;words.push(...words.map(x=>x|b))}
  let entries=[...piv].sort((a,b)=>a[0]>b[0]?-1:1);
  function back(neg){
    return words.map(w=>{let x=w;for(let [b,r] of entries)if(parity(x&r)^(neg&&((r&RHS)!==0n)?1:0))x|=b;return x});
  }
  return [back(false),ok?back(true):[],piv.size]
}
function coreAudit(from,N,dual=true,selected=null){
  check(Number.isInteger(from)&&Number.isInteger(N)&&4<=from&&from<=N&&N<=20000,"range");
  const {p:all,t:spf}=primes(N),ps=all.slice(1),P=ps.length;
  const bits=ps.map((_,i)=>1n<<BigInt(i)),rev=bits.slice().reverse(),RHS=1n<<BigInt(P),idx=new Map(ps.map((p,i)=>[p,i]));
  const char=[],charB=[],cols=Array(P).fill(0n),fac=[],sq=[];
  let C=0n,L=0n;
  for(let i=0;i<P;i++){
    let p=ps[i];if(p%4===3)C|=bits[i];if(p%8===3||p%8===5)L|=bits[i];
    let a=0n,b=0n;let f=new Uint32Array(p),qr=new Uint8Array(p);f[0]=1;
    for(let j=1;j<p;j++){f[j]=f[j-1]*j%p;qr[j*j%p]=1}
    fac.push(f);sq.push(qr);
    for(let j=0;j<P;j++)if(i!==j){
      let x=ps[j]%p;
      if(!qr[x]){a|=bits[j];cols[j]|=bits[i]}
      if(dual&&mpow(x,(p-1)/2,p)===p-1)b|=rev[j];
    }
    char.push(a);charB.push(b);
  }
  let F=1n,odd=0n,offParity=0n,e2=0,count=new Uint16Array(P),len=0,rows=[];
  const stats={from,through:N,indices:0,coreCount:0,positive:0,negative:0,noncanonical:0,canonicalNegative:0,noncanonicalCapacity:0,noncanonicalDyadicEligible:0,noncanonicalDyadicNonpower:0,noncanonicalDyadicNoHit:0,noncanonicalDyadicHits:0,noncanonicalBoth:0,eligibleIndices:[0,0,0,0],eligibleCores:0,eligibleOldFailedCores:0,rootNonpower:0,rootSizeOnly:0,rootDivisorFail:0,rootHits:0,rootCandidates:0,dyadicFallback:0,ordinaryCandidates:0,ordinarySmallBrute:0,exact:[],noncanonicalExamples:[],dyadicExceptionalIndices:[],maxNullity:0,oddEnegative:0,oddEexamples:[],negativeCanonical:0,rescues:[]};
  for(let n=2;n<=N;n++){
    F*=BigInt(n);
    let z=n;
    while(z>1){let p=spf[z],a=0;while(z%p===0){z/=p;a++}if(p===2)e2+=a;else{let j=idx.get(p);count[j]+=a;if(a%2){odd^=bits[j];offParity^=cols[j]}}}
    if(n<from||(selected&&!selected.includes(n)))continue;
    while(len<P&&ps[len]<=n)len++;
    const e=e2-2,B2=1n<<BigInt(e),H=F/4n,diag=offParity^(e%2?L:0n)^C;
    let eq=[],full=[],force=[],free=0n,activeRev=0n,oddRev=0n,Crev=0n,Lrev=0n;
    let blocks=[],roots=[1n,1n,1n,1n],V=1n,W=1n,freeBlocks=[];
    for(let i=0;i<len;i++){
      let p=ps[i],a=count[i],off=char[i]&odd,c=(C&bits[i])!==0n,di=(diag&bits[i])!==0n,isOdd=(odd&bits[i])!==0n;
      check(isOdd===(a%2===1),"valuation parity");
      const b=BigInt(p)**BigInt(a);blocks.push(b);
      if(dual){
        let t=n,aa=0,u=1;while(t){let j=Math.floor(t/p);aa+=j;u=u*fac[i][t%p]%p;t=j}if(aa%2)u=p-u;
        check(a===aa&&di===(!sq[i][(p-u)%p]),"independent diagonal/valuation");
        // Full-system masks use reversed coordinate order.
        if(isOdd){oddRev|=rev[i];if(c)Crev|=rev[i];if(p%8===3||p%8===5)Lrev|=rev[i]}
        for(let k=1;k<=4;k++){
          let d=2**k,order=gcdNumber(d,p-1);
          if(a%d===0&&mpow(((p-u)%p)*mpow(4,p-2,p)%p,(p-1)/order,p)===1)roots[k-1]*=BigInt(p)**BigInt(a/d);
        }
      }
      let r=off|(di?bits[i]:0n),rhs=c?RHS:0n;
      if(isOdd||!di)eq.push(r|rhs);else force.push([i,off,rhs]);
      if(!isOdd&&!di){free|=bits[i];V*=b;W*=BigInt(p)**BigInt(a/2);freeBlocks.push(b)}
      else activeRev|=rev[i];
      if(dual)full.push([i,di,rhs]);
    }
    check(V===W*W&&H%V===0n,"free product");
    if(dual)check(roots[0]===W,"level one root via full power test");
    if(e>=2)eq.push((C&odd)|RHS);if(e>=3)eq.push(L&odd);
    let [pos,neg,rank]=solve(eq,odd,RHS);
    function restore(xs,negative){return xs.map(x=>{let y=x;for(let [i,r,c] of force)if(parity(x&r)^(negative&&c?1:0))y|=bits[i];return y})}
    pos=restore(pos,false);neg=restore(neg,true);
    if(dual){
      const f=full.map(([i,di,rhs])=>(charB[i]&oddRev)|(di?rev[i]:0n)|rhs);
      if(e>=2)f.push(Crev|RHS);if(e>=3)f.push(Lrev);
      let [p2,n2,r2]=solve(f,activeRev,RHS);
      function convert(xs){return xs.map(x=>{let y=0n;for(let i=0;i<len;i++)if(x&rev[i])y|=bits[i];return y})}
      check(same(sorted(pos),sorted(convert(p2)))&&same(sorted(neg),sorted(convert(n2))),"dual core sets "+n);
      check(rank+force.length===r2,"dual rank");
    }
    check(pos.includes(0n),"empty positive");
    let q=popcount(odd)-rank;
    check(pos.length===2**q,"nullity");
    stats.maxNullity=Math.max(stats.maxNullity,q);stats.indices++;
    let fixed=H/V,pre=B2,last=2;
    for(let i=0;i<len&&pre*pre<=V;i++)if(!(free&bits[i])){pre*=blocks[i];last=ps[i]}
    check(pre*pre>V,"ordinary prefix unavailable");
    let elig=Array(4).fill(false);
    for(let k=1;k<=4;k++){if(e>=k+2&&(1n<<BigInt(2*(e-k)))>roots[k-1]){elig[k-1]=true;stats.eligibleIndices[k-1]++}}
    if(!elig[0])stats.dyadicExceptionalIndices.push(n);
    let minK=elig.findIndex(Boolean)+1;
    let kk=0,dd=1;while(2n**BigInt(dd)<BigInt(n)){dd*=2;kk++}
    if(n>=16){check(e-kk>=n/2,"uniform e-k");check((1n<<BigInt(2*dd*(e-kk)))>H,"uniform root bound")}
    if(n>=256){let m=Math.floor(Math.log2(n)),d=1,k=0;while(d*2<=m){d*=2;k++}check((1n<<BigInt(2*d*(e-k)))>H,"floor depth bound")}
    let hits=0,rootHits=0,sol=0,nc=0,cap=0,negOdd=0,rootNonpower=0,rootNoHit=0;
    for(let [xs,s] of [[pos,1n],[neg,-1n]])for(let x of xs){
      stats.coreCount++;if(s===1n)stats.positive++;else stats.negative++;
      let A=1n;for(let i=0;i<len;i++)if(x&bits[i])A*=blocks[i];
      let B=fixed/A;
      check(A*B*V===H&&B%B2===0n,"core products");
      let canonical=s===1n?A===1n:B===B2;
      if(s===-1n&&canonical){stats.canonicalNegative++;stats.negativeCanonical++}
      if(s===-1n&&e%2){stats.oddEnegative++;negOdd++;if(stats.oddEexamples.length<25)stats.oddEexamples.push(n)}
      let capacity=A-B*V<=s&&A*V-B>=s;
      if(!canonical){stats.noncanonical++;nc++;if(capacity){stats.noncanonicalCapacity++;cap++}}
      const old=prefixCandidates(A,B,V,s,pre);
      stats.ordinaryCandidates+=old.size;hits+=old.size;
      let res=dyadic(A,W,e,1,s,true),ds;
      check(res.eligible===elig[0],"eligibility");
      if(res.eligible){
        stats.eligibleCores++;if(B2*B2<=V)stats.eligibleOldFailedCores++;
        if(res.nonpower){stats.rootNonpower++;rootNonpower++;if(!canonical)stats.noncanonicalDyadicNonpower++}
        else if(res.small===0)stats.rootSizeOnly++;
        else if(res.hits.size===0)stats.rootDivisorFail++;
        ds=res.hits;stats.rootCandidates+=ds.size;
        if(ds.size){stats.rootHits++;rootHits+=ds.size}else rootNoHit++;
        if(!canonical){stats.noncanonicalDyadicEligible++;if(ds.size){stats.noncanonicalDyadicHits++;if(capacity)stats.noncanonicalBoth++}else stats.noncanonicalDyadicNoHit++}
        for(let u of old)check(ds.has(u),"ordinary hit missing dyadic "+n);
        if(B2*B2>V)check(same(sorted(ds),sorted(prefixCandidates(A,B,V,s,B2))),"cofactor vs root CRT");
      }else{stats.dyadicFallback++;ds=old;if(n>=8){const rescue=rescueQuartic(n,H,e,ps,bits,rev,len,count,blocks,free,x,A,s,roots[1],RHS);stats.rescues.push(rescue);check(rescue.exact.length===[...old].filter(u=>A*u-B*(V/u)===s).length,"quartic exact mismatch");}}
      if(n<=50){
        const brute=subsets(freeBlocks);
        check(same(sorted(old),sorted(new Set(brute.filter(u=>mod(A*u-B*(V/u)-s,pre)===0n)))),"brute prefix");
        if(res.eligible)check(same(sorted(ds),sorted(new Set(brute.filter(u=>mod(A*u-s,B2)===0n)))),"brute dyadic");
        stats.ordinarySmallBrute+=brute.length;
      }
      let exact=new Set([...ds].filter(u=>A*u-B*(V/u)===s));
      const exactOld=new Set([...old].filter(u=>A*u-B*(V/u)===s));
      check(same(sorted(exact),sorted(exactOld)),"exact results");
      for(let u of exact){stats.exact.push([n,String(A*u+B*(V/u))]);sol++}
      if(!canonical&&capacity&&stats.noncanonicalExamples.length<50)stats.noncanonicalExamples.push({n,s:Number(s),rootEligible:res.eligible,rootHits:res.eligible?ds.size:null,bitA:bitlen(A),bitB:bitlen(B),bitV:bitlen(V),e,exact:exact.size});
    }
    const root=isqrt(F+1n);
    check((sol===1)===(root*root===F+1n)&&sol<=1,"square control "+n);
    rows.push([n,e,q,pos.length,neg.length,freeBlocks.length,last,hits,sol,nc,cap,negOdd,minK,rootHits,rootNonpower,rootNoHit]);
  }
  return {stats,rows};
}

function rescueQuartic(n,H,e,ps,bits,rev,len,count,blocks,free,parent,A,s,W2,RHS){
  // Both methods build the second-level affine equations on the original
  // free coordinates. A uses quartic logarithms; B tests actual units
  // under single-coordinate flips, then solves in reverse bit order.
  const Q=4,baseE=H/A;
  let fa=[],F2=0n,revFree2=0n,activeA=0n,activeB=0n,rowsA=[],rowsB=[];
  for(let j=0;j<len;j++)if(free&bits[j]){
    fa.push(j);
    let p=ps[j],a=count[j],unit=mod(-(H/blocks[j]),BigInt(p));
    if(a%4===0&&mpow(Number(unit),(p-1)/gcdNumber(4,p-1),p)===1){F2|=bits[j];revFree2|=rev[j]}
    else {activeA|=bits[j];activeB|=rev[j]}
  }
  let wr=1n;for(let j of fa)if(F2&bits[j])wr*=BigInt(ps[j])**BigInt(count[j]/4);
  check(wr===W2,"quartic root product");
  let union=0n;
  function row(a,b,r,sb){
    check(r===sb,"quartic rhs");
    for(let j of fa)check(Boolean(a&bits[j])===Boolean(b&rev[j]),"quartic column");
    check(!(a&F2)&&!(b&revFree2),"quartic free");
    union|=a;rowsA.push(a|(r?RHS:0n));rowsB.push(b|(sb?RHS:0n));
  }
  for(let i=0;i<len;i++){
    let p=ps[i];if(p%4!==1)continue;
    let pp=BigInt(p),g=2,t;
    while(true){t=mpow(g,(p-1)/4,p);if(t*t%p===p-1)break;g++}
    const log4=r=>{let v=mpow(r,(p-1)/4,p);return v===1?0:v===t?1:v===p-1?2:v===p-t?3:(()=>{throw Error("quartic log")})()};
    const C=new Uint8Array(len);let T=e*log4(2),c=log4(p-1),ls=s===1n?0:c;
    for(let j=0;j<len;j++)if(j!==i){C[j]=(count[j]*log4(ps[j]%p))%4;T+=C[j]}
    C[i]=((c-T)%4+4)%4;
    let base=0;for(let j=0;j<len;j++)if(parent&bits[j])base+=C[j];
    let rem=((ls-base)%4+4)%4;check(rem%2===0,"quartic residual");
    let ra=0n,rb=0n;
    let unit=(parent&bits[i])?mod(-s*baseE,pp):mod(s*A,pp);
    let test=mpow(Number(unit),(p-1)/4,p);
    check(test===1||test===p-1,"quartic base sign");
    let rhsB=+(test===p-1);
    for(let j of fa){
      check(C[j]%2===0,"quartic coefficient parity");
      if(C[j]===2)ra|=bits[j];
      if(i===j){
        let t=mpow(Number(mod(-s*(baseE/blocks[j]),pp)),(p-1)/4,p);
        check(t===1||t===p-1,"quartic toggle own");
        if(t!==test)rb|=rev[j];
      }else{
        let t=mpow(Number(blocks[j]%pp),(p-1)/4,p);
        check(t===1||t===p-1,"quartic square multiplier");
        if(t===p-1)rb|=rev[j];
      }
    }
    row(ra,rb,rem/2,rhsB);
  }
  // The actual next dyadic row is D=s mod 16. The first-level
  // system already imposes D=s mod 8.
  let log5=x=>[1,5,9,13].indexOf(((x%16)+16)%16);
  let base=0,ra=0n,rb=0n;
  for(let j=0;j<len;j++){
    let p=ps[j],z=log5(p%4===1?p:-p);check(z>=0,"log5");
    let c=count[j]*z%4;
    if(parent&bits[j])base+=c;
    if(free&bits[j]){check(c%2===0,"dyadic even");if(c===2)ra|=bits[j];let b=blocks[j]%16n;check(b===1n||b===9n,"square mod16");if(b===9n)rb|=rev[j]}
  }
  let t=mod(s*A,16n);check(t===1n||t===9n,"dyadic baseline");
  let rem=(((-base)%4)+4)%4;check(rem%2===0,"dyadic residual");row(ra,rb,rem/2,+(t===9n));
  for(let j of fa)if(count[j]%4===0)check(Boolean(F2&bits[j])===!Boolean(union&bits[j]),"high-column zero criterion");
  let [_,xs,r1]=solve(rowsA,activeA,RHS),[__,ys,r2]=solve(rowsB,activeB,RHS);
  let conv=ys.map(x=>{let y=0n;for(let j of fa)if(x&rev[j])y|=bits[j];return y});
  check(r1===r2&&same(sorted(xs),sorted(conv)),"quartic dual children");
  let out={n,s:Number(s),parents:1,children:xs.length,rank:r1,active:popcount(activeA),free:popcount(F2),dyadicCandidates:0,nontrivial:0,exact:[]};
  const V2=W2**4n;
  for(let x of xs){
    let A2=A;for(let j of fa)if(x&bits[j])A2*=blocks[j];
    let B2=H/(A2*V2);check(A2*B2*V2===H,"quartic partition");
    const got=dyadic(A2,W2,e,2,s,true);
    check(got.eligible,"quartic root threshold");
    for(let u of got.hits){
      out.dyadicCandidates++;
      if(A2*u!==1n)out.nontrivial++;
      if(A2*u-B2*(V2/u)===s)out.exact.push(String(A2*u+B2*(V2/u)));
    }
  }
  return out;
}

function gcdNumber(a,b){while(b){let t=a%b;a=b;b=t}return a}
function synthetic(){
  let c={cases:0,eligible:0,ineligible:0,nonpower:0,hitCounts:[0,0,0,0,0],oldThresholdFails:0,oldIncomplete:0,sharp:[],outside:null};
  for(let e=3;e<=10;e++)for(let k=1;k<=Math.min(4,e-2);k++){
    let E=1n<<BigInt(e),M=E>>BigInt(k),d=1n<<BigInt(k);
    let ws=[1n,3n,5n,7n,9n,15n,21n,25n,35n,45n,63n,77n,105n,153n,165n,255n,315n,M*M-1n,M*M+1n];
    for(let W of new Set(ws))for(let aa=1;aa<=31;aa+=2)if(gcd(BigInt(aa),W)===1n)for(let s of [1n,-1n]){
      let A=BigInt(aa),V=W**d;
      c.cases++;
      const got=dyadic(A,W,e,k,s,true);
      if(!got.eligible){c.ineligible++;continue}
      c.eligible++;
      let actual=new Set();
      for(let x=1n;x*x<=W;x+=2n)if(W%x===0n&&gcd(x,W/x)===1n){
        for(let a of [x,W/x])if(mod(A*a**d-s,E)===0n)actual.add(a**d);
      }
      check(same(sorted(actual),sorted(got.hits)),"synthetic brute");
      c.hitCounts[got.hits.size]++;
      if(got.nonpower)c.nonpower++;
      if(E*E<=V){c.oldThresholdFails++;const old=prefixCandidates(A,E,V,s,E);if(!same(sorted(old),sorted(actual)))c.oldIncomplete++}
      if(W===M*M-1n&&A===1n&&s===1n){
        check(got.hits.size===4,"sharp four");c.sharp.push([e,k,String(W)]);
      }
    }
  }
  // Old cofactor reconstruction is not complete outside its hypothesis.
  const got=dyadic(1n,35n,4,1,1n);check(got.eligible&&got.hits.has(49n),"old threshold example");
  check(!prefixCandidates(1n,16n,1225n,1n,16n).has(49n),"old misses");
  check(!dyadic(1n,153n,4,1,1n).eligible&&81n%16n===1n&&289n%16n===1n,"outside threshold");
  c.outside={W:153,x:9,y:17,e:4,k:1};return c;
}
export {coreAudit,synthetic,dyadic,powerRootNewton,powerRootBits};
if(typeof process!=="undefined"&&process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
  let from=Number(process.argv[2]||4),N=Number(process.argv[3]||8000),selected=process.argv[4]?process.argv[4].split(",").map(Number):null;
  console.log(JSON.stringify({version:1,synthetic:synthetic(),...coreAudit(from,N,true,selected)},null,2));
}
