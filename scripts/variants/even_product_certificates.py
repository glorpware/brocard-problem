"""Exact square-bracket certificates for products of consecutive integers.

For P_k(a) = a(a+1)...(a+k-1), truncate the formal square root of
P_k(a)+1 at its constant term. Clearing denominators gives an integer
polynomial Z and a residual R = D^2(P_k+1)-Z^2 of degree below k/2.
Coefficient positivity after a translation certifies the strict bracket
between Z^2 and the adjacent integer square for all a beyond a cutoff.

The remaining interval is checked with modular exclusions and exact square
tests. The independent program verify_even_products.py reconstructs the
polynomial identities and checks the interval by a different algorithm.
No floating-point arithmetic or unproved number-theoretic input is used.

The committed output is docs/data/h3-even-product-certificates.json. The program
refuses to overwrite a file, so regenerate into a new one and compare:

    python scripts/variants/even_product_certificates.py \
        --lengths 6 8 10 12 14 16 18 20 22 24 26 28 30 32 \
        --residue-class-limit 1000000 --output /tmp/h3-certificates.json
    cmp /tmp/h3-certificates.json docs/data/h3-even-product-certificates.json
"""

import argparse
import hashlib
import json
from collections.abc import Iterator
from fractions import Fraction
from math import comb, isqrt, lcm, prod
from pathlib import Path
from typing import Any

DEFAULT_LENGTHS = (10, 12, 14, 16, 18, 20, 24, 28, 32)
Poly = list[int]


def trim(poly: Poly) -> Poly:
    """Remove trailing zero coefficients; zero is represented by [0]."""
    result = list(poly)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def multiply(left: Poly, right: Poly) -> Poly:
    """Multiply integer polynomials in ascending coefficient order."""
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return trim(result)


def rising_polynomial(length: int) -> Poly:
    """Return the coefficients of a(a+1)...(a+length-1)+1."""
    if length < 1:
        raise ValueError("length must be positive")
    poly = [1]
    for j in range(length):
        poly = multiply(poly, [j, 1])
    poly[0] += 1
    return poly


def translated(poly: Poly, start: int) -> Poly:
    """Return coefficients of poly(start+t), by the binomial theorem."""
    return [
        sum(poly[j] * comb(j, i) * start ** (j - i) for j in range(i, len(poly)))
        for i in range(len(poly))
    ]


def strictly_positive_coefficients(poly: Poly, start: int) -> bool:
    """Certify positivity for all real a >= start, including the endpoint."""
    shifted = translated(poly, start)
    return shifted[0] > 0 and all(c >= 0 for c in shifted[1:])


def certificate(length: int) -> dict[str, Any]:
    """Construct an exact eventual bracket for an even product length.

    A zero residual is a polynomial-square identity and cannot yield a strict
    bracket. This includes length four, which has infinitely many solutions.
    """
    if length < 2 or length % 2:
        raise ValueError("length must be positive and even")
    f = rising_polynomial(length)
    half = length // 2
    q = [Fraction(0)] * half + [Fraction(1)]
    for j in range(half - 1, -1, -1):
        root_coefficient = sum(
            (q[i] * q[j + half - i] for i in range(j, half + 1)),
            Fraction(0),
        )
        q[j] = (Fraction(f[j + half]) - root_coefficient) / 2
    denominator = lcm(*(coefficient.denominator for coefficient in q))
    numerator = [int(coefficient * denominator) for coefficient in q]
    square = multiply(numerator, numerator)
    residual = trim(
        [denominator**2 * coefficient - square[i] for i, coefficient in enumerate(f)]
    )
    if residual == [0]:
        raise ValueError(f"length {length} is an exact polynomial square")
    if len(residual) > half:
        raise ArithmeticError("square-root truncation did not cancel its top terms")
    sign = 1 if residual[-1] > 0 else -1
    magnitude = [sign * c for c in residual]
    gap = [2 * c for c in numerator]
    gap[0] += sign
    for j, coefficient in enumerate(magnitude):
        gap[j] -= coefficient

    def valid(start: int) -> bool:
        return all(
            strictly_positive_coefficients(p, start)
            for p in (numerator, magnitude, gap)
        )

    cutoff = 1
    while not valid(cutoff):
        cutoff *= 2
    low = 0
    while low + 1 < cutoff:
        mid = (low + cutoff) // 2
        if valid(mid):
            cutoff = mid
        else:
            low = mid
    return {
        "length": length,
        "denominator": denominator,
        "cutoff": cutoff,
        "numerator": numerator,
        "residual": residual,
        "residual_sign": sign,
        "translated_numerator": translated(numerator, cutoff),
        "translated_magnitude": translated(magnitude, cutoff),
        "translated_gap": translated(gap, cutoff),
    }


