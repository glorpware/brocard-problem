"""Second methods added after review, for claims whose first two checks shared code.

    python second_checks.py DIR

DIR holds the earlier datasets prime-strip, cube-distances and base-distances. Writes
second_checks.csv, one row per claim; any disagreement stops the program.
"""

# --- Imports --- #
import csv
import math
import sqlite3
import sys
from collections import Counter
from pathlib import Path

# --- Configuration --- #
EXPONENT_LEVELS = (
    (1, 100),
    (1, 20),
    (1, 10),
    (1, 5),
    (1, 4),
    (1, 3),
    (2, 5),
    (1, 2),
)
CHECKPOINTS = (1000, 10000, 100000, 1000000)
BITS = 200
EXACT_THROUGH = 100


# --- Shared arithmetic --- #


################################################################
def primes_below(limit: int) -> list[int]:
    """Return the primes below `limit`."""
    marks = bytearray([1]) * limit
    marks[:2] = b"\0\0"
    for p in range(2, math.isqrt(limit - 1) + 1):
        if marks[p]:
            marks[p * p :: p] = bytes(len(range(p * p, limit, p)))
    return [p for p in range(limit) if marks[p]]


################################################################
def exponent(n: int, p: int) -> int:
    """Return the exponent of the prime p in n!."""
    total = 0
    while n:
        n //= p
        total += n
    return total


################################################################
def rows(folder: Path, name: str, query: str) -> list[tuple[int, ...]]:
    """Read rows from one earlier dataset."""
    path = folder / f"2026-12-06-{name}" / f"2026-12-06-{name}.sqlite3"
    connection = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        return list(connection.execute(query))
    finally:
        connection.close()


# --- Checks --- #


################################################################
def square_window() -> str:
    """M5.1: another sieve in front of the exact square test, 2 <= n <= 5000."""
    moduli = [p for p in primes_below(5300) if p > 5100][:12]
    squares = {p: {x * x % p for x in range(p)} for p in moduli}
    factorial = 1
    hits: list[int] = []
    near: list[int] = []
    for n in range(2, 5001):
        factorial *= n
        s = math.isqrt(factorial)
        residues = [(p, s % p, factorial % p, squares[p]) for p in moduli]
        for j in range(1, n + 1):
            if all(((a + j) ** 2 - b) % p in sq for p, a, b, sq in residues):
                value = (s + j) ** 2 - factorial
                if math.isqrt(value) ** 2 == value:
                    hits.append(n)
        gap = min(factorial - s * s, (s + 1) ** 2 - factorial)
        small = 5 * (gap.bit_length() - 1) <= factorial.bit_length()
        if gap <= 1 or (small and gap**5 <= factorial):
            near.append(n)
    assert (len(hits), max(hits), near) == (33, 18, [2, 4, 5, 7])
    return "33 window squares, last n = 18; near squares at n = 2, 4, 5, 7"


################################################################
def circle_points() -> str:
    """N4.6: count the points through primitive Pythagorean triples."""
    for n in range(4, 11):
        size = math.factorial(n)
        counted = Counter({1: 4})
        for m in range(2, math.isqrt(size) + 1):
            for k in range(1, m):
                h = m * m + k * k
                if (m - k) % 2 and math.gcd(m, k) == 1 and size % h == 0:
                    counted[h] += 8
        formula = {1: 4}
        for p in primes_below(n + 1):
            if p % 4 == 1:
                formula = {
                    c * p**j: w * (2 if j else 1)
                    for c, w in formula.items()
                    for j in range(exponent(n, p) + 1)
                }
        assert dict(counted) == formula, n
    return "4 <= n <= 10 agree with the formula"


