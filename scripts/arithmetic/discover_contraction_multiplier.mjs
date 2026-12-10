// R3.54 discovery only, Node.js >= 20. The output is untrusted until the
// Python exact multiplier/contraction verifiers accept it. Floating LLL and
// nearest-plane arithmetic never enter the proof. Replays the successful
// scale-transport experiment starting from the original R3.23 basis.
import { readFileSync } from "node:fs";

const data = JSON.parse(readFileSync(process.argv[2] ||
  "docs/data/r3-prefix-basis-100001-110000.json", "utf8"));
const B=data.basis.map(row=>row.map(Number)), k=B.length,d=k-1;
const ps=[];for(let p=2;p<=data.prime;p++)if(ps.every(q=>p%q))ps.push(p);
const qs=ps.map(p=>{let e=p===2?-2:0;for(let n=data.first;n>=p;){n=Math.floor(n/p);e+=n}return BigInt(p)**BigInt(e)});
const M=qs.reduce((s,q)=>s*q,1n), mod=(x,m)=>((x%m)+m)%m, abs=x=>x<0n?-x:x;
function inv(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1n)throw Error("nonunit");return mod(x,m)}
const rs=qs.map(q=>inv(M/q,q));
function weights(bits){const T=1n<<BigInt(bits);return rs.slice(1).map((r,i)=>(2n*T*r+qs[i+1])/(2n*qs[i+1]))}
function transport(B,old,newb){const T=1n<<BigInt(old),U=1n<<BigInt(newb),w=weights(old),v=weights(newb);return B.map(row=>{let a=BigInt(row[d]),b=0n;for(let i=0;i<d;i++){a-=BigInt(row[i])*w[i];b+=BigInt(row[i])*v[i]}if(a%T)throw Error("bad lattice membership");let z=a/T*U+b;if(abs(z)>BigInt(Number.MAX_SAFE_INTEGER))throw Error("large transport");return row.slice(0,d).concat(Number(z))})}
function gs(B){const n=B.length, mu=Array.from({length:n},()=>new Float64Array(n)), norm=new Float64Array(n), orth=[];for(let i=0;i<n;i++){let v=Float64Array.from(B[i]);for(let j=0;j<i;j++){let dot=0;for(let l=0;l<n;l++)dot+=v[l]*orth[j][l];let a=dot/norm[j];mu[i][j]=a;for(let l=0;l<n;l++)v[l]-=a*orth[j][l]}let a=0;for(let l=0;l<n;l++)a+=v[l]*v[l];if(!(a>0)||!Number.isFinite(a))throw Error("GS failed");norm[i]=a;orth.push(v)}return {mu,norm}}
function lll(B,delta=.95){const n=B.length,{mu,norm}=gs(B);let t=1,steps=0,swaps=0,reds=0;
while(t<n){if(++steps>250000)throw Error("LLL step limit");for(let j=t-1;j>=0;j--){const a=Math.round(mu[t][j]);if(a!==0){reds++;for(let l=0;l<n;l++){let prod=a*B[j][l],x=B[t][l]-prod;if(!Number.isSafeInteger(prod)||!Number.isSafeInteger(x))throw Error("unsafe row");B[t][l]=x}for(let l=0;l<j;l++)mu[t][l]-=a*mu[j][l];mu[t][j]-=a}}
const m=mu[t][t-1],p=norm[t-1],q=norm[t];if(q>=(delta-m*m)*p){t++;continue}const s=q+m*m*p;if(!(s>0))throw Error("swap GS failed");swaps++;[B[t],B[t-1]]=[B[t-1],B[t]];for(let j=0;j<t-1;j++){let v=mu[t][j];mu[t][j]=mu[t-1][j];mu[t-1][j]=v}const nm=m*p/s;mu[t][t-1]=nm;norm[t-1]=s;norm[t]=p*q/s;for(let i=t+1;i<n;i++){const a=mu[i][t-1],b=mu[i][t];mu[i][t]=a-m*b;mu[i][t-1]=b+nm*mu[i][t]}t=Math.max(1,t-1)}
return {B,steps,swaps,reds,minNorm:Math.min(...norm)}}
function lastrow(B,bits){const T=1n<<BigInt(bits), A=B.map((row,i)=>B.map(x=>BigInt(x[i])).concat([i===d?T:0n]));let prev=1n;for(let i=0;i<k-1;i++){if(A[i][i]===0n){const j=A.findIndex((r,j)=>j>i&&r[i]!==0n);if(j<0)throw Error("singular");[A[i],A[j]]=[A[j],A[i]]}const p=A[i][i];for(let j=i+1;j<k;j++){const f=A[j][i];for(let l=i+1;l<=k;l++){const x=p*A[j][l]-f*A[i][l];if(x%prev)throw Error("bad division");A[j][l]=x/prev}A[j][i]=0n}prev=p;}
let C=Array(k).fill(0n);for(let i=k-1;i>=0;i--){let x=A[i][k];for(let j=i+1;j<k;j++)x-=A[i][j]*C[j];if(x%A[i][i])throw Error("nonintegral");C[i]=x/A[i][i]}for(let j=0;j<k;j++)if(C.reduce((s,x,i)=>s+x*BigInt(B[i][j]),0n)!==(j===d?T:0n))throw Error("inverse row failure");return C}
function logr(c){const b=c.toString(2).length;return b-1+Math.log2(Number(c>>BigInt(Math.max(0,b-53)))/2**(Math.min(53,b)-1))}
function collapse(frac,a){let r=frac.slice(),hist=[r.length];while(r.length>1){let count=Math.round(r.reduce((a,b)=>a+b,0));if(count<=0||count>=r.length)break;const order=r.map((v,i)=>i).sort((i,j)=>r[j]-r[i]||i-j),A=order.slice(0,count),B=order.slice(count).filter(i=>r[i]>1e-14);let P=A.reduce((s,i)=>s+1-r[i],0),slack=1-a-P;if(slack<=0||!B.length||r[A[A.length-1]]-r[B[0]]>=slack)break;const g=A.filter(i=>r[i]-r[B[0]]<slack).concat(B.filter(i=>r[A[A.length-1]]-r[i]<slack));const gs=new Set(g),v=g.reduce((s,i)=>s+r[i],0);r=r.filter((_,i)=>!gs.has(i)).concat(v-Math.floor(v));hist.push(r.length)}return hist}
function maxFrac(c){const S=1n<<53n;const r=rs.map((v,i)=>Number((c*v%qs[i])*S/qs[i])/2**53);let lo=0,hi=1;if(collapse(r,0).at(-1)!==1)return 0;for(let i=0;i<25;i++){let a=(lo+hi)/2;if(collapse(r,a).at(-1)===1)lo=a;else hi=a}return lo}
function find(B,bits){const C=lastrow(B,bits),{mu,norm}=gs(B);let best=null;
for(let j=2;j<=18;j++){const sums=B.map(row=>row.slice(0,d).reduce((a,b)=>a+b,0));const t=sums.map(s=>-s*j/(20*d));for(let shift=-3;shift<=3;shift++){const e=[],a=[];for(let i=0;i<k;i++){let v=t[i]+shift*B[i][d]/(20*d);for(let l=0;l<i;l++)v-=mu[i][l]*e[l];a[i]=Math.round(v);e[i]=v-a[i]}let c=abs(C.reduce((s,x,i)=>s+x*BigInt(a[i]),0n));if(c===0n||c>=M)continue;let f=maxFrac(c);if(f===0)continue;let score=Math.log2(f)-logr(c);if(!best||score>best.score)best={c,score,a:f,j,shift}}}
return best}
let current=B,old=data.bits,logs=[],best=null;
for(let i=0;i<41;i++){const next=old-16;let x=transport(current,old,next);let res=lll(x);current=res.B;old=next;if([15,23,31,37,40].includes(i)){try{let v=find(current,old);logs.push({bits:old,minNorm:res.minNorm,maxCoord:Math.max(...current.flat().map(Math.abs)),found:v?{score:v.score,a:v.a,cBits:v.c.toString(2).length,j:v.j,shift:v.shift}:null});if(v&&(!best||v.score>best.score))best={...v,bits:old}}catch(e){logs.push({bits:old,error:String(e)})}}}
console.log(JSON.stringify(logs,null,2));
if(!best)throw Error("no discovery candidate");
console.log(JSON.stringify({multiplier:best.c.toString(),bits:best.bits,multiplierBits:best.c.toString(2).length,approxScore:best.score,a:best.a,j:best.j,shift:best.shift},null,2));