def witness_primes(length: int, count: int) -> list[int]:
    """Return increasing trial-division-certified primes above twice length."""
    if count < 1:
        raise ValueError("prime count must be positive")
    primes: list[int] = []
    candidate = max(17, 2 * length + 1)
    while len(primes) < count:
        if all(candidate % d for d in range(2, isqrt(candidate) + 1)):
            primes.append(candidate)
        candidate += 1
    return primes


def permitted_residues(length: int, modulus: int) -> bytes:
    """Test every residue by direct modular products and enumerated squares."""
    squares = {r * r % modulus for r in range(modulus)}
    allowed = bytearray(modulus)
    for residue in range(modulus):
        value = 1
        for j in range(length):
            value = value * (residue + j) % modulus
        allowed[residue] = (value + 1) % modulus in squares
    return bytes(allowed)


def direct_solutions(length: int, stop: int) -> list[list[int]]:
    """Check every positive start below stop by a fresh product and isqrt."""
    solutions = []
    for start in range(1, stop):
        value = prod(range(start, start + length)) + 1
        root = isqrt(value)
        if root * root == value:
            solutions.append([start, root])
    return solutions


def residue_bound(record: dict[str, Any]) -> dict[str, int] | None:
    """Certify that a square forces a * positive_residue(Z(a), D) < C.

    Write R=-sum(b_j*a^j). If C >= b_j/(2*z_(j+1)) for every j,
    a*s >= C and 1 <= s <= D imply
        2*s*Z(a)-s^2+R(a) >= s*(2*z_0-s) > 0.
    Choosing s as the positive residue of Z(a) modulo D excludes a square:
    its scaled root would be at most Z(a)-s. This strengthens the ordinary
    unit-step bracket without storing one polynomial per residue class.
    """
    z, residual, denominator = (
        record["numerator"],
        record["residual"],
        record["denominator"],
    )
    if (
        record["residual_sign"] != -1
        or len(residual) >= len(z)
        or any(c <= 0 for c in z)
        or any(c > 0 for c in residual)
        or not any(c < 0 for c in residual)
        or 2 * z[0] <= denominator
    ):
        return None
    threshold = max(
        (-coefficient + 2 * z[j + 1] - 1) // (2 * z[j + 1])
        for j, coefficient in enumerate(residual)
    )
    return {"threshold": threshold, "classes": denominator}


