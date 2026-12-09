"""Find the exact joint region of retained factorial depths in smooth neighbours.

The built-in Lehmer catalogue covers n<=42 and needs no file. --odd-table adds
Luca--Najman's corrected data through 100 (claim T1.3). --twins200 runs a separately
reported sample, whose completeness beyond 100 remains conjectural (claim T1.4):
all200twins.txt of Mulder, Sterner and van Woerden, DOI 10.5281/zenodo.18234089.

The downloaded tables are data and are not in the repository. Each of the two options
without a path reads its file (oddsort.txt, all200twins.txt) from the folder named by
the environment variable BROCARD_SMOOTH_PAIR_TABLES; when the variable is unset the
folder is ../data/smooth-pair-tables relative to the repository root. With a path the
option reads that file. A file is accepted only when its SHA-256 equals the recorded
one. Standard library only.
"""

import argparse
import sys
from fractions import Fraction
from math import factorial, gcd, isqrt
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from smooth_neighbour_profiles import (
    ODD_TABLE_NAME,
    PRIMES_41,
    PRIMES_100,
    TABLES_SETTING,
    extended_pairs,
    lehmer_pairs,
    read_table,
    tables_folder,
    valuations,
)

type Point = tuple[Fraction, Fraction]
type Entry = tuple[int, int, int, bool]
type Corners = dict[Point, tuple[int, int]]
TWINS_HASH = "fbc0a9ce238fa417834f6c7cae104864271a534e0928f49ad821799986f1808f"
TWINS_NAME = "all200twins.txt"


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def factorial_depth(n: int, p: int) -> int:
    """Return v_p(n!/4) for p=2,3 and n>=4 using Legendre's sum."""
    total = -2 if p == 2 else 0
    while n:
        n //= p
        total += n
    return total


def point(u: int, v: int, a: int, b: int) -> Point:
    """Clip the two retained fractions at one."""
    return Fraction(min(u, a), a), Fraction(min(v, b), b)


def maxima(points: Corners) -> Corners:
    """Keep the undominated corners of the union of lower rectangles."""
    top = Fraction(-1)
    result = {}
    for pair in sorted(points, reverse=True):
        if pair[1] > top:
            result[pair] = points[pair]
            top = pair[1]
    return result


def entries(
    pairs: dict[int, tuple[int, ...]], primes: tuple[int, ...]
) -> dict[int, Entry]:
    """Record the first smoothness threshold, both depths, and the allocation."""
    results = {}
    for lower, exponents in pairs.items():
        cap = max(p for p, e in zip(primes, exponents, strict=True) if e)
        results[lower] = cap, exponents[0], exponents[1], lower % 6 in (0, 5)
    return results


def regions(
    rows: dict[int, Entry], first: int, last: int
) -> tuple[Corners, Corners, Corners]:
    """Optimize each pair at its earliest eligible index, when depths are smallest."""
    all_rows: Corners = {}
    same: Corners = {}
    split: Corners = {}
    for lower, (cap, u, v, is_same) in rows.items():
        n = max(first, cap)
        if n > last:
            continue
        p = point(u, v, factorial_depth(n, 2), factorial_depth(n, 3))
        modes = [all_rows]
        if v:
            modes.append(same if is_same else split)
        for group in modes:
            witness = n, lower
            group[p] = min(witness, group.get(p, witness))
    return maxima(all_rows), maxima(same), maxima(split)


