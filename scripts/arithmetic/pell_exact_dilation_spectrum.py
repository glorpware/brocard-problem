#!/usr/bin/env python3
"""Exact Pell dilation signatures, with no third-party dependencies.

Method A uses full integer continued-fraction convergents, a direct local
rank scan, and the A6.48 lifting formula. Method B is the separate program
verify_pell_exact_dilation_spectrum.py; this program does not import it.
All large target-order units are evaluated modulo s*n!, never expanded.
"""

# --- Imports --- #
import argparse
import json
import sys
from functools import cache
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from typing import NotRequired, TypedDict

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


# --- Types --- #

type Pair = tuple[int, int]


################################################################
class Local(TypedDict):
    """Rank and lift information for a single prime."""

    p: int
    w: int
    rank: int
    depth: int
    t_pw: int
    required_index_valuation: NotRequired[int]
    coefficient_digit: NotRequired[int]
    t_ps_over_t_s: NotRequired[int]
    class_number_ratio: NotRequired[int]
    multiplier_valuations_csv: NotRequired[str]


################################################################
class Profile(TypedDict):
    """Exact Pell generator and local dilation checks at n."""

    n: int
    F: int
    D: int
    s: int
    fundamental_x: str
    fundamental_y: str
    cf_steps: int
    t_s: int
    compatible: bool
    positive_signature_bad_primes: list[int]
    terminal_bad_primes: list[int]
    bad_primes: list[int]
    generator_x_mod_F: int
    generator_t_mod_F: int
    generator_capped_gcd: int
    local: list[Local]
    seed: dict[str, int] | None


# --- Helpers --- #


################################################################
def primes_through(n: int) -> list[int]:
    """Sieve all primes through the inclusive bound."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


################################################################
def valuation(value: int, p: int) -> int:
    """Count the factors of p in the nonzero input."""
    assert value > 0
    result = 0
    while value % p == 0:
        result += 1
        value //= p
    return result


################################################################
def factorial_valuations(n: int) -> dict[int, int]:
    """Compute the exponents in n! using Legendre's formula."""
    result = {}
    for p in primes_through(n):
        quotient, exponent = n, 0
        while quotient:
            quotient //= p
            exponent += quotient
        result[p] = exponent
    return result


################################################################
@cache
def fundamental(d: int) -> tuple[int, int, int]:
    """Full integer convergents, stopping at the first positive norm one.

    Potential norm +/-1 convergents occur when the next complete quotient
    has denominator one. Check their exact norm; unlike method B, continue
    through a second period when the first gives norm minus one.
    """
    a0 = isqrt(d)
    assert a0 * a0 < d
    m, denominator, a = 0, 1, a0
    previous_x, x = 0, 1
    previous_y, y = 1, 0
    steps = 0
    while True:
        previous_x, x = x, a * x + previous_x
        previous_y, y = y, a * y + previous_y
        steps += 1
        m = denominator * a - m
        assert (d - m * m) % denominator == 0
        denominator = (d - m * m) // denominator
        a = (a0 + m) // denominator
        if denominator == 1 and x * x - d * y * y == 1:
            return x, y, steps


################################################################
def multiply(left: Pair, right: Pair, d: int, modulus: int) -> Pair:
    """Multiply Pell coordinates modulo the given modulus."""
    x, y = left
    u, v = right
    return ((x * u + d * y * v) % modulus, (x * v + y * u) % modulus)


################################################################
def power(unit: Pair, exponent: int, d: int, modulus: int) -> Pair:
    """Raise a Pell unit to a power by modular repeated squaring."""
    answer = (1 % modulus, 0)
    while exponent:
        if exponent % 2:
            answer = multiply(answer, unit, d, modulus)
        unit = multiply(unit, unit, d, modulus)
        exponent //= 2
    return answer


################################################################
def rank_and_depth(x: int, y: int, d: int, p: int) -> Pair:
    """Find the first zero by recurrence modulo p, then its exact depth."""
    u, v = 1, 0
    rank = 0
    while True:
        u, v = (u * x + d * v * y) % p, (u * y + v * x) % p
        rank += 1
        assert rank <= p + 1
        if v == 0:
            break
    depth = 1
    while power((x, y), rank, d, p ** (depth + 1))[1] == 0:
        depth += 1
    return rank, depth


