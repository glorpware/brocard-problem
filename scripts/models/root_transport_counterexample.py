"""Find long lived factorial anchor candidates by exact meet-in-the-middle CRT.

This searches roots of M_k | x(x+1), where k = anchor(N) + delay.
It finds the least positive canonical root by exhausting two half-sized CRT
tables. All comparisons, including the target height, use integer arithmetic.
The two-method full scan is in root_transport.py; this script extends its range
without enumerating the entire Cartesian product of prime-power choices.
"""

from __future__ import annotations

import argparse
import json
from bisect import bisect_right
from math import factorial, isqrt, prod
from pathlib import Path


def factorial_blocks(index: int) -> list[int]:
    """Return the full prime-power blocks of index!/4 by Legendre's formula."""
    if index < 4:
        raise ValueError("the normalized factorial requires index >= 4")
    blocks = []
    for prime in range(2, index + 1):
        if any(prime % d == 0 for d in range(2, isqrt(prime) + 1)):
            continue
        exponent, quotient = 0, index
        while quotient:
            quotient //= prime
            exponent += quotient
        if prime == 2:
            exponent -= 2
        blocks.append(prime**exponent)
    return blocks


def half_sums(weights: list[int], modulus: int) -> list[int]:
    """Enumerate subset sums, reduced modulo the common modulus."""
    residues = [0]
    for weight in weights:
        residues += [(residue + weight) % modulus for residue in residues]
    return residues


def least_root(index: int, max_half_size: int = 1 << 20) -> dict[str, int]:
    """Find the least positive root using a complete modular two-sum search.

    Each root is the sum of a subset of negative CRT idempotents modulo M.
    Split them into two sets. For fixed a and sorted right-hand residues b,
    the least positive sum modulo M is either the first positive sum below M
    or the first sum strictly above M. A sum equal to M is the excluded root 0.
    Thus two candidates per left residue suffice, without a heuristic cutoff.
    """
    blocks = factorial_blocks(index)
    modulus = prod(blocks)
    if modulus != factorial(index) // 4:
        raise ArithmeticError("prime-power blocks do not multiply to the modulus")
    split = len(blocks) // 2
    if 1 << (len(blocks) - split) > max_half_size:
        raise ValueError("CRT table exceeds --max-half-size")
    weights = [
        (-(modulus // block) * pow(modulus // block, -1, block)) % modulus
        for block in blocks
    ]
    left = half_sums(weights[:split], modulus)
    right = sorted(half_sums(weights[split:], modulus))
    best = modulus - 1
    for residue in left:
        above = bisect_right(right, modulus - residue)
        if above < len(right):
            best = min(best, residue + right[above] - modulus)
        # right[0] is 0; if a is 0, use the first positive b instead.
        if residue:
            best = min(best, residue)
        elif len(right) > 1:
            best = min(best, right[1])
    if not (0 < best < modulus and best * (best + 1) % modulus == 0):
        raise ArithmeticError("invalid least-root witness")
    return {
        "index": index,
        "least_root": best,
        "modulus": modulus,
        "prime_blocks": len(blocks),
        "left_table_size": len(left),
        "right_table_size": len(right),
    }


def anchor(target: int) -> int:
    """Find the least h >= 4 for which (h!/4)^2 >= target!/4."""
    if target < 4:
        raise ValueError("target must be at least 4")
    total = factorial(target) // 4
    index, modulus = 4, 6
    while modulus * modulus < total:
        index += 1
        modulus *= index
    return index


def verify_witness(target: int, root: int) -> dict[str, object]:
    """Check a supplied candidate by factorial divisibility and quotient descent."""
    start = anchor(target)
    initial = factorial(start) // 4
    total = factorial(target) // 4
    value = root * (root + 1)
    if not (0 < root < initial and value <= total and value % initial == 0):
        raise ValueError("root is not a size-admissible anchor candidate")
    quotient = value // initial
    steps = []
    for index in range(start + 1, target + 1):
        next_quotient, remainder = divmod(quotient, index)
        direct = value % (factorial(index) // 4) == 0
        if direct != (remainder == 0):
            raise ArithmeticError("direct and quotient divisibility disagree")
        steps.append({"index": index, "remainder": remainder})
        if remainder:
            return {
                "target": target,
                "anchor": start,
                "root": str(root),
                "death_index": index,
                "death_delay": index - start,
                "steps": steps,
                "is_solution": False,
            }
        quotient = next_quotient
    if value != total:
        raise ArithmeticError("positive endpoint candidate must be a solution")
    return {
        "target": target,
        "anchor": start,
        "root": str(root),
        "death_index": None,
        "death_delay": None,
        "steps": steps,
        "is_solution": True,
    }


def scan(first: int, last: int, delay: int, max_half_size: int) -> dict[str, object]:
    """Search the requested target interval with a cached complete CRT search."""
    if not (4 <= first <= last and delay >= 1 and max_half_size >= 1):
        raise ValueError("invalid search range or table bound")
    cache: dict[int, dict[str, int]] = {}
    rows: list[dict[str, object]] = []
    for target in range(first, last + 1):
        start = anchor(target)
        index = start + delay
        if index > target:
            rows.append({"target": target, "anchor": start, "applicable": False})
            continue
        if index not in cache:
            cache[index] = least_root(index, max_half_size)
        root_data = cache[index]
        root = root_data["least_root"]
        total = factorial(target) // 4
        height = (isqrt(4 * total + 1) - 1) // 2
        survivor = root <= height
        row: dict[str, object] = {
            "target": target,
            "anchor": start,
            "tested_through": index,
            "applicable": True,
            "height": str(height),
            "least_root": str(root),
            "has_survivor": survivor,
        }
        if survivor:
            row["witness"] = verify_witness(target, root)
        rows.append(row)
    return {
        "schema_version": 1,
        "method": "complete CRT meet-in-the-middle with exact modular two-sum",
        "first_target": first,
        "last_target": last,
        "survived_transitions": delay,
        "moduli": [
            {
                key: str(value) if key in {"least_root", "modulus"} else value
                for key, value in data.items()
            }
            for _, data in sorted(cache.items())
        ],
        "targets": rows,
    }


def main() -> None:
    """Write a deterministic JSON search record."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=135)
    parser.add_argument("--last", type=int, default=138)
    parser.add_argument("--delay", type=int, default=4)
    parser.add_argument("--max-half-size", type=int, default=1 << 20)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = scan(args.first, args.last, args.delay, args.max_half_size)
    encoded = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
