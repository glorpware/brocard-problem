"""Measure how robustly the third level excludes ramified squareclasses."""

# --- Imports --- #
from dataclasses import dataclass
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path

# --- Configuration --- #
FIRST = 4
LAST = 8192
CLEAR = 737
ORDER = run_path(str(Path(__file__).with_name("order_ranks.py")))


# --- Types --- #
type Primes = tuple[int, ...]
type Failures = dict[int, Primes]


################################################################
@dataclass(frozen=True)
class Result:
    """All third-level primes and each nonidentity word's rejecting subsequence."""

    primes: Primes
    failed: Failures


################################################################
@dataclass(frozen=True)
class Margin:
    """Worst individual word for each statistic at a fixed index."""

    n: int
    count: int
    checks: int
    first: int
    place: int
    distance: int


# --- Two independent methods --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Stop on any disagreement, including in optimized mode."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def by_parity(n: int, primes: Primes, rows: Primes) -> Result:
    """Solve the binary rows, then test each word by parity of nonsquares."""
    active = [j for j, p in enumerate(primes) if ORDER["floor_exponent"](n, p) % 2]
    support = sum(1 << j for j in active)
    disc = prod(primes[j] for j in active)
    mask = support | int(disc % 4 == 3)
    tests: list[int] = []
    eligible: dict[int, int] = {}
    for j, p in enumerate(primes[1:], 1):
        row = rows[j]
        minus = ((row & support).bit_count() + p // 2) % 2
        if support >> j & 1:
            tests.append((row & mask) | (minus << j))
        elif not minus and p % 8 in (1, 7):
            eligible[p] = row
    failed: Failures = {}
    for word in ORDER["row_solutions"](mask, tests):
        if word:
            d = prod(primes[j] for j in ORDER["positions"](word))
            failed[d] = tuple(
                p for p, row in eligible.items() if (word & row).bit_count() % 2
            )
    return Result(tuple(eligible), failed)


################################################################
def by_euler(factors: dict[int, int], columns: Primes) -> Result:
    """Reduce columns and evaluate direct Euler powers at each test prime."""
    primes = tuple(sorted(factors))
    disc = prod(p for p, e in factors.items() if e % 2)
    odd = [j for j, p in enumerate(primes) if j and disc % p == 0]
    words = ORDER["ramified"](primes, odd, disc, columns)
    tests: list[int] = []
    for p in primes[1:]:
        symbol = pow(disc, (p - 1) // 2, p)
        if symbol and (p - (1 if symbol == 1 else -1)) % 8 == 0:
            tests.append(p)
    failed = {
        d: tuple(p for p in tests if pow(d, (p - 1) // 2, p) != 1)
        for d in words
        if d > 1
    }
    return Result(tuple(tests), failed)


# --- Comparisons --- #


################################################################
def compare(n: int, left: Result, right: Result) -> Margin:
    """Compare entire lists and encode a missing witness by zero distance."""
    ensure(left == right, f"disagreement at {n}")
    failed = left.failed
    ensure(bool(failed), "missing principal relation")
    if n in (4, 5, 7):
        ensure(failed[{4: 3, 5: 6, 7: 14}[n]] == (), f"known solution at {n}")
    distance = min(map(len, failed.values()))
    first = max((x[0] for x in failed.values() if x), default=0)
    place = left.primes.index(first) + 1 if first else 0
    return Margin(n, len(failed), len(left.primes), first, place, distance)


################################################################
def report(data: list[Margin]) -> None:
    """Report exact extrema, retaining the first index of a tie."""
    zeros = [r.n for r in data if not r.distance]
    ensure(len(zeros) == 155 and max(zeros) == CLEAR - 1, "B5.18 control")
    print(
        "range, words, nontrivial kernels, last",
        FIRST,
        LAST,
        sum(r.count for r in data),
        len(zeros),
        max(zeros),
    )
    for cutoff in (CLEAR, 1024, 2048, 4096):
        part = [r for r in data if r.n >= cutoff]
        print("starting at, words", cutoff, sum(r.count for r in part))
        print("last first prime", max(part, key=lambda r: r.first))
        print("last position", max(part, key=lambda r: r.place))
        print("least distance", min(part, key=lambda r: r.distance))
        print("least fraction", min(part, key=lambda r: Fraction(r.distance, r.checks)))
        print(
            "worst relative prefix",
            max(part, key=lambda r: Fraction(r.first, r.n.bit_length() ** 2)),
        )
    for k in (3, 4, 5, 6, 8, 10):
        bad = [r.n for r in data if not r.checks or k * r.distance < r.checks]
        print("below 1/k or empty, k, count, last", k, len(bad), max(bad))


# --- Entry point --- #


################################################################
def main() -> None:
    """Measure all nonidentity words through the rank replay limit."""
    left, right = ORDER["sieve"](LAST), ORDER["trial_primes"](LAST)
    rows, columns = ORDER["square_rows"](left), ORDER["euler_columns"](right)
    factors: dict[int, int] = {}
    data: list[Margin] = []
    for n in range(2, LAST + 1):
        ORDER["update"](factors, n, right)
        if n >= FIRST:
            a = by_parity(n, tuple(p for p in left if p <= n), rows)
            b = by_euler(factors, columns)
            data.append(compare(n, a, b))
    report(data)


if __name__ == "__main__":
    main()
