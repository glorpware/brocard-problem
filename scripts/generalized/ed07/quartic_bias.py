"""Factorial bias modulo 4 and a rational certificate for C4 > log(4)."""
from csv import writer
from functools import lru_cache
from fractions import Fraction as Q
from math import fsum, isqrt, log
from pathlib import Path

S=1<<70


def primes(n):
    marks=bytearray([1])*(n+1)
    marks[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if marks[p]:
            marks[p*p::p]=bytes((n-p*p)//p+1)
    return [i for i in range(2,n+1) if marks[i]]


def unit_log(x):
    # 1 <= x <= 2; sum 2*(u + u^3/3 + ...) with positive terms and geometric tail.
    u=(x-1)/(x+1)
    length=24
    start=2*sum(u**(2*j+1)/(2*j+1) for j in range(length))
    err=2*u**(2*length+1)/((2*length+1)*(1-u*u))
    return start, start+err


L2,U2=unit_log(Q(2))


@lru_cache(maxsize=None)
def log_interval(x):
    b=x.bit_length()-1
    lo,hi=unit_log(Q(x,2**b))
    return Q(((lo+b*L2)*S).__floor__(),S), Q(((hi+b*U2)*S).__ceil__(),S)


def certify():
    # Each complete pair in beta' gives a lower partial sum. Beta's upper
    # partial sum ends at term 1/1001 with positive sign.
    derivative=Q(0)
    beta=Q(1)
    for j in range(1,251):
        a,b=4*j-1,4*j+1
        derivative+=log_interval(a)[0]/a-log_interval(b)[1]/b
        beta+=Q(1,b)-Q(1,a)
    assert derivative>0 and beta>0
    prime_sum=sum(2*log_interval(p)[0]/(p*p-1) for p in primes(1001) if p%4==3)
    lower=L2+derivative/beta+prime_sum
    assert lower>Q(139,100)>2*U2
    print('Exact rational certification: C4 > 1.39 > log(4).')


def main():
    certify()
    primary=primes(10**6)
    def v(n,p):
        e=0
        while n:
            n//=p
            e+=n
        return e
    with Path(__file__).with_name('quartic_bias.csv').open('w',newline='') as fp:
        table=writer(fp)
        table.writerow(['n','log_factorial_over_T1_squared_div_n'])
        for n in [10,20,50,100,200,500,1000,5000,10000,100000,1000000]:
            mass=fsum(((-1 if p%4==1 else 1)*v(n,p)*log(p)) for p in primary if p<=n)
            table.writerow([n,f'{mass/n:.12f}'])
    # Midpoint of the first alternating remainder gives a fast numerical illustration.
    j=15000
    dd=fsum((-1)**(i+1)*log(2*i+1)/(2*i+1) for i in range(j))
    dd+=(-1)**(j+1)*log(2*j+1)/(2*(2*j+1))
    beta=fsum((-1)**i/(2*i+1) for i in range(j))+(-1)**j/(2*(2*j+1))
    value=log(2)+dd/beta+fsum(2*log(p)/(p*p-1) for p in primary if p%4==3)
    print('Illustrative truncation at prime cutoff one million:',f'{value:.8f}')


if __name__=='__main__':
    main()