def residue_progressions(record: dict[str, Any]) -> Iterator[tuple[int, int, int]]:
    """Yield first positive start, positive numerator residue, and prefix count."""
    bound = record["residue_bound"]
    denominator, threshold = record["denominator"], bound["threshold"]
    for residue in range(denominator):
        remainder = 0
        for coefficient in reversed(record["numerator"]):
            remainder = (remainder * residue + coefficient) % denominator
        remainder = remainder or denominator
        first = residue or denominator
        maximum = (threshold - 1) // remainder
        count = max(0, (maximum - first) // denominator + 1)
        yield first, remainder, count


def screen_residue_progressions(
    record: dict[str, Any],
    primes: list[int],
    segment_size: int = 1 << 20,
    dense_primes: int = 12,
) -> dict[str, Any]:
    """Check every sparse exceptional start left by the denominator bound."""
    length, denominator = record["length"], record["denominator"]
    if segment_size < 1 or not 1 <= dense_primes <= len(primes):
        raise ValueError("invalid sparse sieve parameters")
    allowed = [permitted_residues(length, p) for p in primes]
    inverses = [pow(denominator, -1, p) for p in primes]
    forbidden = [
        [i for i, flag in enumerate(table) if not flag]
        for table in allowed[:dense_primes]
    ]
    dense = list(
        zip(primes[:dense_primes], inverses[:dense_primes], forbidden, strict=True)
    )
    remaining = list(zip(primes[dense_primes:], allowed[dense_primes:], strict=True))
    survivors = []
    solutions = []
    screened = after_dense = maximum = 0
    digest = hashlib.sha256()
    for first, remainder, count in residue_progressions(record):
        digest.update(f"{first}:{remainder}:{count}\n".encode("ascii"))
        screened += count
        if count:
            maximum = max(maximum, first + (count - 1) * denominator)
        for begin in range(0, count, segment_size):
            start = first + begin * denominator
            size = min(segment_size, count - begin)
            flags = bytearray(b"\x01") * size
            for p, inverse, bad in dense:
                for residue in bad:
                    offset = (residue - start) * inverse % p
                    if offset < size:
                        strikes = (size - 1 - offset) // p + 1
                        flags[offset::p] = b"\x00" * strikes
            offset = flags.find(1)
            while offset >= 0:
                candidate = start + offset * denominator
                after_dense += 1
                if all(table[candidate % p] for p, table in remaining):
                    survivors.append(candidate)
                    value = prod(range(candidate, candidate + length)) + 1
                    root = isqrt(value)
                    if root * root == value:
                        solutions.append([candidate, root])
                offset = flags.find(1, offset + 1)
    return {
        "method": "residue_progression_sieve_then_direct_product_isqrt",
        "threshold": record["residue_bound"]["threshold"],
        "classes": denominator,
        "screened_count": screened,
        "maximum_candidate": maximum,
        "progression_sha256": digest.hexdigest(),
        "primes": primes,
        "dense_primes": dense_primes,
        "segment_size": segment_size,
        "after_dense_count": after_dense,
        "modular_survivors": sorted(survivors),
        "solutions": sorted(solutions),
    }


def screen_interval(
    length: int,
    stop: int,
    primes: list[int],
    segment_size: int = 1 << 20,
    dense_primes: int = 12,
) -> dict[str, Any]:
    """Check every 1 <= a < stop using byte-stride modular elimination.

    The first few moduli sieve a complete byte array for each segment. Every
    surviving start is checked against every remaining modulus, then against
    an exact integer square root. Segments exactly partition [1, stop).
    """
    if length < 1 or stop < 1 or segment_size < 1:
        raise ValueError("length, stop and segment size must be positive")
    if not primes or any(p < 2 for p in primes):
        raise ValueError("at least one modulus >= 2 is required")
    if not 1 <= dense_primes <= len(primes):
        raise ValueError("dense prime count must lie within the modulus list")
    allowed = [permitted_residues(length, p) for p in primes]
    forbidden = [
        [i for i, flag in enumerate(table) if not flag]
        for table in allowed[:dense_primes]
    ]
    survivors = []
    solutions = []
    after_dense = 0
    for low in range(1, stop, segment_size):
        size = min(segment_size, stop - low)
        flags = bytearray(b"\x01") * size
        for p, bad in zip(primes[:dense_primes], forbidden, strict=True):
            for residue in bad:
                offset = (residue - low) % p
                if offset < size:
                    count = (size - 1 - offset) // p + 1
                    flags[offset::p] = b"\x00" * count
        offset = flags.find(1)
        while offset >= 0:
            start = low + offset
            after_dense += 1
            if all(
                table[start % p]
                for p, table in zip(
                    primes[dense_primes:], allowed[dense_primes:], strict=True
                )
            ):
                survivors.append(start)
                value = prod(range(start, start + length)) + 1
                root = isqrt(value)
                if root * root == value:
                    solutions.append([start, root])
            offset = flags.find(1, offset + 1)
    return {
        "method": "byte_stride_sieve_then_direct_product_isqrt",
        "first": 1,
        "stop": stop,
        "screened_count": stop - 1,
        "primes": primes,
        "dense_primes": dense_primes,
        "segment_size": segment_size,
        "after_dense_count": after_dense,
        "modular_survivors": survivors,
        "solutions": solutions,
    }


def main() -> None:
    """Generate certificates, checking affordable finite intervals exactly."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lengths", nargs="+", type=int, default=DEFAULT_LENGTHS)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--finite-limit", type=int, default=1_000_000_000)
    parser.add_argument("--prime-count", type=int, default=64)
    parser.add_argument("--dense-primes", type=int, default=12)
    parser.add_argument("--segment-size", type=int, default=1 << 20)
    parser.add_argument("--direct-limit", type=int, default=100_000)
    parser.add_argument("--residue-class-limit", type=int, default=100_000)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    records = []
    for length in args.lengths:
        record = certificate(length)
        cutoff = record["cutoff"]
        record["residue_bound"] = residue_bound(record)
        sparse_count = None
        if (
            record["residue_bound"] is not None
            and record["denominator"] <= args.residue_class_limit
        ):
            sparse_count = sum(count for _, _, count in residue_progressions(record))
            record["residue_bound"]["candidate_count"] = sparse_count
        record["finite"] = None
        if cutoff - 1 <= args.finite_limit:
            record["finite"] = screen_interval(
                length,
                cutoff,
                witness_primes(length, args.prime_count),
                args.segment_size,
                args.dense_primes,
            )
            if cutoff - 1 <= args.direct_limit:
                direct = direct_solutions(length, cutoff)
                if direct != record["finite"]["solutions"]:
                    raise ArithmeticError("direct finite scan disagrees with sieve")
                record["finite"]["direct_solutions"] = direct
        elif sparse_count is not None and sparse_count <= args.finite_limit:
            record["finite"] = screen_residue_progressions(
                record,
                witness_primes(length, args.prime_count),
                args.segment_size,
                args.dense_primes,
            )
        records.append(record)
        finite = record["finite"]
        print(
            json.dumps(
                {
                    "length": length,
                    "denominator": record["denominator"],
                    "cutoff": cutoff,
                    "finite_checked": finite is not None,
                    "solutions": finite["solutions"] if finite is not None else None,
                }
            ),
            flush=True,
        )
    document = {
        "format_version": 1,
        "coefficient_order": "ascending",
        "definition": "F_k(a) = product(a+j, j=0..k-1) + 1",
        "certificates": records,
    }
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(document, handle, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
