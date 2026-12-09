"""Filter smooth consecutive pairs by necessary factorial conditions.

Table A of D. H. Lehmer (1964), DOI 10.1215/ijm/1256067456, supplies the
global height bound. This script independently enumerates up to that bound
and checks every prime threshold against Table A before applying the filters.
Without options the script replays the self-contained Lehmer range and needs no
file. Claim T1.2 needs --odd-table, which adds the corrected 100-smooth catalogue
oddsort.txt from https://web.math.pmf.unizg.hr/~fnajman/oddsort.txt . Its global
completeness comes from the published computation and erratum,
DOI 10.1090/S0025-5718-2013-02696-8.

The downloaded tables are data and are not in the repository. --odd-table without a
path reads oddsort.txt from the folder named by the environment variable
BROCARD_SMOOTH_PAIR_TABLES; when the variable is unset the folder is
../data/smooth-pair-tables relative to the repository root. --odd-table PATH reads
another file. The file is accepted only when its SHA-256 equals ODD_TABLE_HASH.
Standard library only.
"""

import argparse
import os
from hashlib import sha256
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# (largest allowed prime, number of pairs, largest lower member), Table A.
TABLE_A = (
    (2, 1, 1),
    (3, 4, 8),
    (5, 10, 80),
    (7, 23, 4374),
    (11, 40, 9800),
    (13, 68, 123200),
    (17, 108, 336140),
    (19, 167, 11859210),
    (23, 241, 11859210),
    (29, 345, 177182720),
    (31, 482, 1611308699),
    (37, 653, 3463199999),
    (41, 869, 63927525375),
)
PRIMES_41 = tuple(p for p, _, _ in TABLE_A)
PRIMES_100 = (*PRIMES_41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
ODD_TABLE_HASH = "035f2e7342d11bb86d4b7dacad611e7adb5601f8e5352a1e525e0646ad0f4380"
# The setting that names the folder of the downloaded tables, and its default.
TABLES_SETTING = "BROCARD_SMOOTH_PAIR_TABLES"
REPOSITORY = Path(__file__).resolve().parents[2]
DEFAULT_TABLES = REPOSITORY.parent / "data" / "smooth-pair-tables"
ODD_TABLE_NAME = "oddsort.txt"


def tables_folder() -> Path:
    """Return the folder of the downloaded tables, from the setting or its default."""
    return Path(os.environ.get(TABLES_SETTING) or DEFAULT_TABLES)


def read_table(path: Path, expected_hash: str) -> bytes:
    """Return the bytes of a downloaded table after checking its SHA-256."""
    if not path.is_file():
        msg = (
            f"table {path} not found; set {TABLES_SETTING} to the folder that holds "
            f"the downloaded tables, or pass the file's path"
        )
        raise SystemExit(msg)
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"unexpected SHA-256 for {path.name}")
    return data


def odd_smooth(limit: int) -> list[int]:
    """Enumerate odd 41-smooth numbers through the inclusive limit."""
    values = [1]
    for prime in PRIMES_41[1:]:
        previous_count = len(values)
        for i in range(previous_count):
            value = values[i] * prime
            while value <= limit:
                values.append(value)
                value *= prime
    return values


def valuations(value: int, primes: tuple[int, ...]) -> tuple[int, ...]:
    """Return all prime exponents, or an empty tuple for a nonsmooth value."""
    exponents = []
    for prime in primes:
        exponent = 0
        while value % prime == 0:
            exponent += 1
            value //= prime
        exponents.append(exponent)
    return tuple(exponents) if value == 1 else ()


def lehmer_pairs() -> dict[int, tuple[int, ...]]:
    """Enumerate 41-smooth pairs and compare all thirteen published rows."""
    height = TABLE_A[-1][2]
    odds = odd_smooth(height + 1)
    pairs: dict[int, tuple[int, ...]] = {}
    for odd in odds:
        # Exactly one member is odd, so every consecutive pair is visited once.
        for lower in (odd - 1, odd):
            if 1 <= lower <= height:
                exponents = valuations(lower * (lower + 1), PRIMES_41)
                if exponents:
                    pairs[lower] = exponents

    print(f"odd smooth values checked: {len(odds)}")
    for i, (prime, count, largest) in enumerate(TABLE_A, 1):
        smooth = [a for a, ex in pairs.items() if not any(ex[i:])]
        if (len(smooth), max(smooth)) != (count, largest):
            raise ValueError(f"Lehmer Table A mismatch at {prime}")
    return pairs


def extended_pairs(
    path: Path, lehmer: dict[int, tuple[int, ...]]
) -> dict[int, tuple[int, ...]]:
    """Verify the author-hosted file and compare the full 41-smooth subset."""
    raw = read_table(path, ODD_TABLE_HASH)
    pairs = {}
    for line in raw.splitlines():
        x = int(line)
        if x < 3 or x % 2 == 0:
            raise ValueError(f"invalid odd table entry {x}")
        lower = (x - 1) // 2
        exponents = valuations(lower * (lower + 1), PRIMES_100)
        if not exponents or lower in pairs:
            raise ValueError(f"nonsmooth or duplicate pair at {lower}")
        pairs[lower] = exponents
    if len(pairs) != 13374 or max(pairs) != 9591468737351909375:
        raise ValueError("100-smooth count or maximum mismatch")
    size = len(PRIMES_41)
    subset = {a: ex[:size] for a, ex in pairs.items() if not any(ex[size:])}
    if subset != lehmer:
        raise ValueError("41-smooth pairs disagree")
    return pairs


