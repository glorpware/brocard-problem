"""Compare ramified companion units and five auxiliary-prime constraints.

This continues the A10 exceptional-prime experiment without increasing its
factorial range. The existing independent implementations supply Wilson rows.
Two further implementations compare every new field: trial factorization and
Euler characters versus a smallest-factor sieve and explicit square sets.

For q | p+2 with q = 3 or 5 mod 8 and r=v_q(p+2), the new companion test is
    r even and -(p+2)/q^r a square mod q.
The script checks v_q(n!) > r on every input where this test is applied.
The auxiliary integers are (2r+1)*p-2*r^2 for r=1,2,3,4,5. Their mathematical
necessity is a separate written theorem; their primality is computed here.

Default reproduction recomputes both complete factorial tables. To reuse the
previously reproduced 32..100000 CSV, --verified-rows accepts it only when its
canonical full-row hash matches the committed original report exactly.
The separate prime-only witness scan is not a scan of factorial candidates.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import runpy
import sys
from array import array
from collections.abc import Sequence
from math import factorial, isqrt
from pathlib import Path
from typing import Any, NamedTuple


class BaseRow(NamedTuple):
    """The unchanged columns of the original independently reproduced table."""

    n: int
    p: int
    norm_pass: bool
    third_digit_pass: bool
    full_lift_pass: bool
    a_valuation: int
    normalized_unit: int
    least_shift_witness: int | None
    first_obstruction_exponent: int | None


class CouplingRow(NamedTuple):
    """New conditions and their exact companion-prime obstructions."""

    n: int
    p: int
    old_companion_pass: bool
    companion_pass: bool
    exceptional_pass: bool
    companion_obstructions: tuple[tuple[int, int, int], ...]
    auxiliary_values: tuple[int, ...]
    auxiliary_prime: tuple[bool, ...]
    least_shift_witness: int | None


def baseline() -> dict[str, Any]:
    """Load the unchanged original experiment without executing its CLI."""
    return runpy.run_path(str(Path(__file__).with_name("exceptional_prime_lifting.py")))


def canonical_base(rows: Sequence[BaseRow]) -> bytes:
    """Use exactly the original table's documented integer/null serialization."""
    return "".join(
        ",".join("" if v is None else str(int(v)) for v in row) + "\n" for row in rows
    ).encode("ascii")


def read_verified_rows(path: Path) -> list[BaseRow]:
    """Read the prior CSV, rejecting anything not equal to its committed hash."""
    rows = []
    boolean = {"True": True, "False": False}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != list(BaseRow._fields):
            raise ValueError("CSV columns differ from the original table")
        for row in reader:
            rows.append(
                BaseRow(
                    int(row["n"]),
                    int(row["p"]),
                    boolean[row["norm_pass"]],
                    boolean[row["third_digit_pass"]],
                    boolean[row["full_lift_pass"]],
                    int(row["a_valuation"]),
                    int(row["normalized_unit"]),
                    int(row["least_shift_witness"])
                    if row["least_shift_witness"]
                    else None,
                    int(row["first_obstruction_exponent"])
                    if row["first_obstruction_exponent"]
                    else None,
                )
            )
    report_path = (
        Path(__file__).resolve().parents[2]
        / "docs/data/a10-exceptional-prime-lifting.json"
    )
    expected = json.loads(report_path.read_text())["complete_rows_sha256"]
    if hashlib.sha256(canonical_base(rows)).hexdigest() != expected:
        raise ValueError("CSV is not the previously reproduced complete table")
    return rows


def valuation_factorial(n: int, q: int) -> int:
    """Evaluate Legendre's exact factorial valuation by successive quotients."""
    total = 0
    while n:
        n //= q
        total += n
    return total


def factor_trial(value: int, primes: Sequence[int]) -> list[tuple[int, int]]:
    """Factor an integer by trial division with a sufficient prime catalogue."""
    factors = []
    for q in primes:
        if q * q > value:
            break
        exponent = 0
        while value % q == 0:
            value //= q
            exponent += 1
        if exponent:
            factors.append((q, exponent))
    if value > 1:
        factors.append((value, 1))
    return factors


