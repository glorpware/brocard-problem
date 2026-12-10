"""Replay exact Pell coefficient valuations from independently certified towers.

This consumes the immutable A6.43 certificate. Run its independent reduced-form
verifier first to establish the class numbers. No Pell unit is constructed here.
Ranks and depths are re-derived from the recorded class numbers; exact valuation
compatibility is checked both by a minimum-index formula and direct enumeration
of every exponent up to the finite Chebyshev cap.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from typing import Any


BASE_CERTIFICATE_SHA256 = (
    "37eb3c108a52ae81387a8c8f025eaa9a6cd95abb34213ee0ff10009f6c5d38c4"
)


def require(condition: bool, message: str) -> None:
    """Keep every validation active under Python -O."""
    if not condition:
        raise ValueError(message)


def valuation(number: int, prime: int) -> int:
    """Return the valuation of a positive integer by repeated division."""
    require(number > 0 and prime > 1, "invalid valuation input")
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def minimum_signature(profiles: list[dict[str, int]]) -> dict[str, Any]:
    """Solve all positive target valuations using their prime locks."""
    require(bool(profiles), "at least one positive target valuation is required")
    primes = [row["p"] for row in profiles]
    require(len(primes) == len(set(primes)), "duplicate selected prime")
    require(all(p in (2, 3) for p in primes), "this replay selects 2 and 3")
    require(
        all(row["w"] > 0 and row["b"] > 0 and row["r"] > 0 for row in profiles),
        "target depth, seed depth and rank must be positive",
    )
    rank_lcm = lcm(*(row["r"] for row in profiles))
    locks = {
        row["p"]: row["w"] - row["b"] + valuation(row["r"], row["p"])
        for row in profiles
    }
    failures: list[dict[str, Any]] = []
    for row in profiles:
        prime = row["p"]
        if row["b"] > row["w"]:
            failures.append({"type": "seed_overshoot", "p": prime})
        elif valuation(rank_lcm, prime) > locks[prime]:
            failures.append({"type": "rank_conflict", "p": prime})
    minimum = None
    if not failures:
        minimum = rank_lcm * prod(
            prime ** (locks[prime] - valuation(rank_lcm, prime))
            for prime in primes
        )
    return {
        "rank_lcm": rank_lcm,
        "valuation_locks": {str(p): locks[p] for p in sorted(primes)},
        "incompatibilities": failures,
        "minimum_index": minimum,
        "free_multiplier_coprime_to": prod(primes),
    }


def direct_admissible(profiles: list[dict[str, int]], cap: int) -> list[int]:
    """Test every exponent from the lifting identity, without the lock formula."""
    result = []
    for index in range(1, cap + 1):
        for row in profiles:
            if index % row["r"]:
                attained = 0
            else:
                attained = row["b"] + valuation(index // row["r"], row["p"])
            if attained != row["w"]:
                break
        else:
            result.append(index)
    return result


def formula_admissible(signature: dict[str, Any], cap: int) -> list[int]:
    """List the exponents permitted by the solved minimum-index formula."""
    minimum = signature["minimum_index"]
    if minimum is None:
        return []
    radical = signature["free_multiplier_coprime_to"]
    return [
        minimum * multiplier
        for multiplier in range(1, cap // minimum + 1)
        if gcd(multiplier, radical) == 1
    ]


def chebyshev(index: int, argument: int) -> int:
    """Evaluate T_index by a binomial sum, independently of the recurrence."""
    return sum(
        comb(index, 2 * j)
        * argument ** (index - 2 * j)
        * (argument * argument - 1) ** j
        for j in range(index // 2 + 1)
    )


def tower_profile(
    record: dict[str, Any], prime: int, orders: dict[str, Any]
) -> dict[str, int]:
    """Derive a rank and first positive plateau from certified class numbers."""
    d = record["D"]
    tower = record["towers"][str(prime)]
    keys = tower["order_keys"]
    require(keys == [f"{d}:{prime**j}" for j in range(len(keys))], "bad tower")
    numbers = [orders[key]["narrow_class_number"] for key in keys]
    character = 0 if prime == 2 else {0: 0, 1: 1, 2: -1}[d % 3]
    numerator = (prime - character) * numbers[0]
    require(numerator % numbers[1] == 0, "nonintegral scalar rank")
    rank = numerator // numbers[1]
    if tower["depth_source"] == "first_plateau":
        equalities = [
            j for j in range(1, len(numbers) - 1) if numbers[j] == numbers[j + 1]
        ]
        require(bool(equalities), "missing positive-level plateau")
        depth = min(equalities)
        require(
            all(
                numbers[j + 1] == numbers[j] * (prime if j < depth else 1)
                for j in range(1, len(numbers) - 1)
            ),
            "invalid class-number growth",
        )
    else:
        require(
            tower["depth_source"] == "ramified_mod9"
            and prime == 3
            and d % 9 == 3
            and rank == 3,
            "invalid ramified depth lemma",
        )
        depth = 1
    require((rank, depth) == (tower["rank"], tower["depth"]), "profile mismatch")
    return {"p": prime, "r": rank, "b": depth, "w": valuation(int(record["s"]), prime)}


def check_small_signatures() -> int:
    """Exhaustively check 7,776 profiles, including equality and conflict cases."""
    count = 0
    for rank2, rank3 in product((1, 2), (1, 2, 3)):
        for b2, b3, w2, w3 in product(range(1, 7), repeat=4):
            profiles = [
                {"p": 2, "r": rank2, "b": b2, "w": w2},
                {"p": 3, "r": rank3, "b": b3, "w": w3},
            ]
            require(
                formula_admissible(minimum_signature(profiles), 60)
                == direct_admissible(profiles, 60),
                f"signature disagreement: {profiles}",
            )
            count += 1
    return count


def replay(path: Path) -> dict[str, Any]:
    """Check the fixed evidence and derive all exact-signature conclusions."""
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == BASE_CERTIFICATE_SHA256, "unexpected base certificate bytes")
    payload = json.loads(raw)
    results = []
    for record in payload["indices"]:
        n = record["n"]
        d, s = record["D"], int(record["s"])
        fact = factorial(n)
        require(d * s * s == fact == int(record["factorial"]), "factorial mismatch")
        c = isqrt(d + 1)
        c += c * c < d + 1
        cap = record["K"]
        lower, upper = chebyshev(cap, c), chebyshev(cap + 1, c)
        require(lower * lower <= fact + 1 < upper * upper, "invalid finite cap")
        profiles = [
            tower_profile(record, prime, payload["orders"])
            for prime in (2, 3)
            if str(prime) in record["towers"] and s % prime == 0
        ]
        signature = minimum_signature(profiles)
        direct = direct_admissible(profiles, cap)
        require(direct == formula_admissible(signature, cap), "index disagreement")
        minimum = signature["minimum_index"]
        results.append(
            {
                "n": n,
                "D": d,
                "K": cap,
                "T_K": str(lower),
                "T_K_plus_1": str(upper),
                "profiles": profiles,
                **signature,
                "admissible_indices_up_to_K": direct,
                "excluded": not direct,
                "excludes_pell_index_one": 1 not in direct_admissible(profiles, 1),
                "height_exclusion": minimum is not None and minimum > cap,
                "previous_divisibility_excluded": record["excluded"],
            }
        )
    by_n = {row["n"]: row for row in results}
    require(
        by_n[11]["incompatibilities"] == [{"type": "seed_overshoot", "p": 3}],
        "n=11 must have a triadic overshoot",
    )
    require(
        by_n[15]["incompatibilities"] == [{"type": "rank_conflict", "p": 2}],
        "n=15 must have a dyadic lock / triadic rank conflict",
    )
    require(
        all(not by_n[n]["excluded"] for n in (4, 5, 7)),
        "a known solution was rejected",
    )
    return {
        "schema": "a6-exact-valuation-signature-v1",
        "input_certificate_sha256": digest,
        "class_number_evidence": "A6.43; run verify_pell_plateau_certificate.py first",
        "methods": [
            "minimum index and exact prime-valuation locks",
            "direct exponent enumeration from scalar ranks and coefficient lifting",
        ],
        "synthetic_profiles_checked": check_small_signatures(),
        "synthetic_exponents_checked_per_profile": 60,
        "indices": results,
    }


def main() -> None:
    """Emit deterministic retained evidence or verify an existing output."""
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificate",
        type=Path,
        default=root / "docs/data/A6-plateau-certificates.json",
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check-output", type=Path)
    args = parser.parse_args()
    result = replay(args.certificate)
    serialized = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.check_output:
        require(
            args.check_output.read_text(encoding="utf-8") == serialized,
            "output mismatch",
        )
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
    else:
        print(serialized, end="")


if __name__ == "__main__":
    main()
