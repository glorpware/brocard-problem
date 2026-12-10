"""Exact multistep certificates for even consecutive products plus one.

For D^2 F = Z^2 - B and a positive step limit J, coefficient domination
proves 2 J Z - J^2 - B > 0 for J*a^d >= C_d, with d=1 or 2. Every square in that
tail therefore has a positive integer gap j = Z-D*abs(y) < J. Modular
sieves cover both the remaining start interval and the entire gap interval.

The sieve packs eight positions per byte. Its periodic byte strings and
increasing-prime traversal are independent of the verifier's geometric
integer masks and decreasing-prime traversal. All arithmetic is exact.
The constructor refuses to classify a case with any unresolved gap.
"""

import argparse
import json
import subprocess
import sys
import time
from collections.abc import Sequence
from math import isqrt, prod
from pathlib import Path
from typing import Any

from even_product_certificates import certificate


def evaluate(coefficients: Sequence[int], value: int, modulus: int = 0) -> int:
    """Evaluate ascending coefficients, optionally modulo a positive integer."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
        if modulus:
            result %= modulus
    return result


def prime_list(length: int, count: int = 96) -> list[int]:
    """Return 2 and count odd primes strictly greater than twice the length."""
    if length < 2 or count < 1:
        raise ValueError("length >= 2 and at least one odd prime are required")
    primes = [2]
    candidate = 2 * length + 1
    while len(primes) <= count:
        if all(candidate % divisor for divisor in range(3, isqrt(candidate) + 1, 2)):
            primes.append(candidate)
        candidate += 2
    return primes


def residue_sets(
    length: int, denominator: int, numerator: Sequence[int], prime: int
) -> tuple[set[int], set[int]]:
    """Project modular squares to allowed start residues and gap residues."""
    if prime < 2 or any(prime % d == 0 for d in range(2, isqrt(prime) + 1)):
        raise ValueError("the sieve modulus must be prime")
    roots: dict[int, list[int]] = {}
    for root in range(prime):
        roots.setdefault(root * root % prime, []).append(root)
    starts, gaps = set(), set()
    for start in range(prime):
        product = 1
        for offset in range(length):
            product = product * (start + offset) % prime
        for root in roots.get((product + 1) % prime, []):
            starts.add(start)
            gaps.add((evaluate(numerator, start, prime) - denominator * root) % prime)
    return starts, gaps


def byte_period(prime: int, allowed: set[int]) -> bytes:
    """Pack a full byte-aligned period: p bytes for odd p, one for p=2."""
    if not allowed <= set(range(prime)):
        raise ValueError("residue outside its modulus")
    size = 1 if prime == 2 else prime
    return bytes(
        sum(1 << bit for bit in range(8) if (8 * position + bit) % prime in allowed)
        for position in range(size)
    )


def interval_sieve(
    stop: int,
    conditions: Sequence[tuple[int, set[int]]],
    block_bits: int = 1 << 20,
    progress_label: str = "",
    accelerator: Path | None = None,
) -> list[int]:
    """Enumerate every surviving integer in [1, stop), without sampling."""
    if stop < 1 or block_bits <= 0 or block_bits % 8:
        raise ValueError("positive endpoint and byte-aligned positive block required")
    if accelerator is not None:
        lines = [f"{stop} {len(conditions)}"]
        for prime, allowed in conditions:
            template = byte_period(prime, allowed)
            lines.append(f"{len(template)} " + " ".join(map(str, template)))
        output = subprocess.run(
            [str(accelerator.resolve())],
            input="\n".join(lines) + "\n",
            text=True,
            capture_output=True,
            check=True,
        ).stdout.splitlines()
        if not output or output.pop() != f"complete {stop}":
            raise ValueError("incomplete mask traversal")
        return [int(x) for x in output]
    periods = []
    for prime, allowed in conditions:
        period = byte_period(prime, allowed)
        # One extra byte period makes every phase shift cover a full block.
        copies = (block_bits // 8 + len(period) - 1) // len(period) + 1
        periods.append((len(period), int.from_bytes(period * copies, "little")))
    survivors = []
    last_update = time.monotonic()
    for start in range(0, stop, block_bits):
        width = min(block_bits, stop - start)
        mask = (1 << width) - 1
        if start == 0:
            mask &= ~1
        for period_bytes, repeated in periods:
            offset = (start // 8) % period_bytes
            mask &= repeated >> (8 * offset)
            if not mask:
                break
        while mask:
            bit = mask & -mask
            survivors.append(start + bit.bit_length() - 1)
            mask ^= bit
        now = time.monotonic()
        if progress_label and now - last_update >= 20:
            print(
                f"{progress_label}: covered {start + width:,}/{stop:,}",
                file=sys.stderr,
                flush=True,
            )
            last_update = now
    return survivors


def cube_root_floor(value: int) -> int:
    """Return the exact floor of the cube root for nonnegative inputs."""
    if value < 0:
        raise ValueError("nonnegative input required")
    lo, hi = 0, 1 << ((value.bit_length() + 2) // 3)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**3 <= value:
            lo = mid
        else:
            hi = mid
    return lo


def build_record(
    length: int,
    gap_limit: int | None = None,
    prime_count: int = 96,
    block_bits: int = 1 << 20,
    degree_gap: int = 1,
    accelerator: Path | None = None,
) -> dict[str, Any]:
    """Construct a complete certificate, raising on unresolved tail gaps."""
    original = certificate(length)
    denominator = original["denominator"]
    numerator = original["numerator"]
    deficit = [-entry for entry in original["residual"]]
    if not all(value > 0 for value in numerator):
        raise ValueError("positive numerator coefficients are required")
    if not all(value >= 0 for value in deficit) or not any(deficit):
        raise ValueError("a nonzero coefficientwise nonnegative deficit is required")
    if degree_gap not in (1, 2) or len(deficit) + degree_gap > len(numerator):
        raise ValueError("unsupported degree gap for these polynomials")
    bound = max(
        (coefficient + 2 * numerator[index + degree_gap] - 1)
        // (2 * numerator[index + degree_gap])
        for index, coefficient in enumerate(deficit)
    )
    balance = isqrt(bound) if degree_gap == 1 else cube_root_floor(bound)
    steps = min(balance + 1, 2 * numerator[0] - 1) if gap_limit is None else gap_limit
    if not 1 <= steps < 2 * numerator[0]:
        raise ValueError("gap limit must satisfy 1 <= J < 2 Z(0)")
    cutoff = (bound + steps - 1) // steps
    if degree_gap == 2:
        cutoff = isqrt(cutoff - 1) + 1
    primes = prime_list(length, prime_count)
    local = [residue_sets(length, denominator, numerator, prime) for prime in primes]
    prefix_survivors = interval_sieve(
        cutoff,
        [(p, sets[0]) for p, sets in zip(primes, local, strict=True)],
        block_bits,
        f"length {length} start sieve",
        accelerator,
    )
    gap_survivors = interval_sieve(
        steps,
        [(p, sets[1]) for p, sets in zip(primes, local, strict=True)],
        block_bits,
        f"length {length} gap sieve",
        accelerator,
    )
    if gap_survivors:
        raise ValueError(
            f"length {length}: unresolved gaps {gap_survivors[:20]}; increase primes"
        )
    solutions = []
    for start in prefix_survivors:
        value = prod(range(start, start + length)) + 1
        root = isqrt(value)
        if root * root == value:
            solutions.append({"start": start, "root": root})
    return {
        "length": length,
        **({"degree_gap": 2} if degree_gap == 2 else {}),
        "denominator": denominator,
        "numerator": numerator,
        "deficit": deficit,
        "coefficient_bound": bound,
        "gap_limit": steps,
        "cutoff": cutoff,
        "prefix": {
            "start": 1,
            "stop": cutoff,
            "primes": primes,
            "block_bits": block_bits if accelerator is None else 32768,
            "survivors": prefix_survivors,
        },
        "gaps": {
            "start": 1,
            "stop": steps,
            "primes": primes,
            "block_bits": block_bits if accelerator is None else 32768,
            "survivors": gap_survivors,
        },
        "solutions": solutions,
        "gap_root_checks": [],
    }


def main() -> None:
    """Generate deterministic JSON certificates with explicit interval coverage."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lengths", type=int, nargs="+", default=[22, 26, 30])
    parser.add_argument("--gap-limit", type=int)
    parser.add_argument("--degree-gap", type=int, choices=(1, 2), default=1)
    parser.add_argument("--accelerator", type=Path, help="compiled multistep_masks.cpp")
    parser.add_argument("--prime-count", type=int, default=96)
    parser.add_argument("--block-bits", type=int, default=1 << 20)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new path")
    records = []
    for length in args.lengths:
        record = build_record(
            length,
            args.gap_limit,
            args.prime_count,
            args.block_bits,
            args.degree_gap,
            args.accelerator,
        )
        records.append(record)
        print(
            json.dumps(
                {
                    key: record[key]
                    for key in ("length", "cutoff", "gap_limit", "solutions")
                }
            ),
            flush=True,
        )
    document = {
        "schema_version": 1,
        "coefficient_order": "ascending",
        "certificates": records,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(document, handle, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
