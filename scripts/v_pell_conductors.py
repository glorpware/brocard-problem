"""Exact greedy support-test conductors, with two valuation calculations."""

import argparse
from collections import Counter
from math import factorial, prod

from v_cubic_kernel import legendre, primes_sieve, primes_trial


def prefix_direct(n: int, ps: list[int]) -> tuple[int, ...]:
    """Use n!, Legendre floors and the square of the supported product."""
    vals = [(p, legendre(n, p)) for p in ps if p <= n]
    f = factorial(n)
    w = prod(p**e for p, e in vals if e % 2)
    selected = []
    for p, e in vals:
        if w*w > 4*f:
            break
        if e % 2 == 0:
            w *= p**e
            selected.append(p)
    assert w*w > 4*f
    return tuple(selected)


def scan(first: int, last: int) -> dict:
    """Incremental factors plus quotient comparison versus direct products."""
    ps = primes_sieve(last)
    assert ps == primes_trial(last)
    es = {p: legendre(first-1, p) for p in ps}
    odd = prod(p**e for p, e in es.items() if e % 2)
    even = prod(p**e for p, e in es.items() if e % 2 == 0)
    counts = Counter()
    max_prime = max_d = 0
    max_prime_at = max_d_at = 0
    for n in range(first, last+1):
        rem = n
        changes = {}
        for p in ps:
            if p*p > rem:
                break
            while rem % p == 0:
                rem //= p
                changes[p] = changes.get(p, 0) + 1
        if rem > 1:
            changes[rem] = changes.get(rem, 0) + 1
        for p, v in changes.items():
            e = es[p]
            if e % 2:
                odd //= p**e
            else:
                even //= p**e
            e += v
            es[p] = e
            if e % 2:
                odd *= p**e
            else:
                even *= p**e
        w, r = odd, even
        selected = []
        for p in ps:
            if w > 4*r:
                break
            if p > n:
                raise ArithmeticError('prefix exhausted')
            e = es[p]
            if e % 2 == 0:
                power = p**e
                w *= power
                r //= power
                selected.append(p)
        assert w > 4*r
        if tuple(selected) != prefix_direct(n, ps):
            raise ArithmeticError(f'method mismatch at {n}')
        counts[len(selected)] += 1
        d = prod(selected)
        if d > max_d:
            max_d, max_d_at = d, n
        if selected and selected[-1] > max_prime:
            max_prime, max_prime_at = selected[-1], n
    return {'range': [first,last], 'counts': dict(sorted(counts.items())),
            'max_prime': max_prime, 'first_max_prime_at': max_prime_at,
            'max_d': max_d, 'first_max_d_at': max_d_at}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first', type=int, default=100)
    parser.add_argument('--last', type=int, default=5000)
    args = parser.parse_args()
    if not 100 <= args.first <= args.last:
        parser.error('require 100 <= first <= last')
    print(scan(args.first,args.last))
