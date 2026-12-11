#!/usr/bin/env python3
"""Independent modular certificates for the E7 finite rational-root check.

For integral A a rational root of Psi_A has reduced denominator dividing 3.
Therefore reduction at any prime p != 3 gives a root in F_p. A root-free
reduction at one such prime certifies that Psi_A has no rational root.

This verifier shares no imports or root enumeration with frey_odd_isogeny_check.py.
Its default scope is every nonsingular integer A with |A| <= 256.
The infinite statement is proved in branches/E-frey-odd-isogenies.md.

Run:
    python3 scripts/geometry/frey_odd_isogeny_modular.py
    python3 scripts/geometry/frey_odd_isogeny_modular.py --verify CERTIFICATE.json
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from collections import Counter
from math import isqrt
from pathlib import Path
from typing import Any


# --- Arithmetic checks --- #
################################################################
def prime(value: int) -> bool:
    """Certify primality by trial division; default witnesses are at most 29."""
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


################################################################
def residue_from_invariants(a: int, x: int, p: int) -> int:
    """Horner evaluation from the general Weierstrass b-invariants."""
    b2, b4, b6, b8 = 4 * (1 - a), -2 * a, 0, -a * a
    return ((((3 * x + b2) * x + 3 * b4) * x + 3 * b6) * x + b8) % p


################################################################
def make_certificate(bound: int, prime_limit: int) -> dict[str, Any]:
    """Find one completely enumerated root-free residue field per parameter."""
    primes = [p for p in range(2, prime_limit + 1) if p != 3 and prime(p)]
    witnesses = []
    unresolved = []
    for a in range(-bound, bound + 1):
        if a in (-1, 0):
            continue
        for p in primes:
            if all(residue_from_invariants(a, x, p) for x in range(p)):
                witnesses.append([a, p])
                break
        else:
            unresolved.append(a)
    return {
        "range": [-bound, bound],
        "excluded_singular_parameters": [-1, 0],
        "prime_limit": prime_limit,
        "parameters_checked": 2 * bound - 1,
        "witnesses": witnesses,
        "unresolved": unresolved,
        "witness_distribution": dict(sorted(Counter(p for _, p in witnesses).items())),
        "status": "passed" if not unresolved else "incomplete",
        "scope": "Finite modular certificates; "
        "no claim about parameters outside range.",
    }


################################################################
def verify_certificate(data: dict[str, Any]) -> None:
    """Replay every residue by the doubling numerator, independently of Horner."""
    lower, upper = data["range"]
    if not isinstance(lower, int) or not isinstance(upper, int):
        raise ValueError("Range endpoints must be integers")
    if lower != -upper or upper < 1:
        raise ValueError("Expected a symmetric nonempty integral range")
    expected = [a for a in range(lower, upper + 1) if a not in (-1, 0)]
    witnesses = data["witnesses"]
    if [row[0] for row in witnesses] != expected or data["unresolved"]:
        raise ValueError("Certificate does not cover the requested parameters exactly")
    if data["parameters_checked"] != len(expected) or data["status"] != "passed":
        raise ValueError("Incorrect summary")
    for a, p in witnesses:
        if not isinstance(p, int) or not prime(p) or p == 3:
            raise ValueError(f"Invalid witness modulus for A={a}")
        for x in range(p):
            f = x * (x - a) * (x + 1)
            derivative = 3 * x * x + 2 * (1 - a) * x - a
            duplication_numerator = derivative * derivative - 4 * f * (3 * x + 1 - a)
            if duplication_numerator % p == 0:
                raise ValueError(f"A={a}, p={p}, x={x} invalidates the certificate")
    recorded = {int(key): value for key, value in data["witness_distribution"].items()}
    if recorded != dict(Counter(p for _, p in witnesses)):
        raise ValueError("Incorrect witness distribution")


# --- Entry point --- #
################################################################
def main() -> None:
    """Emit or independently replay a complete finite modular certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=256)
    parser.add_argument("--prime-limit", type=int, default=29)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify is not None:
        data = json.loads(args.verify.read_text(encoding="utf-8"))
        verify_certificate(data)
        print(
            json.dumps(
                {"status": "passed", "parameters_verified": data["parameters_checked"]}
            )
        )
        return
    if args.bound < 1 or args.prime_limit < 5:
        parser.error("--bound must be positive and --prime-limit at least 5")
    data = make_certificate(args.bound, args.prime_limit)
    if data["status"] == "passed":
        verify_certificate(data)
    print(json.dumps(data, indent=2, sort_keys=True))
    if data["status"] != "passed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
