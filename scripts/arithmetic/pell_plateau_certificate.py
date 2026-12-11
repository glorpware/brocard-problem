"""Certify selected narrow class-number plateaus without computing Pell units.

Only integer arithmetic and complete reduced-form enumeration are used.  A state
(a, b) represents (b + sqrt(M)) / a, or the primitive indefinite form
(a, -2*b, -(M-b*b)//a), with discriminant 4*M.  Full ordinary continued-fraction
cycles are retained so an independent verifier can check completeness and count
proper (two-step) cycles directly.

Run from the repository root:
    python3 -I scripts/arithmetic/pell_plateau_certificate.py \
        --output docs/data/A6-plateau-certificates.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
from typing import Any

BASE_COMMIT = "fbbc55d9492c906d889f8704c818c675826cd9e4"
SMALL_INDICES = (4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18)
RAMIFIED_INDICES = (21, 22, 29)


def require(condition: bool, message: str) -> None:
    """Keep certificate checks active when Python is run with -O."""
    if not condition:
        raise ArithmeticError(message)


def squarefree_factorial(n: int) -> tuple[int, int]:
    """Compute n! = D*s^2 from prime valuations using Legendre's formula."""
    d, s = 1, 1
    for prime in range(2, n + 1):
        if any(prime % q == 0 for q in range(2, isqrt(prime) + 1)):
            continue
        quotient, exponent = n, 0
        while quotient:
            quotient //= prime
            exponent += quotient
        d *= prime ** (exponent % 2)
        s *= prime ** (exponent // 2)
    require(d * s * s == factorial(n), "factorial decomposition failed")
    return d, s


def valuation(number: int, prime: int) -> int:
    """Return the exponent of the given prime in a positive integer."""
    require(number > 0 and prime > 1, "positive number and prime > 1 required")
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def height_bracket(n: int, d: int) -> tuple[int, int, int, int]:
    """Return c, K, T_K(c), T_(K+1)(c), using the integer recurrence."""
    root = isqrt(d + 1)
    c = root + (root * root < d + 1)
    previous, current, k = 1, c, 0
    f = factorial(n)
    while current * current <= f + 1:
        previous, current, k = current, 2 * c * current - previous, k + 1
    require(previous * previous <= f + 1 < current * current, "height bracket failed")
    return c, k, previous, current


def reduced_cycles(d: int, conductor: int) -> dict[str, Any]:
    """Enumerate all reduced forms by the middle coefficient and divisors.

    For M = D*f^2, reduction is exactly
        0 <= b < sqrt(M), sqrt(M)-b < a < sqrt(M)+b.
    A must divide M-b^2.  The two strict irrational inequalities are checked by
    squaring positive quantities; no floating-point comparison is used.
    """
    m = d * conductor * conductor
    root = isqrt(m)
    require(root * root != m and m > 1, "positive nonsquare M required")
    successor: dict[tuple[int, int], tuple[int, int]] = {}
    for b in range(root + 1):
        q = m - b * b
        for divisor in range(1, isqrt(q) + 1):
            if q % divisor:
                continue
            paired = q // divisor
            candidates = (divisor,) if divisor == paired else (divisor, paired)
            for a in candidates:
                if (a + b) ** 2 <= m:
                    continue
                if a > b and (a - b) ** 2 >= m:
                    continue
                if gcd(a, 2 * b, q // a) != 1:
                    continue
                digit = (b + root) // a
                next_b = a * digit - b
                numerator = m - next_b * next_b
                require(numerator % a == 0, "nonintegral Gauss successor")
                successor[a, b] = numerator // a, next_b

    require(set(successor) == set(successor.values()), "Gauss map is not a permutation")
    unseen = set(successor)
    cycles: list[list[list[int]]] = []
    narrow_count = 0
    while unseen:
        start = min(unseen)
        state = start
        cycle: list[list[int]] = []
        while state in unseen:
            unseen.remove(state)
            cycle.append(list(state))
            state = successor[state]
        require(state == start, "Gauss orbit did not close at its start")
        cycles.append(cycle)
        # A determinant-minus-one shift gives one proper class for odd period,
        # and two proper classes for even period.
        narrow_count += 1 if len(cycle) % 2 else 2
    require(narrow_count > 0, "empty class set")
    maximal_conductor = conductor * (2 if d % 4 == 1 else 1)
    return {
        "D": d,
        "conductor_in_integer_order": conductor,
        "conductor_in_maximal_order": maximal_conductor,
        "discriminant": 4 * m,
        "reduced_state_count": len(successor),
        "narrow_class_number": narrow_count,
        "cycles": cycles,
    }


def character_at_prime(d: int, prime: int) -> int:
    """Kronecker character of the integer-order discriminant 4D at 2 or 3."""
    if prime == 2 or d % prime == 0:
        return 0
    require(prime == 3, "only the 2 and 3 towers are covered")
    return 1 if d % 3 == 1 else -1


def make_certificate() -> dict[str, Any]:
    """Build all finite order certificates and exact exclusion records."""
    orders: dict[str, dict[str, Any]] = {}
    records: list[dict[str, Any]] = []

    def get_order(d: int, conductor: int) -> tuple[str, int]:
        """Cache a full order certificate and return its key and class number."""
        key = f"{d}:{conductor}"
        if key not in orders:
            orders[key] = reduced_cycles(d, conductor)
        return key, orders[key]["narrow_class_number"]

    for n in SMALL_INDICES + RAMIFIED_INDICES:
        d, s = squarefree_factorial(n)
        u, v = valuation(s, 2), valuation(s, 3)
        c, k, t_k, t_next = height_bracket(n, d)
        towers: dict[str, dict[str, Any]] = {}
        primes = (3,) if n in RAMIFIED_INDICES else (2, 3)
        for prime in primes:
            key0, h0 = get_order(d, 1)
            keys, values = [key0], [h0]
            depth: int | None = None
            source = "ramified_mod9" if n in RAMIFIED_INDICES else "first_plateau"
            for level in range(1, 9):
                key, value = get_order(d, prime**level)
                keys.append(key)
                values.append(value)
                if source == "ramified_mod9":
                    require(
                        d % 9 == 3 and value == h0,
                        "ramified shape conditions failed",
                    )
                    depth = 1
                    break
                if level >= 2:
                    require(
                        value in (values[-2], prime * values[-2]),
                        "unexpected tower growth",
                    )
                    if value == values[-2]:
                        depth = level - 1
                        break
            if depth is None:
                raise ArithmeticError("no plateau found within the stated level limit")
            numerator = (prime - character_at_prime(d, prime)) * h0
            require(numerator % values[1] == 0, "nonintegral scalar rank")
            rank = numerator // values[1]
            require(
                rank in ((1, 2) if prime == 2 else (1, 2, 3)),
                "invalid scalar rank",
            )
            exponent = u if prime == 2 else v
            scalar_order = (
                1 if exponent == 0 else rank * prime ** max(0, exponent - depth)
            )
            towers[str(prime)] = {
                "order_keys": keys,
                "class_numbers": values,
                "rank": rank,
                "depth": depth,
                "depth_source": source,
                "scalar_order": str(scalar_order),
            }
        divisor = lcm(*(int(tower["scalar_order"]) for tower in towers.values()))
        dyadic = towers.get("2")
        ramified = towers.get("3")
        dyadic_family = bool(
            n >= 8
            and d % 8 == 3
            and dyadic
            and dyadic["class_numbers"][1] == dyadic["class_numbers"][0]
            and u >= 2
            and 2 ** (u - 1) > k
        )
        ramified_family = bool(
            n >= 8
            and d % 9 == 3
            and ramified
            and ramified["class_numbers"][1] == ramified["class_numbers"][0]
            and v >= 1
            and 3**v > k
        )
        records.append(
            {
                "n": n,
                "factorial": str(factorial(n)),
                "D": d,
                "s": str(s),
                "u": u,
                "v": v,
                "c": c,
                "K": k,
                "T_K": str(t_k),
                "T_K_plus_1": str(t_next),
                "towers": towers,
                "certified_divisor": str(divisor),
                "exact_joint_order": len(towers) == 2,
                "excluded": divisor > k,
                "excludes_pell_index_one": divisor > 1,
                "dyadic_family": dyadic_family,
                "ramified_family": ramified_family,
            }
        )
    return {
        "schema": "a6-pell-plateau-v1",
        "base_commit": BASE_COMMIT,
        "orders": orders,
        "indices": records,
    }


def main() -> None:
    """Write the deterministic certificate and print its arithmetic summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    certificate = make_certificate()
    serialized = json.dumps(certificate, sort_keys=True, separators=(",", ":"))
    encoded = (serialized + "\n").encode()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(encoded)
    print("n D u v K certified_divisor excluded dyadic_family ramified_family")
    columns = (
        "n",
        "D",
        "u",
        "v",
        "K",
        "certified_divisor",
        "excluded",
        "dyadic_family",
        "ramified_family",
    )
    for record in certificate["indices"]:
        print(*(record[key] for key in columns))
    print(f"orders={len(certificate['orders'])}")
    print(f"bytes={len(encoded)} sha256={hashlib.sha256(encoded).hexdigest()}")


if __name__ == "__main__":
    main()
