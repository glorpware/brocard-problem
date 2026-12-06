"""Recheck the density obstruction examples, structural projection, and CSV consistency."""
import csv
import math
from pathlib import Path
from character_lifts import factor_blocks, pair, primes_up_to, subgroup_check


def records(filename):
    with Path(__file__).with_name(filename).open() as stream:
        return {int(x['n']): x for x in csv.DictReader(stream)}


def odd_part(value):
    return value // (value & -value)


assert odd_part(math.factorial(16)) % 16 == 11
assert odd_part(math.factorial(51)) % 16 == 13
for n, expected_two_exponent in [(787, 780), (4147, 4140)]:
    N = math.factorial(n) // 4
    blocks = factor_blocks(n, primes_up_to(n))
    a, b = pair(1, blocks, N)
    assert b == 2**expected_two_exponent and expected_two_exponent % 60 == 0
    assert a > b and a % 16 == 15 and subgroup_check(blocks, a, b, 60)
    print(f'n={n}, v2(b)={expected_two_exponent}, a mod 16=15, passed local H=60')

lifts = records('lifts.csv')
projections = records('projection.csv')
for n, row in lifts.items():
    for key in ('zero_even_columns', 'projected_dimension', 'prime_blocks'):
        assert projections[n][key] == row[key]
assert sum(int(x['H60']) for x in lifts.values()) == 3
print('overlapping projections agree, and three assignments pass H=60 on 4..350')
