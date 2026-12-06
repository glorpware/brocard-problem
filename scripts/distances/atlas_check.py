"""Second enumeration of n! +- q^a = m^k (k >= 3) for edition IX's prime-power atlas.

Range: q in {2,3,5,7,11,13}, 1 <= a <= 256, every n with v_q(n!) <= a, both signs.
Differences from the edition's programs: residue screens use moduli above 10007, and
roots are taken by Newton's iteration.

Reads solutions.csv as the reference and writes atlas_check.csv with the same columns.
"""

import csv
from functools import cache
from pathlib import Path

BASES = (2, 3, 5, 7, 11, 13)
TOP = 256
SCREEN_FROM = 10_007
SCREENS = 6


@cache
def is_prime(n: int) -> bool:
    """Decide primality by trial division."""
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if n % k == 0:
            return False
        k += 1
    return True


@cache
def screen_moduli(k: int) -> tuple[int, ...]:
    """Primes 1 mod k above SCREEN_FROM."""
    found: list[int] = []
    p = (SCREEN_FROM // k + 1) * k + 1
    while len(found) < SCREENS:
        if is_prime(p):
            found.append(p)
        p += k
    return tuple(found)


def floor_root(value: int, k: int) -> int:
    """Return the floor of the k-th root of a positive integer."""
    x = 1 << -(-value.bit_length() // k)
    while True:
        y = ((k - 1) * x + value // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def basic_degrees(limit: int) -> list[int]:
    """Degree 4 and the odd primes below the limit."""
    return [k for k in range(3, limit) if k == 4 or is_prime(k)]


@cache
def candidate_degrees(valuation: int, bits: int) -> list[int]:
    """Basic degrees that a target of this valuation and size can have."""
    if valuation:
        return [k for k in basic_degrees(valuation + 1) if valuation % k == 0]
    return basic_degrees(bits)


def may_be_power(target: int, k: int) -> bool:
    """Screen by residues, then decide with an exact root."""
    magnitude = abs(target)
    for p in screen_moduli(k):
        residue = magnitude % p
        if residue and pow(residue, (p - 1) // k, p) != 1:
            return False
    root = floor_root(magnitude, k)
    return bool(root**k == magnitude)


def solutions_of(target: int) -> list[tuple[int, int]]:
    """All (m, k) with m^k = target, |m| >= 2 and k >= 3."""
    magnitude = abs(target)
    found = []
    for k in range(3, magnitude.bit_length()):
        if target < 0 and k % 2 == 0:
            continue
        root = floor_root(magnitude, k)
        if root**k == magnitude and root >= 2:
            if k % 2 == 0:
                found += [(root, k), (-root, k)]
            else:
                found.append((root if target > 0 else -root, k))
    return found


def main() -> None:
    """Enumerate, compare with the reference table and write the result."""
    found = []
    targets = 0
    for q in BASES:
        powers = [q**a for a in range(TOP + 1)]
        factorial, n, valuation = 1, 0, 0
        while valuation <= TOP:
            for a in range(max(1, valuation), TOP + 1):
                for sign in (-1, 1):
                    targets += 1
                    target = factorial + sign * powers[a]
                    if abs(target) < 8:
                        continue
                    # Unequal valuations: the target has the smaller one.
                    v = valuation
                    if valuation == a:
                        rest = abs(target) // powers[a]
                        while rest % q == 0:
                            rest //= q
                            v += 1
                    if any(
                        may_be_power(target, k)
                        for k in candidate_degrees(v, abs(target).bit_length())
                        if target > 0 or k % 2
                    ):
                        found += [
                            (q, a, sign, n, m, k) for m, k in solutions_of(target)
                        ]
            n += 1
            factorial *= n
            multiple = n
            while multiple % q == 0:
                multiple //= q
                valuation += 1
        print("base", q, "done through n =", n - 1, flush=True)
    with Path("solutions.csv").open(newline="") as handle:
        reference = sorted(
            tuple(int(cell) for cell in row.values()) for row in csv.DictReader(handle)
        )
    assert sorted(found) == reference, sorted(set(found) ^ set(reference))
    assert targets == 2_344_334, targets
    with Path("atlas_check.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("q", "a", "sign", "n", "m", "k"))
        writer.writerows(sorted(found))
    print(targets, "targets;", len(found), "signed solutions, equal to the reference")


if __name__ == "__main__":
    main()
