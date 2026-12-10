"""Reproduce the finite and scalar certificates for claims A10.41--A10.43.

Method A uses Eratosthenes and Euler's criterion. With --compare-independent,
every row is compared against a separate trial-division and square-set program.
The optional CSV contains canonical ASCII p,q lines, without a header. These
are prime witnesses for exceptional offsets, not a factorial search.

The rational scalar certificate checks arithmetic in the written Chebotarev
argument. It does not establish GRH or the analytic theorem being applied.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
import runpy
from collections import Counter
from collections.abc import Sequence
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
WitnessRow = tuple[int, int]


# --- Helpers --- #


################################################################
def primes_up_to(limit: int) -> list[int]:
    """List all primes through an inclusive bound using Eratosthenes."""
    if limit < 2:
        return []
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for divisor in range(2, isqrt(limit) + 1):
        if flags[divisor]:
            start = divisor * divisor
            flags[start : limit + 1 : divisor] = b"\x00" * (
                (limit - start) // divisor + 1
            )
    return [value for value, prime in enumerate(flags) if prime]


# --- Computation --- #


################################################################
def scan(limit: int, witness_limit: int) -> list[WitnessRow]:
    """Find the least odd prime witness for each eligible exceptional prime."""
    if limit < 0:
        raise ValueError("The prime limit must be nonnegative")
    if witness_limit < 3:
        raise ValueError("The witness limit must be at least 3")
    witnesses = [q for q in primes_up_to(witness_limit) if q > 2]
    rows = []
    for p in primes_up_to(limit):
        if p % 8 not in (5, 7):
            continue
        for q in witnesses:
            exponent = (q - 1) // 2
            if pow(-p, exponent, q) == q - 1 and pow(-p - 2, exponent, q) == q - 1:
                rows.append((p, q))
                break
        else:
            raise ValueError(
                f"No simultaneous nonsquare witness for p={p} "
                f"among odd primes q <= {witness_limit}; coverage is incomplete"
            )
    return rows


################################################################
def canonical_rows(rows: Sequence[WitnessRow]) -> bytes:
    """Serialize complete rows as ASCII p,q lines, ascending in p, no header."""
    return "".join(f"{p},{q}\n" for p, q in rows).encode("ascii")


################################################################
def scalar_certificate() -> dict[str, object]:
    """Check the exact polynomial arithmetic used at the analytic cutoff."""
    # Q(t)=P(t)+(t*t+3*t)/64; coefficients are ordered from constant up.
    p = (Fraction(22), Fraction(55, 6), Fraction(5, 6))
    q = (p[0], p[1] + Fraction(3, 64), p[2] + Fraction(1, 64))
    assert q == (Fraction(22), Fraction(1769, 192), Fraction(163, 192))
    derivative_margin = (q[0] / 2 - q[1], q[1] / 2 - 2 * q[2], q[2] / 2)
    assert all(value > 0 for value in derivative_margin)
    endpoint = Fraction(56, 5)
    value = sum(coefficient * endpoint**i for i, coefficient in enumerate(q))
    assert value == Fraction(46337, 200) < 256
    assert 256**2 == 65_536
    return {
        "cutoff": 65_536,
        "log_cutoff_upper_bound": str(endpoint),
        "Q_coefficients_constant_first": [str(value) for value in q],
        "half_Q_minus_derivative_coefficients": [
            str(value) for value in derivative_margin
        ],
        "Q_at_log_upper_bound": str(value),
        "sqrt_cutoff": 256,
        "endpoint_margin": str(Fraction(256) - value),
        "scope": (
            "exact rational arithmetic only; logarithmic bounds are proved in prose"
        ),
    }


################################################################
def small_windows() -> list[list[int]]:
    """Directly check all close lower-square representations with n below 32."""
    solutions = []
    for n in range(32):
        value = factorial(n) + 1
        m = isqrt(value)
        if m * m != value:
            continue
        for w in range(isqrt(m) + 1):
            s = m - w * w
            if 2 <= s < n:
                solutions.append([n, m, w, s])
    return solutions


# --- Entry point --- #


################################################################
def main(argv: Sequence[str] | None = None) -> None:
    """Run exact certificates and optionally compare the independent program."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=65_535)
    parser.add_argument("--witness-limit", type=int, default=1000)
    parser.add_argument("--compare-independent", action="store_true")
    parser.add_argument("--rows", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        rows = scan(args.limit, args.witness_limit)
    except ValueError as exc:
        parser.error(str(exc))
    raw = canonical_rows(rows)
    histogram = Counter(q for _, q in rows)
    report: dict[str, object] = {
        "claims": ["A10.41", "A10.42", "A10.43"],
        "method_a": "Eratosthenes primality and Euler quadratic characters",
        "prime_limit_inclusive": args.limit,
        "witness_limit_inclusive": args.witness_limit,
        "prime_residues_mod_8": [5, 7],
        "prime_count": len(rows),
        "largest_least_witness": max(histogram, default=None),
        "exceptions_q_ge_p": [[p, q] for p, q in rows if q >= p],
        "least_witness_histogram": dict(sorted(histogram.items())),
        "canonical_rows_format": "ASCII p,q\\n; ascending p; no header",
        "canonical_rows_sha256": hashlib.sha256(raw).hexdigest(),
        "method_a_source_sha256": hashlib.sha256(
            Path(__file__).read_bytes()
        ).hexdigest(),
        "scalar_certificate": scalar_certificate(),
        "direct_integer_windows_n_below_32": small_windows(),
        "scope": "finite prime-only scan; analytic and GRH claims are separate",
    }
    if args.compare_independent:
        independent_path = Path(__file__).with_name("chebotarev_window_independent.py")
        independent = runpy.run_path(str(independent_path))
        other_rows = independent["scan"](args.limit, args.witness_limit)
        if rows != other_rows:
            raise ValueError("Independent witness lists disagree")
        if raw != independent["canonical_rows"](other_rows):
            raise ValueError("Independent canonical serializations disagree")
        report["method_b"] = "trial-division primality and explicit square-residue sets"
        report["method_b_source_sha256"] = hashlib.sha256(
            independent_path.read_bytes()
        ).hexdigest()
        report["independent_rows_agree"] = True
    if args.rows is not None:
        args.rows.parent.mkdir(parents=True, exist_ok=True)
        args.rows.write_bytes(raw)
    serialized = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    print(serialized, end="")


if __name__ == "__main__":
    main()
