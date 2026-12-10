"""Independently verify multi-step certificates for even consecutive products.

No certificate generator is imported. Balanced multiplication reconstructs the
product polynomial, whose complete integer identity is checked. Euler's
criterion and Tonelli--Shanks generate modular roots. Periodic Boolean masks
are integers constructed by geometric series, independently of byte templates.
Every bit of both half-open finite intervals is checked. Nonempty gap-survivor
lists need further certificates and are explicitly rejected here.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any


def polynomial_product(left: list[int], right: list[int]) -> list[int]:
    """Multiply ascending coefficient lists by summing each diagonal."""
    result = [0] * (len(left) + len(right) - 1)
    for degree in range(len(result)):
        result[degree] = sum(
            left[i] * right[degree - i]
            for i in range(max(0, degree - len(right) + 1), min(degree + 1, len(left)))
        )
    return result


def product_polynomial(length: int) -> list[int]:
    """Construct 1 + X(X+1)...(X+k-1) by balanced multiplication."""
    if length < 2 or length % 2:
        raise ValueError("length must be positive and even")
    level = [[i, 1] for i in range(length)]
    while len(level) > 1:
        next_level = [
            polynomial_product(level[i], level[i + 1])
            for i in range(0, len(level) - 1, 2)
        ]
        if len(level) % 2:
            next_level.append(level[-1])
        level = next_level
    level[0][0] += 1
    return level[0]


def evaluate(coefficients: Sequence[int], argument: int, modulus: int = 0) -> int:
    """Evaluate by Horner substitution, optionally modulo a positive integer."""
    value = 0
    for coefficient in reversed(coefficients):
        value = value * argument + coefficient
        if modulus:
            value %= modulus
    return value


def prime_checked(number: int) -> bool:
    """Decide primality by exact trial division."""
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def modular_root(value: int, prime: int) -> int | None:
    """Find a square root modulo a checked prime, or None for a nonsquare."""
    value %= prime
    if prime == 2 or value == 0:
        return value
    if pow(value, (prime - 1) // 2, prime) != 1:
        return None
    if prime % 4 == 3:
        return pow(value, (prime + 1) // 4, prime)
    odd = prime - 1
    exponent = 0
    while odd % 2 == 0:
        odd //= 2
        exponent += 1
    nonsquare = 2
    while pow(nonsquare, (prime - 1) // 2, prime) != prime - 1:
        nonsquare += 1
    factor = pow(nonsquare, odd, prime)
    root = pow(value, (odd + 1) // 2, prime)
    remainder = pow(value, odd, prime)
    while remainder != 1:
        power = remainder
        index = 0
        while power != 1:
            power = power * power % prime
            index += 1
        correction = pow(factor, 1 << (exponent - index - 1), prime)
        root = root * correction % prime
        factor = correction * correction % prime
        remainder = remainder * factor % prime
        exponent = index
    if root * root % prime != value:
        raise ArithmeticError("modular square-root verification failed")
    return root


def residue_tables(
    product: list[int], numerator: list[int], denominator: int, primes: list[int]
) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    """Construct prefix and gap residue masks with independent modular roots."""
    if not primes or len(set(primes)) != len(primes):
        raise ValueError("a nonempty list of distinct primes is required")
    starts = []
    gaps = []
    for prime in primes:
        if not prime_checked(prime):
            raise ValueError(f"invalid prime: {prime}")
        start_mask = gap_mask = 0
        for residue in range(prime):
            value = evaluate(product, residue, prime)
            root = modular_root(value, prime)
            if root is None:
                continue
            start_mask |= 1 << residue
            center = evaluate(numerator, residue, prime)
            gap_mask |= 1 << ((center - denominator * root) % prime)
            gap_mask |= 1 << ((center + denominator * root) % prime)
        starts.append((prime, start_mask))
        gaps.append((prime, gap_mask))
    return starts, gaps


def interval_survivors(
    start: int, stop: int, tables: list[tuple[int, int]], block_size: int = 1 << 20
) -> list[int]:
    """Intersect periodic integer masks over every point of [start,stop)."""
    if start < 0 or stop < start or block_size < 1:
        raise ValueError("invalid interval or block size")
    repeated = []
    for period, pattern in reversed(tables):
        if period < 1 or not 0 <= pattern < 1 << period:
            raise ValueError("invalid periodic mask")
        width = ((block_size + period - 1) // period + 1) * period
        geometric_sum = ((1 << width) - 1) // ((1 << period) - 1)
        repeated.append((period, pattern * geometric_sum))
    survivors = []
    for begin in range(start, stop, block_size):
        size = min(block_size, stop - begin)
        mask = (1 << size) - 1
        for period, full_pattern in repeated:
            mask &= full_pattern >> (begin % period)
            if mask == 0:
                break
        while mask:
            low = mask & -mask
            survivors.append(begin + low.bit_length() - 1)
            mask ^= low
    return survivors


def binary_square_root(value: int) -> int:
    """Compute floor(sqrt(value)) by binary search without math.isqrt."""
    if value < 0:
        raise ValueError("square-root argument must be nonnegative")
    lower, upper = 0, 1 << ((value.bit_length() + 1) // 2)
    while lower < upper:
        middle = (lower + upper + 1) // 2
        if middle * middle <= value:
            lower = middle
        else:
            upper = middle - 1
    return lower


def exact_product(start: int, length: int) -> int:
    """Evaluate a consecutive product through a balanced integer tree."""
    values = list(range(start, start + length))
    while len(values) > 1:
        next_values = [values[i] * values[i + 1] for i in range(0, len(values) - 1, 2)]
        if len(values) % 2:
            next_values.append(values[-1])
        values = next_values
    return values[0]


def table_digest(tables: list[tuple[int, int]]) -> str:
    """Hash canonical prime:integer-mask records."""
    digest = hashlib.sha256()
    for prime, mask in tables:
        digest.update(f"{prime}:{mask}\n".encode("ascii"))
    return digest.hexdigest()


def validate_algebra(record: dict[str, Any]) -> list[int]:
    """Check the exact identity and every hypothesis of the two-domain reduction."""
    length = record["length"]
    denominator = record["denominator"]
    numerator = record["numerator"]
    deficit = record["deficit"]
    degree_gap = record.get("degree_gap", 1)
    if (
        not isinstance(degree_gap, int)
        or isinstance(degree_gap, bool)
        or degree_gap not in (1, 2)
        or len(numerator) - len(deficit) < degree_gap
    ):
        raise ValueError("invalid degree gap for the supplied polynomials")
    if (
        denominator <= 0
        or not numerator
        or any(coefficient <= 0 for coefficient in numerator)
        or not deficit
        or any(coefficient < 0 for coefficient in deficit)
        or all(coefficient == 0 for coefficient in deficit)
    ):
        raise ValueError("invalid denominator, numerator, or positive deficit")
    product = product_polynomial(length)
    square = polynomial_product(numerator, numerator)
    if len(square) != len(product):
        raise ValueError("polynomial degrees do not match")
    for index, coefficient in enumerate(product):
        remainder = deficit[index] if index < len(deficit) else 0
        if denominator * denominator * coefficient != square[index] - remainder:
            raise ValueError("polynomial identity failed")
    threshold = max(
        (value - 1) // (2 * numerator[index + degree_gap]) + 1
        for index, value in enumerate(deficit)
    )
    if record["coefficient_bound"] != threshold:
        raise ValueError("coefficient domination threshold is incorrect")
    gap_limit = record["gap_limit"]
    cutoff = record["cutoff"]
    if not 1 <= gap_limit < 2 * numerator[0]:
        raise ValueError("gap limit violates the strict constant-term bound")
    # Certify minimality by testing both adjacent endpoints directly.
    if cutoff < 1 or not (
        gap_limit * (cutoff - 1) ** degree_gap
        < threshold
        <= gap_limit * cutoff**degree_gap
    ):
        raise ValueError("cutoff does not meet the coefficient bound")
    for domain, stop in (("prefix", cutoff), ("gaps", gap_limit)):
        if record[domain]["start"] != 1 or record[domain]["stop"] != stop:
            raise ValueError(f"incorrect {domain} coverage")
        primes = record[domain]["primes"]
        if not primes or len(set(primes)) != len(primes):
            raise ValueError(f"invalid {domain} prime list")
    return product


def verify_record(record: dict[str, Any], block_size: int = 1 << 20) -> dict[str, Any]:
    """Recompute one certificate and refuse any nonempty gap-survivor list."""
    product = validate_algebra(record)
    prefix, gaps = record["prefix"], record["gaps"]
    primes = list(dict.fromkeys(prefix["primes"] + gaps["primes"]))
    starts, gap_tables = residue_tables(
        product, record["numerator"], record["denominator"], primes
    )
    start_by_prime, gap_by_prime = dict(starts), dict(gap_tables)
    prefix_tables = [(prime, start_by_prime[prime]) for prime in prefix["primes"]]
    tail_tables = [(prime, gap_by_prime[prime]) for prime in gaps["primes"]]
    prefix_survivors = interval_survivors(
        1, record["cutoff"], prefix_tables, block_size
    )
    gap_survivors = interval_survivors(1, record["gap_limit"], tail_tables, block_size)
    solutions = []
    for start in prefix_survivors:
        value = exact_product(start, record["length"]) + 1
        root = binary_square_root(value)
        if root * root == value:
            solutions.append({"start": start, "root": root})
    if prefix_survivors != prefix["survivors"]:
        raise ValueError("prefix modular survivors differ")
    if solutions != record["solutions"]:
        raise ValueError("prefix solutions differ")
    if gap_survivors != gaps["survivors"]:
        raise ValueError("gap modular survivors differ")
    if gap_survivors:
        raise ValueError(
            "gap survivors require additional exact exclusion certificates"
        )
    return {
        "length": record["length"],
        "algebra_verified": True,
        "complete": True,
        "cutoff": record["cutoff"],
        "gap_limit": record["gap_limit"],
        "prefix_count": record["cutoff"] - 1,
        "gap_count": record["gap_limit"] - 1,
        "prefix_survivors": prefix_survivors,
        "gap_survivors": gap_survivors,
        "solutions": solutions,
        "prefix_residue_sha256": table_digest(prefix_tables),
        "gap_residue_sha256": table_digest(tail_tables),
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Verify a JSON certificate file and write a separate audit result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--block-size", type=int, default=1 << 20)
    arguments = parser.parse_args(argv)
    if arguments.output.exists():
        parser.error("refusing to overwrite an existing output file")
    source_bytes = arguments.input.read_bytes()
    source = json.loads(source_bytes)
    if source.get("schema_version") != 1:
        parser.error("unsupported schema version")
    results = []
    for record in source["certificates"]:
        result = verify_record(record, arguments.block_size)
        results.append(result)
        print(
            f"Verified length {record['length']}: {len(result['solutions'])} solutions",
            flush=True,
        )
    output = {
        "schema_version": 1,
        "method": "balanced polynomials, Euler/Tonelli roots, geometric-series masks",
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "certificates": results,
    }
    arguments.output.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
