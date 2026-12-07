"""Screen all odd prime exponents of normalized factorial neighbors."""

import argparse
from array import array
from bisect import bisect_right
from collections import defaultdict
from math import factorial, isqrt

SCALE = 64
Pair = tuple[int, int]


def spf_table(limit: int) -> array[int]:
    """Smallest prime factor table."""
    spf = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for k in range(p * p, limit + 1, p):
                if spf[k] == k:
                    spf[k] = p
    return spf


def odd_factors(n: int, spf: array[int]) -> list[int]:
    """Distinct odd prime factors of a nonnegative exponent."""
    result = []
    while n > 1:
        q = spf[n]
        if q != 2:
            result.append(q)
        while n % q == 0:
            n //= q
    return result


def pointwise(limit: int) -> list[Pair]:
    """Maintain all cube/power-capacity sums by factoring each index."""
    if limit < 4:
        return []
    spf = spf_table(limit)
    weights = {
        p: (p**SCALE).bit_length() - 1 for p in range(2, limit + 1) if spf[p] == p
    }
    exps = array("I", [0]) * (limit + 1)
    masses: dict[int, int] = defaultdict(int)
    active: set[int] = set()
    hits: list[Pair] = []
    lower = 0
    for n in range(2, limit + 1):
        k = n
        touched = set(active)
        while k > 1:
            p = spf[k]
            d = 0
            while k % p == 0:
                k //= p
                d += 1
            old = exps[p]
            new = old + d
            exps[p] = new
            if p == 2 and n >= 4:
                new -= 2
                if n > 4:
                    old -= 2
            lower += (new - old) * weights[p]
            h = weights[p] + 1
            for q in odd_factors(old, spf):
                masses[q] -= old * h
                touched.add(q)
            for q in odd_factors(new, spf):
                masses[q] += new * h
                touched.add(q)
        if n < 4:
            continue
        active = {q for q in touched if 2 * masses[q] + SCALE >= lower}
        hits.extend((n, q) for q in sorted(active))
    return hits


