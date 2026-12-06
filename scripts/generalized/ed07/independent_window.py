"""Independently replay the degree-by-degree finite exclusion ledger."""
from collections import defaultdict
from csv import DictReader
from math import factorial, isqrt
from pathlib import Path

UPPER = 27182


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def candidate_shifts(degree):
    shifts = []
    for a in range(-UPPER//2, UPPER//2 + 1):
        if abs(a) < 2 or (a < 0 and degree % 2 == 0):
            continue
        left, right = 2, abs(a)
        while left <= right:
            mid = (left+right)//2
            test = mid**degree
            if test == abs(a):
                shifts.append(a)
                break
            if test < abs(a):
                left = mid+1
            else:
                right = mid-1
    return shifts


def backward_factorials(p):
    # Wilson gives the final term. Recover earlier terms by modular division.
    inverses = [0, 1] + [0]*(p-2)
    for i in range(2, p):
        inverses[i] = -(p//i)*inverses[p % i] % p
    fs = [0]*p
    fs[-1] = p-1
    for i in range(p-1, 0, -1):
        fs[i-1] = fs[i]*inverses[i] % p
    assert fs[0] == fs[1] == 1
    return fs


def verify():
    with Path(__file__).with_name('window_sieve.csv').open() as file:
        grouped = defaultdict(list)
        for row in DictReader(file):
            grouped[int(row['degree'])].append(tuple(int(row[c]) for c in ('prime','incoming','surviving')))
    # Any k>=3 has an odd prime factor or is divisible by 4.
    degrees = {d for d in range(3, UPPER.bit_length()+1) if 2**d <= UPPER//2 and (d==4 or prime(d))}
    assert set(grouped) == degrees
    total = 0
    for d, tests in grouped.items():
        candidates = {a:list(range(2*abs(a), UPPER+1)) for a in candidate_shifts(d)}
        total += sum(map(len,candidates.values()))
        for p, incoming, surviving in tests:
            assert p > UPPER and prime(p) and (p-1) % d == 0
            assert incoming == sum(map(len,candidates.values()))
            fs = backward_factorials(p)
            # Finite-field cyclicity gives the test; the zero class always survives.
            good = [v == 0 or pow(v,(p-1)//d,p)==1 for v in range(p)]
            for a, indices in candidates.items():
                candidates[a] = [n for n in indices if good[(fs[n]+a) % p]]
            assert surviving == sum(map(len,candidates.values()))
        assert not any(candidates.values())
    for n in range(8):
        low, high = factorial(n)-n//2, factorial(n)+n//2
        assert low >= 0
        for base in range(2, isqrt(high)+1):
            power = base**3
            while power <= high:
                assert power < low
                power *= base
    print(f'Independent Wilson/cyclic-group replay accepted {total:,} initial (index, shift, degree) triples, {sum(map(len,grouped.values()))} sieve rows, zero survivors.')


if __name__ == '__main__':
    verify()
