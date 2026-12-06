"""Exact necessary condition for Pell index divisible by two, standard library only."""
from argparse import ArgumentParser
from collections import Counter
from csv import DictWriter
from math import factorial, isqrt
from pathlib import Path


def smallest_prime_factors(limit):
    smallest = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if smallest[p] == p:
            for m in range(p * p, limit + 1, p):
                if smallest[m] == m:
                    smallest[m] = p
    return smallest


def factors(value, smallest):
    while value > 1:
        prime = smallest[value]
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        yield prime, exponent


def large_enough(t, f):
    if t < 2:
        return False
    bits = t.bit_length()
    # 2^(4b-3) <= 2*t^4 <= 4*t^2*(t^2-1) < 2^(4b+2).
    if f.bit_length() <= 4 * bits - 3:
        return True
    if f.bit_length() > 4 * bits + 2:
        return False
    return 4 * t**2 * (t**2 - 1) >= f


def direct_check(n, odd_root, e2):
    expected = 1
    for prime in range(3, n + 1, 2):
        if any(prime % d == 0 for d in range(3, isqrt(prime) + 1, 2)):
            continue
        quotient = factorial(n)
        total = 0
        while quotient % prime == 0:
            total += 1
            quotient //= prime
        if total % 2 == 0:
            expected *= prime ** (total // 2)
    assert expected == odd_root
    assert e2 == n - n.bit_count()


def evaluate(limit, path):
    smallest = smallest_prime_factors(limit)
    exponents = [0] * (limit + 1)
    f = odd_root = 1
    segments = Counter()
    with Path(path).open("w", newline="") as output:
        fields = ["n", "v2_factorial", "t_bound_bits", "even_index_capacity_possible"]
        table = DictWriter(output, fieldnames=fields)
        table.writeheader()
        for n in range(1, limit + 1):
            f *= n
            for prime, jump in factors(n, smallest):
                old = exponents[prime]
                new = old + jump
                exponents[prime] = new
                if prime > 2:
                    if old % 2 == 0:
                        odd_root //= prime ** (old // 2)
                    if new % 2 == 0:
                        odd_root *= prime ** (new // 2)
            if n < 4:
                continue
            e2 = exponents[2]
            if e2 >= 4 and e2 % 2 == 0:
                tmax = odd_root << ((e2 - 2) // 2)
            elif e2 >= 5:
                tmax = odd_root
            else:
                tmax = 0
            possible = large_enough(tmax, f)
            if n <= 100:
                direct_check(n, odd_root, e2)
                assert possible == (tmax >= 2 and 4*tmax**2*(tmax**2-1) >= f)
                if any(4*t**2*(t**2-1) == f for t in range(2, 2000)):
                    assert possible
            table.writerow(dict(n=n, v2_factorial=e2, t_bound_bits=tmax.bit_length(),
                                even_index_capacity_possible=int(possible)))
            segments["survives" if possible else "excluded"] += 1
    return segments


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=20000)
    parser.add_argument("--output", default="index_two_capacity.csv")
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("limit must be at least four")
    print(dict(evaluate(args.limit, args.output)))