def prime_sieve(limit: int) -> list[int]:
    """Eratosthenes sieve, independent of the smallest-factor table."""
    if limit < 2:
        return []
    flag = bytearray(b"\x01") * (limit + 1)
    flag[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flag[p]:
            flag[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flag[p]]


def factorial_valuation(n: int, p: int) -> int:
    """Legendre sum."""
    result = 0
    while n:
        n //= p
        result += n
    return result


def intervals(limit: int) -> list[Pair]:
    """Sweep prime-specific valuation plateaus, then each exponent's events."""
    if limit < 4:
        return []
    primes = prime_sieve(limit)
    # Largest odd prime factor (different sieve and factorization order).
    lpf = array("I", [0]) * (limit + 1)
    for q in primes:
        if q != 2:
            lpf[q::q] = array("I", [q]) * (limit // q)
    deltas = array("q", [0]) * (limit + 1)
    events: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for p in primes:
        # Derive exact weights using the binary size of p^S, not floating logs.
        lw = (p**SCALE).bit_length() - 1
        h = lw + 1
        power = p
        while power <= limit:
            for n in range(power, limit + 1, power):
                deltas[n] += lw
            power *= p
        for k in range(1, limit // p + 1):
            start = max(4, k * p)
            end = min(limit, (k + 1) * p - 1)
            if start > end:
                continue
            e = k + factorial_valuation(k, p) - (2 if p == 2 else 0)
            # e_p(n!) = k + e_p(k!) when k = floor(n/p).
            rest = e
            while rest > 1 and (q := lpf[rest]):
                weight = e * h
                events[q].append((start, weight))
                events[q].append((end + 1, -weight))
                while rest % q == 0:
                    rest //= q
    lower = array("q", [0]) * (limit + 1)
    running = -2 * SCALE
    for n in range(2, limit + 1):
        running += deltas[n]
        if n >= 4:
            lower[n] = running
    hits: list[Pair] = []
    for q, changes in events.items():
        changes.sort()
        total = 0
        prev = 4
        for n, delta in changes:
            # Between events, capacity is constant and lower log N increases.
            if prev < n and 2 * total + SCALE >= lower[prev]:
                stop = bisect_right(lower, 2 * total + SCALE, prev, n)
                hits.extend((i, q) for i in range(prev, stop))
            total += delta
            prev = n
        if total:
            raise RuntimeError("unbalanced event sweep")
    return sorted(hits)


def direct_filters(hits: list[Pair]) -> tuple[list[Pair], list[Pair]]:
    """Evaluate linear and cyclotomic inequalities by Legendre division."""
    primes = prime_sieve(max((n for n, _ in hits), default=0))
    weights = {p: (p**SCALE).bit_length() - 1 for p in primes}
    linear, cyclo = [], []
    for n, q in hits:
        lower = upper = forced = support = 0
        for p in primes:
            if p > n:
                break
            e = factorial_valuation(n, p) - (2 if p == 2 else 0)
            lw = weights[p]
            h = lw + 1
            lower += e * lw
            upper += e * h
            if p == q or (p - 1) % q == 0:
                support += e * h
            elif e % q:
                forced += e * lw
        if 2 * q * forced <= upper + (2 * q + 1) * SCALE:
            linear.append((n, q))
        if 2 * q * (support + SCALE) >= (q - 1) * (lower - SCALE):
            cyclo.append((n, q))
    return linear, cyclo


def grouped_filters(hits: list[Pair]) -> tuple[list[Pair], list[Pair]]:
    """Group the larger primes by their single-term Legendre quotient."""
    linear, cyclo = [], []
    primes = prime_sieve(max((n for n, _ in hits), default=0))
    weights = [(p**SCALE).bit_length() - 1 for p in primes]
    lower = [0]
    for w in weights:
        lower.append(lower[-1] + w)
    for q in sorted({q for _, q in hits}):
        supp_lo, supp_hi = [0], [0]
        for p, w in zip(primes, weights, strict=True):
            allowed = p == q or (p - 1) % q == 0
            supp_lo.append(supp_lo[-1] + (w if allowed else 0))
            supp_hi.append(supp_hi[-1] + (w + 1 if allowed else 0))
        for n, r in hits:
            if r != q:
                continue
            root = isqrt(n)
            low = high = forced = support = 0
            cut = bisect_right(primes, root)
            for i in range(cut):
                p = primes[i]
                k = n // p
                # The identity e_p(n!) = k + e_p(k!) gives an independent
                # first division, then count the successive p-power multiples.
                e = k - (2 if p == 2 else 0)
                power = p
                while power <= k:
                    e += k // power
                    power *= p
                w = weights[i]
                low += e * w
                high += e * (w + 1)
                if p == q or (p - 1) % q == 0:
                    support += e * (w + 1)
                elif e % q:
                    forced += e * w
            for e in range(1, n // (root + 1) + 1):
                i = bisect_right(primes, max(root, n // (e + 1)))
                j = bisect_right(primes, n // e)
                if i >= j:
                    continue
                mass = lower[j] - lower[i]
                low += e * mass
                high += e * (mass + j - i)
                support += e * (supp_hi[j] - supp_hi[i])
                if e % q:
                    forced += e * (mass - (supp_lo[j] - supp_lo[i]))
            if 2 * q * forced <= high + (2 * q + 1) * SCALE:
                linear.append((n, q))
            if 2 * q * (support + SCALE) >= (q - 1) * (low - SCALE):
                cyclo.append((n, q))
    return sorted(linear), sorted(cyclo)


def residuals(hits: list[Pair]) -> tuple[list[int], list[Pair]]:
    """Exact square-root test and independent unitary-power divisor enumeration."""
    square_hits = []
    power_hits = []
    for n, q in hits:
        f = factorial(n)
        if isqrt(f + 1) ** 2 == f + 1:
            square_hits.append(n)
        blocks = []
        for p in prime_sieve(n):
            e = factorial_valuation(n, p) - (2 if p == 2 else 0)
            if e > 0 and e % q == 0:
                blocks.append(p**e)
        target = f // 4
        candidates = [1]
        for block in blocks:
            candidates += [c * block for c in candidates]
        if any(c * (c + 1) == target or c * (c - 1) == target for c in candidates):
            power_hits.append((n, q))
    return square_hits, power_hits


def main() -> None:
    """Run either or both independent all-exponent capacity scans."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument(
        "--method", choices=("pointwise", "intervals", "both"), default="both"
    )
    args = parser.parse_args()
    if args.method == "pointwise":
        hits = pointwise(args.limit)
        linear, cyclo = direct_filters(hits)
    elif args.method == "intervals":
        hits = intervals(args.limit)
        linear, cyclo = grouped_filters(hits)
    else:
        hits = pointwise(args.limit)
        other = intervals(args.limit)
        if hits != other:
            raise RuntimeError(f"capacity mismatch: {set(hits) ^ set(other)}")
        linear, cyclo = direct_filters(hits)
        if (linear, cyclo) != grouped_filters(other):
            raise RuntimeError("factor-capacity filters disagree")
    counts = {q: sum(r == q for _, r in hits) for q in sorted({q for _, q in hits})}
    both = sorted(set(linear) & set(cyclo))
    print("range", 4, args.limit)
    print("power capacity candidates", len(hits), counts)
    print("largest candidate index", max((n for n, _ in hits), default=None))
    print("noncubic candidates", [(n, q) for n, q in hits if q != 3])
    print("linear survivors", len(linear))
    print("cyclotomic survivors", len(cyclo))
    print("joint survivors", len(both), both)
    print("residual Brown and power hits", residuals(both))


if __name__ == "__main__":
    main()
