"""Elementary local certificates and exact fourth roots for the effective quartic bound."""
from fractions import Fraction
from math import isqrt


def primes_below(limit):
    sieve = bytearray([1])*limit
    sieve[:2] = bytes(2)
    for k in range(2,isqrt(limit-1)+1):
        if sieve[k]:
            sieve[k*k::k] = bytes((limit-1-k*k)//k+1)
    return [k for k in range(2,limit) if sieve[k]]


def main():
    primes = primes_below(10**6)
    tests = [(p, {i*i % p for i in range(1,p)}) for p in primes if p < 1300 and p%4 == 1]
    remaining = []
    for q in primes:
        if q%8 not in (1,7):
            continue
        if all(q%p in squares for p,squares in tests if 10*p<=9*q):
            remaining.append(q)
    assert len(primes) == 78498 and remaining == []
    reciprocal = sum((Fraction(1,p*p) for p in primes if p <= 1000), Fraction(1,1000))
    assert reciprocal < Fraction(46,100)
    # For q≥10^6, L≥(1−.002) sqrt(.45q), L≥669.
    assert Fraction(2,1000)**2 * Fraction(45,100) * 10**6 > 1
    fraction = 2*Fraction(45,100)*Fraction(998,1000)**2
    density = 1-Fraction(46,100)+(Fraction(1,6)-Fraction(1,669))**2
    assert fraction*density > Fraction(1,2)
    f = 1
    minima = []
    for n in range(1,401):
        f *= n
        a = isqrt(isqrt(f))
        assert a**4<=f<(a+1)**4
        gap = min(f-a**4, (a+1)**4-f)
        if n>=5: assert 9*gap>11*n*n
        if n>=7:
            assert 7*gap>=944*n
            if 7*gap==944*n: minima.append((n,a,gap))
    assert minima == [(7,8,944)]
    print('Survivors below 1,000,000:',remaining,'; exact linear minimum:', minima[0])


if __name__ == '__main__':
    main()
