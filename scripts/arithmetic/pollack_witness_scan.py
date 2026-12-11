"""Exact finite prime and signed-offset witness scans, with two methods.
No finite scan asserts an analytic cutoff or a factorial solution.
"""

# --- Imports --- #
import json
from argparse import ArgumentParser
from collections import Counter
from collections.abc import Iterator
from hashlib import sha256
from itertools import zip_longest
from math import isqrt

# --- Helpers --- #


################################################################
def primes_a(n: int) -> Iterator[int]:
    """Yield primes through n from a full sieve."""
    a = bytearray(b"\x01") * (n + 1)
    a[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    p = a.find(b"\x01", 2)
    while p != -1:
        yield p
        p = a.find(b"\x01", p + 1)


################################################################
def primes_b(n: int) -> Iterator[int]:
    """Yield primes through n by independently sieving odd segments."""
    # Independently generate base primes by trial division; odd segmented sieve.
    if n >= 2:
        yield 2
    base = [
        p
        for p in range(3, isqrt(n) + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    ]
    step = 1 << 20
    for lo in range(3, n + 1, 2 * step):
        hi = min(n, lo + 2 * (step - 1))
        count = (hi - lo) // 2 + 1
        a = bytearray(b"\x01") * count
        for p in base:
            start = max(p * p, ((lo + p - 1) // p) * p)
            if start % 2 == 0:
                start += p
            i = (start - lo) // 2
            if i < count:
                a[i::p] = b"\x00" * ((count - 1 - i) // p + 1)
        i = a.find(b"\x01")
        while i != -1:
            yield lo + 2 * i
            i = a.find(b"\x01", i + 1)


################################################################
def prime_rows_a(n: int, cap: int) -> Iterator[tuple[int, int]]:
    """Pair each eligible prime with its first witness from Euler tests."""
    qs = [(q, (q - 1) // 2) for q in primes_a(cap) if q > 2]
    for p in primes_a(n):
        if p % 8 in (5, 7):
            yield (
                p,
                next(
                    (
                        q
                        for q, e in qs
                        if pow(-p, e, q) == q - 1 and pow(-p - 2, e, q) == q - 1
                    ),
                    0,
                ),
            )


################################################################
def masks_b(cap: int) -> Iterator[tuple[int, tuple[bool, ...]]]:
    """Mark residues with two nonsquare neighbours for each odd prime."""
    for q in primes_b(cap):
        if q > 2:
            squares = {x * x % q for x in range(q)}
            yield (
                q,
                tuple(
                    (r - 1) % q not in squares and (r + 1) % q not in squares
                    for r in range(q)
                ),
            )


################################################################
def prime_rows_b(n: int, cap: int) -> Iterator[tuple[int, int]]:
    """Pair each eligible prime with its first witness from residue masks."""
    masks = list(masks_b(cap))
    for p in primes_b(n):
        if p % 8 in (5, 7):
            yield p, next((q for q, mask in masks if mask[(-p - 1) % q]), 0)


################################################################
def prime_scan(n: int, cap: int) -> dict[str, object]:
    """Cross-check prime witness streams and summarize their least witnesses."""
    digest = sha256()
    hist: Counter[int] = Counter()
    exceptions = []
    records = []
    prefix = {}
    best = count = 0
    horizons = iter(h for h in (65535, 1000000, 10000000, 100000000) if h <= n)
    h = next(horizons, None)
    for a, b in zip_longest(prime_rows_a(n, cap), prime_rows_b(n, cap)):
        if a != b or a is None:
            raise AssertionError((a, b))
        p, q = a
        if not q:
            raise AssertionError(("witness cap exhausted", p))
        while h is not None and h < p:
            prefix[h] = [count, digest.copy().hexdigest()]
            h = next(horizons, None)
        count += 1
        hist[q] += 1
        digest.update(f"{p},{q}\n".encode())
        if q >= p:
            exceptions.append([p, q])
        if q > best:
            best = q
            records.append([p, q])
    while h is not None:
        prefix[h] = [count, digest.copy().hexdigest()]
        h = next(horizons, None)
    return {
        "limit": n,
        "cap": cap,
        "count": count,
        "exceptions_q_ge_p": exceptions,
        "max_q": best,
        "records": records,
        "histogram": dict(sorted(hist.items())),
        "sha256": digest.hexdigest(),
        "prefix_count_and_hash": prefix,
        "methods_agree": True,
    }


################################################################
def signed_scan(n: int, cap: int) -> dict[str, object]:
    """Cross-check progression and residue tests for both signs of each shift."""
    qs = [q for q in primes_a(cap) if q > 2]
    if len(qs) > 255:
        raise ValueError("byte index requires at most 255 odd primes")
    size = 2 * n + 1
    a = bytearray(size)
    # Reverse prime order: overwrite each forbidden residue class with its index.
    for i in range(len(qs), 0, -1):
        q = qs[i - 1]
        e = (q - 1) // 2
        for r in range(q):
            if pow(r - 1, e, q) == q - 1 and pow(r + 1, e, q) == q - 1:
                start = (r + n) % q
                if start < size:
                    a[start::q] = bytes([i]) * ((size - 1 - start) // q + 1)
    masks = list(masks_b(cap))
    summaries = {}
    for sign in (-1, 1):
        digest = sha256()
        hist: Counter[int] = Counter()
        specials = best = 0
        records = []
        for k in range(2, n + 1):
            c = sign * k
            i = a[c + n]
            q_a = qs[i - 1] if i else 0
            special = c >= 2 and (
                isqrt(c - 1) ** 2 == c - 1 or isqrt(c + 1) ** 2 == c + 1
            )
            q_b = 0 if special else next((q for q, mask in masks if mask[c % q]), 0)
            if q_a != q_b or (q_a == 0) != special:
                raise AssertionError((c, q_a, q_b, special))
            digest.update(f"{c},{q_a}\n".encode())
            if special:
                specials += 1
            else:
                hist[q_a] += 1
                if q_a > best:
                    best = q_a
                    records.append([c, q_a])
        summaries[str(sign)] = {
            "count": n - 1,
            "specials": specials,
            "max_q": best,
            "records": records,
            "histogram": dict(sorted(hist.items())),
            "sha256": digest.hexdigest(),
        }
    return {"limit": n, "cap": cap, "signs": summaries, "methods_agree": True}


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the prime and signed-shift witness reports as JSON."""
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--prime-limit", type=int, default=10_000_000)
    parser.add_argument("--shift-limit", type=int, default=2_000_000)
    parser.add_argument("--cap", type=int, default=1000)
    args = parser.parse_args()
    if min(args.prime_limit, args.shift_limit, args.cap) < 3:
        parser.error("limits must be at least 3")
    result = {
        "prime_scan": prime_scan(args.prime_limit, args.cap),
        "signed_scan": signed_scan(args.shift_limit, args.cap),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
