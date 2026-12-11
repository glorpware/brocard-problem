"""Exact power-of-two character sieve for signed odd unitary factorial factors.

A: odd-prime logarithms, projected binary lifting, then exact dyadic check.
B: direct projected residues, full binary lifting including dyadic rows.
All final checks use integer products. No floating-point or random decisions.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import csv
from collections.abc import Iterator
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
CharacterTable = tuple[int, list[int], dict[int, int]]
Assignments = list[tuple[int, int]]


# --- Helpers --- #


################################################################
def bits(x: int) -> Iterator[int]:
    """Yield the positions of set bits, least significant first."""
    while x:
        bit = x & -x
        yield bit.bit_length() - 1
        x ^= bit


################################################################
def v2(x: int) -> int:
    """Return the exponent of two in a positive integer."""
    assert x > 0
    return (x & -x).bit_length() - 1


################################################################
def primes(n: int) -> list[int]:
    """List all primes through the inclusive bound."""
    s = bytearray(b"\1") * (n + 1)
    s[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if s[p]:
            s[p * p :: p] = b"\0" * ((n - p * p) // p + 1)
    return [i for i in range(2, n + 1) if s[i]]


################################################################
def exponents(n: int, ps: list[int]) -> list[int]:
    """Compute the prime exponents in n!/4 by Legendre's formula."""
    out = []
    for p in ps:
        q, a = n, -(2 if p == 2 else 0)
        while q:
            q //= p
            a += q
        out.append(a)
    return out


################################################################
def increment(n: int, counts: dict[int, int]) -> None:
    """Add the prime exponents of n to the running factorial factorization."""
    p = 2
    while p * p <= n:
        while n % p == 0:
            counts[p] = counts.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        counts[n] = counts.get(n, 0) + 1


