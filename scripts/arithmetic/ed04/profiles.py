"""Exact dyadic parity witnesses; logarithms are used only for descriptive statistics."""
from bisect import bisect_right
from csv import writer
from math import isqrt, lgamma, log
from pathlib import Path


def primes_below(n):
    prime=bytearray([1])*(n+1)
    prime[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if prime[p]:
            prime[p*p::p]=bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if prime[p]]


def val(n,p):
    e=0
    while n:
        n//=p
        e+=n
    return e


def run(out):
    primes=primes_below(2_000_000)
    with (out/'profile_coverage.csv').open('w',newline='') as f, (out/'witnesses.csv').open('w',newline='') as g:
        summary, witnesses=writer(f),writer(g)
        summary.writerow(['n','s','profiles','occupied_quotient_cells'])
        witnesses.writerow(['n','s','r','prime','quotient'])
        for n in (10_000,100_000,1_000_000):
            for s in range(2,14):
                M=2**s
                T=(M//2)*n
                if (n//4)**2<=T: continue
                count=0
                for r in range(M):
                    j=M+r
                    idx=bisect_right(primes,T//j)-1
                    p=primes[idx]
                    if not T<(j+1)*p:continue
                    assert n<4*p and 2*p<=n and j*p<=T<p*p
                    bits=sum((val(T//2**i,p)%2)<<i for i in range(s))
                    assert bits==r
                    if (n,s) in [(10000,5),(1000000,8)]:
                        witnesses.writerow([n,s,r,p,j])
                    count+=1
                summary.writerow([n,s,M,count])
    with (out/'two_scale.csv').open('w',newline='') as f:
        table=writer(f)
        table.writerow(['n','log_gcd_Dn_D2n_per_n','odd_odd_full_block_mass','weighted00','weighted01','weighted10','weighted11'])
        for n in (1000,10000,100000,1000000):
            joint=[0.0]*4
            kernel=0.0
            for p in primes[:bisect_right(primes,n)]:
                a,b=val(n,p),val(2*n,p)
                k=2*(a%2)+b%2
                joint[k]+=a*log(p)
                if k==3:kernel+=log(p)
            L=lgamma(n+1)
            assert abs(sum(joint)-L)<1e-8*L
            table.writerow([n,kernel/n,joint[3]/L,*(v/L for v in joint)])


if __name__=='__main__':
    run(Path(__file__).resolve().parent)
