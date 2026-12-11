#!/usr/bin/env python3
"""Independent exact diagnostics for A10.100; no branch checker imports.

Enumerate each real coordinate, factor (c-1)(c+1), and use integer
square tests. Unit recurrences and floating-point logarithms are not used.
This finite diagnostic does not prove the unbounded assertions.
"""

# --- Imports --- #
import argparse
import json
from collections import defaultdict
from math import gcd, isqrt


# --- Arithmetic checks --- #
################################################################
def audit(limit: int) -> dict[str, object]:
    """Check fiber counts against explicit offset multiplicities."""
    if limit < 2:
        raise ValueError("limit must be at least 2")
    spf = list(range(limit + 2))
    for p in range(2, isqrt(limit + 1) + 1):
        if spf[p] == p:
            for z in range(p * p, limit + 2, p):
                if spf[z] == z:
                    spf[z] = p

    sf = [0] * (limit + 2)
    sf[1] = 1
    for z in range(2, limit + 2):
        p = spf[z]
        sf[z] = sf[z // (p * p)] if z % (p * p) == 0 else p * sf[z // p]

    counts: defaultdict[int, int] = defaultdict(int)
    exponents: defaultdict[int, int] = defaultdict(int)
    first: dict[int, int] = {}
    maximum = 0
    for c in range(2, limit + 1):
        a, b = sf[c - 1], sf[c + 1]
        d = a * b // gcd(a, b) ** 2
        first.setdefault(d, c)
        exponents[d] += 1
        special = isqrt(c - 1) ** 2 == c - 1 or isqrt(c + 1) ** 2 == c + 1
        counts[d] += 1 if special else 2
        k, x = exponents[d], first[d]
        first_special = isqrt(x - 1) ** 2 == x - 1 or isqrt(x + 1) ** 2 == x + 1
        expected = k if d == 2 else k + k // 2 if first_special else 2 * k
        if counts[d] != expected:
            raise AssertionError(("fibre count", c, d, counts[d], expected))
        maximum = max(maximum, counts[d])
        if maximum != max(counts[3], counts[15]):
            raise AssertionError(
                ("universal maximum", c, maximum, counts[3], counts[15])
            )

    prime_rows = 0
    for p in range(3, limit):
        if spf[p] != p:
            continue
        a, b = sf[p], sf[p + 2]
        d = a * b // gcd(a, b) ** 2
        if first[d] != p + 1 or d % 4 != 3:
            raise AssertionError(("prime parameter", p, d, first[d]))
        prime_rows += 1
    if 368640**2 != 135895449600:
        raise AssertionError("weak-exception numerical square")
    return {
        "method": "all real coordinates; SPF kernels; integer-square special test",
        "coordinate_range": [2, limit],
        "nonempty_fibres": len(first),
        "per_fibre_count_formula_checks": limit - 1,
        "universal_maximum_checks": limit - 1,
        "prime_parameter_range": [3, limit - 1],
        "fundamental_prime_checks": prime_rows,
        "maximum_signed_nonspecial_count": maximum,
        "d3_count": counts[3],
        "d15_count": counts[15],
        "weak_exception_numerical_square": 135895449600,
        "result": "PASS",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=100000)
    args = parser.parse_args()
    print(json.dumps(audit(args.limit), indent=2, sort_keys=True))
