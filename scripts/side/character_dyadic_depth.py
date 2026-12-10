"""Exact signed dyadic depths restricted by odd-prime character equations.

Two independent implementations: projected equations + modular product joins;
full affine elimination + base-5 logs and reversed-bit prefix matching.
The empty subset is never a candidate. A saturated cap is not an exclusion.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import csv
import itertools
from collections.abc import Iterable
from math import factorial, isqrt, prod
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def primes_through(n: int) -> list[int]:
    """Sieve all primes through n."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


################################################################
def legendre_exponents(n: int, ps: list[int]) -> list[int]:
    """Compute the factorial prime exponents used in the block assignments."""
    a = []
    for p in ps:
        q, v = n, 0
        while q:
            q //= p
            v += q
        a.append(v - (2 if p == 2 else 0))
    return a


################################################################
def incremental(n: int, a: dict[int, int]) -> None:
    """Factor the new factorial multiplier by trial division, independently."""
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            a[p] = a.get(p, 0) + 1
        p += 1
    if n > 1:
        a[n] = a.get(n, 0) + 1


################################################################
def symbol_masks(ps: list[int], squares: bool) -> list[int]:
    """Encode the primewise quadratic characters as bit masks."""
    out = []
    for p in ps[1:]:
        qr = {i * i % p for i in range(1, p)} if squares else set()
        out.append(
            sum(
                1 << j
                for j, q in enumerate(ps)
                if q != p
                and (q % p not in qr if squares else pow(q, (p - 1) // 2, p) == p - 1)
            )
        )
    return out


################################################################
def parity(x: int) -> int:
    """Return the parity of the number of set bits."""
    return x.bit_count() & 1


################################################################
def bits(x: int) -> Iterable[int]:
    """Yield the positions of set bits, least significant first."""
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


################################################################
def solve_high(rows: list[tuple[int, int]], active: int) -> list[int]:
    """Project first; highest-bit pivots, then ascending back substitution."""
    piv: dict[int, tuple[int, int]] = {}
    for row, rhs in rows:
        while row:
            j = row.bit_length() - 1
            if j not in piv:
                piv[j] = (row, rhs)
                break
            z, b = piv[j]
            row ^= z
            rhs ^= b
        else:
            if rhs:
                return []
    out = [0]
    for j in bits(active & ~sum(1 << j for j in piv)):
        out += [x | (1 << j) for x in out]
    for j, (row, rhs) in sorted(piv.items()):
        out = [x | ((rhs ^ parity(x & row)) << j) for x in out]
    return sorted(out)


################################################################
def projected(
    ps: list[int], a: list[int], syms: list[int]
) -> tuple[list[int], list[list[int]], int]:
    """Separate free even-exponent columns and eliminate forced ones."""
    par = sum((v & 1) << j for j, v in enumerate(a))
    odd = par >> 1
    free, force, eq = [], [], []
    for j, p in enumerate(ps[1:]):
        off = (syms[j] & par) >> 1
        c = int(p % 4 == 3)
        diag = parity(syms[j] & par) ^ c
        if odd >> j & 1:
            eq.append((off ^ (diag << j), c))
        elif diag:
            force.append((j, off, c))
        else:
            free.append(j)
            eq.append((off, c))
    cores = []
    q = 0
    for neg in (0, 1):
        xs = solve_high([(row, c * neg) for row, c in eq], odd)
        if neg == 0:
            q = len(xs).bit_length() - 1
        cores.append(
            sorted(
                x | sum((parity(x & row) ^ (c * neg)) << j for j, row, c in force)
                for x in xs
            )
        )
    return free, cores, q


################################################################
def solve_low(rows: list[tuple[int, int]], active: int) -> list[int]:
    """Independent column-ordered elimination with lowest-bit pivots."""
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
    for j in bits(active ^ sum(1 << j for j, _, _ in piv)):
        out += [x + (1 << j) for x in out]
    for j, r, b in reversed(piv):
        out = [x + ((parity(x & r) ^ b) << j) for x in out]
    return sorted(out)


################################################################
def full_affine(
    ps: list[int], a: list[int], syms: list[int]
) -> tuple[list[int], list[list[int]]]:
    """Construct full rows via their zero and one-hot residuals."""
    pm = sum((v % 2) << j for j, v in enumerate(a))
    rows = []
    for j, p in enumerate(ps[1:]):
        # At y=0, D=1. At y_j=1, E is the complement of that block.
        # A one-hot different from j uses only that block in D.
        off = (syms[j] & pm) >> 1
        residual_at_j = parity(syms[j] & pm) ^ int(p % 4 == 3)
        rows.append((off | (residual_at_j << j), int(p % 4 == 3)))
    nonzero = 0
    for r, _ in rows:
        nonzero |= r
    all_mask = (1 << (len(ps) - 1)) - 1
    # Only zero columns with *even* exponent are removed. A zero odd column
    # remains in the core, so the decomposition agrees with method A.
    free = list(bits(all_mask & ~nonzero & ~(pm >> 1)))
    active = all_mask ^ sum(1 << j for j in free)
    return free, [solve_low([(r, c * neg) for r, c in rows], active) for neg in (0, 1)]


################################################################
def products(bs: list[int], mask: int) -> list[int]:
    """List the subset products reduced modulo the supplied power of two."""
    out = [1]
    for b in bs:
        out += [(x * b) & mask for x in out]
    return out


################################################################
def vcap(x: int, c: int) -> int:
    """Return the two-adic valuation truncated at c, including zero."""
    return min(c, (x & -x).bit_length() - 1) if x else c


################################################################
def product_depths(
    bs: list[int], free: list[int], cores: list[list[int]], c: int
) -> list[int]:
    """Compute the attainable depths by searching subset products."""
    mod = 1 << c
    mask = mod - 1
    weights = [bs[j] for j in free]
    mid = len(weights) // 2
    left = products(weights[:mid], mask)
    right = products([pow(b, -1, mod) for b in weights[mid:]], mask)
    # Cache sets at the requested precision. For the nonempty-left test,
    # do not remove residue 1 if a nonempty assignment also yields it.
    cache: dict[tuple[int, bool], set[int]] = {}

    ################################################################
    def hit(k: int, target: int, empty_core: bool) -> bool:
        """Test whether the chosen halves realize the target residue."""
        m = (1 << k) - 1
        key = k, empty_core
        if key not in cache:
            cache[key] = {x & m for x in left[int(empty_core) :]}
        ls = cache[key]
        if any((target * x & m) in ls for x in right):
            return True
        return empty_core and any((target * x & m) == 1 for x in right[1:])

    out = []
    for neg, xs in enumerate(cores):
        best = 0
        s = -1 if neg else 1
        for x in xs:
            if not x and not free:
                continue
            base = prod(bs[j] for j in bits(x)) & mask
            # Free blocks are odd squares, hence 1 modulo 8.
            low = vcap(base - s, min(c, 3))
            if low < min(c, 3) or c <= 3:
                best = max(best, low)
                continue
            target = s * pow(base, -1, mod) & mask
            lo, hi = max(3, best), c + 1
            if lo > 3 and not hit(lo, target, not x):
                continue
            while lo + 1 < hi:
                k = (lo + hi) // 2
                if hit(k, target, not x):
                    lo = k
                else:
                    hi = k
            best = max(best, lo)
        out.append(best)
    return out


################################################################
def log5(x: int, c: int) -> int:
    """Lift the base-5 exponent one bit at a time modulo 2**c."""
    assert x % 4 == 1
    m = (1 << c) - 1
    z, b, r = 1, 5 & m, 0
    for j in range(c - 2):
        if (x ^ z) >> (j + 2) & 1:
            r |= 1 << j
            z = z * b & m
        b = b * b & m
    assert z == (x & m) == pow(5, r, 1 << c)
    return r


################################################################
def sums(ws: list[int], mask: int) -> list[int]:
    """Enumerate subset sums of the supplied logarithms."""
    out = [0]
    for w in ws:
        out += [(x + w) & mask for x in out]
    return out


REVERSE = bytes(int(f"{j:08b}"[::-1], 2) for j in range(256))


################################################################
def rev(x: int) -> int:
    """Reverse the bits of a 64-bit logarithm key."""
    return int.from_bytes(x.to_bytes(8, "little").translate(REVERSE), "big")


################################################################
def log_depths(
    bs: list[int], free: list[int], cores: list[list[int]], c: int
) -> list[int]:
    """Compute depths independently by matching low logarithm bits."""
    if c <= 2:
        return [
            max(
                (
                    vcap(prod(bs[j] for j in bits(x)) - (-1 if neg else 1), c)
                    for x in xs
                    if x or free
                ),
                default=0,
            )
            for neg, xs in enumerate(cores)
        ]
    m = (1 << (c - 2)) - 1
    ws = [log5(bs[j], c) for j in free]
    left, right = sums(ws[::2], m), sums(ws[1::2], m)
    reversed_left = [rev(z) << 1 for z in left]
    out = []
    for neg, xs in enumerate(cores):
        best = 0
        s = -1 if neg else 1
        for x in xs:
            if not x and not free:
                continue
            base = prod(bs[j] for j in bits(x)) & ((1 << c) - 1)
            if (base - s) % 4:
                best = max(best, 1)
                continue
            z = log5(s * base & ((1 << c) - 1), c)
            # Compare the low-bit prefixes of a left sum and -(z+right sum).
            # Label bit distinguishes the lists, including duplicated values.
            tagged = reversed_left[int(not x) :] + [
                (rev((-z - r) & m) << 1) | 1 for r in right
            ]
            tagged.sort()
            d = max(
                (
                    min(c - 2, 64 - ((a ^ b) >> 1).bit_length())
                    for a, b in itertools.pairwise(tagged)
                    if (a ^ b) & 1
                ),
                default=-2,
            )
            if not x:
                # Empty left + nonempty right must also be considered.
                d = max(d, max((vcap(z + r, c - 2) for r in right[1:]), default=-2))
            best = max(best, d + 2)
        out.append(best)
    return out


################################################################
def brute(n: int, ps: list[int], a: list[int], c: int) -> list[int]:
    """Enumerate assignments directly to check the character depths."""
    h = factorial(n) // 4
    ds = [1]
    for p, e in zip(ps[1:], a[1:], strict=True):
        ds += [d * p**e for d in ds]
    out = [0, 0]
    for d in ds[1:]:
        e = h // d
        for neg, s in enumerate((1, -1)):
            if all(
                pow((e * s * -1 if d % p == 0 else d * s) % p, (p - 1) // 2, p) == 1
                for p in ps[1:]
            ):
                out[neg] = max(out[neg], vcap(d - s, c))
    return out


################################################################
def digit_free(
    n: int, ps: list[int], a: list[int], facts: dict[int, list[int]]
) -> list[int]:
    """Check zero even columns from the p-free factorial digit formula."""
    out = []
    for j, (p, e) in enumerate(zip(ps[1:], a[1:], strict=True)):
        if e % 2:
            continue
        x, u = n, 1
        while x:
            x, digit = divmod(x, p)
            u = u * facts[p][digit] % p
        if pow(-u % p, (p - 1) // 2, p) == 1:
            out.append(j)
    return out


################################################################
def size_cores(
    h: int,
    blocks: list[int],
    free: list[int],
    cores: list[list[int]],
    division: bool = False,
) -> list[list[int]]:
    """Retain whole cores whose possible product interval crosses the required side."""
    total = prod(blocks[j] for j in free)
    smallest = min((blocks[j] for j in free), default=1)
    out: list[list[int]] = [[], []]
    for neg, xs in enumerate(cores):
        for x in xs:
            if not x and not free:
                continue
            d = prod(blocks[j] for j in bits(x))
            if neg:
                d *= smallest if not x else 1
                ok = d < h // d if division else d * d < h
            else:
                d *= total
                ok = d > h // d if division else d * d > h
            if ok:
                out[neg].append(x)
    return out


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the checked dyadic depths for the requested range."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1000)
    parser.add_argument("--output", required=True)
    parser.add_argument("--brute-through", type=int, default=50)
    args = parser.parse_args()
    if not 4 <= args.through <= 1200 or not 3 <= args.brute_through <= 50:
        parser.error("require 4<=through<=1200 and 3<=brute-through<=50")
    ps = primes_through(args.through)
    # Verify the prime sieve via independent trial primality.
    assert ps == [
        p
        for p in range(2, args.through + 1)
        if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    syms_a, syms_b = symbol_masks(ps, False), symbol_masks(ps, True)
    assert syms_a == syms_b
    facts: dict[int, list[int]] = {}
    for p in ps[1:]:
        fs = [1]
        for j in range(1, p):
            fs.append(fs[-1] * j % p)
        facts[p] = fs
    inc: dict[int, int] = {}
    with Path(args.output).open("w", encoding="ascii", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            (
                "n",
                "e",
                "odd_blocks",
                "free_even",
                "projected_nullity",
                "cores_plus",
                "cores_minus",
                "cap",
                "plus_depth",
                "minus_depth",
                "excludes",
                "size_plus",
                "size_minus",
                "size_plus_depth",
                "size_minus_depth",
                "size_excludes",
            )
        )
        for n in range(2, args.through + 1):
            incremental(n, inc)
            if n < 4:
                continue
            pn = [p for p in ps if p <= n]
            a = legendre_exponents(n, pn)
            b = [inc[p] - (2 if p == 2 else 0) for p in pn]
            assert a == b
            ca, cb, q = projected(pn, a, syms_a)
            fa, fb = full_affine(pn, b, syms_b)
            assert (ca, cb) == (fa, fb), n
            assert ca == digit_free(n, pn, a, facts), n
            if a[0] % 2 == 0:
                assert len(cb[1]) == len(cb[0]), n
            c = min(a[0], 64)
            aa = [pow(p, e, 1 << c) for p, e in zip(pn[1:], a[1:], strict=True)]
            bb = [pow(p, e, 1 << c) for p, e in zip(pn[1:], b[1:], strict=True)]
            x = product_depths(aa, ca, cb, c)
            y = log_depths(bb, fa, fb, c)
            assert x == y, (n, x, y)
            if n <= args.brute_through:
                assert x == brute(n, pn, a, c), (n, x, brute(n, pn, a, c))
            h = factorial(n) // 4
            blocks = [p**e for p, e in zip(pn[1:], a[1:], strict=True)]
            sa = size_cores(h, blocks, ca, cb)
            sb = size_cores(h, blocks, fa, fb, division=True)
            assert sa == sb, n
            z = (
                [0, 0]
                if not any(sa)
                else x
                if sa == cb
                else product_depths(aa, ca, sa, c)
            )
            zz = [0, 0] if not any(sb) else y if sb == fb else log_depths(bb, fa, sb, c)
            assert z == zz, (n, z, zz)
            if isqrt(4 * h + 1) ** 2 == 4 * h + 1:
                assert max(z) == c, n
            w.writerow(
                (
                    n,
                    a[0],
                    len(pn) - 1,
                    len(ca),
                    q,
                    len(cb[0]),
                    len(cb[1]),
                    c,
                    *x,
                    int(max(x) < c),
                    len(sa[0]),
                    len(sa[1]),
                    *z,
                    int(max(z) < c),
                )
            )
            if n % 50 == 0:
                f.flush()
                print(n, x, "free", len(ca), flush=True)


if __name__ == "__main__":
    main()
