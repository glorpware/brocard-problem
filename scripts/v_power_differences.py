"""Two exact cubic searches for V4.3. Run with Python 3.14, no dependencies.

Both signs are encoded by a signed second base. Compare the complete sets of
possible square classes and every surviving linear factor before checking roots.
"""

from collections import Counter
from collections.abc import Iterator
from functools import cache
from math import factorial, isqrt, prod

FULL = 800
CLASSES = 2000


# Method A: row elimination on the linear factor's valuation choices.


def legendre(n: int) -> dict[int, int]:
    """Compute v_p(n!) by a prime sieve and floor sums."""
    primes = bytearray([1]) * (n + 1)
    result = {}
    for p in range(2, n + 1):
        if primes[p]:
            for j in range(p * p, n + 1, p):
                primes[j] = 0
            e, k = 0, n
            while k:
                k //= p
                e += k
            result[p] = e
    return result


def linear(p: int, e: int) -> list[int]:
    """Possible valuations of x+y, allowing negative y."""
    out = set()
    for t in range(e // 3 + 1):
        r = e - 3 * t
        if not r or p % 3 == 1:
            out.add(t)
        if r > int(p == 3):
            out.add(e - 2 * t - int(p == 3))
    return sorted(out)


def rows(es: dict[int, int]) -> set[int]:
    """Eliminate mandatory character equations and back-substitute."""
    cols = [p for p, e in es.items() if len({i % 2 for i in linear(p, e)}) == 2]
    pivots: dict[int, int] = {}
    for p, e in es.items():
        if p <= 3 or p % 3 != 2 or not e % 3:
            continue
        r = sum(1 << i for i, q in enumerate(cols) if pow(q, p // 2, p) == p - 1)
        while r:
            j = r.bit_length() - 1
            if j not in pivots:
                pivots[j] = r
                break
            r ^= pivots[j]
    masks = [0]
    for i in range(len(cols)):
        if i in pivots:
            masks = [m | (((m & pivots[i]).bit_count() % 2) << i) for m in masks]
        else:
            masks += [m + (1 << i) for m in masks]
    return {prod(q for i, q in enumerate(cols) if m >> i & 1) for m in masks}


def gaps(es: dict[int, int], d: int, total: int) -> set[int]:
    """Enumerate gaps above the compulsory divisor by depth-first search."""
    options = []
    base = 1
    for p, e in es.items():
        wrong = p % 3 == 1 and pow(d, p // 2, p) == p - 1
        xs = [
            i
            for i in linear(p, e)
            if (e - i + (p == 3)) % 2 == (d % p == 0) and (not wrong or 3 * i <= e)
        ]
        if not xs:
            return set()
        base *= p ** xs[0]
        if len(xs) > 1:
            options.append([p ** (i - xs[0]) for i in xs])
    bound = 4 * total // base**3

    def descend(k: int, mult: int) -> Iterator[int]:
        if k == 0:
            yield mult * base
            return
        for step in options[k - 1]:
            if (mult * step) ** 3 > bound:
                break
            yield from descend(k - 1, mult * step)

    return set(descend(len(options), 1)) if bound else set()


def recover(a: int, total: int) -> tuple[int, int] | None:
    """Recover the companion difference from its exact square."""
    w = 4 * (total // a) - a * a
    b = isqrt(w // 3)
    if 3 * b * b != w or (a - b) % 2 or a == b:
        return None
    return (a + b) // 2, (a - b) // 2


# Method B: accumulate prime factors by trial division, then find dependencies
# of the columns using explicit residue tables. Work with Q instead of x+y.


def factors(n: int) -> dict[int, int]:
    """Factor each multiplier separately."""
    powers: Counter[int] = Counter()
    for k in range(2, n + 1):
        p = 2
        while p * p <= k:
            while k % p == 0:
                powers[p] += 1
                k //= p
            p += 1
        if k > 1:
            powers[k] += 1
    return dict(powers)


@cache
def squares(p: int) -> set[int]:
    """Table of nonzero squares modulo p."""
    return {j * j % p for j in range(1, p)}


def columns(es: dict[int, int]) -> set[int]:
    """Construct the entire span of the column dependencies."""
    cols = [
        q for q, e in es.items() if (q == 3 and e % 3 == 0) or (q % 3 == 1 and e != 2)
    ]
    tests = [p for p, e in es.items() if p > 2 and p % 3 == 2 and e % 3]
    basis: dict[int, tuple[int, int]] = {}
    deps = [0]
    for j, q in enumerate(cols):
        sig = sum(1 << i for i, p in enumerate(tests) if q % p not in squares(p))
        mask = 1 << j
        while sig:
            i = sig & -sig
            if i not in basis:
                basis[i] = sig, mask
                break
            vec, comb = basis[i]
            mask ^= comb
            sig ^= vec
        else:
            deps.extend([s ^ mask for s in deps])
    return {prod(q for j, q in enumerate(cols) if s & (1 << j)) for s in deps}


def cofactors(es: dict[int, int], d: int, total: int) -> set[int]:
    """Generate large enough values of Q by iterative divisor expansion."""
    peak = 1
    steps = []
    for p, e in es.items():
        # k is the exponent of p in Q. The three possibilities are
        # a shared factor only, a primitive linear or a primitive norm prime.
        rejects = p % 3 == 1 and d % p != 0 and d % p not in squares(p)
        opts = []
        for k in range(e, -1, -1):
            if (k + int(p == 3)) % 2 != int(d % p == 0):
                continue
            a = e - k
            if 2 * a == k:
                opts.append(k)
            elif 2 * a < k:
                if p % 3 == 1:
                    opts.append(k)
            elif p == 3:
                if k % 2 and a > k // 2:
                    opts.append(k)
            elif k % 2 == 0 and not rejects:
                opts.append(k)
        if not opts:
            return set()
        peak *= p ** opts[0]
        if len(opts) > 1:
            steps.append([p ** (opts[0] - k) for k in opts[1:]])
    # a^3 <= 4N is equivalent to 4Q^3 >= N^2.
    cap = 4 * peak**3 // (total * total)
    if cap == 0:
        return set()
    ratios = [1]
    for group in reversed(steps):
        added = []
        for r in ratios:
            for t in group:
                if (r * t) ** 3 > cap:
                    break
                added.append(r * t)
        ratios.extend(added)
    return {peak // r for r in ratios}


def solve(q: int, total: int) -> tuple[int, int] | None:
    """Solve 3x²-3ax+a²-Q=0 via the discriminant and verify the cubes."""
    a = total // q
    root = isqrt(12 * q - 3 * a * a)
    x = (3 * a + root) // 6
    y = a - x
    if x * y and x >= y and x**3 + y**3 == total:
        return x, y
    return None


def survey(last: int = CLASSES) -> tuple[dict[int, int], set[tuple[int, int, int]]]:
    """Check the two searches index by index, including all surviving divisors."""
    counts: dict[int, int] = {}
    solutions = set()
    for n in range(6, last + 1):
        es = legendre(n)
        other = factors(n)
        ds = rows(es)
        if es != other or ds != columns(other):
            raise ValueError(f"character checks disagree at {n}")
        for d in ds:
            if n > FULL and d == 1:
                continue
            total = factorial(n)
            aa = gaps(es, d, total)
            qq = cofactors(other, d, prod(p**e for p, e in other.items()))
            if aa != {total // q for q in qq}:
                raise ValueError(f"divisors disagree at {n}")
            if not aa:
                continue
            if n > FULL:
                raise ValueError(f"nontrivial class remains at {n}")
            counts[n] = counts.get(n, 0) + len(aa)
            for a in aa:
                pair = recover(a, total)
                if pair != solve(total // a, total):
                    raise ValueError(f"root tests disagree at {n}")
                if pair:
                    solutions.add((n, *pair))
    return counts, solutions


if __name__ == "__main__":
    counts, solutions = survey()
    print("Gap counts for 6..800", counts, sum(counts.values()))
    print("Signed solutions for 6..800", sorted(solutions))
    print("No nonsquare 3Q for 801..2000")
