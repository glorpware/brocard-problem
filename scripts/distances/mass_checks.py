"""Run the finite mass inequalities of edition IX's index bound by two programs.

check.py (the edition's) is imported for its integer comparisons; its own entry point
would also compile finite.cpp, so that program is ported here instead.

Writes mass_checks.csv. Usage: python mass_checks.py
"""

import csv
import importlib
from pathlib import Path

QUARTIC_THROUGH = 6_000_000
CUBIC_THROUGH = 27_182
UNIT = 1 << 60


def finite_port(limit: int) -> tuple[list[int], int]:
    """Port of finite.cpp: lower bounds for n!/(2^n T^2) with a binary mantissa.

    T is the part of n! on primes 1 mod 4. Returns the indices where the bound
    does not exceed 4, and the final binary exponent.
    """
    part = [1] * (limit + 1)
    composite = bytearray(limit + 1)
    for q in range(2, limit + 1):
        if composite[q]:
            continue
        if q * q <= limit:
            composite[q * q :: q] = b"\1" * len(range(q * q, limit + 1, q))
        if q % 4 != 1:
            continue
        power = q
        while power <= limit:
            for j in range(power, limit + 1, power):
                part[j] *= q
            power *= q
    exponent = 0
    mantissa = UNIT
    uncertified = []
    for n in range(1, limit + 1):
        h = part[n]
        value = mantissa * n // (2 * h * h)
        assert value
        shift = value.bit_length() - 61
        value = value >> shift if shift >= 0 else value << -shift
        exponent += shift
        mantissa = value
        if exponent < 2 or (exponent == 2 and mantissa == UNIT):
            uncertified.append(n)
    return uncertified, exponent


def main() -> None:
    """Run every comparison and write the results."""
    # The edition's cutoff/check.py, copied next to this script when it is run. It is
    # not the repository's scripts/check.py, so it is loaded by name at run time.
    check = importlib.import_module("check")
    small = check.small()
    cubic = check.checks(CUBIC_THROUGH, 3)
    quartic = check.checks(QUARTIC_THROUGH, 4)
    ported, exponent = finite_port(QUARTIC_THROUGH)
    assert ported == quartic, (ported[:20], quartic)
    rows = [
        ("check", "range", "result"),
        ("small shifts with a prime not locked", "n<100", f"{small} cases"),
        ("cubic comparison fails at", f"n<={CUBIC_THROUGH}", str(cubic)),
        ("quartic comparison fails at", f"n<={QUARTIC_THROUGH}", str(quartic)),
        ("ported program, same list", f"n<={QUARTIC_THROUGH}", str(ported)),
        ("final binary exponent of the port", f"n={QUARTIC_THROUGH}", str(exponent)),
    ]
    with Path("mass_checks.csv").open("w", newline="") as handle:
        csv.writer(handle, lineterminator="\n").writerows(rows)
    for row in rows[1:]:
        print(*row, sep=" | ")


if __name__ == "__main__":
    main()