def check_full_region(
    pairs: dict[int, tuple[int, ...]],
    primes: tuple[int, ...],
    first: int,
    last: int,
    expected: tuple[Corners, Corners, Corners],
) -> None:
    """Check all n by independent divisibility, including witnesses at each corner."""
    products = {lower: lower * (lower + 1) for lower in pairs}
    bits = max(value.bit_length() for value in products.values())
    three_log = {3**j: j for j in range(bits + 1)}
    envelope = 1
    all_depths: dict[int, tuple[int, int]] = {}
    for lower, value in products.items():
        u = (value & -value).bit_length() - 1
        v = three_log[gcd(value, 3**bits)]
        all_depths[lower] = u, v
    for n in range(2, last + 1):
        if n in primes:
            envelope *= n**bits
        if n < first:
            continue
        f = factorial(n) // 4
        a = (f & -f).bit_length() - 1
        b = 0
        while f % 3 == 0:
            b += 1
            f //= 3
        # Equal (u,v,mode) need only be compared to the boundary once per index.
        seen = set()
        for lower, value in products.items():
            if envelope % value:
                continue
            u, v = all_depths[lower]
            same = lower % 6 == 0 or (lower + 1) % 6 == 0
            key = u, v, same
            if key in seen:
                continue
            seen.add(key)
            modes = (0, 1 if same else 2) if v else (0,)
            for mode in modes:
                require(
                    any(
                        (x == 1 or u * x.denominator <= a * x.numerator)
                        and (y == 1 or v * y.denominator <= b * y.numerator)
                        for x, y in expected[mode]
                    ),
                    f"check failed: pair {lower} at n={n} is outside the region",
                )
    for mode, region in enumerate(expected):
        for (x, y), (n, lower) in region.items():
            value = products[lower]
            require(
                all(value % p for p in primes if p > n),
                "check failed: corner witness is not n-smooth",
            )
            require(
                mode == 0 or value % 3 == 0, "check failed: mode == 0 or value % 3 == 0"
            )
            require(
                mode == 0
                or (mode == 1) == (gcd(lower, 6) == 6 or gcd(lower + 1, 6) == 6),
                "check failed: corner witness has the wrong allocation of 2 and 3",
            )
            a, b = 0, 0
            f = factorial(n) // 4
            while f % 2 == 0:
                a += 1
                f //= 2
            while f % 3 == 0:
                b += 1
                f //= 3
            require(
                value % (2 ** ((x.numerator * a + x.denominator - 1) // x.denominator))
                == 0,
                "check failed: corner witness misses its 2-adic depth",
            )
            require(
                value % (3 ** ((y.numerator * b + y.denominator - 1) // y.denominator))
                == 0,
                "check failed: corner witness misses its 3-adic depth",
            )


def read_twins(path: Path, known: dict[int, tuple[int, ...]]) -> dict[int, Entry]:
    """Validate the Zenodo file and compare its full 100-smooth subset."""
    data = read_table(path, TWINS_HASH)
    rows = {}
    primes = tuple(
        n for n in range(2, 201) if all(n % d for d in range(2, isqrt(n) + 1))
    )
    for line in data.splitlines():
        lower = int(line)
        if lower < 1 or lower in rows:
            raise ValueError("invalid or duplicate lower neighbour")
        ex = valuations(lower * (lower + 1), primes)
        if not ex:
            raise ValueError("nonsmooth input pair")
        cap = max(p for p, e in zip(primes, ex, strict=True) if e)
        rows[lower] = cap, ex[0], ex[1], lower % 6 in (0, 5)
    require(len(rows) == 348865, "check failed: len(rows) == 348865")
    require(
        {a for a, (cap, *_) in rows.items() if cap <= 100} == known.keys(),
        "check failed: the 100-smooth subset differs from the smaller catalogue",
    )
    return rows


def check_sample_fraction(rows: dict[int, Entry], common: Fraction) -> None:
    """Recompute the threshold by direct residue and divisibility comparisons."""
    primes = [p for p in range(2, 201) if all(p % d for d in range(2, isqrt(p) + 1))]
    strict: dict[int, int] = {}
    weak: dict[int, int] = {}
    for n in range(101, 201):
        f = factorial(n) // 4
        max_divisor = f.bit_length()
        u = gcd(f, 2**max_divisor).bit_length() - 1
        three_power = gcd(f, 3**max_divisor)
        v = 0
        while three_power > 1:
            v += 1
            three_power //= 3
        ua, va = common * u, common * v
        strict[n] = 2 ** (ua.__floor__() + 1) * 3 ** (va.__floor__() + 1)
        weak[n] = 2 ** ua.__ceil__() * 3 ** va.__ceil__()
    witnesses = []
    for lower in rows:
        n = max(101, next(p for p in reversed(primes) if lower % p in (0, p - 1)))
        product = lower * (lower + 1)
        require(product % strict[n] != 0, "check failed: product % strict[n] != 0")
        if product % weak[n] == 0:
            witnesses.append((n, lower))
    require(
        witnesses == [(103, 5218275295232)],
        "check failed: witnesses == [(103, 5218275295232)]",
    )


def main() -> None:
    """Print the feasible corners and the suffixes' sharp common depth fraction."""
    parser = argparse.ArgumentParser(description=__doc__)
    folder = tables_folder()
    parser.add_argument(
        "--odd-table",
        type=Path,
        nargs="?",
        const=folder / ODD_TABLE_NAME,
        help=f"add the 100-smooth catalogue; without a path, {ODD_TABLE_NAME} in the "
        f"folder named by {TABLES_SETTING}",
    )
    parser.add_argument(
        "--twins200",
        type=Path,
        nargs="?",
        const=folder / TWINS_NAME,
        help=f"run the 200-smooth sample; without a path, {TWINS_NAME} in the folder "
        f"named by {TABLES_SETTING}",
    )
    args = parser.parse_args()
    pairs = lehmer_pairs()
    primes = PRIMES_41
    end = 42
    if args.odd_table:
        pairs = extended_pairs(args.odd_table, pairs)
        primes = PRIMES_100
        end = 100
    rows = entries(pairs, primes)
    full = regions(rows, 9, end)
    check_full_region(pairs, primes, 9, end, full)
    for mode, region in zip(("all", "same", "split"), full, strict=True):
        print(
            f"{mode}: " + ", ".join(f"({x},{y}) at {w}" for (x, y), w in region.items())
        )
    for start in (9, 10, 16, 25, 32, 42, 64):
        if start > end:
            continue
        region, _, _ = regions(rows, start, end)
        frac = max(min(p) for p in region)
        print(f"{start}..{end}: common fraction {frac}")
    if args.twins200:
        if not args.odd_table:
            parser.error("--twins200 needs --odd-table for the subset check")
        sample = read_twins(args.twins200, pairs)
        region, _, _ = regions(sample, 101, 200)
        common = max(min(p) for p in region)
        check_sample_fraction(sample, common)
        print(f"101..200 sampled: common fraction {common}; corners {len(region)}")
        print(sorted((w, p) for p, w in region.items() if min(p) == common))


if __name__ == "__main__":
    main()
