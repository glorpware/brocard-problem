"""Two random-dilation models: exact interval geometry and high-precision forecasts."""
from csv import DictWriter
from decimal import Decimal as D, getcontext
from math import factorial, isqrt
from pathlib import Path

getcontext().prec = 115
getcontext().Emin = -999999999
getcontext().Emax = 999999999
HERE = Path(__file__).resolve().parent


def primes_through(n):
    sieve = bytearray([1])*(n+1)
    sieve[:2] = bytes(2)
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]


def deltas(f, q):
    center = D(f).sqrt()
    ends = [1-D(q)/2, 1+D(q)/2]
    return tuple(z/((f+z).sqrt()+center) for z in ends)


def merge(intervals):
    merged = []
    for a,b in sorted(intervals):
        if merged and a<=merged[-1][1]:
            merged[-1] = (merged[-1][0],max(b,merged[-1][1]))
        else:
            merged.append((a,b))
    return merged


def arcs_small(n,q):
    f = factorial(n)
    a,b = deltas(f,q)
    arcs = []
    for r in range(q):
        if (r*r-1)%q:
            continue
        for k in (-1,0,1):
            l,h = D(r+k*q)-b, D(r+k*q)-a
            if max(0,l)<min(q,h):
                arcs.append((max(D(0),l),min(D(q),h)))
    return merge(arcs)


def measure(arcs):
    return sum((b-a for a,b in arcs),D(0))


def joint_eight_nine(q):
    left = arcs_small(8,q)
    right = arcs_small(9,q)
    lifts = [( (a+j*q)/3,(b+j*q)/3) for a,b in right for j in range(3)]
    return sum((max(D(0),min(b,d)-max(a,c))
                for a,b in left for c,d in lifts),D(0))/q


def calculate(limit=150):
    primes = set(primes_through(2048))
    f, q, rho = 1,4,2
    out = {}
    for n in range(1,2049):
        f *= n
        if n in primes:
            q *= n
            rho *= 2
        if n<8:
            continue
        if n>=9:
            assert q*q<4*f   # arc width < Q/sqrt(F) < 2, the minimum gap
        t = isqrt(n+1)
        if t*t==n+1 and t>=4:
            assert (t+1)**2*(q+2)**2<f
        if n>limit:
            continue
        for name,mod,roots in [('spacing',1,1),('factorial_primes',q,rho)]:
            a,b = deltas(f,mod)
            # Rationalized width avoids subtracting similar square roots.
            width = D(mod)/((D(f+1)-D(mod)/2).sqrt()+(D(f+1)+D(mod)/2).sqrt())
            prob = width*roots/mod
            if n==8:
                prob = measure(arcs_small(n,mod))/mod
            out[n,name] = prob
    return out


def records(prob, start, stop, name):
    survival = D(1)
    n = start
    while n<=stop:
        t=isqrt(n+1)
        first = prob[n,name]
        if t*t!=n+1 or n==stop:
            yield n, first, survival*first
            survival*=1-first
            n+=1
            continue
        second = prob[n+1,name]
        both = joint_eight_nine(840) if n==8 and name=='factorial_primes' else D(0)
        yield n, first, survival*first
        yield n+1, second, survival*(second-both)
        survival *= 1-first-second+both
        n+=2


def main():
    pr = calculate()
    with (HERE/'distribution.csv').open('w', newline='') as f:
        writer=DictWriter(f,fieldnames=['model','n','marginal','first_after_7','conditional_n_given_hit_after_7'])
        writer.writeheader()
        for name in ['spacing','factorial_primes']:
            rows=list(records(pr,8,150,name))
            total=sum(z for _,_,z in rows)
            for n,p,z in rows:
                writer.writerow(dict(model=name,n=n,marginal=f'{p:.22E}',first_after_7=f'{z:.22E}',
                                     conditional_n_given_hit_after_7=f'{z/total:.22E}'))
    for name in ['spacing','factorial_primes']:
        for k in [7,10,20,50,100]:
            rows=list(records(pr,k+1,150,name))
            mean=sum(p for _,p,_ in rows)
            total=sum(z for _,_,z in rows)
            print(name,k,'E',f'{mean:.13E}','any',f'{total:.13E}','next first conditional',f'{rows[0][2]/total:.9f}')
        print('n, p:', [(k,f'{pr[k,name]:.8E}') for k in [8,9,10,20,50,100]])
    print('joint8,9 wheel',joint_eight_nine(840))
    assert joint_eight_nine(1)==0
    assert abs(measure(arcs_small(9,840))/840-pr[9,'factorial_primes']) < D('1e-105')


if __name__=='__main__':
    main()
