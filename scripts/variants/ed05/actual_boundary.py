"""Exact arithmetic for the lower-square constant and the signed-offset boundary."""
from fractions import Fraction
from math import isqrt, prod


def analytic_constants():
    primes = [q for q in range(2, 1001) if all(q % j for j in range(2, isqrt(q)+1))]
    small = [p for p in primes if p <= 17]
    c = prod(1-Fraction(1,p*p) for p in small)
    c -= sum(Fraction(1,p*p) for p in primes if p>17) + Fraction(1,1000)
    C = 2*prod(1+Fraction(1,p) for p in small)
    assert c > Fraction(3,5) and C < 7
    # At h>=2048, (8/15)h² - 19h > (h+1)²/2.
    assert Fraction(1,30)*2048 > 21
    assert 9*2**45 > 11*46**4 and 2*46**4 > 47**4
    assert Fraction(11,9)<Fraction(10,9)**2


def verify_actual():
    F = 1
    meetings = []
    least = None
    argmin = []
    for n in range(1, 2048):
        F *= n
        if n<6:
            continue
        lower = isqrt(F)
        ratio = Fraction(F-lower**2,n*n)
        if least is None or ratio<least:
            least,argmin=ratio,[n]
        elif ratio==least:
            argmin.append(n)
        radius=11*n*n//9
        lo=isqrt(F-radius)
        hi=isqrt(F+radius)
        for x in range(lo,hi+1):
            d=x*x-F
            if abs(d)>radius:
                continue
            if d<0 or isqrt(d)**2!=d:
                meetings.append((n,x,d))
    assert meetings==[(6,26,-44)]
    assert least==Fraction(11,9) and argmin==[6]
    print('Through 2047, unique nonsquare signed offset with 9|d| <= 11n^2:',meetings)
    print('Minimum ratio for the lower square:',least,'at',argmin)

if __name__=='__main__':
    analytic_constants()
    verify_actual()
