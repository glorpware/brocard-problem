"""List the first root of unity above 1, with and without exact local valuations."""
import argparse
from bisect import bisect_left
from csv import DictReader, DictWriter
from heapq import heapify, heappop, heappush
from math import factorial, gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLUMNS = ('n', 'first_root', 'first_multiplier', 'first_exact_root',
           'first_exact_multiplier', 'rank_among_nontrivial_roots')


def prime_powers(number):
    """Return the pairwise coprime maximal prime powers of number."""
    powers = []
    for p in range(2, isqrt(number) + 1):
        if p * p > number:
            break
        if number % p == 0:
            q = 1
            while number % p == 0:
                number //= p
                q *= p
            powers.append(q)
    if number > 1:
        powers.append(number)
    return powers


def subsets(terms, period):
    values = [0]
    for term in terms:
        values += [(value + term) % period for value in values]
    return values


def roots_in_order(period, powers):
    """Merge sorted CRT subset sums modulo period without listing all roots."""
    terms = []
    for power in powers:
        complement = period // power
        terms.append((-2 * complement * pow(complement, -1, power)) % period)
    split = len(terms) // 2
    left = subsets(terms[:split], period)
    right = sorted(subsets(terms[split:], period))
    size = len(right)
    rows = []
    for row, value in enumerate(left):
        offset = (1 + value) % period
        first = bisect_left(right, period - offset) % size
        rows.append(((offset + right[first]) % period, row, first, 1))
    heapify(rows)
    while rows:
        root, row, col, used = heappop(rows)
        yield root
        if used < size:
            col = (col + 1) % size
            heappush(rows, ((1 + left[row] + right[col]) % period, row, col, used + 1))


def record(n):
    fact = factorial(n)
    period = fact // 2
    powers = prime_powers(period)
    first = None
    rank = 0
    for root in roots_in_order(period, powers):
        if root < 2:
            continue
        multiplier, remainder = divmod(root**2 - 1, fact)
        assert remainder == 0
        rank += 1
        if first is None:
            first = (root, multiplier)
        if gcd(multiplier, fact) == 1:
            return (n, *first, root, multiplier, rank)
    raise ArithmeticError('The guaranteed root at n!/2−1 was missed.')


def independent_small(n, row):
    from sympy.ntheory import sqrt_mod
    fact = factorial(n)
    roots = sorted(x for x in sqrt_mod(1, fact, all_roots=True) if x > 1)
    exact = next(x for x in roots if gcd((x*x-1)//fact, fact) == 1)
    assert (row[1], row[3], row[5]) == (roots[0], exact, roots.index(exact)+1)


def check_density():
    from fractions import Fraction
    for n in range(4, 8):
        f = factorial(n)
        primes = [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]
        radical = prod(primes)
        eligible = 0
        exact = 0
        for x in range(f*radical):
            quotient, remainder = divmod(x*x-1, f)
            if remainder == 0:
                eligible += 1
                exact += gcd(quotient, f) == 1
        assert eligible == radical * 2**(1+len(primes))
        assert Fraction(exact, eligible) == prod(Fraction(p-1,p) for p in primes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the supplied table')
    args = parser.parse_args()
    path = HERE / 'records.csv'
    indices = list(range(4, 121)) + [125, 130, 135, 140, 145, 150]
    results = []
    for n in indices:
        row = record(n)
        if n <= 50:
            independent_small(n, row)
        results.append(row)
    check_density()
    if args.write:
        with path.open('w', newline='') as file:
            writer = DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(dict(zip(COLUMNS, row)) for row in results)
    else:
        with path.open() as file:
            assert results == [tuple(int(values[c]) for c in COLUMNS) for values in DictReader(file)]
    assert [r[0] for r in results if r[2] == 1] == [4, 5, 7]
    assert all(results[i][1] <= results[i+1][1] for i in range(len(results)-1))
    print('Checked', len(results), 'factorial indices. Independent complete CRT check through 50.')
    print('Largest rank of an exact-valuation root in the table:', max((r[5],r[0]) for r in results))
    print('Full-period valuation densities checked at n = 4,5,6,7.')


if __name__ == '__main__':
    main()
