"""Exact elementary and finite inputs to the all-index cubic bound."""
from fractions import Fraction as Q
from math import factorial, isqrt
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def primes(limit):
    flags=bytearray([1])*(limit+1)
    flags[:2]=bytes(2)
    for q in range(2,isqrt(limit)+1):
        if flags[q]:
            flags[q*q::q]=bytes(1+(limit-q*q)//q)
    return [q for q in range(2,limit+1) if flags[q]]


def cube_floor(a):
    assert a>=0
    lo,hi=0,1 << ((a.bit_length()+2)//3)
    while hi-lo>1:
        b=(lo+hi)//2
        if b**3<=a: lo=b
        else: hi=b
    if hi**3<=a: lo=hi
    assert lo**3<=a<(lo+1)**3
    return lo


def all_bases(low,high):
    for sign in (-1,1):
        a,b=(low,high) if sign==1 else (-high,-low)
        if b<8: continue
        a=max(8,a)
        for m in range(cube_floor(a-1)+1,cube_floor(b)+1):
            yield sign*m


def small_solutions():
    signed=[]
    for n in range(100):
        f=factorial(n); g=(100*n)//49
        for m in all_bases(f-g,f+g):
            signed.append((n,m**3-f,m))
    assert signed==[(3,2,2),(4,3,3),(5,5,5),(6,9,9)],signed
    print('All small-index solutions (n,p,cube root):',signed)
    # The theorem also permits trivial bases in its n>=7 exclusion.
    assert factorial(7)-1>Q(100,49)*7


def prime_form():
    ps=primes(100000)
    tests=[r for r in ps if r%3==1 and r<1000]
    surviving=[]
    for q in ps:
        lower=(49*q+99)//100
        if lower>=6 and pow(q,2,9)!=1: continue
        if any(pow(q,(r-1)//3,r)!=1 for r in tests if r<=lower and r<q): continue
        surviving.append(q)
    assert surviving==[2,3,5,7],surviving
    hits=[]
    for q in surviving:
        for n in range((49*q+99)//100,2*q):
            for sign in (-1,1):
                target=factorial(n)+sign*q
                for m in all_bases(target,target):
                    hits.append((n,sign*q,m))
    assert hits==[(3,2,2),(4,3,3),(5,5,5)],hits
    # Every unramified filter used in either d=3 wheel is <=1000.
    assert len(tests)>=43
    for fname in ('power_screen.csv','replay_screen.csv'):
        with (ROOT/fname).open() as f: first=next(csv.DictReader(f))
        assert int(first['degree'])==3 and int(first['prime_survivors'])==0


def constants():
    # Elementary enclosures 3.13<pi<22/7 imply the following zeta and area bounds.
    assert 4*Q(313,100)**2/3>13
    assert Q(22,7)**2/6<Q(165,100)
    assert Q(165,100)*(1-Q(1,4)+Q(1,16))<Q(1341,1000)
    assert 13*Q(49,100)**2*(2-Q(1341,1000)-Q(49,7000))>2
    print('Eisenstein lattice and Dedekind-zeta comparison verified with rational arithmetic.')


if __name__=='__main__':
    small_solutions()
    prime_form()
    constants()
