"""Reproduce finite controls for the N4 factor-assignment proof lemmas.

The uniform statements are written proofs, not consequences of these checks.
No character-rank estimate or conjectural hypothesis is used here.
"""

from __future__ import annotations

import argparse
import json
from itertools import combinations
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from typing import Any


def valuation(n: int, p: int) -> int:
    """Compute the valuation of n! by Legendre's sum."""
    result = 0
    while n:
        n //= p
        result += n
    return result


def unitary_divisors(n: int) -> list[int]:
    """Enumerate all unitary divisors by ordinary integer division."""
    result: set[int] = set()
    for divisor in range(1, isqrt(n) + 1):
        if n % divisor == 0 and gcd(divisor, n // divisor) == 1:
            result.update((divisor, n // divisor))
    return sorted(result)


def combine(left: int, a: int, right: int, b: int) -> int:
    """Solve two coprime congruences, including a vacuous modulus one."""
    if b == 1:
        return left % a
    return (left + a * ((right - left) * pow(a, -1, b) % b)) % (a * b)


def reconstructed(a: int, b: int, v: int, sign: int, modulus: int) -> set[int]:
    """Apply the two-way rule, without assuming that it is complete."""
    ma = gcd(a, modulus)
    mb = modulus // ma
    residues = (
        combine(-sign * b * v, ma, sign * pow(a, -1, mb), mb),
        combine(-sign * pow(b, -1, ma), ma, sign * a * v, mb),
    )
    result: set[int] = set()
    for index, residue in enumerate(residues):
        if (
            residue > 0
            and residue <= isqrt(v)
            and v % residue == 0
            and gcd(residue, v // residue) == 1
        ):
            result.add(residue if index == 0 else v // residue)
    return result


def crt_controls() -> dict[str, int]:
    """Compare CRT reconstruction against direct congruences exhaustively."""
    cases = two = below_v = 0
    for a in range(1, 21):
        for b in range(1, 21):
            if gcd(a, b) != 1:
                continue
            moduli = [m for m in range(1, a * b + 1) if a * b % m == 0]
            for v in range(1, 31):
                if gcd(a * b, v) != 1:
                    continue
                for modulus in moduli:
                    if modulus * modulus <= v:
                        continue
                    for sign in (-1, 1):
                        direct = {
                            u
                            for u in unitary_divisors(v)
                            if (a * u - b * (v // u) - sign) % modulus == 0
                        }
                        assert reconstructed(a, b, v, sign, modulus) == direct
                        cases += 1
                        two += len(direct) == 2
                        below_v += modulus <= v
    assert (cases, two, below_v) == (32156, 1260, 12320)
    return {"signed_cases": cases, "two_completions": two, "modulus_le_V": below_v}


def boundary_controls() -> dict[str, Any]:
    """Retain endpoints, the factorial control, and two failed criteria."""
    assert reconstructed(1, 1, 1, 1, 1) == set()
    assert reconstructed(1, 20, 9, 1, 4) == {1, 9}
    assert factorial(6) // 4 == 1 * 20 * 9
    assert reconstructed(1, 4, 225, 1, 4) == {1, 225}
    actual_without_dominance = {
        u for u in unitary_divisors(225) if (u - 4 * (225 // u) - 1) % 4 == 0
    }
    assert actual_without_dominance == {1, 9, 25, 225}
    assert reconstructed(1, 16, 49, 1, 16) == {1, 49}
    v, modulus = 3**4 * 19**2, 256
    residue = v % modulus
    assert (v, residue, v // residue, gcd(residue, v // residue)) == (
        29241,
        57,
        513,
        57,
    )
    assert residue * residue <= v < modulus * modulus
    assert v % residue == 0
    assert reconstructed(1, modulus, v, 1, modulus) == {1}
    return {
        "strict_endpoint": {"m": 1, "V": 1, "canonical_candidates": []},
        "factorial_n6_candidates": [1, 9],
        "without_dominance_true_candidates": sorted(actual_without_dominance),
        "dyadic_endpoint_candidates": [1, 49],
        "nonunitary_divisor": {
            "m": modulus,
            "V": v,
            "residue": residue,
            "quotient": v // residue,
            "gcd": 57,
        },
    }


def dyadic_controls() -> dict[str, int]:
    """Exhaustively check the least-square and proper-split lemmas."""
    cases = 0
    congruent_cases = 0
    for exponent in range(3, 14):
        modulus = 1 << exponent
        threshold = (modulus // 2 - 1) ** 2
        assert (
            next(t * t for t in range(3, modulus, 2) if t * t % modulus == 1)
            == threshold
        )
        if exponent > 12:
            continue
        for root in range(1, modulus, 2):
            v = root * root
            for small_root in unitary_divisors(root):
                u = small_root * small_root
                complement = (root // small_root) ** 2
                assert u * complement == v
                assert gcd(u, complement) == 1
                cases += 1
                if u % modulus == 1:
                    congruent_cases += 1
                    assert u == 1 or (complement == 1 and v % modulus == 1)
    return {
        "exponents_from": 3,
        "exponents_through": 12,
        "unitary_square_factor_cases": cases,
        "congruent_cases": congruent_cases,
        "least_square_through": 13,
    }


def stripped_unit(n: int, p: int) -> tuple[int, int]:
    """Multiply the actual p-free factors, independently of base-p digits."""
    unit, exponent = 1, 0
    for value in range(1, n + 1):
        while value % p == 0:
            value //= p
            exponent += 1
        unit = unit * value % p
    return unit, exponent


def digit_unit(n: int, p: int) -> int:
    """Evaluate the unit-factorial digit formula used in the proof."""
    result = pow(-1, valuation(n, p), p)
    while n:
        n, digit = divmod(n, p)
        result = result * factorial(digit) % p
    return result


def family_controls(through: int) -> list[dict[str, int | bool]]:
    """Compare arithmetic formulas and direct p-free products on n=9^k+2."""
    results = []
    for k in range(1, through + 1):
        n = 9**k + 2
        exponent = (n - 3) // 2
        unit, direct_exponent = stripped_unit(n, 3)
        assert exponent == direct_exponent == valuation(n, 3)
        assert exponent % 2 == 0
        assert unit == digit_unit(n, 3) == 2
        assert (-unit * pow(4, -1, 3)) % 3 == 1
        e = valuation(n, 2) - 2
        assert e == n - n.bit_count() - 2
        v, modulus = 3**exponent, 1 << e
        secondary = v % modulus
        assert modulus * modulus > v
        assert secondary * secondary > v
        if k == 1:
            assert (n, e, v, modulus, secondary) == (11, 6, 81, 64, 17)
        else:
            assert 5 * e > 8 * exponent
            assert v < modulus
            assert secondary == v
        if k <= 4:
            h = factorial(n) // 4
            assert reconstructed(1, h // v, v, 1, modulus) == {1}
        results.append(
            {
                "k": k,
                "n": n,
                "a3": exponent,
                "e": e,
                "free_3": True,
                "V_less_than_m": v < modulus,
                "secondary_rejected_by_size": True,
            }
        )
    return results


def small_prime_controls(through: int) -> dict[str, int]:
    """Check actual free blocks at 3,5,7 and every refined subset finitely."""
    constant = 3**12 * 5**6 * 7**4
    assert constant == 19937341265625
    assert constant < 2**45
    h = factorial(255) // 4
    indices = subsets = capacity_checks = 0
    for n in range(256, through + 1):
        h *= n
        e = valuation(n, 2) - 2
        blocks = []
        for p in (3, 5, 7):
            exponent = valuation(n, p)
            block = p**exponent
            direct = pow(-(h // block), (p - 1) // 2, p) == 1
            digits = pow(-digit_unit(n, p) * pow(4, -1, p), (p - 1) // 2, p) == 1
            assert direct == digits
            if exponent % 2 == 0 and direct:
                blocks.append(block)
        v = prod(blocks)
        assert v**24 <= constant**n < 1 << (45 * n)
        assert 16 * n.bit_count() <= n - 64
        assert v < ((1 << (e - 1)) - 1) ** 2
        survivors = []
        for count in range(len(blocks) + 1):
            for chosen in combinations(blocks, count):
                u = prod(chosen)
                subsets += 1
                if u % (1 << e) == 1:
                    survivors.append(u)
        assert survivors == [1]
        # R4.6's height test is a separate necessary condition, not CRT sufficiency.
        assert v < isqrt(h)
        capacity_checks += 1
        indices += 1
    for n in range(256, 100001):
        assert 16 * n.bit_count() <= n - 64
    return {
        "from": 256,
        "through": through,
        "indices": indices,
        "refined_subsets": subsets,
        "exact_capacity_checks": capacity_checks,
        "binary_bound_checked_through": 100000,
        "mass_constant": constant,
    }


def main() -> None:
    """Write a deterministic record of every finite proof control."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=3000)
    parser.add_argument("--family-through", type=int, default=6)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.through < 256 or args.family_through < 1:
        parser.error("require through>=256 and family-through>=1")
    report = {
        "schema_version": 1,
        "crt_exhaustive": crt_controls(),
        "boundaries": boundary_controls(),
        "dyadic": dyadic_controls(),
        "family": family_controls(args.family_through),
        "small_primes": small_prime_controls(args.through),
        "scope": "Finite controls only; uniform conclusions use the written proofs.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