def smallest_factors(limit: int) -> array[int]:
    """Independently sieve the smallest factor of every integer through limit."""
    factors = array("I", range(limit + 1))
    for q in range(2, isqrt(limit) + 1):
        if factors[q] == q:
            for value in range(q * q, limit + 1, q):
                if factors[value] == value:
                    factors[value] = q
    return factors


def factor_from_sieve(value: int, factors: array[int]) -> list[tuple[int, int]]:
    """Recover a factorization from the independent smallest-factor table."""
    output = []
    while value > 1:
        q = factors[value]
        exponent = 0
        while value % q == 0:
            value //= q
            exponent += 1
        output.append((q, exponent))
    return output


def rows_a(rows: Sequence[BaseRow]) -> list[CouplingRow]:
    """Use trial factors, Euler's criterion, and trial primality."""
    old = baseline()
    largest = max((row.p for row in rows), default=3)
    primes = old["primes_sieve"](isqrt(11 * largest) + 1)
    output = []
    for row in rows:
        obstructions = []
        for q, exponent in factor_trial(row.p + 2, primes):
            if q % 8 not in (3, 5):
                continue
            if valuation_factorial(row.n, q) <= exponent:
                raise ValueError("The companion theorem's valuation hypothesis fails")
            unit = -((row.p + 2) // q**exponent) % q
            if exponent % 2 or pow(unit, (q - 1) // 2, q) != 1:
                obstructions.append((q, exponent, unit))
        values = tuple((2 * r + 1) * row.p - 2 * r * r for r in range(1, 6))
        flags = tuple(factor_trial(value, primes) == [(value, 1)] for value in values)
        output.append(
            CouplingRow(
                row.n,
                row.p,
                row.norm_pass,
                not obstructions,
                row.full_lift_pass,
                tuple(obstructions),
                values,
                flags,
                row.least_shift_witness,
            )
        )
    return output


def rows_b(rows: Sequence[BaseRow]) -> list[CouplingRow]:
    """Use a smallest-factor sieve, explicit square sets, and sieved primality."""
    largest = max((row.p for row in rows), default=3)
    factors = smallest_factors(11 * largest)
    squares: dict[int, set[int]] = {}
    output = []
    for row in rows:
        obstructions = []
        for q, exponent in factor_from_sieve(row.p + 2, factors):
            if q % 8 not in (3, 5):
                continue
            # A different summation of Legendre's formula checks the hypothesis.
            power, factorial_exponent = q, 0
            while power <= row.n:
                factorial_exponent += row.n // power
                power *= q
            if factorial_exponent <= exponent:
                raise ValueError("The companion theorem's valuation hypothesis fails")
            unit = -(row.p + 2) // q**exponent % q
            if exponent % 2:
                obstructions.append((q, exponent, unit))
            else:
                if q not in squares:
                    squares[q] = {z * z % q for z in range(q)}
                if unit not in squares[q]:
                    obstructions.append((q, exponent, unit))
        values = tuple((2 * r + 1) * row.p - 2 * r * r for r in range(1, 6))
        output.append(
            CouplingRow(
                row.n,
                row.p,
                row.norm_pass,
                not obstructions,
                row.full_lift_pass,
                tuple(obstructions),
                values,
                tuple(factors[value] == value for value in values),
                row.least_shift_witness,
            )
        )
    return output


def summarize(
    rows: Sequence[CouplingRow], start: int, through: int
) -> dict[str, object]:
    """Count the successive conditions without claiming any new A10.1 coverage."""
    chosen = [row for row in rows if start <= row.n <= through]
    old_norm = [row for row in chosen if row.old_companion_pass]
    companion = [row for row in old_norm if row.companion_pass]
    exceptional = [row for row in companion if row.exceptional_pass]
    current = exceptional
    chain_counts = []
    for index in range(5):
        current = [row for row in current if row.auxiliary_prime[index]]
        chain_counts.append(len(current))
    return {
        "range_inclusive": [start, through],
        "wilson_pairs": len(chosen),
        "old_companion_pairs": len(old_norm),
        "complete_companion_pairs": len(companion),
        "complete_companion_and_exceptional_pairs": len(exceptional),
        "successive_auxiliary_prime_pairs": chain_counts,
        "final_pairs": [[row.n, row.p] for row in current],
        "companion_unit_rejections_after_old_norm": len(old_norm) - len(companion),
        "companion_unit_rejections_after_old_norm_and_exceptional": sum(
            row.exceptional_pass and not row.companion_pass for row in old_norm
        ),
        "pairs_without_existing_A10_1_witness": sum(
            row.least_shift_witness is None for row in chosen
        ),
        "new_exclusions_beyond_A10_1": sum(
            row.least_shift_witness is None
            and (not row.companion_pass or not all(row.auxiliary_prime))
            for row in chosen
        ),
    }


def prime_witness_scan(limit: int, witness_limit: int) -> dict[str, object]:
    """Compare two scans of primes only; these primes need not have Wilson rows."""
    old = baseline()
    primes_a = old["primes_sieve"](limit)
    primes_b = old["primes_trial"](limit)
    if primes_a != primes_b:
        raise AssertionError("Independent prime catalogues disagree")
    witnesses_a = old["primes_sieve"](witness_limit)
    witnesses_b = old["primes_trial"](witness_limit)
    squares = {q: {z * z % q for z in range(q)} for q in witnesses_b}
    first = []
    second = []
    for p in primes_a:
        if p % 8 in (5, 7):
            q = old["least_shift_witness"](p, witnesses_a, old["euler"])
            if q is None:
                raise ValueError(
                    "Increase --witness-through; an unresolved prime remains"
                )
            first.append((p, q))
    for p in primes_b:
        if p % 8 in (5, 7):
            q = next(
                (
                    q
                    for q in witnesses_b
                    if -p % q not in squares[q] and (-p - 2) % q not in squares[q]
                ),
                None,
            )
            if q is None:
                raise ValueError("The square-set scan has an unresolved prime")
            second.append((p, q))
    if first != second:
        raise AssertionError("Independent complete prime-witness tables disagree")
    records, previous = [], 0
    for p, q in first:
        if q > previous:
            records.append([p, q])
            previous = q
    encoded = "".join(f"{p},{q}\n" for p, q in first).encode("ascii")
    return {
        "prime_range_inclusive": [2, limit],
        "witness_search_through": witness_limit,
        "prime_count": len(first),
        "record_least_witnesses": records,
        "least_witness_greater_than_p": [[p, q] for p, q in first if q > p],
        "least_witness_greater_than_107": [[p, q] for p, q in first if q > 107],
        "complete_rows_sha256": hashlib.sha256(encoded).hexdigest(),
        "scope": "Prime-only enumeration; no factorial Wilson condition is imposed.",
    }


def square_companion_certificates(t_limit: int, w_limit: int) -> dict[str, object]:
    """Check explicit lower-shift witnesses and the complementary 3-adic identity."""
    old = baseline()
    primes = old["primes_sieve"](isqrt(2 * t_limit + 3) + 1)
    sieve = smallest_factors(2 * t_limit + 3)
    certificates = []
    valuation_cases = 0
    for t in range(2, t_limit + 1):
        if t % 3:
            value = 2 * t - 3 if t % 2 else 2 * t + 3
            qa = min(q for q, _ in factor_trial(value, primes) if q % 4 == 3)
            qb = min(q for q, _ in factor_from_sieve(value, sieve) if q % 4 == 3)
            if qa != qb:
                raise AssertionError("Independent square-companion witnesses disagree")
            if not (
                qa <= value
                and t % qa
                and pow((2 - t * t) % qa, (qa - 1) // 2, qa) == qa - 1
                and pow((-t * t) % qa, (qa - 1) // 2, qa) == qa - 1
                and (4 * (2 - t * t) + 1) % qa == 0
            ):
                raise AssertionError("Invalid explicit lower-shift witness")
            certificates.append((t, value, qa))
        elif t <= 300:
            t_unit, t_exponent = t, 0
            while t_unit % 3 == 0:
                t_unit //= 3
                t_exponent += 1
            for w in range(w_limit + 1):
                w_unit, w_exponent = w, 0
                if w == 0:
                    minimum = t_exponent
                else:
                    while w_unit % 3 == 0:
                        w_unit //= 3
                        w_exponent += 1
                    minimum = min(t_exponent, w_exponent)
                product = (w * w + t * t) * (w * w + t * t - 2)
                observed = 0
                while product % 3 == 0:
                    product //= 3
                    observed += 1
                if observed != 2 * minimum:
                    raise AssertionError("The sum-of-squares valuation identity failed")
                valuation_cases += 1
    encoded = "".join(f"{t},{value},{q}\n" for t, value, q in certificates).encode()
    return {
        "t_range_inclusive": [2, t_limit],
        "certificate_count_for_3_not_dividing_t": len(certificates),
        "complete_certificate_rows_sha256": hashlib.sha256(encoded).hexdigest(),
        "valuation_t_range_inclusive": [3, min(t_limit, 300)],
        "valuation_w_range_inclusive": [0, w_limit],
        "valuation_cases_with_3_dividing_t": valuation_cases,
        "scope": (
            "Finite checks of the general written theorem for lower shifts t^2-1. "
            "They do not replace its proof or assert a factorial solution."
        ),
    }


def targeted_cutoff_counterexample() -> dict[str, object]:
    """Verify one actual Wilson pair that passes every shift prime through 107."""
    old = baseline()
    n, p, bound, witness = 119191, 115781, 107, 149
    primes = old["primes_trial"](isqrt(p + 2) + 1)
    if factor_trial(p, primes) != [(p, 1)]:
        raise AssertionError("The exceptional prime certificate failed")
    companion_factors = factor_trial(p + 2, primes)
    if companion_factors != [(p + 2, 1)] or (p + 2) % 8 != 7:
        raise AssertionError("The companion-prime certificate failed")
    # The companion criterion of A10.33 tests only prime divisors of p + 2 that
    # are 3 or 5 modulo 8. Here p + 2 is itself a prime that is 7 modulo 8, so
    # this list is empty and the criterion passes with nothing to test.
    inert_companion_primes = [q for q, _ in companion_factors if q % 8 in (3, 5)]
    if old["wilson_forward"](n, n, [p]) != [(n, p)]:
        raise AssertionError("The forward Wilson test failed")
    if old["wilson_reflected"](n, n, [p]) != [(n, p)]:
        raise AssertionError("The reflected Wilson test failed")
    value = factorial(n)
    displacement, remainder = divmod(value - p * (p + 2), p * p)
    if remainder:
        raise AssertionError("The exact factorial fails the older Wilson digits")
    unit = displacement * ((p + 1) // 2) % p
    if not displacement % p or unit in {z * z % p for z in range(p)}:
        raise AssertionError("The exceptional nonsquare certificate failed")
    modular_unit = old["pfree_unit"](n, p, 2)
    if value // p % (p * p) != modular_unit:
        raise AssertionError("Exact and modular factorial computations disagree")
    primes_q = old["primes_sieve"](witness)
    squares = {q: {z * z % q for z in range(q)} for q in primes_q}
    witnesses = [
        q
        for q in primes_q
        if -p % q not in squares[q] and (-p - 2) % q not in squares[q]
    ]
    if not witnesses or witnesses[0] != witness:
        raise AssertionError("The least shift-witness certificate failed")
    certificates = []
    for q in primes_q:
        if q == 2 or q > bound:
            continue
        w, sign = next(
            (w, sign)
            for w in range(1, q)
            for sign in (1, -1)
            if (w * w + p + 1 - sign) % q == 0
        )
        # The search above takes w from 1..q-1 with w^2 + p + 1 = sign modulo q,
        # so the derivative 4w(w^2 + p + 1) of the quartic is 4*w*sign, a unit
        # modulo the odd prime q. The root is therefore simple by construction;
        # this line evaluates the derivative itself and cannot fail unless the
        # search is changed.
        if 4 * w * (w * w + p + 1) % q == 0:
            raise AssertionError("A small-prime root was not simple")
        certificates.append({"q": q, "w": w, "m_sign": sign})
    return {
        "n": n,
        "p": p,
        "p_plus_2_prime": p + 2,
        "complete_companion_pass": not inert_companion_primes,
        "factorial_mod_p_cubed": value % p**3,
        "p_free_factorial_mod_p_squared": modular_unit,
        "displacement_mod_p": displacement % p,
        "normalized_unit_mod_p": unit,
        "first_exceptional_failure_exponent": 3,
        "least_A10_1_witness": witness,
        "small_prime_test_bound": bound,
        "odd_small_prime_simple_root_certificates": certificates,
        "dyadic_square_target_mod_8": (-p - 2) % 8,
        "factorial_2_adic_valuation": valuation_factorial(n, 2),
        "scope": (
            "One targeted actual Wilson factorial pair outside the original range. "
            "It is not a Brocard solution or an exhaustive extension scan. "
            "The odd old-prime roots are simple; the dyadic square criterion also "
            "passes; the exceptional third digit fails."
        ),
    }


def main() -> None:
    """Require both new tables to agree, then write a deterministic compact report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=32)
    parser.add_argument("--through", type=int, default=100000)
    parser.add_argument("--prime-through", type=int, default=1000000)
    parser.add_argument("--witness-through", type=int, default=1000)
    parser.add_argument("--verified-rows", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not 32 <= args.start <= args.through or args.prime_through < 2:
        parser.error("Require 32 <= start <= through and prime-through >= 2")
    old = baseline()
    if args.verified_rows is not None:
        if (args.start, args.through) != (32, 100000):
            parser.error(
                "--verified-rows is restricted to the committed 32..100000 table"
            )
        base_rows = read_verified_rows(args.verified_rows)
    else:
        first_base = [BaseRow(*row) for row in old["rows_a"](args.start, args.through)]
        print(f"Baseline method A: {len(first_base)} rows", file=sys.stderr)
        second_base = [BaseRow(*row) for row in old["rows_b"](args.start, args.through)]
        if first_base != second_base:
            raise AssertionError("The independent baseline factorial tables disagree")
        base_rows = first_base
    first, second = rows_a(base_rows), rows_b(base_rows)
    if first != second:
        raise AssertionError("The independent complete coupling tables disagree")
    summaries = {"full": summarize(first, args.start, args.through)}
    if args.start <= 1001 and args.through >= 20000:
        summaries["historical_1001_20000"] = summarize(first, 1001, 20000)
    if args.through > 20000:
        summaries["extension_after_20000"] = summarize(
            first, max(20001, args.start), args.through
        )
    serialized_rows = json.dumps(first, separators=(",", ":")).encode("ascii")
    examples = [
        row._asdict()
        for row in first
        if (row.n, row.p)
        in ((33, 23), (45, 31), (49, 31), (66, 61), (209, 191), (274, 167))
    ]
    report = {
        "schema_version": 1,
        "script": "scripts/arithmetic/exceptional_prime_coupling.py",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": (
            "python3 scripts/arithmetic/exceptional_prime_coupling.py "
            f"--start {args.start} --through {args.through} "
            f"--prime-through {args.prime_through} "
            f"--witness-through {args.witness_through}"
        ),
        "baseline_rows_sha256": hashlib.sha256(canonical_base(base_rows)).hexdigest(),
        "complete_coupling_rows_sha256": hashlib.sha256(serialized_rows).hexdigest(),
        "row_columns": CouplingRow._fields,
        "verification": "Two independent algorithms agree on every new row and witness",
        "scope": (
            "Necessary conditions only. The five auxiliary primality implications "
            "require the written theorem's actual-Brocard hypotheses. All recorded "
            "factorial candidates remain covered by earlier A10.1 shift witnesses. "
            "The prime-only scan does not impose the factorial Wilson condition."
        ),
        "summaries": summaries,
        "examples": examples,
        "prime_only_scan": prime_witness_scan(args.prime_through, args.witness_through),
        "square_companion_certificates": square_companion_certificates(10000, 300),
        "targeted_fixed_cutoff_counterexample": targeted_cutoff_counterexample(),
    }
    content = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(content, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(content, encoding="utf-8")
        print(f"Report: {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
