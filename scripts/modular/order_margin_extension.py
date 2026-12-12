"""Stress-test the proposed rank and distance bounds on a disjoint interval."""

# --- Imports --- #
from dataclasses import dataclass
from fractions import Fraction
from math import factorial, prod
from pathlib import Path
from runpy import run_path

# --- Configuration --- #
FIRST = 8193
LAST = 16384
MARGIN = run_path(str(Path(__file__).with_name("order_margin.py")))
ORDER = MARGIN["ORDER"]


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Extremes:
    """Summarize witness positions and minimum distances for an index."""

    n: int
    count: int
    checks: int
    first: int
    place: int
    distance: int
    mass_ok: bool


# --- Checks --- #


################################################################
def mass(n: int, primes: tuple[int, ...], factors: dict[int, int], value: int) -> bool:
    """Compare the mass cutoff by floors and by accumulated valuations."""
    odd = ((p, ORDER["floor_exponent"](n, p)) for p in primes if p > 2)
    a: int = prod(p**e for p, e in odd if e % 2)
    b = prod(p**e for p, e in factors.items() if p != 2 and e % 2)
    left = a**4 > factorial(n)
    right = b**3 > value // b
    if a != b or left != right:
        raise ArithmeticError(f"mass disagreement at {n}")
    return left


################################################################
def report(data: list[Extremes]) -> None:
    """Report violations as data, including any empty conductor or kernel failure."""
    print("first, last, words", data[0].n, data[-1].n, sum(t.count for t in data))
    for k in (3, 4, 5, 6, 9):
        bad = [r.n for r in data if not r.checks or k * r.distance < r.checks]
        print("below 1/k or empty, k, count, last", k, len(bad), max(bad, default=0))
    print("mass exceptions", [r.n for r in data if not r.mass_ok])
    print("kernel exceptions", [r.n for r in data if not r.distance])
    print("last first prime", max(data, key=lambda r: r.first))
    print("last position", max(data, key=lambda r: r.place))
    print("least distance", min(data, key=lambda r: r.distance))
    tested = [r for r in data if r.checks]
    if tested:
        print(
            "least fraction", min(tested, key=lambda r: Fraction(r.distance, r.checks))
        )
    print("maximum words", max(data, key=lambda r: r.count))


# --- Entry point --- #


################################################################
def main() -> None:
    """Advance the factorial from two and analyze exactly the new range."""
    left, right = ORDER["sieve"](LAST), ORDER["trial_primes"](LAST)
    rows, columns = ORDER["square_rows"](left), ORDER["euler_columns"](right)
    factors: dict[int, int] = {}
    value = 1
    data: list[Extremes] = []
    for n in range(2, LAST + 1):
        value *= n
        ORDER["update"](factors, n, right)
        if n < FIRST:
            continue
        primes = tuple(p for p in left if p <= n)
        a = MARGIN["by_parity"](n, primes, rows)
        b = MARGIN["by_euler"](factors, columns)
        t = MARGIN["compare"](n, a, b)
        good = mass(n, primes, factors, value)
        data.append(Extremes(n, t.count, t.checks, t.first, t.place, t.distance, good))
        if not t.distance:
            print(
                "surviving words",
                n,
                [d for d, failures in a.failed.items() if not failures],
                flush=True,
            )
        if not n % 512:
            print("compared through", n, flush=True)
    report(data)


if __name__ == "__main__":
    main()
