"""Second implementations of three finite claims of edition VII.

    python check_small_claims.py

Reads equal_power_hits.csv and interval_counts.csv.

* J5.8: every n! = m^3 - a^3 (m + a >= 0) and n! = m^4 - a^4 (m, a >= 0) with
  2 <= n <= 30, by solving for a at each divisor d = m - a of n!.
* J3.9: for 1 <= n <= 27182, 2n*T(n) <= n!/T(n) fails only for n = 1, 2, 5, where
  T(n) is the part of n! made of primes 1 mod 4.
* J6.2: the interval counts, by listing every perfect power near n! for n <= 12.
"""

# --- Imports --- #
import csv
import math
from pathlib import Path

# --- Configuration --- #
LAST_DIVISOR_INDEX = 30
LAST_MASS_INDEX = 27182
LAST_COUNT_INDEX = 12


################################################################
def prime_exponents(n: int) -> dict[int, int]:
    """Return the factorization of n! by Legendre's formula."""
    exponents = {}
    for p in range(2, n + 1):
        if all(p % d for d in range(2, math.isqrt(p) + 1)):
            total, rest = 0, n
            while rest:
                rest //= p
                total += rest
            exponents[p] = total
    return exponents


################################################################
def divisors_up_to(factors: dict[int, int], bound: int) -> list[int]:
    """Return the divisors of the factored number that are at most bound."""
    found = [1]
    for p, exponent in factors.items():
        found = [
            scaled
            for d in found
            for e in range(exponent + 1)
            if (scaled := d * p**e) <= bound
        ]
    return found


################################################################
def cube_root(value: int) -> int:
    """Return the largest integer whose cube is at most value, by bisection."""
    low, high = 0, 1 << (value.bit_length() // 3 + 1)
    while low < high:
        middle = (low + high + 1) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle - 1
    return low


################################################################
def cube_hits(f: int, factors: dict[int, int]) -> list[tuple[int, int]]:
    """Solve (a+d)^3 - a^3 = f with 2a + d >= 0, a quadratic in a."""
    hits = []
    # With m + a >= 0 the difference is at least d^3/4.
    for d in divisors_up_to(factors, cube_root(4 * f)):
        discriminant = 12 * d * f - 3 * d**4
        if discriminant < 0:
            continue
        root = math.isqrt(discriminant)
        if root * root == discriminant and (root - 3 * d * d) % (6 * d) == 0:
            a = (root - 3 * d * d) // (6 * d)
            hits.append((a + d, a))
    return hits


################################################################
def quartic_hits(f: int, factors: dict[int, int]) -> list[tuple[int, int]]:
    """Solve (a+d)^4 - a^4 = f with a >= 0 by bisection; the left side increases."""
    hits = []
    for d in divisors_up_to(factors, math.isqrt(math.isqrt(f)) + 1):
        low, high = 0, 1
        while (high + d) ** 4 - high**4 < f:
            high *= 2
        while low < high:
            middle = (low + high) // 2
            if (middle + d) ** 4 - middle**4 < f:
                low = middle + 1
            else:
                high = middle
        if (low + d) ** 4 - low**4 == f:
            hits.append((low + d, low))
    return hits


################################################################
def equal_power_hits(last: int) -> set[tuple[int, int, int, int, int]]:
    """Return every (n, k, m, a, gcd) for k = 3, 4."""
    found = set()
    for n in range(2, last + 1):
        f, factors = math.factorial(n), prime_exponents(n)
        for k, search in ((3, cube_hits), (4, quartic_hits)):
            for m, a in search(f, factors):
                assert m**k - a**k == f
                found.add((n, k, m, a, math.gcd(m, a)))
    return found


################################################################
def mass_exceptions(last: int) -> list[int]:
    """Return the n <= last where n!/T(n) < 2n*T(n)."""
    smallest = list(range(last + 1))
    for p in range(2, math.isqrt(last) + 1):
        if smallest[p] == p:
            for multiple in range(p * p, last + 1, p):
                smallest[multiple] = min(smallest[multiple], p)
    inside, outside, exceptions = 1, 1, []
    for n in range(1, last + 1):
        rest = n
        while rest > 1:
            p = smallest[rest]
            rest //= p
            if p % 4 == 1:
                inside *= p
            else:
                outside *= p
        if outside < 2 * n * inside:
            exceptions.append(n)
    return exceptions


################################################################
def powers_between(low: int, high: int, least: int) -> set[int]:
    """Return the integers in [low, high] equal to m^k with |m| >= 2 and k >= least."""
    reach = max(abs(low), abs(high))
    found = set()
    base = 2
    while base**least <= reach:
        value, k = base**least, least
        while value <= reach:
            if low <= value <= high:
                found.add(value)
            if k % 2 and low <= -value <= high:
                found.add(-value)
            value, k = value * base, k + 1
        base += 1
    return found


################################################################
def check_counts(rows: list[dict[str, str]], last: int) -> int:
    """Recount every table row with n <= last and return how many were checked."""
    checked = 0
    for row in rows:
        n = int(row["n"])
        if n > last:
            continue
        f = math.factorial(n)
        low, high = f + int(row["min_shift"]), f + int(row["max_shift"])
        count = len(powers_between(low, high, int(row["min_exponent"])))
        assert count == int(row["distinct_shifts"]), row
        checked += 1
    return checked


################################################################
def main() -> None:
    """Run the three checks."""
    with Path("equal_power_hits.csv").open(newline="") as file:
        reported = {
            (int(r["n"]), int(r["k"]), int(r["m"]), int(r["a"]), int(r["gcd"]))
            for r in csv.DictReader(file)
        }
    found = equal_power_hits(LAST_DIVISOR_INDEX)
    assert found == reported
    print("equal-power hits:", sorted(found))

    exceptions = mass_exceptions(LAST_MASS_INDEX)
    assert exceptions == [1, 2, 5]
    print("quartic mass exceptions:", exceptions)

    with Path("interval_counts.csv").open(newline="") as file:
        rows = list(csv.DictReader(file))
    print("interval rows recounted:", check_counts(rows, LAST_COUNT_INDEX))
    f = math.factorial(10)
    assert len(powers_between(f, 2 * f - 1, 2)) == 831
    assert len(powers_between(f, 2 * f - 1, 3)) == 53
    assert not powers_between(f - 100, f + 100, 2)
    print("n = 10: 831 shifts (k >= 2), 53 (k >= 3), none within 100 of 10!")


if __name__ == "__main__":
    main()
