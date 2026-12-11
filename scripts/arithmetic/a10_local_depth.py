"""A10 continuation: exact local-depth and finite-density replay."""

# --- Imports --- #
import argparse
import hashlib
import json
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def primes(limit: int) -> list[int]:
    """List primes through the limit by trial division."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


################################################################
def valuation_unit(x: int, p: int) -> tuple[int, int]:
    """Split a nonzero integer into its p-adic valuation and unit."""
    assert x != 0
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v, x


################################################################
def chi(x: int, p: int) -> int:
    """Evaluate the quadratic character modulo an odd prime."""
    a = pow(x % p, (p - 1) // 2, p)
    return -1 if a == p - 1 else a


################################################################
def first_failure(t: int, c: int, p: int) -> int | None:
    """Return first failing quartic exponent, or None for a p-adic root."""
    h = c * c - t
    if p == 2:
        if c % 2 == 0:
            return None if c % 8 in (0, 2) else 4
        if h == 0:
            return None
        v, unit = valuation_unit(h, 2)
        s = -1 if c % 4 == 1 else 1
        unit = unit * ((c - s) // 2) % 8
        # v is valuation of H; the relevant square has valuation v-1.
        assert v >= 3
        if v % 2 == 0:
            return v + 1
        if unit % 4 == 3:
            return v + 2
        return None if unit == 1 else v + 3
    a, b = chi(c - 1, p), chi(c + 1, p)
    if 1 in (a, b):
        return None
    if -1 == a == b:
        return 1
    assert 0 in (a, b)
    if h == 0:
        return None
    v, unit = valuation_unit(h, p)
    return None if v % 2 == 0 and chi(2 * c * unit, p) == 1 else v + 1


################################################################
def square_density(p: int, k: int) -> Fraction:
    """Return the fraction of square residues modulo p to the power k."""
    if p == 2:
        if k == 1:
            return Fraction(1)
        if k == 2:
            return Fraction(1, 2)
        return Fraction(1, 8) + square_density(2, k - 2) / 4
    return sum(
        (Fraction(p - 1, 2 * p ** (2 * j + 1)) for j in range((k + 1) // 2)),
        Fraction(0),
    ) + Fraction(1, p**k)


################################################################
def density(p: int, k: int) -> Fraction:
    """Return the predicted fraction of admissible shifts modulo p to the power k."""
    if p == 2:
        return Fraction(1) if k <= 2 else 2 * square_density(2, k - 1)
    s = chi(2, p) + chi(-2, p)
    w = (p - 3 + s) // 4
    b = (2 - s) // 2
    return 1 - Fraction(w + b, p) + b * (square_density(p, k) - Fraction(p - 1, 2 * p))


# --- Computation --- #


################################################################
def run() -> dict[str, object]:
    """Verify depth and density predictions against enumerated residue classes."""
    digest = hashlib.sha256()
    count = 0
    moduli = 0
    direct_rows = 0
    for n in range(8, 41):
        t = factorial(n) + 1
        for p in primes(n):
            for k in range(1, 9):
                mod = p**k
                if mod > 4096:
                    break
                # Independent: construct every allowed c from all possible W^2
                # and all roots of T modulo the actual modulus.
                sq = {w * w % mod for w in range(mod)}
                roots = {r for r in range(mod) if r * r % mod == t % mod}
                image = {(s - r) % mod for s in sq for r in roots}
                predicted = {
                    c
                    for c in range(mod)
                    if (d := first_failure(t, c, p)) is None or d > k
                }
                assert image == predicted, (n, p, k, image ^ predicted)
                assert len(image) == mod * density(p, k), (n, p, k)
                # Third check: literal quartic enumeration for small moduli.
                if mod <= 128:
                    brute = {
                        c
                        for c in range(mod)
                        if any(((w * w - c) ** 2 - t) % mod == 0 for w in range(mod))
                    }
                    assert brute == image, (n, p, k)
                    direct_rows += mod
                digest.update(f"{n},{p},{k}:{len(image)}:".encode())
                digest.update(bytes(c in image for c in range(mod)))
                count += mod
                moduli += 1
    return {
        "n": [8, 40],
        "prime_powers_max": 4096,
        "max_exponent": 8,
        "modulus_cases": moduli,
        "residue_rows": count,
        "literal_quartic_rows": direct_rows,
        "disagreements": 0,
        "row_sha256": digest.hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the local-depth verification counts and residue digest."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = run()
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
