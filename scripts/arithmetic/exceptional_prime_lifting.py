"""Compare exceptional-prime lifting with every A10.1 prime obstruction.

For n! + 1 = m^2 and m = w^2 + p + 1 with p | w, put w = p*z and

    A = ((n! / p - 2) / p) - 1.

After the Wilson condition has made A integral, the local equation is
    A = 2*(p+1)*z^2 + p^2*z^4.
Its complete p-adic obstruction is the squareclass of A/2: a nonzero A must
have even p-adic valuation and square unit after division by 2. A zero
residue at finite precision is not a rejection; method A increases precision.

Method A uses forward Wilson tails, ordinary p-free factorial products,
trial factorization, and Euler's criterion. Method B enumerates reflected
Wilson tails, pairs the Wilson block, evaluates the first two coefficients
of product(X+j), and uses a valuation sieve and Jacobi reciprocity. Singular
cases in method B are evaluated by exact factorial division. Both methods
compare every candidate, including its least A10.1 prime witness. The first
obstruction exponent is not compared: both methods derive it from the
valuation by claim A10.26 (valuation plus 3).

Example:
    python3 scripts/arithmetic/exceptional_prime_lifting.py --through 100000 \
        --output docs/data/a10-exceptional-prime-lifting.json

The compact JSON contains complete-table hashes, summaries, and singular
cases. --rows optionally writes the full reproducible table as CSV. These
are necessary-condition candidates, not Brocard solutions.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from collections.abc import Callable, Sequence
from math import factorial, isqrt
from pathlib import Path
from time import perf_counter
from typing import NamedTuple


class Row(NamedTuple):
    """One Wilson candidate and every independently compared local result."""

    n: int
    p: int
    norm_pass: bool
    third_digit_pass: bool
    full_lift_pass: bool
    a_valuation: int
    normalized_unit: int
    least_shift_witness: int | None
    first_obstruction_exponent: int | None


def primes_sieve(limit: int) -> list[int]:
    """List all primes through limit by the sieve of Eratosthenes."""
    if limit < 2:
        return []
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def primes_trial(limit: int) -> list[int]:
    """Independently list primes by trial division by earlier primes."""
    found: list[int] = []
    for candidate in range(2, limit + 1):
        for p in found:
            if p * p > candidate:
                break
            if candidate % p == 0:
                break
        else:
            found.append(candidate)
            continue
        if candidate % p:
            found.append(candidate)
    return found


def jacobi(a: int, n: int) -> int:
    """Evaluate the Jacobi symbol by quadratic reciprocity, without powering."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("The Jacobi denominator must be positive and odd")
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == 3 and n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def euler(a: int, p: int) -> int:
    """Return the quadratic character modulo an odd prime, allowing zero."""
    value = pow(a % p, (p - 1) // 2, p)
    return -1 if value == p - 1 else value


def wilson_forward(
    start: int, through: int, primes: Sequence[int]
) -> list[tuple[int, int]]:
    """Enumerate n=p+k by k! = -2 modulo p, with 2 <= k < p."""
    pairs = []
    for p in primes:
        if p % 8 not in (5, 7) or p + 2 > through:
            continue
        residue = 1
        for k in range(1, min(p - 1, through - p) + 1):
            residue = residue * k % p
            if k >= 2 and p + k >= start and residue == p - 2:
                pairs.append((p + k, p))
    return sorted(pairs)


def wilson_reflected(
    start: int, through: int, primes: Sequence[int]
) -> list[tuple[int, int]]:
    """Enumerate n=2p-1-j independently using 2*j! = (-1)^j modulo p."""
    pairs = []
    for p in primes:
        if p % 8 not in (5, 7) or p + 2 > through:
            continue
        low = max(0, 2 * p - 1 - through)
        high = min(p - 3, 2 * p - 1 - start)
        residue = 1
        for j in range(high + 1):
            if j:
                residue = residue * j % p
            if j >= low and 2 * residue % p == (1 if j % 2 == 0 else p - 1):
                pairs.append((2 * p - 1 - j, p))
    return sorted(pairs)


def norm_by_factorization(value: int, primes: Sequence[int]) -> bool:
    """Test even valuations at the primes congruent to 3 or 5 modulo 8."""
    for q in primes:
        if q * q > value:
            break
        odd = False
        while value % q == 0:
            value //= q
            odd = not odd
        if odd and q % 8 in (3, 5):
            return False
    return value == 1 or value % 8 not in (3, 5)


def norm_obstructions(limit: int, primes: Sequence[int]) -> bytearray:
    """Mark odd inert-prime valuations by an independent exact-valuation sieve."""
    bad = bytearray(limit + 1)
    for q in primes:
        if q % 8 not in (3, 5):
            continue
        power = q
        while power <= limit:
            for cofactor in range(1, limit // power + 1):
                if cofactor % q:
                    bad[power * cofactor] = 1
            power *= q * q
    return bad


def least_shift_witness(
    p: int, primes: Sequence[int], character: Callable[[int, int], int]
) -> int | None:
    """Find the least prime at which both -p and -p-2 are nonsquares."""
    for q in primes:
        if q != 2 and character(-p, q) == character(-p - 2, q) == -1:
            return q
    return None


def pfree_unit(n: int, p: int, precision: int) -> int:
    """Compute n!/p modulo p^precision by multiplying with p omitted."""
    if not p <= n < 2 * p or precision < 1:
        raise ValueError("The product requires p <= n < 2p and positive precision")
    modulus = p**precision
    unit = 1
    for j in range(1, n + 1):
        if j != p:
            unit = unit * j % modulus
    return unit


def local_squareclass(a: int, p: int) -> tuple[bool, int | None, int | None]:
    """Classify an exact A; zero is allowed and has no finite valuation."""
    if p < 3 or p % 2 == 0:
        raise ValueError("The local criterion requires an odd prime")
    if a == 0:
        return True, None, None
    valuation = 0
    while a % p == 0:
        a //= p
        valuation += 1
    normalized_unit = a * pow(2, -1, p) % p
    return (
        valuation % 2 == 0 and euler(normalized_unit, p) == 1,
        valuation,
        normalized_unit,
    )


def adaptive_squareclass(n: int, p: int, unit_mod_p2: int) -> tuple[bool, int, int]:
    """Resolve singular A by increasing factorial precision until a digit is nonzero."""
    if not p + 2 <= n < 2 * p or unit_mod_p2 % p != 2:
        raise ValueError("A Wilson candidate with p+2 <= n < 2p is required")
    precision = 2
    unit = unit_mod_p2
    while True:
        a = ((unit - 2) // p - 1) % (p ** (precision - 1))
        if a:
            allowed, valuation, normalized_unit = local_squareclass(a, p)
            assert valuation is not None
            assert normalized_unit is not None
            return allowed, valuation, normalized_unit
        # A is positive: n! >= n(n-1) > n(n-2) >= p(p+2). Thus this
        # loop terminates, and a zero residue is never treated as a witness.
        precision += 1
        unit = pfree_unit(n, p, precision)


def exact_squareclass(n: int, p: int) -> tuple[bool, int, int]:
    """Resolve a singular factorial candidate using the full exact integer."""
    value = factorial(n)
    assert value % p == 0
    assert (value // p - 2) % p == 0
    a = (value // p - 2) // p - 1
    assert a > 0
    valuation = 0
    while a % p == 0:
        a //= p
        valuation += 1
    normalized_unit = a * ((p + 1) // 2) % p
    return (
        valuation % 2 == 0 and jacobi(normalized_unit, p) == 1,
        valuation,
        normalized_unit,
    )


def rows_a(start: int, through: int) -> list[Row]:
    """Compute every Wilson candidate with forward factorial products."""
    primes = primes_sieve(through + 2)
    groups: dict[int, list[int]] = defaultdict(list)
    for n, p in wilson_forward(start, through, primes):
        groups[p].append(n)
    output = []
    for p, indices in groups.items():
        norm_pass = norm_by_factorization(p + 2, primes)
        witness = least_shift_witness(p, primes, euler)
        modulus = p * p
        unit = pfree_unit(p, p, 2)
        previous = p
        for n in indices:
            for j in range(previous + 1, n + 1):
                unit = unit * j % modulus
            previous = n
            allowed, valuation, normalized_unit = adaptive_squareclass(n, p, unit)
            third_pass = valuation > 0 or allowed
            output.append(
                Row(
                    n,
                    p,
                    norm_pass,
                    third_pass,
                    allowed,
                    valuation,
                    normalized_unit,
                    witness if witness is not None and witness <= n else None,
                    None if allowed else valuation + 3,
                )
            )
    return sorted(output)


def rows_b(start: int, through: int) -> list[Row]:
    """Independently compute reflected candidates and their first two unit digits."""
    primes = primes_trial(through + 2)
    bad = norm_obstructions(through + 2, primes)
    groups: dict[int, list[int]] = defaultdict(list)
    for n, p in wilson_reflected(start, through, primes):
        groups[p].append(n)
    output = []
    for p, indices in groups.items():
        witness = least_shift_witness(p, primes, jacobi)
        modulus = p * p
        wilson = 1
        for j in range(1, (p - 1) // 2 + 1):
            wilson = wilson * (j * (p - j)) % modulus
        # The constant and linear coefficients of product_(j<=k)(X+j)
        # give product(p+j) = constant + p*linear modulo p^2.
        constant = 1
        linear = 0
        previous = 0
        for n in indices:
            k = n - p
            for j in range(previous + 1, k + 1):
                linear = (j * linear + constant) % p
                constant = constant * j % modulus
            previous = k
            unit = wilson * (constant + p * linear) % modulus
            assert unit % p == 2
            a0 = ((unit - 2) // p - 1) % p
            third_pass = jacobi(a0 * ((p + 1) // 2), p) != -1
            if a0:
                valuation = 0
                normalized_unit = a0 * ((p + 1) // 2) % p
                allowed = third_pass
            else:
                allowed, valuation, normalized_unit = exact_squareclass(n, p)
            output.append(
                Row(
                    n,
                    p,
                    not bad[p + 2],
                    third_pass,
                    allowed,
                    valuation,
                    normalized_unit,
                    witness if witness is not None and witness <= n else None,
                    None if allowed else valuation + 3,
                )
            )
    return sorted(output)


def table_bytes(rows: Sequence[Row]) -> bytes:
    """Serialize complete rows canonically, with booleans as 0/1 and null as empty."""
    return "".join(
        ",".join("" if v is None else str(int(v)) for v in row) + "\n" for row in rows
    ).encode("ascii")


def summarize(rows: Sequence[Row], start: int, through: int) -> dict[str, object]:
    """Summarize nested filters and their overlap with all smaller-prime tests."""
    chosen = [row for row in rows if start <= row.n <= through]
    norm = [row for row in chosen if row.norm_pass]
    third = [row for row in norm if row.third_digit_pass]
    full = [row for row in norm if row.full_lift_pass]
    third_rejections = [row for row in norm if not row.third_digit_pass]
    witnesses = Counter(row.least_shift_witness for row in chosen)
    singulars = [row._asdict() for row in chosen if row.a_valuation]
    return {
        "range_inclusive": [start, through],
        "wilson_pairs": len(chosen),
        "wilson_indices": len({row.n for row in chosen}),
        "wilson_and_norm_pairs": len(norm),
        "wilson_and_norm_and_third_digit_pairs": len(third),
        "wilson_and_norm_and_full_lift_pairs": len(full),
        "singular_pairs": singulars,
        "least_A10_1_witness_histogram": {
            str(q): count
            for q, count in sorted(witnesses.items(), key=lambda item: item[0] or 0)
        },
        "maximum_least_A10_1_witness": max(
            (row.least_shift_witness or 0 for row in chosen), default=0
        ),
        "wilson_pairs_without_A10_1_witness": sum(
            row.least_shift_witness is None for row in chosen
        ),
        "third_digit_rejections_after_norm": len(third_rejections),
        "third_digit_rejections_already_obstructed_by_A10_1": sum(
            row.least_shift_witness is not None for row in third_rejections
        ),
        "full_lift_survivors_already_obstructed_by_A10_1": sum(
            row.least_shift_witness is not None for row in full
        ),
        "new_exclusions_beyond_A10_1": sum(
            row.norm_pass and not row.full_lift_pass and row.least_shift_witness is None
            for row in chosen
        ),
        "rejection_modulus_exponents": {
            str(exponent): count
            for exponent, count in sorted(
                Counter(
                    row.first_obstruction_exponent
                    for row in chosen
                    if row.first_obstruction_exponent is not None
                ).items()
            )
        },
        "complete_rows_sha256": hashlib.sha256(table_bytes(chosen)).hexdigest(),
    }


def main() -> None:
    """Run both exact algorithms, require complete agreement, and write the report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=32)
    parser.add_argument("--through", type=int, default=20000)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--rows", type=Path)
    args = parser.parse_args()
    if args.start < 32 or args.through < args.start:
        parser.error("Require 32 <= start <= through")
    begun = perf_counter()
    first = rows_a(args.start, args.through)
    middle = perf_counter()
    print(f"Method A: {len(first)} pairs in {middle - begun:.3f}s", file=sys.stderr)
    second = rows_b(args.start, args.through)
    elapsed = perf_counter() - middle
    print(f"Method B: {len(second)} pairs in {elapsed:.3f}s", file=sys.stderr)
    if first != second:
        raise AssertionError("The independent complete candidate tables disagree")
    summaries = {"full": summarize(first, args.start, args.through)}
    if args.start <= 1001 and args.through >= 20000:
        summaries["historical_1001_20000"] = summarize(first, 1001, 20000)
    if args.through > 20000:
        summaries["extension_after_20000"] = summarize(
            first, max(20001, args.start), args.through
        )
    report = {
        "schema_version": 1,
        "script": "scripts/arithmetic/exceptional_prime_lifting.py",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": (
            "python3 scripts/arithmetic/exceptional_prime_lifting.py "
            f"--start {args.start} --through {args.through}"
        ),
        "row_columns": Row._fields,
        "complete_rows_sha256": hashlib.sha256(table_bytes(first)).hexdigest(),
        "verification": "Two independent algorithms agree on every complete row",
        "scope": (
            "Necessary-condition candidates only. A least shift witness q is "
            "recorded only when q <= n; it has (-p/q)=(-p-2/q)=-1. "
            "A nonzero full-lift survivor admits all further p-adic lifts. "
            "The column first_obstruction_exponent is derived from a_valuation "
            "by claim A10.26 (valuation plus 3); neither algorithm measures it, "
            "so the agreement of the two tables does not test it. "
            "There is no assertion of a global integer solution."
        ),
        "summaries": summaries,
    }
    serialized = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(serialized, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
        print(f"Report: {args.output}", file=sys.stderr)
    if args.rows is not None:
        with args.rows.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(Row._fields)
            writer.writerows(first)
        print(f"Full table: {args.rows}", file=sys.stderr)


if __name__ == "__main__":
    main()
