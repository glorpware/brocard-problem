"""Checks around the prime strip q <= n < 2q, written independently of the edition.

1. The 17 pairs (n, +-q) reported through n = 10^6: each satisfies q^3 | n! +- q and
   n! +- q is not a cube modulo the listed prime. (Completeness is not checked here.)
2. Odd primes q <= OFFSET_THROUGH at distance 1..8 from the midpoint (3q-1)/2: the
   pairs with q^2 | n! +- q must be those of offsets.csv.
3. Odd primes q <= HALF_THROUGH with ((q-1)/2)!^2 = +-1 mod q^2, found from the half
   factorial and again from (q-1)! + 4^(q-1) = 0 mod q^2.

Reads million_obstructions.csv and offsets.csv; writes strip_checks.csv.
"""

import csv
from pathlib import Path

OFFSET_THROUGH = 3000
HALF_THROUGH = 100_000


def primes_up_to(limit: int) -> list[int]:
    """Return the primes up to the limit."""
    composite = bytearray(limit + 1)
    found = []
    for n in range(2, limit + 1):
        if not composite[n]:
            found.append(n)
            composite[n * n :: n] = b"\1" * len(range(n * n, limit + 1, n))
    return found


def reduced_factorial(n: int, q: int, modulus: int) -> int:
    """Return n!/q modulo `modulus`, for q <= n < 2q."""
    value = 1
    for j in range(2, q):
        value = value * j % modulus
    for j in range(q + 1, n + 1):
        value = value * j % modulus
    return value


def check_strip_pairs() -> int:
    """Check every listed pair and its witness modulus."""
    with Path("million_obstructions.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        n, shift, ell = (int(row[key]) for key in ("index", "shift", "noncube_modulus"))
        q, sign = abs(shift), 1 if shift > 0 else -1
        # q^3 divides n! + shift exactly when q^2 divides n!/q + sign.
        assert (reduced_factorial(n, q, q * q) + sign) % (q * q) == 0, (n, shift)
        factorial = 1
        for j in range(2, n + 1):
            factorial = factorial * j % ell
        assert (factorial + shift) % ell not in {pow(a, 3, ell) for a in range(ell)}
    return len(rows)


def check_offsets() -> int:
    """Search directly near the midpoint and compare with offsets.csv."""
    expected = set()
    with Path("offsets.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            q = int(row["prime"])
            if q <= OFFSET_THROUGH:
                expected.add((int(row["index"]), int(row["shift_sign"]) * q))
    found = set()
    for q in primes_up_to(OFFSET_THROUGH)[1:]:
        middle = (3 * q - 1) // 2
        for t in range(1, 9):
            for n in (middle - t, middle + t):
                if not q <= n < 2 * q:
                    continue
                value = reduced_factorial(n, q, q)
                for sign in (-1, 1):
                    if (value + sign) % q == 0:
                        found.add((n, sign * q))
    listed = {pair for pair in expected if abs(pair[1]) <= pair[0] < 2 * abs(pair[1])}
    assert found == listed, (found - listed, listed - found)
    return len(found)


def half_factorial_primes() -> list[int]:
    """Find the exceptional primes two ways."""
    by_half = []
    by_wilson = []
    for q in primes_up_to(HALF_THROUGH)[1:]:
        square = q * q
        h = (q - 1) // 2
        value = 1
        for j in range(2, h + 1):
            value = value * j % square
        if (value * value + (1 if h % 2 == 0 else -1)) % square == 0:
            by_half.append(q)
        for j in range(h + 1, q):
            value = value * j % square
        if (value + pow(4, q - 1, square)) % square == 0:
            by_wilson.append(q)
    assert by_half == by_wilson, (by_half, by_wilson)
    return by_half


def main() -> None:
    """Run the three checks and write the results."""
    pairs = check_strip_pairs()
    offsets = check_offsets()
    primes = half_factorial_primes()
    assert pairs == 17
    assert primes == [3, 11, 31, 47, 53], primes
    rows = [
        ("check", "range", "result"),
        ("listed strip pairs verified", "n<=10^6, listed only", str(pairs)),
        ("midpoint pairs with q^2 | n!+-q", f"q<={OFFSET_THROUGH}", str(offsets)),
        ("half-factorial primes", f"q<={HALF_THROUGH}", " ".join(map(str, primes))),
    ]
    with Path("strip_checks.csv").open("w", newline="") as handle:
        csv.writer(handle, lineterminator="\n").writerows(rows)
    for row in rows[1:]:
        print(*row, sep=" | ")


if __name__ == "__main__":
    main()
