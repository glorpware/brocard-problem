"""Exact offsets in the quadratic window, plus rational bounds for the analytic proof."""
from csv import DictWriter
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path

def integer_window(n, f):
    lo = isqrt(max(0, f-n*n))
    hi = isqrt(f+n*n)
    for x in range(lo,hi+1):
        a = x*x-f
        if abs(a) <= n*n:
            yield x,a

def square(a):
    return a >= 0 and isqrt(a)**2 == a

def enumerate_window(limit=5000):
    events=[]
    f=1
    for n in range(1,limit+1):
        f *= n
        for x,a in integer_window(n,f):
            events.append((n,x,a))
            if n>=6:
                assert a>0 and square(a)
    return events

def check_bounds():
    # The odd-integer tail beyond 31 is at most sum 1/(4j(j+1)), j>=16.
    primes=[2,3,5,7,11,13,17,19,23,29,31]
    assert sum(Fraction(1,p*p) for p in primes)+Fraction(1,64)<Fraction(465,1000)
    # Polynomials have positive coefficients around the indicated thresholds.
    for h,cost in [(32,0),(1024,4)]:
        assert Fraction(535,1000)*h*h-cost*h>Fraction((h+1)**2,2)
        assert Fraction(70,1000)*h-cost-1>0
    assert 2**20>21**4 and 2*21**4>22**4

if __name__=="__main__":
    check_bounds()
    out=Path(__file__).resolve().parent/"quadratic_window.csv"
    ev=enumerate_window()
    with out.open("w",newline="") as f:
        w=DictWriter(f,fieldnames=("n","root","signed_offset","offset_is_square"))
        w.writeheader()
        for n,x,a in ev:
            w.writerow(dict(n=n,root=x,signed_offset=a,offset_is_square=int(square(a))))
    print("From n=6 through 5000:",[(n,x,a) for n,x,a in ev if n>=6])
