"""Exact finite checks for T6 rational rank padding, not a valuation-bound proof."""
import hashlib
import itertools
import json
from fractions import Fraction
from math import gcd, isqrt, prod, factorial


def primes_sieve(n):
    flags = bytearray(b'\x01') * (n + 1)
    flags[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p::p] = bytes(len(range(p*p, n+1, p)))
    return [p for p in range(2, n+1) if flags[p]]


def primes_trial(n):
    return [p for p in range(2, n+1)
            if all(p % d for d in range(2, isqrt(p)+1))]


def valuation(x, p):
    if x == 0:
        raise ValueError('zero valuation input')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def determinant(a):
    a = [[Fraction(x) for x in row] for row in a]
    result = Fraction(1)
    for j in range(len(a)):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            result = -result
        d = a[j][j]
        result *= d
        for i in range(j+1, len(a)):
            ratio = a[i][j] / d
            a[i] = [x-ratio*y for x,y in zip(a[i], a[j])]
    return result


def fraction_method(p, bases, extra):
    k = len(bases)
    aux = [a for a in primes_sieve(100) if a != p and a not in bases][:extra]
    D = prod(aux)
    alpha = [Fraction(bases[0], D), *map(Fraction, bases[1:]), *map(Fraction, aux)]
    assert len(aux) == extra and gcd(p, D) == 1
    assert max(alpha[0].numerator, alpha[0].denominator) <= bases[0]*D
    assert not aux or max(aux) <= primes_sieve(100)[k+extra]
    matrix = [[valuation(a.numerator, l)-valuation(a.denominator, l)
               for a in alpha] for l in [*bases, *aux]]
    assert determinant(matrix) == 1
    rows = []
    for b in itertools.product((-3, -1, 1, 3), repeat=k):
        w = prod(Fraction(q)**r for q,r in zip(bases,b))
        new = prod(a**r for a,r in zip(alpha, [*b,*([b[0]]*extra)]))
        assert w == new and w != 1 and w.denominator % p != 0
        v = valuation((w-1).numerator, p)
        rows.append([p, list(bases), extra, list(b), v])
    return rows


def modular_method(p, bases, extra):
    aux = tuple(a for a in primes_trial(100) if a not in (*bases,p))[:extra]
    rows = []
    for b in itertools.product((-3, -1, 1, 3), repeat=len(bases)):
        m, v = p, 0
        while True:
            before = prod(pow(q, r, m) for q,r in zip(bases,b)) % m
            first = bases[0] * pow(prod(aux), -1, m) % m
            after = pow(first, b[0], m)
            for q,r in zip(bases[1:], b[1:]):
                after = after * pow(q,r,m) % m
            for a in aux:
                after = after * pow(a,b[0],m) % m
            assert before == after
            if before != 1:
                break
            v += 1
            m *= p
        rows.append([p, list(bases), extra, list(b), v])
    return rows


def scalar_anchors():
    # Rigorous rational bounds for e from its convergent Taylor series.
    lower = sum(Fraction(1, factorial(j)) for j in range(9))
    upper = lower + Fraction(1, factorial(9))*Fraction(10, 9)
    assert Fraction(27, 10) < lower < upper < Fraction(68, 25)
    assert 50 < 7*lower**2 < 7*upper**2 < 52
    # Anchors for ell >= 10; continuation uses monotonic exp(ell)/ell.
    assert lower**10 > 104*10
    assert lower**10 > 6*52*10
    assert Fraction(10,1)/lower**10 < Fraction(1,100)
    assert lower**13 > 400000
    # Anchors for ell >= 14 in the explicit support corollary.
    assert lower**14 > 52*12*14*(6*14+13)
    assert lower**14 > 6*(14+6)
    assert lower**4 > 3
    return 9


def run():
    rows_a, rows_b = [], []
    structures = 0
    for p in primes_trial(31):
        if p < 5:
            continue
        allowed = [q for q in primes_sieve(19) if q != p][:6]
        for k in (1,2,3):
            for bases in itertools.combinations(allowed, k):
                for extra in range(4):
                    rows_a.extend(fraction_method(p,bases,extra))
                    rows_b.extend(modular_method(p,bases,extra))
                    structures += 1
    assert rows_a == rows_b
    # Failure of naive nonzero-exponent padding: 2^2 != 2^2*3^2.
    assert valuation(2**2-1, 5) == 0
    assert valuation((2*3)**2-1, 5) == 1
    return {'structures': structures, 'rows_each_method': len(rows_a),
            'positive_valuations': sum(row[-1] > 0 for row in rows_a),
            'max_valuation': max(row[-1] for row in rows_a),
            'sha256_rows': hashlib.sha256(json.dumps(rows_a,separators=(',',':')).encode()).hexdigest(),
            'scalar_anchor_checks': scalar_anchors(),
            'naive_padding_control': True}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
