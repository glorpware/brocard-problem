"""Certified upper index for a signed shift with supplied factorization. Example: 2^1000."""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import ceil, isqrt


def first_valuation(q, target):
    """First n for which q^target divides n!, with prime q."""
    lo, hi = 0, q * target
    while hi - lo > 1:
        mid = (lo + hi)//2
        total, power = 0, mid
        while power:
            power //= q
            total += power
        if total >= target:
            hi = mid
        else:
            lo = mid
    return hi


def upper_unit_log(x):
    """Upper bound for log x on [1,2], from a positive atanh series."""
    z = (x-1)/(x+1)
    z2 = z*z
    total, term = Fraction(0), z
    for j in range(24):
        total += term/(2*j+1)
        term *= z2
    return 2*(total + term/(49*(1-z2)))


@lru_cache(maxsize=None)
def upper_log(q):
    b = q.bit_length()-1
    return b*upper_unit_log(Fraction(2)) + upper_unit_log(Fraction(q,1 << b))


def cap(factors):
    if not factors:
        raise ValueError('Supply prime powers for an absolute shift of at least two.')
    upper = Fraction(0)
    threshold = 0
    for q,a in factors.items():
        if q < 2 or a < 1 or any(q % t == 0 for t in range(2,isqrt(q)+1)):
            raise ValueError('Each input must have a prime base and a positive exponent.')
        upper += a * upper_log(q)
        threshold = max(threshold, first_valuation(q,a+1))
    return max(ceil(6*upper), threshold) - 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('factors', nargs='+', help='Prime powers, for instance 2^12 3^2')
    args=parser.parse_args()
    factors={}
    try:
        for token in args.factors:
            parts=token.split('^')
            if len(parts)>2:
                raise ValueError('Use one exponent per prime.')
            q=int(parts[0]); a=int(parts[1]) if len(parts)==2 else 1
            if q in factors:
                raise ValueError('List each prime only once.')
            factors[q]=a
        print('Upper index (inclusive):',cap(factors))
    except ValueError as exc:
        parser.error(str(exc))
