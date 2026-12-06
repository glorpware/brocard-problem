"""Find all n>=1, x>=0 with n!+A=x² for a fixed nonsquare integer A."""
import argparse
import json
import sys
from math import isqrt


def factorial_index_bound(offset):
    """Sharp signed gap inequalities apply from n=6. Always include n=1,...,5."""
    if offset >= 0 and isqrt(offset)**2 == offset:
        raise ValueError("A must be a signed nonsquare integer; nonnegative squares are excluded.")
    if offset > 0:
        bound = isqrt(offset // 5)
    else:
        bound = isqrt((9 * abs(offset)) // 11)
    return max(5, bound)


def nonresidue_prime(offset, limit):
    """An odd prime witness p forces n<p, even at the smallest indices."""
    if limit < 3:
        return None
    prime = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if not prime[p]:
            continue
        if p > 2 and pow(offset % p, (p - 1) // 2, p) == p - 1:
            return p
        if p * p <= limit:
            prime[p*p::p] = bytes((limit - p*p) // p + 1)
    return None


def solve(offset, prime_limit=1000):
    """Return the effective bound, optional prime witness, and all solutions."""
    stop = factorial_index_bound(offset)
    if prime_limit < 0:
        raise ValueError("The prime limit must be nonnegative.")
    witness = nonresidue_prime(offset, min(stop, prime_limit))
    if witness is not None:
        stop = witness - 1
    solutions = []
    value = 1
    for n in range(1, stop + 1):
        value *= n
        target = value + offset
        if target >= 0:
            x = isqrt(target)
            if x*x == target:
                solutions.append((n, x))
    return stop, witness, solutions


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("A", type=int, help="integer offset, excluding nonnegative squares")
    parser.add_argument("--prime-limit", type=int, default=1000, metavar="P",
                        help="search odd primes up to P to shorten the range (default 1000; 0 disables)")
    args = parser.parse_args()
    try:
        stop, witness, solutions = solve(args.A, args.prime_limit)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps({"A": args.A, "n_max": stop, "prime_witness": witness,
                      "solutions": [{"n": n, "x": x} for n, x in solutions]}))


if __name__ == "__main__":
    main()
