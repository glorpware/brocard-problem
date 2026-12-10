"""Independently verify finite class-number plateau certificates, without Pell units.

This program does not import the producer. It enumerates primitive reduced forms
by their leading coefficient, counts two-step Gauss orbits, decomposes factorials
by direct division, and evaluates Chebyshev polynomials by a binomial sum.
"""

from __future__ import annotations

import argparse
import json
from copy import deepcopy
from math import comb, gcd, isqrt, lcm
from pathlib import Path
from typing import Any, cast


def require(condition: bool, message: str) -> None:
    """Reject incorrect evidence even when Python assertions are disabled."""
    if not condition:
        raise ValueError(message)


def integer(value: object, label: str) -> int:
    """Parse an integer or its decimal serialization, excluding booleans."""
    require(not isinstance(value, bool), f"{label}: boolean is not an integer")
    require(isinstance(value, (int, str)), f"{label}: expected integer")
    return int(cast("int | str", value))


def reduced_forms(discriminant: int) -> dict[tuple[int, int], tuple[int, int]]:
    """Enumerate all reduced primitive forms (a,-B,c) by a, using full B.

    The associated positive root is (B+sqrt(discriminant))/(2a).
    We impose its reduction inequalities by exact integer squaring. A single
    Gauss step has determinant -1, so its square gives proper equivalence.
    """
    root = isqrt(discriminant)
    require(discriminant > 0 and root * root != discriminant, "bad discriminant")
    require(discriminant % 4 == 0, "this certificate uses discriminants 4 D f^2")
    successor: dict[tuple[int, int], tuple[int, int]] = {}
    for leading in range(1, root + 1):
        lower = abs(root - 2 * leading)
        lower += lower % 2
        for middle in range(lower, root + 1, 2):
            remainder = discriminant - middle * middle
            if remainder % (4 * leading):
                continue
            trailing_abs = remainder // (4 * leading)
            if gcd(leading, middle, trailing_abs) != 1:
                continue
            if (middle + 2 * leading) ** 2 <= discriminant:
                continue
            if 2 * leading > middle and (2 * leading - middle) ** 2 >= discriminant:
                continue
            digit = (middle + root) // (2 * leading)
            next_middle = 2 * leading * digit - middle
            next_leading = (discriminant - next_middle * next_middle) // (
                4 * leading
            )
            successor[leading, middle] = next_leading, next_middle
    require(bool(successor), "no reduced forms found")
    require(
        set(successor) == set(successor.values()), "Gauss step is not a permutation"
    )
    return successor


def proper_class_count(successor: dict[tuple[int, int], tuple[int, int]]) -> int:
    """Count orbits of two Gauss steps directly, without period-parity weights."""
    unseen = set(successor)
    total = 0
    while unseen:
        start = min(unseen)
        current = start
        while current in unseen:
            unseen.remove(current)
            current = successor[successor[current]]
        require(current == start, "a proper cycle collided with a previous cycle")
        total += 1
    return total


def verify_order(key: str, record: dict[str, Any]) -> tuple[int, int]:
    """Check every reduced state, successor, conductor, and narrow class count."""
    d = integer(record["D"], "D")
    conductor = integer(record["conductor_in_integer_order"], "relative conductor")
    require(d > 1 and conductor > 0, f"{key}: invalid D or conductor")
    require(
        all(d % (divisor * divisor) != 0 for divisor in range(2, isqrt(d) + 1)),
        f"{key}: D is not squarefree",
    )
    require(key == f"{d}:{conductor}", f"{key}: key disagrees with order")
    expected_discriminant = 4 * d * conductor * conductor
    require(
        integer(record["discriminant"], "discriminant") == expected_discriminant,
        f"{key}: wrong discriminant",
    )
    maximal_conductor = conductor * (2 if d % 4 == 1 else 1)
    require(
        integer(record["conductor_in_maximal_order"], "maximal conductor")
        == maximal_conductor,
        f"{key}: wrong maximal-order conductor",
    )
    enumerated = reduced_forms(expected_discriminant)
    certified: dict[tuple[int, int], tuple[int, int]] = {}
    first_states: list[tuple[int, int]] = []
    for raw_cycle in record["cycles"]:
        require(bool(raw_cycle), f"{key}: empty cycle")
        cycle: list[tuple[int, int]] = []
        for state in raw_cycle:
            require(len(state) == 2, f"{key}: state has wrong dimension")
            cycle.append((integer(state[0], "a"), 2 * integer(state[1], "b")))
        require(cycle[0] == min(cycle), f"{key}: noncanonical cycle start")
        first_states.append(cycle[0])
        for position, state in enumerate(cycle):
            require(state not in certified, f"{key}: duplicate reduced state")
            certified[state] = cycle[(position + 1) % len(cycle)]
    require(first_states == sorted(first_states), f"{key}: cycles are unsorted")
    require(
        certified == enumerated, f"{key}: omitted, extra, or incorrect reduced forms"
    )
    require(
        integer(record["reduced_state_count"], "state count") == len(enumerated),
        f"{key}: wrong state count",
    )
    class_number = proper_class_count(enumerated)
    require(
        integer(record["narrow_class_number"], "class number") == class_number,
        f"{key}: wrong narrow class number",
    )
    return class_number, len(enumerated)


