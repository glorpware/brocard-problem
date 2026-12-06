"""Independent verifier for the 10,000-index frontier using a segmented sieve and Jacobi symbols."""
from csv import DictReader
from functools import lru_cache
from math import factorial, isqrt, prod
from pathlib import Path

BASE = 10**15
HERE = Path(__file__).resolve().parent


def primes_in_interval(lo, hi):
    """Exact primality by a narrow classical sieve with factors through sqrt(hi)."""
    limit = isqrt(hi)
    small = bytearray([1]) * (limit+1)
    small[:2] = bytes(2)
    for i in range(2, isqrt(limit)+1):
        if small[i]:
            small[i*i::i] = bytes((limit-i*i)//i+1)
    strip = bytearray([1]) * (hi-lo+1)
    # Each entry flagged in the small sieve is prime. hi-lo is under 12000 for these data.
    p = small.find(b'\x01', 2)
    while p >= 0:
        start = max(p*p, ((lo+p-1)//p)*p)-lo
        if start<len(strip):
            strip[start::p] = bytes((len(strip)-1-start)//p+1)
        p = small.find(b'\x01', p+1)
    return {lo+i for i,is_prime in enumerate(strip) if is_prime}


def jacobi(a, n):
    """Binary reciprocity algorithm, independent of modular exponentiation."""
    assert n>0 and n%2==1
    a %= n
    sign = 1
    while a:
        while a%2==0:
            a //= 2
            if n%8 in (3, 5):
                sign = -sign
        if a%4==n%4==3:
            sign = -sign
        a, n = n%a, a
    return sign if n==1 else 0


@lru_cache(maxsize=None)
def factorial_checkpoint(k):
    return factorial(k*64)


def tail_product(n, p):
    """The exact positive factorial d! gives the complementary Wilson product, including sign."""
    d = p-n-1
    assert d>=0
    block = d//64
    integer = factorial_checkpoint(block)*prod(range(block*64+1, d+1))
    return (-integer if d%2 else integer)%p


def verify(rows):
    indices = [BASE+int(r['n_offset']) for r in rows]
    witnesses = [BASE+int(r['p_offset']) for r in rows]
    assert len(indices)==10000 and sorted(indices)==list(range(BASE+1, BASE+10001))
    first_n, first_p = BASE+1, BASE+91
    primes = primes_in_interval(min(min(witnesses),first_n+1),max(max(witnesses),first_p))
    assert {p for p in primes if first_n<p<=first_p}=={BASE+37, first_p}
    assert set(witnesses)<=primes
    for r,n,p in zip(rows,indices,witnesses):
        residue = int(r['residue'])
        assert 0<residue<p and n<p
        c = tail_product(n,p)
        # n! c = -1. Also (n!+1) c² = c(c-1), which has the same square class.
        assert (residue-1)*c%p == p-1
        assert jacobi(c*(c-1),p)==-1
    earlier = BASE+37
    earlier_c = tail_product(first_n,earlier)
    assert jacobi(earlier_c*(earlier_c-1),earlier)==1
    c = tail_product(first_n,first_p)
    a = 6675156026354
    assert (a-1)*c%first_p==first_p-1 and jacobi(c*(c-1),first_p)==-1
    print(f'{len(indices)} indices and {len(set(witnesses))} different witness primes verified; first-index least excluding prime {first_p}.')


if __name__=='__main__':
    with (HERE/'frontier.csv').open() as stream:
        verify(list(DictReader(stream)))
