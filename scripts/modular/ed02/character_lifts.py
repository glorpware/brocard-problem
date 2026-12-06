"""Bounded-order local unit characters on factorial partitions, Python 3.10+.

Examples (run without -O, so integrity assertions execute):
    python3 character_lifts.py --through 300 --output lifts.csv
    python3 character_lifts.py --density-through 1000000 --density-output density.csv

Masks select prime-power blocks for the upper factor b. Counts exclude mask 0.
"""
import argparse
import csv
import math
from functools import lru_cache
from pathlib import Path

ORDERS = (2, 3, 4, 5)
CAPS = (2, 6, 12, 60)


def primes_up_to(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes(len(flags[p*p::p]))
    return [p for p in range(2, limit + 1) if flags[p]]


def factorial_valuation(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def factor_blocks(n, primes):
    return [(p, factorial_valuation(n, p) - (2 if p == 2 else 0))
            for p in primes if p <= n]


@lru_cache(maxsize=None)
def cyclic_character(p, modulus, order):
    """Character table on units of an odd prime or a small odd prime power."""
    phi = modulus // p * (p - 1)
    if phi % order:
        return None
    for candidate in range(2, modulus):
        if candidate % p == 0:
            continue
        root = pow(candidate, phi // order, modulus)
        if pow(root, order // (2 if order == 4 else order), modulus) != 1:
            break
    else:
        raise ValueError('cyclic group generator search failed')
    log = {pow(root, i, modulus): i for i in range(order)}
    return {u: log[pow(u, phi // order, modulus)]
            for u in range(1, modulus) if u % p}


def local_characters(p, exponent):
    if p == 2:
        if exponent >= 2:
            yield 2, 4, {1: 0, 3: 1}
        if exponent >= 3:
            yield 2, 8, {1: 0, 3: 1, 5: 1, 7: 0}
        if exponent >= 4:
            yield 4, 16, {(sign * 5**j) % 16: j
                          for sign in (-1, 1) for j in range(4)}
        return
    for order in ORDERS:
        modulus = p*p if order == p and exponent >= 2 else p
        table = cyclic_character(p, modulus, order)
        if table is not None:
            yield order, modulus, table


def character_rows(blocks):
    rows = {k: [] for k in ORDERS}
    for i, (p, e) in enumerate(blocks):
        for order, modulus, table in local_characters(p, e):
            coefficients = [0 if j == i else f * table[q % modulus] % order
                            for j, (q, f) in enumerate(blocks)]
            coefficients[i] = (table[(-1) % modulus] - sum(coefficients)) % order
            masks = tuple(sum(1 << j for j, c in enumerate(coefficients) if c == a)
                          for a in range(1, order))
            rows[order].append(masks)
    return rows


def kernel(rows, width):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    basis = []
    for free in range(width):
        if free not in pivots:
            x = 1 << free
            for i in sorted(pivots):
                if (pivots[i] & x).bit_count() % 2:
                    x |= 1 << i
            assert not any((r & x).bit_count() % 2 for r in rows)
            basis.append(x)
    return basis


def row_passes(mask, power, coeff_masks):
    score = sum(a * (mask & bits).bit_count()
                for a, bits in enumerate(coeff_masks, 1))
    return score % power == 0


def subgroup_check(blocks, a, b, cap):
    """Independent test of power-subgroup membership on FULL local moduli."""
    for p, e in blocks:
        u = b if a % p == 0 else -a
        if p == 2:
            v2 = (cap & -cap).bit_length() - 1
            if (u - 1) % (2 ** min(e, 2 + v2)):
                return False
        else:
            modulus = p**e
            phi = modulus // p * (p - 1)
            if pow(u, phi // math.gcd(cap, phi), modulus) != 1:
                return False
    return True


def pair(mask, blocks, N):
    b = math.prod(p**e for j, (p, e) in enumerate(blocks) if mask & (1 << j))
    return N // b, b


def examine(n, primes, brute_through):
    blocks = factor_blocks(n, primes)
    N = math.factorial(n) // 4
    assert math.prod(p**e for p, e in blocks) == N
    rows = character_rows(blocks)
    quad_rows = [mask for (mask,) in rows[2]]
    basis = kernel(quad_rows, len(blocks))
    active = sum(1 << j for j, (p, e) in enumerate(blocks) if e % 2)
    zero_even = sum(1 for j, (p, e) in enumerate(blocks) if e % 2 == 0
                    and all((r >> j) & 1 == 0 for r in quad_rows))
    # No even-exponent column meets another prime's rows, including p=2.
    proj_dim = len(basis) - zero_even
    assert sum(1 for v in basis if v & active) >= proj_dim
    D = math.prod(p for p, e in blocks if e % 2)
    for j, (p, e) in enumerate(blocks):
        if p > 2 and e % 2 == 0:
            zero = all((r >> j) & 1 == 0 for r in quad_rows)
            assert zero == (pow(-D % p, (p-1)//2, p) == 1)
    counts = {cap: 0 for cap in CAPS}
    final = []
    count_h60_ordered = count_h60_oriented_and_prime = 0
    vector = 0
    for index in range(1, 1 << len(basis)):
        # Consecutive reflected Gray words differ in their least significant changed bit.
        bit = (index & -index).bit_length() - 1
        vector ^= basis[bit]
        counts[2] += 1
        for cap, order in ((6, 3), (12, 4), (60, 5)):
            if not all(row_passes(vector, order, masks) for masks in rows[order]):
                break
            counts[cap] += 1
        else:
            a, b = pair(vector, blocks, N)
            assert subgroup_check(blocks, a, b, 60)
            if b > a:
                count_h60_ordered += 1
                if all((b-a-1) % p == 0 for p, e in blocks):
                    count_h60_oriented_and_prime += 1
            if b == a+1:
                final.append(a+b)
    r = math.isqrt(4*N + 1)
    assert final == ([r] if r*r == 4*N + 1 else [])
    if n <= brute_through:
        # All assignments, including the universal zero assignment, no matrix input.
        direct = dict.fromkeys(CAPS, 0)
        projected = set()
        for mask in range(1 << len(blocks)):
            a, b = pair(mask, blocks, N)
            for cap in CAPS:
                subgroup = subgroup_check(blocks, a, b, cap)
                character = all(row_passes(mask, order, masks)
                                for order in ORDERS if cap % order == 0
                                for masks in rows[order])
                assert subgroup == character, (n, mask, cap)
                if cap == 2 and subgroup:
                    projected.add(mask & active)
                if mask:
                    direct[cap] += int(subgroup)
        assert counts == direct, (n, counts, direct)
        assert (1 << proj_dim) == len(projected)
    return dict(n=n, prime_blocks=len(blocks), quadratic_nullity=len(basis),
                zero_even_columns=zero_even, projected_dimension=proj_dim,
                **{f'H{h}': total for h, total in counts.items()},
                H60_b_gt_a=count_h60_ordered,
                H60_b_gt_a_all_primes=count_h60_oriented_and_prime,
                exact_m=(final[0] if final else ''))


def density(through):
    """Track the sufficient single-2-block obstruction using factorial recurrence."""
    counts = {h: 0 for h in CAPS}
    exponent, odd = 0, 1
    for n in range(1, through+1):
        lowbit = n & -n
        exponent += lowbit.bit_length()-1
        odd = (odd * (n // lowbit)) % 16
        if n < 10:
            continue
        for h in CAPS:
            modulus = 4 * (h & -h)
            if (exponent - 2) % h == 0 and (odd + 1) % modulus == 0:
                counts[h] += 1
        if n in (1000, 10000, 100000, 1000000, through):
            yield dict(n=n, **{f'H{h}': v for h,v in counts.items()})


def write_csv(path, records):
    records = iter(records)
    first = next(records)
    with Path(path).open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(first))
        writer.writeheader()
        writer.writerow(first)
        writer.writerows(records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int)
    parser.add_argument('--brute-through', type=int, default=32)
    parser.add_argument('--output', default='lifts.csv')
    parser.add_argument('--density-through', type=int)
    parser.add_argument('--density-output', default='density.csv')
    args = parser.parse_args()
    if args.through is None and args.density_through is None:
        parser.error('specify --through or --density-through')
    if args.through is not None:
        if args.through < 4:
            parser.error('--through must be at least 4')
        primes = primes_up_to(args.through)
        write_csv(args.output, (examine(n, primes, args.brute_through)
                                for n in range(4, args.through+1)))
    if args.density_through is not None:
        if args.density_through < 10:
            parser.error('--density-through must be at least 10')
        write_csv(args.density_output, density(args.density_through))
