"""Independent all-index inputs for the signed-shift upper bound."""
from math import factorial, isqrt
from index_cap import cap, first_valuation

# Test all possible powers via a separate binary-search root implementation.
def root(x,k):
    lo,hi=0,1 << ((x.bit_length()+k-1)//k)
    while lo < hi:
        mid=(lo+hi+1)//2
        if mid**k <= x:
            lo=mid
        else:
            hi=mid-1
    return lo


def check():
    holes=[]
    for n in range(100):
        f=factorial(n)
        h=1 << ((n+3)//4)
        assert f-h > -8
        for k in range(3,(f+h).bit_length()):
            for m in range(max(2,1+root(max(0,f-h-1),k)),1+root(f+h,k)):
                if abs(m**k-f)>=2:
                    holes.append((n,m**k-f,m,k))
    assert holes==[(3,2,2,3)]
    # Strip away every 1 mod 4 prime factor using the smallest prime divisor of each j.
    bound=27182
    smallest=list(range(bound+1))
    for q in range(2,isqrt(bound)+1):
        if smallest[q]==q:
            for j in range(q*q,bound+1,q):
                if smallest[j]==j:
                    smallest[j]=q
    f,mass_sq=1,1
    exceptions=[]
    for n in range(1,bound+1):
        t,part=n,1
        while t>1:
            q=smallest[t]
            if q%4==1:
                part*=q
            t//=q
        f*=n
        mass_sq*=part*part
        if f <= 4*mass_sq*(1<<((n+3)//4)):
            exceptions.append(n)
    assert exceptions==[1,2,3,5]
    assert cap({2:1000})==4158
    for q in (2,3,5,7,11,13):
        for a in range(1,21):
            j=first_valuation(q,a)
            assert factorial(j)%(q**a)==0 and factorial(j-1)%(q**a)!=0
    print('Finite exponential comparison excludes 100..27182. Small-index power check:',holes)
    print('Upper index for either sign of 2^1000:',cap({2:1000}))


if __name__=='__main__':
    check()