################################################################
def strip_noncubes(folder: Path) -> str:
    """K3.7: a modulus at which each n! + shift is not a cube."""
    pairs = rows(folder, "prime-strip", 'select "index", shift from prime_band')
    candidates = primes_below(200000)
    for n, shift in pairs:
        for ell in candidates:
            if ell > n and ell % 3 == 1:
                factorial = 1
                for j in range(2, n + 1):
                    factorial = factorial * j % ell
                value = (factorial + shift) % ell
                if value and pow(value, (ell - 1) // 3, ell) != 1:
                    break
        else:
            raise AssertionError((n, shift))
        # With q = |shift|, q^3 divides n! + shift and q^4 does not, so a higher
        # power could only be a cube.
        q = abs(shift)
        exact = math.factorial(n) + shift
        assert exact % q**3 == 0
        assert exact % q**4 != 0
    assert len(pairs) == 16
    return "16 pairs, each a non-cube modulo some prime"


################################################################
def half_factorials() -> str:
    """M1.15: h! reduced modulo products of blocks of q^2."""
    primes = primes_below(100001)[1:]
    exact, reached, found = 1, 0, []
    for first in range(0, len(primes), 200):
        block = primes[first : first + 200]
        k = (block[0] - 1) // 2
        exact *= math.prod(range(reached + 1, k + 1))
        reached = k
        modulus = math.prod(p * p for p in block)
        running = exact % modulus
        for p in block:
            while k < (p - 1) // 2:
                k += 1
                running = running * k % modulus
            x = running % (p * p)
            if (x * x - 1) % (p * p) == 0 or (x * x + 1) % (p * p) == 0:
                found.append(p)
    assert found == [3, 11, 31, 47, 53]
    return "3, 11, 31, 47, 53"


################################################################
def quartet_images() -> str:
    """R1.7: compare the set of roots with the set of images of t^2 + 3t + 1."""
    for n in range(4, 10):
        modulus = math.factorial(n)
        roots = {m for m in range(modulus) if (m * m - 1) % modulus == 0}
        images = {(t * t + 3 * t + 1) % modulus for t in range(modulus)}
        assert roots <= images, n
    assert len(roots) == 32
    return "every root is an image for 4 <= n <= 9"


################################################################
def fourth_powers() -> str:
    """N1.8: the exact factorials at the two hits."""
    for n, q in ((10447, 4451), (70929, 35221)):
        value = math.factorial(n) + q * q
        assert value % q**4 == 0
        assert value % q**5 != 0
    return "q^4 divides exactly at both pairs"


################################################################
def pell_denominators() -> str:
    """A6.5: continued fractions by Euclid on two rationals that enclose sqrt(D)."""
    primes = primes_below(1001)
    factorial, small = 1, []
    for n in range(1, 1001):
        factorial *= n
        if n < 4:
            continue
        d = math.prod(p for p in primes if p <= n and exponent(n, p) % 2)
        cap = math.isqrt(factorial // d)
        assert cap * cap * d == factorial
        precision = 2 * cap.bit_length() + d.bit_length() + 80
        root = math.isqrt(d << (2 * precision))
        ends = [[root, 1 << precision], [root + 1, 1 << precision]]
        p0, p1, q0, q1 = 0, 1, 1, 0
        while True:
            terms = []
            for end in ends:
                a, rest = divmod(end[0], end[1])
                end[0], end[1] = end[1], rest
                terms.append(a)
            assert terms[0] == terms[1], n
            p0, p1 = p1, terms[0] * p1 + p0
            q0, q1 = q1, terms[0] * q1 + q0
            if q1 > cap:
                break
            if p1 * p1 - d * q1 * q1 == 1:
                small.append(n)
                break
    assert max(small) == 28
    return "last n with a fundamental solution inside the cap is 28"


################################################################
def screen_controls(folder: Path) -> str:
    """M1.11: the screens' survivors are as many as the d-th powers that must pass."""
    for table, count in (("power_screen", 38), ("replay_screen", 43)):
        query = f"select degree, residue_survivors, prime_survivors from {table}"
        for degree, survivors, primes in rows(folder, "cube-distances", query):
            moduli = [r for r in primes_below(100000) if r % degree == 1][:count]
            blocked = [2, *moduli]
            if table == "power_screen":
                blocked.append(degree)
            expected = 0
            x = 1
            while x**degree <= 10**12:
                if x**degree > 100000 and all(x % r for r in blocked):
                    expected += 1
                x += 2
            assert (survivors, primes) == (expected, 0), (table, degree)
    return "survivors of both screens = odd d-th powers prime to the moduli"


################################################################
def power_counts(folder: Path) -> str:
    """K4.4: recount with integer intervals for n! and for the powers themselves."""
    query = (
        "select indices, numerator, denominator, base2, base3, both "
        "from fixed_base_counts"
    )
    table = {row[:3]: list(row[3:]) for row in rows(folder, "base-distances", query)}
    # Each number is held as (low, high, shift): low*2^shift <= value <= high*2^shift.
    factorial = (1, 1, 0)
    # For each base b: the exponent k with b^k <= n! < b^(k+1), and both powers.
    powers = {b: (0, (1, 1, 0), (b, b, 0)) for b in (2, 3)}
    totals = [[0, 0, 0] for _ in EXPONENT_LEVELS]
    exact = 1

    def times(x: tuple[int, int, int], k: int) -> tuple[int, int, int]:
        low, high, shift = x[0] * k, x[1] * k, x[2]
        extra = high.bit_length() - BITS
        if extra > 0:
            return low >> extra, -(-high >> extra), shift + extra
        return low, high, shift

    def at_most(
        a: int, x: tuple[int, int, int], b: int, y: tuple[int, int, int]
    ) -> bool:
        base = min(x[2], y[2])
        up_x, up_y = x[2] - base, y[2] - base
        if (a * x[1]) << up_x <= (b * y[0]) << up_y:
            return True
        assert (a * x[0]) << up_x > (b * y[1]) << up_y, "undecided"
        return False

    for n in range(1, max(CHECKPOINTS) + 1):
        factorial = times(factorial, n)
        small = n <= EXACT_THROUGH
        if small:
            exact *= n
        flags = []
        for base, (k, below, above) in powers.items():
            while (
                base ** (k + 1) <= exact if small else at_most(1, above, 1, factorial)
            ):
                k, below, above = k + 1, above, times(above, base)
            powers[base] = (k, below, above)
            if small:
                gap = min(exact - base**k, base ** (k + 1) - exact)
                flags.append([c * gap <= a * exact for a, c in EXPONENT_LEVELS])
            else:
                flags.append(
                    [
                        at_most(c - a, factorial, c, below)
                        or at_most(c, above, c + a, factorial)
                        for a, c in EXPONENT_LEVELS
                    ]
                )
        for bucket, u, v in zip(totals, *flags, strict=True):
            bucket[0] += u
            bucket[1] += v
            bucket[2] += u and v
        if n in CHECKPOINTS:
            for (a, c), bucket in zip(EXPONENT_LEVELS, totals, strict=True):
                assert table[n, a, c] == bucket, (n, a, c, bucket)
    return f"{len(table)} rows agree"


# --- Main --- #


################################################################
def main() -> None:
    """Run every check and write the results."""
    folder = Path(sys.argv[1])
    results = [
        ("M5.1", square_window()),
        ("N4.6", circle_points()),
        ("K3.7", strip_noncubes(folder)),
        ("M1.15", half_factorials()),
        ("R1.7", quartet_images()),
        ("N1.8", fourth_powers()),
        ("A6.5", pell_denominators()),
        ("M1.11", screen_controls(folder)),
        ("K4.4", power_counts(folder)),
    ]
    with Path("second_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("claim", "result"))
        writer.writerows(results)
    for claim, result in results:
        print(claim, result)


if __name__ == "__main__":
    main()
