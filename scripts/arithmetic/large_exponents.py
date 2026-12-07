"""Necessary large-exponent candidates for normalized factorial neighbors."""

import argparse
from math import gcd, isqrt

FILTER_PRIMES = (7, 11, 13, 17)


def valuation(n: int, p: int) -> int:
    """Return the exponent of p in n!."""
    total = 0
    while n:
        n //= p
        total += n
    return total


def prime_factors(n: int) -> list[int]:
    """Distinct prime factors by trial division."""
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def direct(limit: int) -> tuple[int, list[tuple[int, int]]]:
    """Legendre valuations, equality test, then trial factorization."""
    equal = 0
    candidates = []
    for n in range(24, limit + 1):
        a, b, c = valuation(n, 2) - 2, valuation(n, 3), valuation(n, 5)
        if a != 2 * b or a != 4 * c:
            continue
        equal += 1
        threshold = 2 * (n - 1).bit_length()
        for q in prime_factors(c):
            if q > threshold:
                candidates.append((n, q))
    return equal, candidates


def incremental(limit: int) -> tuple[int, list[tuple[int, int]]]:
    """Factor each successive index at 2, 3, 5; independently sieve q."""
    if limit < 24:
        return 0, []
    # The gcd is at most v_5(n!) <= n/4.
    bound = limit // 4
    spf = list(range(bound + 1))
    for p in range(2, isqrt(bound) + 1):
        if spf[p] == p:
            for k in range(p * p, bound + 1, p):
                if spf[k] == k:
                    spf[k] = p
    exps = [-2, 0, 0]
    equal = 0
    candidates: list[tuple[int, int]] = []
    for n in range(2, limit + 1):
        for i, p in enumerate((2, 3, 5)):
            k = n
            while k % p == 0:
                exps[i] += 1
                k //= p
        if n < 24:
            continue
        a, b, c = exps
        if a == 2 * b and a == 4 * c:
            equal += 1
        # No equality hypothesis: independently check the weaker gcd condition.
        g = gcd(gcd(a, b), c)
        threshold = 2 * (n - 1).bit_length()
        factors = []
        while g > 1:
            q = spf[g]
            if q > threshold:
                factors.append(q)
            while g % q == 0:
                g //= q
        candidates.extend((n, q) for q in factors)
    return equal, candidates


def filter_direct(candidates: list[tuple[int, int]]) -> list[int]:
    """Use Legendre exponents and the binary bound on each prime block."""
    counts = []
    for p in FILTER_PRIMES:
        kept = []
        for n, q in candidates:
            e = valuation(n, p)
            if (
                p < q
                and e % q
                and 2 * q * ((p.bit_length() - 1) * e - 1) > (n * (n - 1).bit_length())
            ):
                continue
            kept.append((n, q))
        candidates = kept
        counts.append(len(candidates))
    return counts


def filter_incremental(candidates: list[tuple[int, int]]) -> list[int]:
    """Independently factor successive indices; keep the same exact bound."""
    if not candidates:
        return [0] * len(FILTER_PRIMES)
    survivors = candidates
    counts = []
    for p in FILTER_PRIMES:
        e = 0
        last = 0
        kept = []
        b = p.bit_length() - 1
        for n, q in survivors:
            # Count multiples of each p-power in (last,n], telescoping.
            k = p
            while k <= n:
                e += n // k - last // k
                k *= p
            last = n
            if (
                q <= p
                or e % q == 0
                or 2 * q * (b * e - 1) <= (n * (n - 1).bit_length())
            ):
                kept.append((n, q))
        survivors = kept
        counts.append(len(survivors))
    return counts


def main() -> None:
    """Run both exact enumerations and compare their full candidate lists."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    a = direct(args.limit)
    b = incremental(args.limit)
    if a != b:
        raise RuntimeError("independent candidate enumerations disagree")
    equal, candidates = a
    print("range", 24, args.limit)
    print("equalities", equal)
    print("large candidates", len(candidates))
    print("candidate indices", len({n for n, _ in candidates}))
    print("first ten", candidates[:10])
    print("last ten", candidates[-10:])
    if candidates:
        print("largest q", max(q for _, q in candidates))
    a_counts = filter_direct(candidates)
    b_counts = filter_incremental(b[1])
    if a_counts != b_counts:
        raise RuntimeError("independent filters disagree")
    print("filter survivors", list(zip(FILTER_PRIMES, a_counts, strict=True)))


if __name__ == "__main__":
    main()