def factorial_decomposition(n: int) -> tuple[int, int, int]:
    """Extract the squarefree kernel by dividing the full factorial."""
    require(n >= 4, "the evidence range starts at n=4")
    factorial_value = 1
    for factor in range(2, n + 1):
        factorial_value *= factor
    remaining = factorial_value
    d = square_root_part = 1
    for divisor in range(2, n + 1):
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        d *= divisor ** (exponent % 2)
        square_root_part *= divisor ** (exponent // 2)
    require(remaining == 1, "factor extraction did not finish")
    require(
        d * square_root_part * square_root_part == factorial_value,
        "bad decomposition",
    )
    return factorial_value, d, square_root_part


def valuation(number: int, prime: int) -> int:
    """Find the prime valuation by exact repeated division."""
    require(number > 0, "valuation input must be positive")
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


def chebyshev_value(index: int, argument: int) -> int:
    """Evaluate T_k(c) by the even part of (c+sqrt(c^2-1))^k."""
    return sum(
        comb(index, 2 * j)
        * argument ** (index - 2 * j)
        * (argument * argument - 1) ** j
        for j in range(index // 2 + 1)
    )


def verify_index(record: dict[str, Any], classes: dict[str, int]) -> dict[str, Any]:
    """Verify factorial data, local ranks, depths, orders, and finite exclusions."""
    n = integer(record["n"], "n")
    factorial_value, d, s = factorial_decomposition(n)
    require(integer(record["factorial"], "factorial") == factorial_value, f"n={n}: F")
    require(integer(record["D"], "D") == d, f"n={n}: D")
    require(integer(record["s"], "s") == s, f"n={n}: s")
    u, v = valuation(s, 2), valuation(s, 3)
    require((record["u"], record["v"]) == (u, v), f"n={n}: factorial depths")
    c = isqrt(d + 1)
    c += c * c < d + 1
    require(record["c"] == c, f"n={n}: c")
    bound = 0
    while chebyshev_value(bound + 1, c) ** 2 <= factorial_value + 1:
        bound += 1
    require(record["K"] == bound, f"n={n}: K")
    lower = chebyshev_value(bound, c)
    upper = chebyshev_value(bound + 1, c)
    require(integer(record["T_K"], "T_K") == lower, f"n={n}: lower polynomial")
    require(
        integer(record["T_K_plus_1"], "T_K_plus_1") == upper,
        f"n={n}: upper polynomial",
    )
    require(lower * lower <= factorial_value + 1 < upper * upper, f"n={n}: bracket")
    scalar_orders: dict[int, int] = {}
    class_sequences: dict[int, list[int]] = {}
    require(bool(record["towers"]), f"n={n}: no tower evidence")
    for prime_text, tower in record["towers"].items():
        prime = int(prime_text)
        require(prime in (2, 3), f"n={n}: unsupported prime")
        keys = tower["order_keys"]
        expected_keys = [f"{d}:{prime**j}" for j in range(len(keys))]
        require(keys == expected_keys, f"n={n},p={prime}: tower levels")
        values = [classes[key] for key in keys]
        class_sequences[prime] = values
        require(values == tower["class_numbers"], f"n={n},p={prime}: class numbers")
        require(len(values) >= 2, f"n={n},p={prime}: missing first level")
        character = 0 if prime == 2 else {0: 0, 1: 1, 2: -1}[d % 3]
        numerator = (prime - character) * values[0]
        require(numerator % values[1] == 0, f"n={n},p={prime}: nonintegral rank")
        rank = numerator // values[1]
        possible_ranks = (1, 2) if prime == 2 else (1, 2, 3)
        require(rank in possible_ranks, f"n={n},p={prime}: impossible rank")
        require(tower["rank"] == rank, f"n={n},p={prime}: rank")
        if tower["depth_source"] == "first_plateau":
            plateaus = [
                j for j in range(1, len(values) - 1) if values[j + 1] == values[j]
            ]
            require(bool(plateaus), f"n={n},p={prime}: no positive-level plateau")
            depth = min(plateaus)
            for j in range(1, len(values) - 1):
                factor = prime if j < depth else 1
                require(values[j + 1] == factor * values[j], f"n={n},p={prime}: growth")
        else:
            require(
                tower["depth_source"] == "ramified_mod9",
                f"n={n},p={prime}: unknown depth source",
            )
            require(
                prime == 3 and d % 9 == 3 and rank == 3 and values[0] == values[1],
                f"n={n}: ramified residue lemma hypotheses fail",
            )
            depth = 1
        require(tower["depth"] == depth, f"n={n},p={prime}: depth")
        target_depth = u if prime == 2 else v
        order = 1 if target_depth == 0 else rank * prime ** max(0, target_depth - depth)
        require(
            integer(tower["scalar_order"], "scalar order") == order,
            f"n={n},p={prime}: scalar order",
        )
        scalar_orders[prime] = order
    divisor = lcm(*scalar_orders.values())
    exact_joint = all(
        prime in scalar_orders or exponent == 0
        for prime, exponent in ((2, u), (3, v))
    )
    require(
        integer(record["certified_divisor"], "divisor") == divisor,
        f"n={n}: divisor",
    )
    require(record["exact_joint_order"] == exact_joint, f"n={n}: exact-joint flag")
    require(record["excluded"] == (divisor > bound), f"n={n}: exclusion flag")
    require(
        record["excludes_pell_index_one"] == (divisor > 1),
        f"n={n}: index-one flag",
    )
    dyadic = (
        n >= 8
        and d % 8 == 3
        and 2 in class_sequences
        and class_sequences[2][0] == class_sequences[2][1]
        and u >= 2
        and 2 ** (u - 1) > bound
    )
    ramified = (
        n >= 8
        and d % 9 == 3
        and 3 in class_sequences
        and class_sequences[3][0] == class_sequences[3][1]
        and v >= 1
        and 3**v > bound
    )
    require(record["dyadic_family"] == dyadic, f"n={n}: dyadic-family flag")
    require(record["ramified_family"] == ramified, f"n={n}: ramified-family flag")
    return {
        "n": n,
        "D": d,
        "K": bound,
        "certified_divisor": divisor,
        "excluded": divisor > bound,
        "dyadic_family": dyadic,
        "ramified_family": ramified,
    }


def corruption_checks(payload: dict[str, Any]) -> list[str]:
    """Require rejection of six targeted corruptions of this finite evidence."""
    rejected: list[str] = []

    def reject_order(name: str, key: str, record: dict[str, Any]) -> None:
        """Require this single-order mutation to fail independent validation."""
        try:
            verify_order(key, record)
        except ValueError:
            rejected.append(name)
        else:
            raise ValueError(f"accepted corrupted certificate: {name}")

    key = next(iter(payload["orders"]))
    raw = payload["orders"][key]
    altered = deepcopy(raw)
    altered["cycles"][0].pop()
    reject_order("omitted_reduced_state", key, altered)
    altered = deepcopy(raw)
    altered["narrow_class_number"] += 1
    reject_order("wrong_narrow_class_number", key, altered)
    altered = deepcopy(raw)
    altered["conductor_in_maximal_order"] += 1
    reject_order("wrong_absolute_conductor", key, altered)
    for key, raw in payload["orders"].items():
        if any(len(cycle) >= 4 for cycle in raw["cycles"]):
            altered = deepcopy(raw)
            cycle = next(cycle for cycle in altered["cycles"] if len(cycle) >= 4)
            cycle[1], cycle[2] = cycle[2], cycle[1]
            reject_order("reordered_cycle", key, altered)
            break
    require("reordered_cycle" in rejected, "missing nontrivial cycle for regression")
    classes = {
        key: record["narrow_class_number"]
        for key, record in payload["orders"].items()
    }
    for name, n in (("wrong_height_bound", 13), ("invalid_ramified_shortcut", 12)):
        altered = deepcopy(next(row for row in payload["indices"] if row["n"] == n))
        if n == 13:
            altered["K"] += 1
        else:
            altered["towers"]["3"]["depth_source"] = "ramified_mod9"
            altered["towers"]["3"]["depth"] = 1
        try:
            verify_index(altered, classes)
        except ValueError:
            rejected.append(name)
        else:
            raise ValueError(f"accepted corrupted certificate: {name}")
    return rejected


def main() -> None:
    """Read and independently verify the complete deterministic certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificate",
        nargs="?",
        type=Path,
        default=(
            Path(__file__).resolve().parents[2]
            / "docs/data/A6-plateau-certificates.json"
        ),
    )
    parser.add_argument(
        "--check-corruptions",
        action="store_true",
        help="also require rejection of six deliberately corrupted records",
    )
    args = parser.parse_args()
    payload = cast(
        "dict[str, Any]", json.loads(args.certificate.read_text(encoding="utf-8"))
    )
    require(payload["schema"] == "a6-pell-plateau-v1", "unknown certificate schema")
    require(
        payload["base_commit"] == "fbbc55d9492c906d889f8704c818c675826cd9e4",
        "unexpected research base",
    )
    classes: dict[str, int] = {}
    total_states = 0
    for key, record in payload["orders"].items():
        classes[key], count = verify_order(key, record)
        total_states += count
    summaries = [verify_index(record, classes) for record in payload["indices"]]
    indices = [row["n"] for row in summaries]
    require(len(indices) == len(set(indices)), "duplicate factorial index")
    summary: dict[str, Any] = {
        "status": "verified",
        "orders": len(classes),
        "reduced_states": total_states,
        "indices": summaries,
        "method": (
            "a-first forms; two-step orbits; direct factorial division; "
            "binomial Chebyshev"
        ),
    }
    if args.check_corruptions:
        summary["rejected_corruptions"] = corruption_checks(payload)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