################################################################
def tables(ps: list[int]) -> list[CharacterTable]:
    """Build independently labelled character tables for both methods.

    A assigns logs by full primitive-root orbit. B chooses an element
    of exact 2-power order and labels only the projected residues.
    """
    out = []
    for p in ps[1:]:
        d = 1 << v2(p - 1)
        f = p - 1
        qs = []
        for q in ps:
            if q * q > f:
                break
            if f % q == 0:
                qs.append(q)
                while f % q == 0:
                    f //= q
        if f > 1:
            qs.append(f)
        g = next(
            g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in qs)
        )
        ls = [-1] * p
        x = 1
        for j in range(p - 1):
            assert ls[x] < 0
            ls[x] = j % d
            x = x * g % p
        assert x == 1
        h = next(
            pow(r, (p - 1) // d, p)
            for r in range(p - 1, 1, -1)
            if pow(r, (p - 1) // 2, p) == p - 1
        )
        small = {pow(h, j, p): j for j in range(d)}
        assert len(small) == d
        # Verify that A and B label the same cyclic quotient up to a unit.
        unit = small[pow(g, (p - 1) // d, p)]
        assert unit % 2 == 1
        for q in ps:
            if q != p:
                assert small[pow(q, (p - 1) // d, p)] == unit * ls[q % p] % d
        out.append((d, ls, small))
    return out


# Each row is (modulus, vector of integer coefficients, RHS for negative sign).
# Positive sign has RHS zero. The 2-adic log row has RHS zero for both signs.
Row = tuple[int, list[int], int]


################################################################
def rows_a(ps: list[int], es: list[int], ts: list[CharacterTable]) -> list[Row]:
    """Construct character equations from full primitive-root logarithms."""
    out = []
    for i, (p, (d, ls, _)) in enumerate(zip(ps[1:], ts, strict=True)):
        cs = [0 if j == i else es[j + 1] * ls[q % p] % d for j, q in enumerate(ps[1:])]
        total = (sum(cs) + es[0] * ls[2 % p]) % d
        c = ls[p - 1]
        cs[i] = (c - total) % d
        out.append((d, cs, c))
    return out


################################################################
def rows_b(
    ps: list[int], blocks: list[int], h: int, ts: list[CharacterTable]
) -> list[Row]:
    """Construct character equations from projected prime-power residues."""
    out = []
    for i, (p, (d, _, small)) in enumerate(zip(ps[1:], ts, strict=True)):
        odd = (p - 1) // d
        # One-hot signed residuals at all coordinates. At i the unit
        # is -1/(H/B_i), otherwise it is B_j; at zero it is 1.
        cs = [
            small[pow(b, odd, p)] if j != i else small[pow(-pow(h // b, -1, p), odd, p)]
            for j, b in enumerate(blocks)
        ]
        out.append((d, cs, small[pow(-1, odd, p)]))
    return out


################################################################
def dyadic_rows(ps: list[int], es: list[int], kmax: int) -> list[Row]:
    """Build sign and base-five logarithm equations for the dyadic component."""
    e = es[0]
    if e < 2:
        return []
    out = [
        (2, [(a * (p % 4 == 3)) % 2 for p, a in zip(ps[1:], es[1:], strict=True)], 1)
    ]
    d = min(e - 2, kmax)
    if d:
        mod = 1 << (d + 2)
        table = {pow(5, j, mod): j for j in range(1 << d)}
        assert len(table) == 1 << d
        # Multiplicative sign normalization, and logs of p then multiply by a.
        cs = [
            a * table[(p if p % 4 == 1 else -p) % mod] % (1 << d)
            for p, a in zip(ps[1:], es[1:], strict=True)
        ]
        out.append((1 << d, cs, 0))
    return out


################################################################
def solve_high(rows: list[tuple[int, int]], active: int) -> list[int]:
    """Enumerate binary solutions using highest-bit pivots."""
    piv = {}
    for r, b in rows:
        while r:
            j = r.bit_length() - 1
            if j not in piv:
                piv[j] = r, b
                break
            s, c = piv[j]
            r ^= s
            b ^= c
        else:
            if b:
                return []
    out = [0]
    for j in bits(active & ~sum(1 << j for j in piv)):
        out += [x | (1 << j) for x in out]
    for j, (r, b) in sorted(piv.items()):
        out = [x | ((b ^ ((x & r).bit_count() & 1)) << j) for x in out]
    return out


################################################################
def solve_low(rows: list[tuple[int, int]], active: int) -> list[int]:
    """Enumerate binary solutions using lowest-bit pivots."""
    rows = rows.copy()
    piv = []
    for j in bits(active):
        bit = 1 << j
        loc = next((i for i, (r, _) in enumerate(rows) if r & bit), None)
        if loc is None:
            continue
        r, b = rows.pop(loc)
        piv.append((j, r, b))
        rows = [(s ^ r, t ^ b) if s & bit else (s, t) for s, t in rows]
    if any(r or b for r, b in rows):
        return []
    out = [0]
    for j in bits(active & ~sum(1 << j for j, _, _ in piv)):
        out += [x | (1 << j) for x in out]
    for j, r, b in reversed(piv):
        out = [x | ((b ^ ((x & r).bit_count() & 1)) << j) for x in out]
    return out


################################################################
def lift(
    rows: list[Row], es: list[int], method: str
) -> tuple[list[list[int]], list[tuple[int, int, int, int]]]:
    """Return families of fixed masks, with a common independent free set.

    At stage k, retain only zero columns with exponent divisible by 2^k.
    The remaining high-valuation columns occur only in their own row.
    Every other coordinate is fixed, including low-valuation zero columns.
    """
    active = (1 << len(es)) - 1
    cores = [[0], [0]]
    kmax = 1 + max(v2(a) for a in es)
    trace = []
    for k in range(1, kmax + 1):
        if not active or not any(cores):
            break
        base = 1 << (k - 1)
        high = active & sum(1 << j for j, a in enumerate(es) if a % (2 * base) == 0)
        low = active ^ high
        stage = []
        seen = 0
        ix = list(bits(active))
        for d, cs, c in rows:
            if d < 2 * base:
                continue
            assert all(cs[j] % base == 0 for j in ix)
            r = sum(((cs[j] // base) & 1) << j for j in ix)
            h = r & high
            assert h.bit_count() <= 1
            assert not (seen & h)
            seen |= r
            stage.append((r, cs, c))
        free = high & ~seen
        fixed = active ^ free
        new: list[list[int]] = [[], []]
        max_children = 0
        for neg, xs in enumerate(cores):
            for x in xs:
                xbits = list(bits(x))
                eq = []
                for r, cs, c in stage:
                    residual = neg * c - sum(cs[j] for j in xbits)
                    assert residual % base == 0
                    eq.append((r, (residual // base) & 1))
                if method == "A":
                    proj = [(r, b) for r, b in eq if not r & high]
                    forced = [(r, b, (r & high)) for r, b in eq if r & high]
                    words = solve_high(proj, low)
                    words = [
                        w
                        | sum(h for r, b, h in forced if b ^ ((r & w).bit_count() & 1))
                        for w in words
                    ]
                else:
                    words = solve_low(eq, fixed)
                max_children = max(max_children, len(words))
                new[neg].extend(x | w for w in words)
        cores = new
        active = free
        trace.append(
            (k, len(cores[0]) + len(cores[1]), active.bit_count(), max_children)
        )
    assert active == 0 or not any(cores)
    return [sorted(x) for x in cores], trace


################################################################
def product_for(x: int, bs: list[int]) -> int:
    """Multiply the prime-power blocks selected by the mask."""
    return prod(bs[j] for j in bits(x))


################################################################
def character_pass(d: int, e: int, s: int, ps: list[int]) -> bool:
    """Test each odd-prime character on the signed complementary factor."""
    return all(
        pow((-s * e if d % p == 0 else s * d) % p, (p - 1) >> v2(p - 1), p) == 1
        for p in ps[1:]
    )


################################################################
def finish(
    cores: list[list[int]], h: int, bs: list[int], ps: list[int], e: int
) -> tuple[Assignments, Assignments, Assignments, Assignments]:
    """Filter lifted assignments by exact character, size and gap conditions."""
    pure, dyadic, size, exact = [], [], [], []
    for neg, xs in enumerate(cores):
        s = 1 - 2 * neg
        for x in xs:
            d = product_for(x, bs)
            other = h // d
            # Direct checks of all higher-order bits not necessarily lifted.
            if not character_pass(d, other, s, ps):
                continue
            if d == 1:
                continue
            item = (neg, x)
            pure.append(item)
            if (d - s) % (1 << e):
                continue
            dyadic.append(item)
            if s * (d - other) > 0:
                size.append(item)
            if d - other == s:
                exact.append(item)
    return pure, dyadic, size, exact


# --- Computation --- #


################################################################
def run(nmax: int, brute_through: int, output: Path) -> None:
    """Compare both lifting methods and write the checked counts by index."""
    all_ps = primes(nmax)
    assert all_ps == [
        p for p in range(2, nmax + 1) if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    all_ts = tables(all_ps)
    counts: dict[int, int] = {}
    h = 1
    totals = [0] * 5
    brute_count = 0
    with output.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "n",
                "e",
                "odd_blocks",
                "pure",
                "dyadic",
                "size",
                "exact",
                "stage1_free",
                "stage2_free",
                "max_children_A",
                "max_children_B",
                "max_cores_A",
                "max_cores_B",
            ]
        )
        for n in range(2, nmax + 1):
            increment(n, counts)
            h *= n
            if n < 4:
                continue
            ps = all_ps[: len(counts)]
            es = exponents(n, ps)
            assert es == [counts[p] - (2 if p == 2 else 0) for p in ps]
            bs = [p**a for p, a in zip(ps[1:], es[1:], strict=True)]
            hh = h // 4
            assert prod(bs) * (1 << es[0]) == hh == factorial(n) // 4
            ts = all_ts[: len(ps) - 1]
            aa, trace_a = lift(rows_a(ps, es, ts), es[1:], "A")
            bb, trace_b = lift(
                rows_b(ps, bs, hh, ts)
                + dyadic_rows(ps, es, 1 + max(v2(a) for a in es[1:])),
                es[1:],
                "B",
            )
            a = finish(aa, hh, bs, ps, es[0])
            b = finish(bb, hh, bs, ps, es[0])
            assert a[1:] == b[1:], (n, a, b)
            if n <= brute_through:
                brute = finish([list(range(1 << len(bs)))] * 2, hh, bs, ps, es[0])
                assert a == brute, (n, a, brute)
                brute_count += 2 * ((1 << len(bs)) - 1)
            stage = {k: free for k, _, free, _ in trace_a}
            a_max = max((j for _, _, _, j in trace_a), default=0)
            b_max = max((j for _, _, _, j in trace_b), default=0)
            ac = max((j for _, j, _, _ in trace_a), default=0)
            bc = max((j for _, j, _, _ in trace_b), default=0)
            vals = [len(x) for x in a]
            w.writerow(
                [
                    n,
                    es[0],
                    len(bs),
                    *vals,
                    stage.get(1, 0),
                    stage.get(2, 0),
                    a_max,
                    b_max,
                    ac,
                    bc,
                ]
            )
            for i, val in enumerate(vals):
                totals[i] += val
            totals[4] += 1
            if n % 100 == 0 or vals[2]:
                f.flush()
                print(
                    n,
                    vals,
                    "free:",
                    stage.get(1, 0),
                    stage.get(2, 0),
                    "cores:",
                    ac,
                    bc,
                    flush=True,
                )
    print(
        "totals pure/dyadic/size/exact/indices",
        totals,
        "brute sign assignments",
        brute_count,
    )
    print("sha256", sha256(output.read_bytes()).hexdigest())


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1200)
    parser.add_argument("--brute-through", type=int, default=45)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.through >= 4 or not 3 <= args.brute_through <= min(50, args.through):
        parser.error("require through>=4 and 3<=brute-through<=min(50,through)")
    run(args.through, args.brute_through, args.output)
