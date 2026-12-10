"""Eisenstein norm-power tower: exact necessary tests, not a general proof."""

# --- Imports --- #
import argparse
import sys
from collections import Counter
from functools import cache, lru_cache
from math import factorial, prod
from typing import TypedDict

from v_cubic_kernel import col_kernel, legendre, primes_sieve, primes_trial, row_kernel

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Types --- #


################################################################
class TowerSurvey(TypedDict):
    """Counts for each tower level and indices surviving the survey."""

    range: list[int]
    counts: dict[str, int]
    unresolved: list[int]


# --- Helpers --- #


################################################################
def row_ok(p: int, k: int) -> bool:
    """The norm-one torus has order divisible by 2k."""
    return p > 3 and (p - (1 if p % 3 == 1 else -1)) % (2 * k) == 0


################################################################
@cache
def min_gcd(kind: int, e: int, k: int, bit: bool, bad: bool) -> int | None:
    """Enumerate gcd exponents and primitive allocations (kind 3, 1, 2)."""
    vals = []
    for t in range(e // 3 + 1):
        r = e - 3 * t
        if kind == 3:
            if k == 1 and r == 0 and bit:
                vals.append(t)
            if r >= 2 and not bit:
                vals.append(t + r - 1)
        else:
            if not bit and (r == 0 or not bad):
                vals.append(t + r)
            if kind == 1 and r > 0 and r % k == 0 and bool(r // k % 2) == bit:
                vals.append(t)
    return min(vals) if vals else None


################################################################
@cache
def min_linear(kind: int, e: int, k: int, bit: bool, bad: bool) -> int | None:
    """Independently enumerate linear exponents i=v_p(x+y)."""
    for i in range(e + 1):
        q = e - i
        if kind == 3:
            if k == 1 and bit and 2 * i == q:
                return i
            if not bit and q % 2 and 2 * i > q:
                return i
        elif 2 * i >= q:
            if not bit and q % 2 == 0 and (2 * i == q or not bad):
                return i
        elif kind == 1:
            r = q - 2 * i
            if r % k == 0 and bool(r // k % 2) == bit:
                return i
    return None


################################################################
@cache
def can_norm(e: int, k: int) -> bool:
    """Whether some positive primitive norm exponent is possible."""
    return any(r % 3 == e % 3 for r in range(k, e + 1, k))


################################################################
@cache
def can_odd(e: int, k: int) -> bool:
    """Whether the kth root of the norm can have odd valuation."""
    return any(r % 3 == e % 3 for r in range(k, e + 1, 2 * k))


# --- Computation --- #


################################################################
def survey(first: int, last: int, max_power: int = 64) -> TowerSurvey:
    """Check every support at every visited level by two exact methods."""
    ps = primes_sieve(last)
    assert ps == primes_trial(last)
    cols = [p for p in ps if p == 3 or p % 3 == 1]
    rows = [p for p in ps if p > 3]
    cb = {p: 1 << j for j, p in enumerate(cols)}
    rb = {p: 1 << j for j, p in enumerate(rows)}
    row_bits = {
        p: sum(cb[q] for q in cols if pow(q, (p - 1) // 2, p) == p - 1) for p in rows
    }
    col_bits = dict.fromkeys(cols, 0)
    for p in rows:
        squares = {j * j % p for j in range(1, (p + 1) // 2)}
        for q in cols:
            if q != p and q % p not in squares:
                col_bits[q] |= rb[p]

    ################################################################
    @lru_cache(maxsize=2048)
    def kernels(cm: int, rm: int) -> set[int]:
        rs = [p for p in rows if rb[p] & rm]
        cs = [q for q in cols if cb[q] & cm]
        a = row_kernel([row_bits[p] & cm for p in rs], [cb[q] for q in cs])
        b = col_kernel([(cb[q], col_bits[q] & rm) for q in cs])
        if a != b:
            raise ArithmeticError("kernel disagreement")
        return a

    counts: Counter[tuple[int, str]] = Counter()
    unresolved = []
    f = factorial(first - 1)
    es = {p: legendre(first - 1, p) for p in ps}
    for n in range(first, last + 1):
        f *= n
        rest = n
        for p in ps:
            if p * p > rest:
                break
            while rest % p == 0:
                es[p] += 1
                rest //= p
        if rest > 1:
            es[rest] += 1
        direct = {p: legendre(n, p) for p in ps if p <= n}
        assert all(es[p] == e for p, e in direct.items())
        k = 1
        survives = False
        while k <= max_power:
            counts[(k, "visited")] += 1
            if k == 1:
                cs = [
                    p
                    for p in cols
                    if p <= n
                    and ((p == 3 and es[p] % 3 == 0) or (p != 3 and es[p] != 2))
                ]
                rs = [p for p in rows if p <= n and p % 3 == 2 and es[p] % 3]
            else:
                cs = [p for p in cols if p != 3 and p <= n and can_odd(es[p], k)]
                rs = [
                    p
                    for p in rows
                    if p <= n
                    and row_ok(p, k)
                    and es[p] % 3
                    and (p % 3 == 2 or not can_norm(es[p], k))
                ]
            cm = sum(cb[q] for q in cs)
            rm = sum(rb[p] for p in rs)
            a = kernels(cm, rm)
            counts[(k, "max_nullity")] = max(
                counts[(k, "max_nullity")], len(a).bit_length() - 1
            )
            counts[(k, "nonzero")] += len(a) - 1
            zero_survives = False
            for support in a:
                d = prod(q for q in cs if support & cb[q])
                minimum_a = 1
                feasible = True
                for p, e in direct.items():
                    bit = bool(support & cb.get(p, 0))
                    eligible = p > 3 and (k == 1 or row_ok(p, k))
                    bad = eligible and bool((support & row_bits[p]).bit_count() % 2)
                    bad2 = eligible and pow(d, (p - 1) // 2, p) == p - 1
                    kind = 3 if p == 3 else p % 3
                    i = min_gcd(kind, e, k, bit, bad)
                    j = min_linear(kind, es[p], k, bit, bad2)
                    assert i == j, (n, k, p, d, i, j)
                    if i is None:
                        feasible = False
                        break
                    minimum_a *= p**i
                if not feasible:
                    continue
                counts[(k, "feasible_nonzero" if support else "feasible_zero")] += 1
                if minimum_a**3 > 4 * f:
                    continue
                counts[(k, "size_nonzero" if support else "size_zero")] += 1
                if support:
                    survives = True
                else:
                    zero_survives = True
            if not zero_survives:
                break
            k *= 2
        if survives or (zero_survives and k > max_power):
            unresolved.append(n)
        if n % 500 == 0:
            print(
                f"checked {n}; unresolved={len(unresolved)}",
                file=sys.stderr,
                flush=True,
            )
    return {
        "range": [first, last],
        "counts": {f"{k}:{s}": v for (k, s), v in sorted(counts.items())},
        "unresolved": unresolved,
    }


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=2001)
    parser.add_argument("--last", type=int, default=6000)
    parser.add_argument("--max-power", type=int, default=64)
    args = parser.parse_args()
    if (
        not 6 <= args.first <= args.last
        or args.max_power < 2
        or args.max_power & (args.max_power - 1)
    ):
        parser.error("invalid range or max-power (must be a power of two)")
    print(survey(args.first, args.last, args.max_power), flush=True)
