// Exact dual free-block mass and CRT prefix audit. All decisions use integers.
// Run from the repository root: node scripts/side/n4_free_mass_audit.mjs 8000 4 docs/computations/character-core-crt.csv
// Floating logarithms summarize finite data only.
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
function audit(N=8000,K=4){
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const mod=(a,m)=>(a%m+m)%m;
  function mpow(a,k,p){let r=1;while(k){if(k%2)r=r*a%p;a=a*a%p;k=Math.floor(k/2)}return r}
  function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
  function inv(a,m){if(m===1n)return 0n;let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}assert(a===1n,"inverse");return mod(x,m)}
  function leg(n,p){let a=0;while(n){n=Math.floor(n/p);a+=n}return a}
  function bits(x){return x.toString(2).length}
  function crt(x,a,y,b){if(b===1n)return mod(x,a);return mod(x+a*mod((y-x)*inv(a,b),b),a*b)}
  function squareRoot(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(bits(n)/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
  function log2big(n){let b=bits(n),s=Math.max(0,b-50);return Math.log2(Number(n>>BigInt(s)))+s}
  assert(Number.isInteger(N)&&N>=50&&N<=30000&&Number.isInteger(K)&&K>=1&&K<=8,"bounds");
  const sieve=new Uint8Array(N+1);let ps=[];
  for(let p=2;p<=N;p++)if(!sieve[p]){ps.push(p);for(let q=p*p;q<=N;q+=p)sieve[q]=1}
  let qs=[];for(let p=2;p<=N;p++){let prime=true;for(let q=2;q*q<=p;q++)if(p%q===0){prime=false;break}if(prime)qs.push(p)}
  assert(String(ps)===String(qs),"prime methods");
  let table=[],cells=0,depthChecks=0,firstLevelFree=0,shiftChecks=0;
  let shiftMismatch=0;
  for(let p of ps.slice(1)){
    const fac=new Uint32Array(p);fac[0]=1;for(let j=1;j<p;j++)fac[j]=fac[j-1]*j%p;
    const d=[];for(let k=1;k<=K;k++)d.push(2**Math.min(k,Math.log2((p-1)&-(p-1))));
    const marks=new Uint8Array(p);
    for(let j=1;j<p;j++){let x=j;for(let k=0;k<K;k++){if(k===0||d[k]!==d[k-1])x=x*x%p;let r=mod(-4*x,p);marks[r]=Math.max(marks[r],k+1)}}
    let units=new Uint32Array(N+1),as=new Uint16Array(N+1),ds=new Uint8Array(N+1);
    let ub=1,eb=0;
    const inv4=mpow(4%p,p-2,p);
    for(let n=1;n<=N;n++){
      let i=n;while(i%p===0){i/=p;eb++}ub=ub*(i%p)%p;
      if(n<p){units[n]=ub;continue}
      let a=0,u=1,t=n;while(t){let z=Math.floor(t/p);a+=z;u=u*fac[t%p]%p;t=z}
      if(a%2)u=p-u;
      assert(a===eb&&u===ub,`unit ${n},${p}`);
      let max=0,alt=0;
      for(let k=1;k<=K;k++){
        let ca=a%(2**k)===0&&mpow(mod(-u*inv4,p),(p-1)/d[k-1],p)===1;
        let cb=eb%(2**k)===0&&marks[ub]>=k;
        assert(ca===cb,`free ${n},${p},${k}`);
        if(ca)max=k;if(cb)alt=k;
        depthChecks++;
      }
      assert(max===alt,"max depth");
      as[n]=a;ds[n]=max;units[n]=u;cells++;if(max)firstLevelFree++;
    }
    // For every small prime and fixed h=1..4, independently check the
    // stripped-unit shift identity wherever the polynomial is nonzero.
    if(p<=97)for(let h=1;h<=4&&h<p;h++)for(let n=p;n+h<=N;n++){
      let prod=1;for(let j=1;j<=h;j++)prod=prod*((n+j)%p)%p;
      if(prod===0){shiftMismatch++;continue}
      assert(as[n]===as[n+h]&&units[n+h]===units[n]*prod%p,"shift identity");
      shiftChecks++;
    }
    table.push({p,as,ds});
  }
  let rows=[],H=6n,fact=24n, canonical={positive:0,positiveNontrivial:[],negative:0,negativeCapacity:0,negativeCRT:0,negativeUnitary:0,negativeGap:0,negativeSolutions:[],negativeSurvivors:[],negativeNoDominance:[],negativeIndependentChecks:0,negativeIndependentPasses:0,knownControls:[]}, e1440=null;
  let summaries=[];
  const bands=[[4,7],[8,100],[101,1000],[1001,3000],[3001,N]].filter(([a,b])=>a<=b&&a<=N).map(([a,b])=>({from:a,through:Math.min(N,b),indices:0,meanRatio:Array(K).fill(0),meanCountRatio:Array(K).fill(0),meanPrefix2:Array(K).fill(0),meanPrefix1:Array(K).fill(0),maxRatio:Array(K).fill(0),maxPrefix2:Array(K).fill(0),maxPrefix1:Array(K).fill(0),V3leH:Array(K).fill(0),V2ltH:Array(K).fill(0),fullSquareSideCapacity:Array(K).fill(0),prefix2Missing:Array(K).fill(0),prefix1Missing:Array(K).fill(0)}));
  for(let n=4;n<=N;n++){
    if(n>4){fact*=BigInt(n);H*=BigInt(n)}
    let e=leg(n,2)-2,B=1n<<BigInt(e),blocks=[];
    let V=Array(K).fill(1n),root=Array(K).fill(1n),counts=Array(K).fill(0);
    for(let {p,as,ds} of table){if(p>n)break;let a=as[n],depth=ds[n];let block=BigInt(p)**BigInt(a);blocks.push([p,block,depth]);if(depth){assert(a%2===0,"even");let half=BigInt(p)**BigInt(a/2);for(let k=0;k<depth;k++){V[k]*=block;root[k]*=half;counts[k]++}}}
    const hlog=log2big(H), band=bands.find(b=>b.from<=n&&n<=b.through);band.indices++;
    let row=[n,e,bits(H)];
    for(let k=0;k<K;k++){
      let v=V[k],r=root[k];assert(r*r===v,"square product");assert(H%v===0n,"factorial division");
      let m=B, p2=m*m>v?2:0, p1=m>v?2:0;
      let p2b=m>r?2:0;
      for(let [p,block,depth] of blocks){
        if(p2&&p1)break;
        if(depth>k)continue;
        let prev=m;m*=block;
        if(!p2&&m*m>v){assert(prev*prev<=v,"least two");p2=p}
        if(!p2b&&m>r)p2b=p;
        if(!p1&&m>v){assert(prev<=v,"least one");p1=p}
      }
      assert(p2===p2b,"two prefix by root");
      let full=H/v;assert(!!p2===(full*full>v)&&!!p1===(full>v),"prefix availability");
      if(!p2)band.prefix2Missing[k]++;if(!p1)band.prefix1Missing[k]++;
      let ratio=log2big(v)/hlog;band.meanRatio[k]+=ratio;band.meanCountRatio[k]+=counts[k]/(blocks.length+1);band.maxRatio[k]=Math.max(band.maxRatio[k],ratio);
      band.meanPrefix2[k]+=p2?Math.log(p2)/Math.log(n):0;band.meanPrefix1[k]+=p1?Math.log(p1)/Math.log(n):0;
      band.maxPrefix2[k]=Math.max(band.maxPrefix2[k],p2);band.maxPrefix1[k]=Math.max(band.maxPrefix1[k],p1);
      const c3=v*v*v<=H,c2=v*v<H,cap=(B*v)*(B*v+1n)<H;
      if(c3)band.V3leH[k]++;if(c2)band.V2ltH[k]++;if(cap)band.fullSquareSideCapacity[k]++;
      row.push([counts[k],bits(v),p2,p1,Number(c3),Number(c2),Number(cap)]);
    }
    rows.push(row);
    let v=V[0],M=H/v;canonical.positive++;
    if(v>=M)canonical.positiveNontrivial.push(n);
    if(e%2===0){
      canonical.negative++;
      const A=M/B;
      // Independent canonical-negative reconstruction using a Hensel inverse
      // modulo the power of two, not the extended-Euclidean CRT.
      assert(M>v,"full modulus needed for independent negative scan");
      let ia=1n,precision=2n;
      while(precision<B){
        precision=precision*precision>B?B:precision*precision;
        ia=mod(ia*(2n-A*ia),precision);
      }
      assert(mod(A*ia,B)===1n,"dyadic inverse");
      let t=mod(-ia,B);
      let v0=(1n+t*A)/B;
      assert((1n+t*A)%B===0n,"inverse quotient");
      if(A===1n)v0=0n;
      else assert(v0<A&&mod(B*v0,A)===1n,"odd residue");
      let rv2=v0+A*mod((-A*v-v0)*ia,B);
      assert(rv2>=0n&&rv2<M,"full canonical representative");
      assert(mod(rv2+A*v,B)===0n&&(A===1n||mod(B*rv2,A)===1n),"independent CRT congruences");
      let residue=rv2,unitary2=residue>0n&&residue<=v;
      if(unitary2){
        for(let [p,block,depth] of blocks)if(depth>0&&residue%BigInt(p)===0n){
          if(residue%block!==0n){unitary2=false;break}
          residue/=block;
        }
        unitary2=unitary2&&residue===1n;
      }
      canonical.negativeIndependentChecks++;
      if(unitary2)canonical.negativeIndependentPasses++;
      if(A>B*v){assert(!unitary2,"negative capacity vs independent CRT");}
      if(A>B*v){canonical.negativeCapacity++}
      else{
        canonical.negativeCRT++;
        if(M<=v){canonical.negativeNoDominance.push(n);continue}
        let rv=crt(inv(B,A),A,-A*v,B),ru=crt(B*v,A,-inv(A,B),B);
        assert(mod(ru*rv,M)===v,"CRT product");
        const pass=rv>0n&&rv<=v&&v%rv===0n&&gcd(rv,v/rv)===1n;
        assert(rv===rv2&&pass===unitary2,"negative reconstruction comparison");
        if(pass){
          assert(ru===v/rv,"full canonical");
          canonical.negativeUnitary++;
          const D=A*ru,E=B*rv;
          assert(D*E===H&&(D-E+1n)%M===0n,"gap congruence");
          canonical.negativeSurvivors.push({n,D:String(D),E:String(E),exact:D-E===-1n});
          if(D-E===-1n){canonical.negativeGap++;canonical.negativeSolutions.push([n,String(D+E)])}
        }
        if(n===1440){
          let vv=inv(B,A);
          e1440={n,A_bits:bits(A),B_bits:bits(B),V_bits:bits(v),odd_modulus_inverse_bits:bits(vv),inverse_gt_V:vv>v,verified:(B*vv)%A===1n,full_u_bits:bits(ru),full_v_bits:bits(rv),full_v_gt_V:rv>v,full_u_gt_V:ru>v};
          assert(A>v&&vv>v,"1440 odd modulus witness");
          let prefix=B, chosen=[2];
          for(let [p,block,depth] of blocks){
            if(prefix*prefix>v)break;
            if(depth>0)continue;
            prefix*=block;chosen.push(p);
          }
          let ma=prefix/B;
          let pu=crt(B*v,ma,-inv(A,B),B);
          let pv=crt(inv(B,ma),ma,-A*v,B);
          assert(pu*pu<=v&&pv*pv<=v,"1440 old size");
          assert(pu%283n===0n&&pv%53n===0n&&v%283n!==0n&&v%53n!==0n,"forbidden prime witness");
          assert(leg(n,283)===5&&leg(n,53)===27,"odd exponents");
          e1440.old_prefix=chosen;e1440.old_u_forbidden_prime=283;e1440.old_v_forbidden_prime=53;
          e1440.old_u=String(pu);e1440.old_v=String(pv);
          e1440.odd_modulus_inverse=String(vv);
        }
      }
    }
    if(n<=50){
      let h=squareRoot(fact+1n);
      if(h*h===fact+1n){canonical.knownControls.push([n,String(h)]);let a=(h-1n)/2n,b=a+1n,D=a%2n?a:b,E=a%2n?b:a;
        if(D===1n||D<=V[0])assert(false,"positive capacity discarded control");
        if(e%2===0&&squareRoot(E)**2n===E&&E===a+1n)assert(canonical.negativeSolutions.some(x=>x[0]===n),"negative control");
      }
    }
  }
  for(let b of bands)for(let k=0;k<K;k++){
    b.meanRatio[k]=Number((b.meanRatio[k]/b.indices).toFixed(8));
    b.meanCountRatio[k]=Number((b.meanCountRatio[k]/b.indices).toFixed(8));
    b.maxRatio[k]=Number(b.maxRatio[k].toFixed(8));
    b.meanPrefix2[k]=Number((b.meanPrefix2[k]/b.indices).toFixed(8));
    b.meanPrefix1[k]=Number((b.meanPrefix1[k]/b.indices).toFixed(8));
  }
  assert(JSON.stringify(canonical.knownControls)===JSON.stringify([[4,"5"],[5,"11"],[7,"71"]]),"known controls through 50");
  // Separate exhaustive algebraic test, including the strict H>V(V+1) boundary.
  let algebra={signedCases:0,congruenceSurvivors:0,exact:0,nonexact:0,strictBoundary:{A:1,B:10,V:9,D:9,E:10,s:-1}};
  for(let a=1;a<=20;a++)for(let b=2;b<=40;b+=2)for(let v=1;v<=81;v+=2){
    let A=BigInt(a),B=BigInt(b),V=BigInt(v),M=A*B,H=M*V;
    if(gcd(A,B)!==1n||gcd(M,V)!==1n||H<=V*(V+1n))continue;
    for(let s of [-1n,1n]){
      let ru=crt(-s*B*V,A,s*inv(A,B),B),rv=crt(-s*inv(B,A),A,s*A*V,B);
      let actual=[];
      for(let u=1n;u<=V;u++)if(V%u===0n&&gcd(u,V/u)===1n){
        let D=A*u,E=B*(V/u);
        if((D-E-s)%M!==0n)continue;
        actual.push(u);algebra.congruenceSurvivors++;
        let exact=D-E===s;
        assert(exact===(D>V&&E>V),"full gap dichotomy");
        algebra[exact?"exact":"nonexact"]++;
      }
      let reconstructed=ru>0n&&ru<=V&&V%ru===0n&&gcd(ru,V/ru)===1n?[ru]:[];
      assert(String(actual)===String(reconstructed),"full one-way CRT");
      if(reconstructed.length)assert(rv===V/ru,"both canonical");
      algebra.signedCases++;
    }
  }
  assert(9n*10n===9n*(9n+1n)&&9n-10n===-1n,"strict boundary");
  assert(256n>64n&&Array.from({length:256},(_,i)=>BigInt(i+1)).reduce((a,b)=>a*b,1n)/4n>2n**(6n*254n),"explicit factorial base");
  return {version:3,through:N,depth:K,primeCount:ps.length,cells,depthChecks,firstLevelFree,shiftChecks,shiftBoundarySkipped:shiftMismatch,canonical,e1440,algebra,bands,rows};
}


function compareOriginalCsv(report,csv){
  let lines=csv.trim().split("\n").slice(1),checked=0;
  for(let ln of lines){let a=ln.split(",").map(Number),row=report.rows[a[0]-4];if(!row)continue;if(row[3][0]!==a[5]||row[3][2]!==a[6])throw Error("CSV mismatch "+a[0]);checked++}
  report.originalCsvRows=checked;
  return report;
}

export {audit,compareOriginalCsv};
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const report=audit(Number(process.argv[2]||8000),Number(process.argv[3]||4));
  if(process.argv[4])compareOriginalCsv(report,readFileSync(process.argv[4],"utf8"));
  console.log(JSON.stringify(report,null,2));
}
