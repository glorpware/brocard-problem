"""Replay the triadic census, add independent dyadic and quintic checks."""
import json
from math import gcd, isqrt, factorial, lcm
import subprocess
import sys
from padic_scan import cap, disc, factors, interpolation, kernel, prime_factors, require, scan, val
from measure_scan import kronecker, measure, parameters


def vp_factorial(n, p):
    e=0
    while n:
        n//=p
        e+=n
    return e


def verify_factorial(n,D,K,c,lo,hi):
    F=factorial(n); x=F; d=1
    for p in range(2,n+1):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):
            continue
        while x%(p*p)==0:
            x//=p*p
        if x%p==0:
            x//=p; d*=p
    require(x==1 and d==D,'factorial split mismatch')
    from math import comb
    def T(j):
        return sum(comb(j,2*i)*c**(j-2*i)*(c*c-1)**i for i in range(j//2+1))
    require(T(K)==lo and T(K+1)==hi and lo*lo<=F+1<hi*hi,'height mismatch')


def alt_direct(delta,p,t,exe):
    args=parameters(delta,p,t); F=args[2]*args[3]; c=args[-1]+1
    while gcd(c,F)!=1 or kronecker(delta,c)!=-1:
        c+=1
    args[-1]=c
    return int(subprocess.check_output([exe,'direct'],input=' '.join(map(str,args))+'\n',text=True))


def narrow(delta):
    root=isqrt(delta); states={}
    def add(a,b):
        r=delta-b*b
        if r%(4*a) or gcd(a,b,r//(4*a))!=1 or (2*a+b)**2<=delta or (2*a>b and (2*a-b)**2>=delta):
            return
        k=(b+root)//(2*a); nb=2*a*k-b; na=(delta-nb*nb)//(4*a)
        states[a,b]=na,nb
    for a in range(1,root+1):
        for b in range(root+1):
            add(a,b)
    original=states.copy();states.clear()
    for b in range(root+1):
        r=delta-b*b
        if r%4==0:
            for a in range(1,isqrt(r//4)+1):
                if (r//4)%a==0:
                    add(a,b);add(r//(4*a),b)
    require(original==states and set(states)==set(states.values()),'reduced state mismatch')
    def orbits(step):
        unseen=set(states); result=[]
        while unseen:
            x=min(unseen); cur=x; cycle=[]
            while cur in unseen:
                unseen.remove(cur);cycle.append(cur)
                cur=states[cur]
                if step==2:cur=states[cur]
            require(cur==x,'not cycle')
            result.append(cycle)
        return result
    cycles=orbits(1); two=orbits(2); h=sum(1 if len(c)%2 else 2 for c in cycles)
    require(h==len(two),'class counts disagree')
    return {'disc':delta,'hplus':h,'cycles':cycles}


def main(moments,measure_exe,source):
    rows=json.load(open(source,encoding='utf-8'));checks=0
    for r in rows:
        verify_factorial(r['n'],r['D'],r['K'],r['c'],int(r['T_K']),int(r['T_K1']))
        for t,x in r['residues']:
            require(measure(r['delta'],3,t,measure_exe)==x,'triadic mismatch')
            checks+=1
    dyadic=[]
    for r in rows[:14]: # n=4..17
        n,D,delta,K=r['n'],r['D'],r['delta'],r['K']
        u=vp_factorial(n,2)//2; g=len(prime_factors(delta))-2
        for t in range(1,11):
            x=measure(delta,2,t,measure_exe)
            if x:break
        require(x!=0 and x==alt_direct(delta,2,t,measure_exe),'dyadic mismatch')
        ell=val(x,2); B=2**max(0,u+g-ell)
        dyadic.append(dict(n=n,u=u,g=g,t=t,residue=x,ell=ell,B=B,K=K))
    quintic=[]
    for n in (15,16):
        r=rows[n-4];delta,D,K=r['delta'],r['D'],r['K'];w=vp_factorial(n,5)//2
        x=measure(delta,5,1,measure_exe)
        require(x!=0 and x==interpolation(delta,5,1,2,moments,'crt')==interpolation(delta,5,1,4,moments,'crt'),'quintic mismatch')
        B=5**max(0,w-val(x,5)-int(D%5!=0))
        quintic.append(dict(n=n,w=w,t=1,residue=x,B=B,K=K))
    classes=[narrow(d) for d in (5,20,77,308)]
    require([a['hplus'] for a in classes]==[1,1,2,2],'small class numbers')
    # hplus(5)=1. At D77, index e=(2-chi_77(2))*hplus(77)/hplus(308)=3.
    e6=3*classes[0]['hplus']//classes[1]['hplus']; e=3*classes[2]['hplus']//classes[3]['hplus'];require(e6==e==3,'order index')
    overshoots={6:rows[2]['v']+val(classes[0]['hplus'],3)-val(e6,3)-1-rows[2]['ell'],11:rows[7]['v']+val(classes[2]['hplus'],3)-val(e,3)-1-rows[7]['ell']}
    require(all(v<0 for v in overshoots.values()),'overshoot failure')
    results=[]
    for r in rows:
        n,K=r['n'],r['K']; B=lcm(r['B'] or 1,*(x['B'] for x in dyadic+quintic if x['n']==n))
        results.append(dict(n=n,K=K,combined=B,overshoot=overshoots.get(n),excluded=B>K or n in overshoots))
    require([r['n'] for r in results if not r['excluded']]==[4,5,7],'unexpected survivors')
    return dict(triadic_rows=len(rows),triadic_measure_checks=checks,dyadic=dyadic,quintic=quintic,narrow=classes,results=results)


if __name__=='__main__':
    print(json.dumps(main(sys.argv[1],sys.argv[2],sys.argv[3]),indent=2))
