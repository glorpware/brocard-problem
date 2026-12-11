#!/usr/bin/env python3
"""Purely external accepting-only inconsistency certificates.
Uses the companion script's sieve/Legendre/valuation routines. The decision
path never expands n! or tests its integer square root. Finite diagnostics.
"""

# --- Imports --- #
import json
from collections import Counter
from math import factorial, isqrt, prod

from check_terminal_external import PS, bit, blocks, leg, root_pair

# --- Helpers --- #


################################################################
def modular_factorial(n: int, q: int) -> int:
    """Compute n! modulo q without expanding the factorial."""
    f = 1
    for k in range(2, n + 1):
        f = f * k % q
    return f


################################################################
def certificate(n: int) -> tuple[list[int] | None, int, int, int]:
    """Find and verify a contradictory subset of accepting primes, if any."""
    odd_exponent_primes = [p for p, e in blocks(n).items() if e % 2]
    D = prod(odd_exponent_primes)
    basis = {}
    accepted: list[tuple[int, int, int]] = []
    for q in PS:
        if q <= n or leg(-D, q) != 1:
            continue
        f = modular_factorial(n, q)
        if leg(f + 1, q) == -1:
            continue
        roots = root_pair(f, q)
        assert roots
        rhs_set = {bit((r + 1) * pow(2, -1, q), q) for r in roots}
        assert len(rhs_set) == 1
        rhs = rhs_set.pop()
        row = sum(bit(p, q) << j for j, p in enumerate(odd_exponent_primes))
        dependency = 1 << len(accepted)
        accepted.append((q, row, rhs))
        while row:
            j = row.bit_length() - 1
            if j not in basis:
                basis[j] = (row, rhs, dependency)
                break
            a, b, c = basis[j]
            row, rhs, dependency = row ^ a, rhs ^ b, dependency ^ c
        if row or not rhs:
            continue
        cert = [p for i, (p, _, _) in enumerate(accepted) if dependency >> i & 1]
        assert 1 <= len(cert) <= len(odd_exponent_primes) + 1
        # Independent direct verification from the prime list, not the basis.
        for p in odd_exponent_primes:
            assert prod(leg(p, q) for q in cert) == 1
        bits = []
        for q in cert:
            assert q > n
            assert leg(-D, q) == 1
            roots = root_pair(modular_factorial(n, q), q)
            assert roots
            signs = {leg((r + 1) * pow(2, -1, q), q) for r in roots}
            assert len(signs) == 1
            assert 0 not in signs
            bits.append(signs.pop())
        assert prod(bits) == -1
        return cert, q, len(accepted), len(odd_exponent_primes)
    assert len(basis) == len(odd_exponent_primes)
    return None, PS[-1], len(accepted), len(odd_exponent_primes)


# --- Entry point --- #
if __name__ == "__main__":
    counts: Counter[str] = Counter()
    sizes: Counter[int] = Counter()
    examples = []
    max_rejecting_prime = 0
    accepted_at_rejection = 0
    for n in range(4, 301):
        cert, q, tested, r = certificate(n)
        # Independent truth check, performed only after the modular method.
        F = factorial(n)
        truth = isqrt(F + 1) ** 2 == F + 1
        assert (cert is None) == truth
        if cert is None:
            counts["consistent_through_20000"] += 1
        else:
            counts["inconsistent"] += 1
            sizes[len(cert)] += 1
            accepted_at_rejection += tested
            max_rejecting_prime = max(max_rejecting_prime, q)
            if n in (6, 8, 10, 12, 100, 300):
                examples.append(
                    {
                        "n": n,
                        "columns": r,
                        "certificate_primes": cert,
                        "last_prime": q,
                        "accepted_rows": tested,
                    }
                )
    print(
        json.dumps(
            {
                "counts": dict(counts),
                "certificate_size_histogram": dict(sorted(sizes.items())),
                "max_rejecting_prime": max_rejecting_prime,
                "accepted_rows_at_all_rejections": accepted_at_rejection,
                "examples": examples,
                "scope": "Exact author diagnostics, 4<=n<=300; no search extension.",
            },
            indent=2,
            sort_keys=True,
        )
    )