################################################################
def profile(n: int) -> Profile:
    """Compute local ranks and test the dilation law at a single index."""
    exponents = factorial_valuations(n)
    f = factorial(n)
    d = prod(p for p, e in exponents.items() if e % 2)
    s = prod(p ** (e // 2) for p, e in exponents.items())
    assert d * s * s == f
    x, y, steps = fundamental(d)
    local: list[Local] = []
    for p, e in exponents.items():
        rank, depth = rank_and_depth(x, y, d, p)
        w = e // 2
        local.append(
            {
                "p": p,
                "w": w,
                "rank": rank,
                "depth": depth,
                "t_pw": rank * p ** max(w - depth, 0) if w else 1,
            }
        )
    h = lcm(*(row["t_pw"] for row in local))
    r = lcm(*(row["rank"] for row in local if row["w"]))
    positive_failures = []
    for row in local:
        p, w, rank, depth = row["p"], row["w"], row["rank"], row["depth"]
        if w:
            target = w - depth + valuation(rank, p)
            row["required_index_valuation"] = target
            if depth > w or valuation(r, p) > target:
                positive_failures.append(p)
    terminal_bad = [p for p, e in exponents.items() if e == 1 and y % p == 0]
    compatible = not positive_failures and not terminal_bad
    # Evaluate the actual generator of Z[s sqrt(D)] modulo s*n!.
    target_x, target_y = power((x, y), h, d, s * f)
    assert target_y % s == 0
    b_mod_f = target_y // s
    x_mod_f = target_x % f
    capped_gcd = gcd(b_mod_f, f)
    assert x_mod_f * x_mod_f % f == 1
    assert compatible == (capped_gcd == 1)
    bad = []
    for row in local:
        p, w = row["p"], row["w"]
        residue = power((x, y), h, d, p ** (w + 1))[1]
        assert residue % (p**w) == 0
        row["coefficient_digit"] = residue // (p**w)
        t_next = row["rank"] * p ** max(w + 1 - row["depth"], 0)
        row["t_ps_over_t_s"] = lcm(h, t_next) // h
        assert row["t_ps_over_t_s"] in (1, p)
        row["class_number_ratio"] = p // row["t_ps_over_t_s"]
        values = []
        for a in range(1, 121):
            index = h * a
            coefficient_valuation = (
                row["depth"] + valuation(index // row["rank"], p)
                if index % row["rank"] == 0
                else 0
            )
            assert coefficient_valuation >= w
            values.append(coefficient_valuation - w)
        row["multiplier_valuations_csv"] = ",".join(map(str, values))
        if row["coefficient_digit"] == 0:
            bad.append(p)
        assert (row["coefficient_digit"] == 0) == (row["class_number_ratio"] == p)
    # Exact finite controls of the stronger capped-gcd law.
    unit_target = (x_mod_f, b_mod_f)
    current = (1, 0)
    for a in range(1, 121):
        current = multiply(current, unit_target, f, f)
        assert gcd(current[1], f) == gcd(a * b_mod_f, f)
        if compatible and gcd(a, f) == 1:
            assert current[0] == x_mod_f
            assert current[1] == a * b_mod_f % f
    # Only expand the small controls; huge target-order coordinates are unnecessary.
    seed = None
    if compatible and n <= 10:
        xx, yy = 1, 0
        for _ in range(h):
            xx, yy = xx * x + d * yy * y, xx * y + yy * x
        t = yy // s
        lower = (xx - 1) // 2
        assert yy % s == 0
        assert xx % 2 == 1
        assert gcd(t, f) == 1
        assert lower * (lower + 1) == (f // 4) * t * t
        seed = {"r": lower, "t": t, "x": xx, "y": yy}
    return {
        "n": n,
        "F": f,
        "D": d,
        "s": s,
        "fundamental_x": str(x),
        "fundamental_y": str(y),
        "cf_steps": steps,
        "t_s": h,
        "compatible": compatible,
        "positive_signature_bad_primes": positive_failures,
        "terminal_bad_primes": terminal_bad,
        "bad_primes": bad,
        "generator_x_mod_F": x_mod_f,
        "generator_t_mod_F": b_mod_f,
        "generator_capped_gcd": capped_gcd,
        "local": local,
        "seed": seed,
    }


################################################################
def compare_independent(rows: list[Profile], path: Path) -> dict[str, int]:
    """Compare global and local invariants against the independent audit."""
    other = json.loads(Path(path).read_text())
    assert other["range"] == [4, rows[-1]["n"]]
    assert len(other["rows"]) == len(rows)
    comparisons = 0
    for first, second in zip(rows, other["rows"], strict=True):
        for key in (
            "n",
            "D",
            "s",
            "t_s",
            "compatible",
            "bad_primes",
            "terminal_bad_primes",
            "seed",
        ):
            assert first[key] == second[key], (first["n"], key)
        modulus = second["modulus"]
        assert [
            int(first["fundamental_x"]) % modulus,
            int(first["fundamental_y"]) % modulus,
        ] == second["unit_modulus"]
        assert [first["generator_x_mod_F"], first["generator_t_mod_F"]] == second[
            "full_order_unit_mod_F"
        ]
        assert first["generator_capped_gcd"] == second["minimal_multiplier_gcd_F"]
        for a, b in zip(first["local"], second["local"], strict=True):
            assert a["p"] == b["p"]
            for field in ("w", "t_pw", "t_ps_over_t_s"):
                assert a[field] == b[field], (first["n"], a["p"], field)
            assert a["coefficient_digit"] == b["seed_quotient_digit"]
            assert (
                a["multiplier_valuations_csv"]
                == b["adaptive_valuation_audit"]["coefficient_valuations_csv"]
            )
            comparisons += 1
    return {
        "indices": len(rows),
        "local_profiles": comparisons,
        "uncapped_valuation_comparisons": 120 * comparisons,
        "all_matched": True,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the dilation census and optionally compare its independent replay."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=55)
    parser.add_argument(
        "--out", type=Path, default=Path("docs/data/pell-exact-dilation-primary.json")
    )
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be at least 4")
    rows = [profile(n) for n in range(4, args.through + 1)]
    result = {
        "method": "integer convergents, direct ranks, exact lifting depths",
        "range": [4, args.through],
        "rows": rows,
        "compatible_indices": [r["n"] for r in rows if r["compatible"]],
        "incompatible_indices": [r["n"] for r in rows if not r["compatible"]],
        "terminal_only_obstructions": [
            r["n"]
            for r in rows
            if r["terminal_bad_primes"] and not r["positive_signature_bad_primes"]
        ],
        "local_profiles": sum(len(r["local"]) for r in rows),
        "capped_gcd_controls": 120 * len(rows),
    }
    if args.compare:
        result["independent_comparison"] = compare_independent(rows, args.compare)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, sort_keys=True))


if __name__ == "__main__":
    main()
