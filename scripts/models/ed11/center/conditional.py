"""Numerical Fourier inversion for the two small-prime assignments. Diagnostics only."""
from math import cos, exp, isqrt, log, pi, prod


def primes(bound):
    sieve = bytearray([1])*(bound+1)
    for p in range(2,isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p+1)
    return [p for p in range(5,bound+1) if sieve[p]]


def approximate(head, stop, step, prime_list):
    weights = [log(p)/(p-1) for p in prime_list if p<=head]
    tail_variance = sum((log(p)/(p-1))**2 for p in prime_list if p>head)
    a,b=log(2),log(3)/2
    same,opposite=0.,0.
    cells=round(stop/step)
    for j in range(cells+1):
        t=j*step
        weight=(0.5 if j in (0,cells) else 1)*step/pi
        characteristic=prod(cos(t*v) for v in weights)*exp(-0.5*t*t*tail_variance)
        same+=weight*characteristic*cos(t*(a+b))
        opposite+=weight*characteristic*cos(t*(a-b))
    return same,opposite,same/(same+opposite),(same+opposite)/2


if __name__=='__main__':
    ps=primes(10**6)
    for config in ((500,30,.02),(2000,45,.01)):
        s,o,p,d=approximate(*config,ps)
        print('g(a+b), g(a-b), same-side share, unconditional f(0):',f'{s:.7f}',f'{o:.7f}',f'{p:.7f}',f'{d:.7f}')
