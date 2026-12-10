from explore import *
import subprocess
from pathlib import Path

def trim(p):
 p=p[:]
 while len(p)>1 and p[-1]==0:p.pop()
 return p

def add(a,b,scale=1):
 c=a[:] + [0]*max(0,len(b)-len(a))
 for i,v in enumerate(b):c[i]+=scale*v
 return trim(c)

def scale(p,x):return [c*x for c in p]

def setup(k,extra):
 m=k//2; parity=m%2
 n=(m+1)//2;D,z,b=coeff(k);c=D/F(2**m)
 # prod(1-odd^2 u) + 4^m u^m
 p=[1]
 for i in range(1,m+1):p=mul(p,[1,-(2*i-1)**2])
 p[m]+=4**m
 sq=[F(1)]
 for i in range(1,n+extra+1):sq.append(((p[i] if i<len(p) else 0)-sum(sq[j]*sq[i-j] for j in range(1,i)))/F(2))
 W=[0]+[c*x for x in sq[n-1::-1]] if parity else [c*x for x in sq[n::-1]]
 # V^2 target D^2 S F = (D/2^m)^2 S * reversed p
 target=[0]*parity+[c*c*x for x in p[::-1]]
 la=[-c*sq[n+i] if parity or i else F(0) for i in range(extra+1)]
 return W,target,la

def bound(W,target,la,qs,A,k):
 # choose scale to clear nonconstant polynomial part of MR
 d=len(qs)-1
 c=lcm(*(sum(qs[i]*la[i-j] for i in range(j,d+1)).denominator for j in range(1,d+1))) if d else 1
 M=[c*q for q in qs]
 H=[F(0)]*(d+1)
 for i,mi in enumerate(M):
  for j in range(i+1):H[i-j]+=mi*la[j]
 C=H[0];H[0]=0
 assert all(x.denominator==1 for x in H)
 V=add(add(mul(M,W),H,-1),[C],-1)
 E=add(mul(V,V),mul(mul(M,M),target),-1)
 if V[-1]<0:
  M=scale(M,-1);H=scale(H,-1);C=-C;V=scale(V,-1)
 n=len(V)-1; assert len(E)<=n # E degree <= n-1 (unless exact zero)
 S=(2*A+k-1)**2
 den=V[-1]*S**n-sum(abs(v)*S**i for i,v in enumerate(V[:-1]))
 mden=M[-1]*S**d-sum(abs(v)*S**i for i,v in enumerate(M[:-1]))
 if den<=0 or mden<=0:return None
 eps=sum(abs(e)*S**i for i,e in enumerate(E))/den
 # sign certificate for all S>=S0
 sign=0
 if E[-1] and abs(E[-1])*S**(len(E)-1)>sum(abs(e)*S**i for i,e in enumerate(E[:-1])):sign=1 if E[-1]>0 else -1
 low=C if sign==1 else C-eps;high=C if sign==-1 else C+eps
 lo=low.numerator//low.denominator+1
 hi=-(-high.numerator//high.denominator)
 return dict(A=A,d=d,q=qs,c=c,M=M,H=[int(h) for h in H],C=C,eps=eps,lo=lo,hi=hi,count=max(0,hi-lo),sign=sign,E=E,V=V)

def opt_lll(W,target,la,k,A,d,rows=3):
 # construct exact integer lattice representing small weighted linear forms.
 # Objective: evaluate remainder divided by A^2. Normalize by lambda_1.
 # use S0 scaling (powers) and integer entries from rational coefficients.
 # Include weighted forms through ell=rows; q controls via regularizer S^-(rows+1) times max lambda.
 S=(2*A+k-1)**2
 assert len(la)>=d+rows+1
 den=lcm(*(x.denominator for x in la[1:d+rows+1]))
 weights=[max(abs(int(la[j+rows]*den)),1) for j in range(d+1)]
 # weighted coordinates: form_ell * S^(rows+1-ell); plus q norm regularizer mx
 basis=[]
 for j in range(d+1):
  v=[int(den*la[ell+j])*S**(rows+1-ell) for ell in range(1,rows+1)]
  v.extend(weights[j]*int(i==j) for i in range(d+1));basis.append(v)
 payload=f"{len(basis)} {len(basis[0])}\n"+"\n".join(" ".join(map(str,row)) for row in basis)+"\n"
 R=[list(map(int,row.split())) for row in subprocess.run([str(Path(__file__).with_name("lll_fast"))],input=payload,text=True,check=True,capture_output=True).stdout.splitlines()]
 out=[]
 for row in R:
  qs=[int(x)//w for x,w in zip(row[rows:],weights)]
  while len(qs)>1 and qs[-1]==0:qs.pop()
  if qs[-1]<0:qs=scale(qs,-1)
  o=bound(W,target,la,qs,A,k)
  if o:out.append(o)
 return sorted(out,key=lambda o:o['count'])

if __name__=='__main__':
 import sys,time
 k=int(sys.argv[1]) if len(sys.argv)>1 else 46
 W,t,la=setup(k,18)
 print('k',k,'D',2**v2(factorial(k)), 'Lambda first', [(str(x)[:120],x.denominator) for x in la[:6]],flush=True)
 for A in [10**i for i in range(4,13)]:
  print('A',A,flush=True)
  for d in range(1,5):
   try:
    os=opt_lll(W,t,la,k,A,d,rows=d+1)
    if os:
     o=os[0];print('degree',d,'count',o['count'],'sign',o['sign'],'c',o['c'],'q',o['q'],'eps',float(o['eps']),flush=True)
   except Exception as e: print('ERR',d,type(e).__name__,str(e)[:80],flush=True)
