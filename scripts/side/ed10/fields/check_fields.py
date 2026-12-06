"""Replay fourth-power distance and modular obstruction examples using integer arithmetic."""
import argparse
import csv
from fractions import Fraction
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHECKPOINTS = {2, 3, 4, 5, 6, 7, 8, 10, 25, 100, 250, 500, 1000, 2500, 5000}


def fourth_root_newton(f):
    x = 1 << ((f.bit_length() + 3) // 4)
    while True:
        y = (3 * x + f // (x*x*x)) // 4
        if y >= x:
            return x
        x = y


def fourth_gaps():
    f = 1
    best = None
    minimizers = []
    rows = []
    below = []
    for n in range(1,5001):
        f *= n
        if n < 2:
            continue
        x = isqrt(isqrt(f))
        if n <= 250:
            assert fourth_root_newton(f) == x
        a, b = x**4, (x+1)**4
        assert a <= f < b
        gap, sign = min((f-a,-1), (b-f,1))
        if not best or gap*best.denominator < best.numerator*n**4:
            best = Fraction(gap, n**4)
            minimizers = []
        if gap*best.denominator == best.numerator*n**4:
            minimizers.append(n)
        if 81*gap <= n**4:
            below.append(n)
        if n in CHECKPOINTS:
            rows.append((n, x if n <= 25 else '', gap if n <= 25 else '',
                         sign, gap.bit_length(), gap % 1000000007))
    assert best == Fraction(1,32) and minimizers == [4] and below == []
    return rows


def prime_list(stop):
    return [p for p in range(2,stop+1) if all(p%q for q in range(2,isqrt(p)+1))]


def modular_examples():
    # Check the local eighth-power example and the shared fourth-power obstruction.
    primes = prime_list(300)
    assert all(16 % p in {pow(b,8,p) for b in range(1,p)} for p in primes if p != 2)
    for a in range(2,251):
        if isqrt(a)**2 == a:
            continue
        ell = next(p for p in primes if p%4==1 and a%p and pow(a,(p-1)//2,p)==p-1)
        assert (a*a)%ell not in {pow(b,4,ell) for b in range(ell)}
    # Direct verification of the Gaussian quadratic character norm and rank branches.
    for q in primes:
        if q < 5 or q%8 not in (1,7):
            continue
        assert pow(2,(q-1)//2,q)==1
        for r in primes:
            if r == q or r%4 != 1:
                continue
            r_is_square = pow(r,(q-1)//2,q) == 1
            q_is_square = pow(q,(r-1)//2,r) == 1
            assert r_is_square == q_is_square


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    if not __debug__:
        parser.error('enable assertions')
    rows = [('n','lower_root_if_n_le_25','nearest_gap_if_n_le_25','shift_sign','gap_bits','gap_mod_1000000007'),*fourth_gaps()]
    path = ROOT/'quartic_checkpoints.csv'
    if args.write:
        with path.open('w', newline='') as out:
            csv.writer(out,lineterminator='\n').writerows(rows)
    with path.open(newline='') as stream:
        assert list(csv.reader(stream)) == [list(map(str,r)) for r in rows]
    modular_examples()
    print('2 ≤ n ≤ 5000: minimum D4(n)/n^4 = 1/32 only at n=4; zero gaps ≤ n^4/81.')
    print('Fourth- and eighth-power local examples verified.')


if __name__ == '__main__':
    main()
