"""Replay the finite mass inequalities with segmented factorization and outward integer rounding."""
from math import factorial,isqrt,prod
from pathlib import Path
import argparse
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent

def primes(n):
    flags=bytearray([1])*(n+1)
    flags[:2]=bytes(2)
    for q in range(2,isqrt(n)+1):
        if flags[q]: flags[q*q::q]=bytes(1+(n-q*q)//q)
    return [q for q in range(2,n+1) if flags[q]]


def components(limit,mod):
    small=primes(isqrt(limit))
    for lo in range(1,limit+1,32768):
        hi=min(limit+1,lo+32768)
        rem=list(range(lo,hi)); parts=[1]*len(rem)
        for q in small:
            if q*q>=hi: break
            for j in range((-lo)%q,hi-lo,q):
                z=rem[j];orig=z
                while z%q==0: z//=q
                rem[j]=z
                if q%mod==1: parts[j]*=orig//z
        for z,h in zip(rem,parts):
            yield h*z if z%mod==1 else h


def checks(limit,degree):
    unit=1<<100; lower=unit; exp=0
    exceptions=[]
    for n,t in enumerate(components(limit,4 if degree==4 else 6),1):
        if degree==4:
            lower=lower*n//(2*t*t); target=4*unit
        else:
            lower=lower*n*n//(4*t**3); target=108*unit
        assert lower>0
        if lower.bit_length()>900: lower>>=512; exp+=512
        if lower.bit_length()<300 and exp>=512: lower<<=512; exp-=512
        if exp<=target.bit_length() and lower<<exp<=target: exceptions.append(n)
    assert exceptions==([1,2,3,4,5,6,7,17] if degree==4 else [1,2,3,4,5,7,8]),exceptions[:30]
    return exceptions


def root(z,r):
    lo=0;hi=1<<((z.bit_length()+r-1)//r)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**r<=z:lo=m
        else:hi=m-1
    return lo


def small():
    count=0
    for n in range(100):
        F=factorial(n); H=2**n
        for k in range(3,(F+H).bit_length()):
            for sign in ((1,-1) if k%2 else (1,)):
                low,high=(F-H,F+H) if sign>0 else (-F-H,H-F)
                if high<8:continue
                for m in range(max(2,1+root(max(0,low-1),k)),1+root(high,k)):
                    gap=abs(sign*m**k-F)
                    if gap<2:continue
                    # All hits happen early, so trial factorization is cheap.
                    z=gap; unlocked=False
                    for q in range(2,isqrt(z)+1):
                        if z%q:continue
                        power=1
                        while z%q==0:z//=q;power*=q
                        unlocked |= F%(power*q)!=0
                    if z>1:unlocked |= F%(z*z)!=0
                    assert unlocked,(n,m,k,gap)
                    count+=1
    return count


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--quick',action='store_true')
    args=parser.parse_args()
    print('Small-index cases checked:',small())
    print('Cubic mass exceptions:',checks(27182,3))
    print('Quartic mass exceptions:',checks(27182 if args.quick else 6000000,4))
    with tempfile.TemporaryDirectory() as tmp:
        binary=Path(tmp)/'finite'
        subprocess.run(['c++','-O3','-std=c++17',str(HERE/'finite.cpp'),'-o',str(binary)],check=True)
        subprocess.run([str(binary)],check=True)