def check_by_divisibility(
    n: int, products: dict[int, int], expected: dict[str, set[int]]
) -> None:
    """Compare each candidate set with a second filter that never factors a pair."""
    # Enumerate primes independently of the catalogue's valuation columns.
    primes = [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]
    largest = max(products.values())
    envelope = 1
    for p in primes:
        power = p
        while power <= largest // p:
            power *= p
        envelope *= power
    # For all input B, B divides this envelope exactly when B is n-smooth.
    primorial = prod(primes)
    upper_band = prod(p for p in primes if 2 * p > n)
    f = prod(range(1, n + 1))
    parts = {p: gcd(f // 4, p ** f.bit_length()) for p in (2, 3, 5, 7)}
    smooth = {a for a, b in products.items() if envelope % b == 0}
    full = {a for a in smooth if products[a] % primorial == 0}
    band = {a for a in full if gcd(products[a] // upper_band, upper_band) == 1}
    # (2a+1)^2 > F is equivalent to a(a+1) >= F/4 since 4 divides F.
    tall = {a for a in smooth if (2 * a + 1) ** 2 > f}
    eligible = band & tall
    two = {a for a in smooth if products[a] % parts[2] == 0}
    actual = {
        "smooth": smooth,
        "full": full,
        "band": band,
        "smooth_height": tall,
        "full_height": full & tall,
        "band_height": eligible,
        "dyadic_height": {
            a for a in eligible if products[a] % (2 * parts[2]) == parts[2]
        },
        "two": two,
        **{
            f"two_{p}": {a for a in two if products[a] % parts[p] == 0}
            for p in (3, 5, 7)
        },
    }
    for name, surviving in actual.items():
        if surviving != expected[name]:
            lower = min(surviving ^ expected[name])
            raise ValueError(f"{name} differs at n={n}, lower member={lower}")


def main() -> None:
    """Verify the selected catalogue and report survivors of each relaxation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--odd-table",
        type=Path,
        nargs="?",
        const=tables_folder() / ODD_TABLE_NAME,
        help=f"add the 100-smooth catalogue; without a path, {ODD_TABLE_NAME} in the "
        f"folder named by {TABLES_SETTING}",
    )
    parser.add_argument(
        "--cross-check",
        action="store_true",
        help="compare every candidate set against independent divisibility tests",
    )
    args = parser.parse_args()
    pairs = lehmer_pairs()
    primes = PRIMES_41
    last_n = 42
    if args.odd_table:
        pairs = extended_pairs(args.odd_table, pairs)
        primes = PRIMES_100
        last_n = 100
    print(
        "B,pairs,largest_lower,full_support_pairs,largest_full_lower,"
        "minimum_missing_primes,all_prefix_primes_allowing_larger_factors"
    )
    for i, prime in enumerate(primes, 1):
        smooth = [a for a, ex in pairs.items() if not any(ex[i:])]
        full = [a for a in smooth if all(pairs[a][:i])]
        minimum_missing = min(pairs[a][:i].count(0) for a in smooth)
        full_prefix = sum(all(ex[:i]) for ex in pairs.values())
        print(
            f"{prime},{len(smooth)},{max(smooth)},{len(full)},"
            f"{max(full, default=0)},{minimum_missing},{full_prefix}"
        )

    print(
        "n,smooth_height,full_height,band_count,band_max,band_height,dyadic_height,"
        "two_three_only_lower_members,two_five_only,two_seven_only,two_only"
    )
    products = (
        {a: ((2 * a + 1) ** 2 - 1) // 4 for a in pairs} if args.cross_check else {}
    )
    for n in range(4, last_n + 1):
        target = factorial(n) // 4
        two_adic = (target & -target).bit_length() - 1
        prime_count = sum(p <= n for p in primes)
        smooth = [a for a, ex in pairs.items() if not any(ex[prime_count:])]
        full = [a for a in smooth if all(pairs[a][:prime_count])]
        band = [
            a
            for a in full
            if all(
                e == 1 for p, e in zip(primes, pairs[a], strict=True) if n // 2 < p <= n
            )
        ]
        eligible = sorted(a for a in band if a * (a + 1) >= target)
        dyadic = [a for a in eligible if pairs[a][0] == two_adic]
        smooth_height = {a for a in smooth if a * (a + 1) >= target}
        full_height = {a for a in full if a * (a + 1) >= target}
        # These four control filters use only smoothness and the specified lower
        # valuation bounds, independently of the height, support and band tests.
        target_ex = valuations(target, primes)
        two_only = [a for a in smooth if pairs[a][0] >= two_adic]
        two_three = sorted(a for a in two_only if pairs[a][1] >= target_ex[1])
        two_five = {a for a in two_only if pairs[a][2] >= target_ex[2]}
        two_seven = {a for a in two_only if pairs[a][3] >= target_ex[3]}
        if args.cross_check:
            check_by_divisibility(
                n,
                products,
                {
                    "smooth": set(smooth),
                    "full": set(full),
                    "band": set(band),
                    "smooth_height": smooth_height,
                    "full_height": full_height,
                    "band_height": set(eligible),
                    "dyadic_height": set(dyadic),
                    "two": set(two_only),
                    "two_3": set(two_three),
                    "two_5": two_five,
                    "two_7": two_seven,
                },
            )
        # Separate surviving lower members with | so each output row remains CSV.
        band_list = "|".join(map(str, eligible))
        dyadic_list = "|".join(map(str, dyadic))
        two_three_list = "|".join(map(str, two_three))
        print(
            f"{n},{int(bool(smooth_height))},{int(bool(full_height))},{len(band)},"
            f"{max(band, default=0)},{band_list},{dyadic_list},{two_three_list},"
            f"{int(bool(two_five))},{int(bool(two_seven))},{int(bool(two_only))}"
        )
    if args.cross_check:
        print(f"all eleven candidate sets agreed at each index from 4 through {last_n}")


if __name__ == "__main__":
    main()
