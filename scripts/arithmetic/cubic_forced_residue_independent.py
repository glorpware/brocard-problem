"""Independent exact checks of A8 forced cubic residues.

Factorial regressions use direct factorization of N and full-derivative Newton
precision doubling. No existing lifting or prime-testing module is imported.
The constant-distance families and unique-candidate false positives are
NONFACTORIAL examples; they make no claim about large factorial indices.

The final example has M = N - 756 and passes the necessary size test despite
having only one possible signed representative. One additional lift makes
M > N and rejects, illustrating the exact-decision hypothesis in A8.57.
"""

from __future__ import annotations

import argparse
import json
from math import factorial, isqrt, prod
from pathlib import Path
from typing import Any

SURVIVORS = (15, 26, 40, 41, 160, 282, 283, 346, 347)
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[2]
    / "docs/data/A8-forced-residue-independent.json"
)


def polynomial(t: int) -> int:
    """Evaluate the same signed equation for both cubic orientations."""
    return t**6 - t**3


def trial_factor(value: int) -> list[tuple[int, int]]:
    """Factor a positive integer by exact trial division."""
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    blocks = []
    p = 2
    while p * p <= value:
        exponent = 0
        while value % p == 0:
            value //= p
            exponent += 1
        if exponent:
            blocks.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if value > 1:
        blocks.append((value, 1))
    return blocks


def full_forced_divisor(blocks: list[tuple[int, int]]) -> int:
    """Construct the full forced divisor from complete prime-power blocks."""
    return prod(p**e for p, e in blocks if p % 3 == 2 and e % 3)


def newton_root(value: int, divisor: int, depth: int) -> int:
    """Lift by doubling precision, using the full derivative modulo each target."""
    if divisor <= 1 or divisor % 3 == 0 or value % divisor or depth < 1:
        raise ValueError("require D > 1, gcd(D,3) = 1, D dividing N and k >= 1")
    root, exponent = 1, 1
    while exponent < depth:
        next_exponent = min(2 * exponent, depth)
        modulus = divisor**next_exponent
        derivative = 6 * root**5 - 3 * root**2
        root = (
            root - (polynomial(root) - value) * pow(derivative, -1, modulus)
        ) % modulus
        exponent = next_exponent
    assert (polynomial(root) - value) % (divisor**depth) == 0
    assert root % divisor == 1
    return root


def prime_trial(p: int) -> bool:
    """Decide primality by trial division, with no probabilistic test."""
    return p > 1 and all(p % divisor for divisor in range(2, isqrt(p) + 1))


def evidence() -> dict[str, Any]:
    """Return deterministic mathematical data for independent comparison."""
    out: dict[str, Any] = {"survivors": []}
    for n in SURVIVORS:
        value = factorial(n) // 4
        divisor = full_forced_divisor(trial_factor(value))
        roots = []
        for depth in (1, 2, 3):
            root = newton_root(value, divisor, depth)
            modulus = divisor**depth
            distance = min(root, modulus - root)
            roots.append(
                {
                    "depth": depth,
                    "root": str(root),
                    "modulus": str(modulus),
                    "distance": str(distance),
                    "rejects": 7 * distance**6 > 8 * value,
                }
            )
        first = next(row["depth"] for row in roots if row["rejects"])
        assert first == (3 if n == 15 else 2)
        out["survivors"].append(
            {
                "n": n,
                "N": str(value),
                "D": str(divisor),
                "first_reject": first,
                "roots": roots,
            }
        )

    family_cases = []
    for sign in (1, -1):
        for depth in range(3 if sign == 1 else 2, 10):
            exponent = 3 + 2 ** (depth - 2 if sign == 1 else 2 * depth - 2)
            coefficient = 26 if sign == 1 else 28
            value = coefficient * 3**exponent
            divisor = 2 if sign == 1 else 4
            modulus = divisor**depth
            # The known complete factorization is 2*13*3^a or 2^2*7*3^a.
            # Every full exponent is nonzero modulo three, so a unitary cube
            # with absolute cube root at least two cannot divide this value.
            blocks = [(2, 1 if sign == 1 else 2), (3, exponent)]
            blocks.append((13 if sign == 1 else 7, 1))
            assert prod(p**e for p, e in blocks) == value
            assert full_forced_divisor(blocks) == divisor
            assert all(e % 3 for _, e in blocks)
            assert newton_root(value, divisor, depth) == (sign * 3) % modulus
            assert 7 * 3**6 <= 8 * value
            family_cases.append(
                {
                    "sign": sign,
                    "depth": depth,
                    "exponent_of_3": exponent,
                    "D": divisor,
                    "distance": 3,
                }
            )
    assert len(family_cases) == 15
    out["constant_distance_families"] = family_cases

    false_positives = []
    for sign in (1, -1):
        for depth in range(3 if sign == 1 else 2, 32 if sign == 1 else 16):
            divisor = 2 if sign == 1 else 4
            modulus = divisor**depth
            value = (702 if sign == 1 else 756) + modulus
            p = value // divisor
            if p % 3 != 1 or not prime_trial(p):
                continue
            blocks = trial_factor(value)
            assert full_forced_divisor(blocks) == divisor
            assert all(e % 3 for _, e in blocks)
            root = newton_root(value, divisor, depth)
            distance = min(root, modulus - root)
            assert distance == 3
            assert 7 * distance**6 <= 8 * value
            assert 7 * modulus**6 > 512 * value  # M > 2*(8N/7)^(1/6)
            assert polynomial(sign * distance) != value
            false_positives.append(
                {
                    "sign": sign,
                    "depth": depth,
                    "N": value,
                    "D": divisor,
                    "M": modulus,
                    "split_prime": p,
                    "root": root,
                    "distance": distance,
                }
            )
    assert len(false_positives) == 7
    out["unique_candidate_false_positives"] = false_positives

    # At depth twelve M=N-756, and the sole signed candidate is -3.
    # At depth thirteen M>N, making the size criterion an exact decision.
    value, divisor, depth = 16777972, 4, 13
    assert divisor ** (depth - 1) == value - polynomial(-3)
    modulus = divisor**depth
    root = newton_root(value, divisor, depth)
    distance = min(root, modulus - root)
    assert modulus > value
    assert (modulus, root, distance) == (67108864, 50331645, 16777219)
    assert 7 * distance**6 > 8 * value
    out["near_threshold_transition"] = {
        "N": value,
        "D": divisor,
        "depth": depth,
        "M": modulus,
        "root": root,
        "distance": distance,
        "rejects": True,
    }
    return out


def main() -> None:
    """Write independent evidence and optionally compare the primary payload."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--compare", type=Path, metavar="PRIMARY_JSON")
    args = parser.parse_args()
    result = evidence()
    if args.compare:
        expected = json.loads(args.compare.read_text())
        assert result == expected, "independent mathematical payload differs"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "27 factorial roots; 15 nonfactorial family checks; "
        "7 nonfactorial unique-candidate false positives; "
        "1 exact-decision transition checked"
    )
    if args.compare:
        print("Independent mathematical payload agrees with comparison file")


if __name__ == "__main__":
    main()
