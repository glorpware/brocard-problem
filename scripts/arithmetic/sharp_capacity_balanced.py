#!/usr/bin/env python3
"""Exact whole-block constructions near the optimal exponent thresholds.

All decisions use integer products and squares. Output records are reproducible
certificates, not a search for Brocard solutions. See H5-sharp-capacity-proof.md.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# --- Helpers --- #


################################################################
def require(test: object, message: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not test:
        raise ArithmeticError(message)


################################################################
def primes_through(n: int) -> list[int]:
    """Sieve all primes through the inclusive bound."""
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


################################################################
def valuation_factorial(n: int, p: int) -> int:
    """Compute the exponent of p in n!."""
    value = 0
    while n:
        n //= p
        value += n
    return value


################################################################
def integer_digest(n: int) -> str:
    """Hash the minimal big-endian byte encoding of n."""
    return hashlib.sha256(n.to_bytes((n.bit_length() + 7) // 8, "big")).hexdigest()


################################################################
def construction(n: int, parity: int) -> dict[str, object]:
    """Search for adjacent exchanges straddling the capacity threshold."""
    primes = primes_through(n)
    exponents = {p: valuation_factorial(n, p) for p in primes}
    exponents[2] -= 2
    N = factorial(n) // 4
    L = (n - 1).bit_length()
    target_square = N * n ** (20 * L)
    groups: dict[int, int] = {}
    for p in primes:
        if p != 2:
            e = exponents[p]
            groups[e] = groups.get(e, 1) * p**e
    B = 2 ** exponents[2] if parity else 1
    previous_B = B
    k = None
    for e in sorted(groups):
        previous_B = B
        B *= groups[e]
        if target_square <= B * B:
            k = e
            break
    if k is None:
        return {"n": n, "parity": parity, "outcome": "no reserved capacity"}
    require(previous_B**2 < target_square <= B**2, "first capacity crossing")
    terminals = [p for p in primes if p > n // 2]
    require(k > 1, "construction requires a nonterminal highest layer")
    Q_max = 1
    r = 0
    while r < len(terminals) and N * Q_max**2 < B**2:
        Q_max *= terminals[-1 - r]
        r += 1
    if N * Q_max**2 < B**2:
        return {
            "n": n,
            "parity": parity,
            "k": k,
            "outcome": "insufficient terminal mass",
        }
    indices = list(range(r))
    Q = prod(terminals[:r])
    if N * Q**2 >= B**2:
        return {
            "n": n,
            "parity": parity,
            "k": k,
            "outcome": "fixed-cardinality ranges do not overlap",
        }
    crossing = None
    phases = 0
    for j in range(r - 1, -1, -1):
        phases += 1
        old_index = indices[j]
        maximum = len(terminals) - r + j
        base = Q // terminals[old_index]
        Q_end = base * terminals[maximum]
        if N * Q_end**2 < B**2:
            indices[j] = maximum
            Q = Q_end
            continue
        lo, hi = old_index, maximum
        while hi - lo > 1:
            middle = (lo + hi) // 2
            if N * (base * terminals[middle]) ** 2 < B**2:
                lo = middle
            else:
                hi = middle
        require(hi == lo + 1, "adjacent terminal crossing")
        indices[j] = lo
        lower = [terminals[i] for i in indices]
        indices[j] = hi
        upper = [terminals[i] for i in indices]
        crossing = (lower, upper, terminals[lo], terminals[hi])
        break
    if crossing is None:
        raise ArithmeticError("missing product crossing")
    lower, upper, p_left, p_right = crossing
    Q_lower, Q_upper = prod(lower), prod(upper)
    require(
        N * Q_lower**2 < B**2 < N * Q_upper**2, "strict sqrt straddling; N is nonsquare"
    )
    samples = []
    for orientation, removed in [("above", lower), ("below", upper)]:
        Q = prod(removed)
        u, remainder = divmod(B, Q)
        require(remainder == 0, "removed primes divide capacity")
        v, remainder = divmod(N, u)
        require(remainder == 0 and u * v == N, "factor product")
        require(gcd(u, v) == 1, "unitary split")
        require(int(u % 2 == 0) == parity, "selected parity")
        allocated = [
            p for p in primes if p != 2 and exponents[p] <= k and p not in set(removed)
        ]
        require(max(exponents[p] for p in allocated) == k, "retained highest layer")
        if orientation == "above":
            require(
                u * u > N and u * u * p_left * p_left < N * p_right * p_right,
                "upper ratio enclosure",
            )
        else:
            require(
                u * u < N and N * p_left * p_left < u * u * p_right * p_right,
                "lower ratio enclosure",
            )
        samples.append(
            {
                "orientation": orientation,
                "removed_terminal_primes": removed,
                "u_bits": u.bit_length(),
                "v_bits": v.bit_length(),
                "u_sha256_big_endian": integer_digest(u),
                "v_sha256_big_endian": integer_digest(v),
                "gap_bits": abs(u - v).bit_length(),
                "consecutive": abs(u - v) == 1,
            }
        )
    require(
        not all(s["consecutive"] for s in samples),
        "distinct same-parity pairs cannot both be consecutive",
    )
    return {
        "n": n,
        "parity": parity,
        "outcome": "certified",
        "k": k,
        "ceil_log2_n": L,
        "terminal_count": len(terminals),
        "removed_count": r,
        "exchange_phases": phases,
        "adjacent_prime_ratio": [p_right, p_left],
        "capacity_sha256_big_endian": integer_digest(B),
        "samples": samples,
    }


################################################################
def layer_profiles(limit: int) -> dict[str, int | str]:
    """Compare factorial layers with their prime product formulas."""
    primes = primes_through(limit)
    digest = hashlib.sha256()
    count = 0
    for n in range(4, limit + 1):
        es = {p: valuation_factorial(n, p) for p in primes if p <= n}
        for k in range(1, isqrt(n)):
            direct = prod(p**e for p, e in es.items() if p != 2 and e <= k)
            factors = [
                p
                for j in range(1, k + 1)
                for p in es
                if p > n // (k + 1) and p <= n // j
            ]
            tail = prod(factors)
            require(direct == tail, f"layer identity at {(n, k)}")
            digest.update(f"{n},{k},{direct}\n".encode())
            count += 1
    return {"n_max": limit, "profiles": count, "sha256": digest.hexdigest()}


# --- Entry point --- #


################################################################
def main() -> None:
    """Build whole-block splits and report their layer checks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--indices", type=int, nargs="+", default=[10000, 20000, 100000]
    )
    parser.add_argument("--layer-limit", type=int, default=1000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    require(all(n >= 4 for n in args.indices), "index domain")
    report = {
        "schema": "sharp-capacity-balanced-v1",
        "layer_profiles": layer_profiles(args.layer_limit),
        "constructions": [
            construction(n, parity) for n in args.indices for parity in (0, 1)
        ],
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
