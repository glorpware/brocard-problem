"""Locate every ordered terminal rejection in the N4 first-core CRT scan.

Core construction and the two CRT algorithms are reused from
character_core_crt.py.  The terminal tests are implemented independently as
(A) integer remainder/gcd and (B) extraction of each free prime's valuation.
The output is finite evidence; it does not assert a uniform exclusion.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path

import character_core_crt as core

STAGES = ("nonpositive", "too_large", "nondivisor", "nonunitary", "passed")


def classify_a(residue: int, free_product: int) -> str:
    """Apply exactly the original ordered integer predicates."""
    if residue <= 0:
        return "nonpositive"
    if residue * residue > free_product:
        return "too_large"
    if free_product % residue:
        return "nondivisor"
    if gcd(residue, free_product // residue) != 1:
        return "nonunitary"
    return "passed"


def classify_b(residue: int, free_product: int, factors: list[tuple[int, int]]) -> str:
    """Use a square-root cutoff and prime-valuation extraction, without gcd."""
    if residue < 1:
        return "nonpositive"
    if residue > isqrt(free_product):
        return "too_large"
    remainder = residue
    partial_block = False
    too_many = False
    for prime, exponent in factors:
        count = 0
        while remainder % prime == 0:
            remainder //= prime
            count += 1
        too_many |= count > exponent
        partial_block |= count not in (0, exponent)
    if remainder != 1 or too_many:
        return "nondivisor"
    if partial_block:
        return "nonunitary"
    return "passed"


def counts(counter: Counter[str]) -> dict[str, int]:
    """Include zero counts in a fixed order."""
    return {stage: counter[stage] for stage in STAGES}


def terminal_controls() -> dict[str, object]:
    """Exercise every rejection stage, including absent factorial gcd failures."""
    stage_counts: Counter[str] = Counter()
    cases = 0
    for exponents in (
        (0, 0, 0),
        (2, 0, 0),
        (0, 2, 0),
        (4, 0, 0),
        (2, 2, 0),
        (0, 2, 2),
        (2, 2, 2),
        (4, 2, 2),
    ):
        factors = [(p, a) for p, a in zip((3, 5, 7), exponents, strict=True) if a]
        value = prod(p**a for p, a in factors)
        for residue in range(-1, isqrt(value) + 3):
            stage = classify_a(residue, value)
            assert stage == classify_b(residue, value, factors)
            stage_counts[stage] += 1
            cases += 1
    assert all(stage_counts[stage] > 0 for stage in STAGES)
    assert classify_a(9, 225) == "passed"
    assert classify_a(15, 225) == "nonunitary"
    assert classify_a(7, 225) == "nondivisor"
    return {"residues": cases, "stages": counts(stage_counts)}


def run(through: int, brute_through: int, output: Path) -> dict[str, object]:
    """Compare all signed cores and two independently classified residues."""
    predicate_controls = terminal_controls()
    all_primes: list[int] = core.primes(through)[1:]
    assert all_primes == [
        p
        for p in range(3, through + 1, 2)
        if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    masks_a = []
    masks_b = []
    for i, prime in enumerate(all_primes):
        masks_a.append(
            sum(
                1 << j
                for j, q in enumerate(all_primes)
                if j != i and pow(q, (prime - 1) // 2, prime) == prime - 1
            )
        )
        masks_b.append(
            sum(
                1 << j
                for j, q in enumerate(all_primes)
                if j != i and core.jacobi(q, prime) == -1
            )
        )
    assert masks_a == masks_b
    c_mask = sum(1 << j for j, p in enumerate(all_primes) if p % 4 == 3)
    l_mask = sum(1 << j for j, p in enumerate(all_primes) if p % 8 in (3, 5))
    factorial = 1
    exponents_b: dict[int, int] = {}
    totals: Counter[str] = Counter()
    stages: Counter[str] = Counter()
    nontrivial_stages: Counter[str] = Counter()
    high_stages: Counter[str] = Counter()
    small_failures = []
    core_records = []
    index_records = []
    controls = []
    solutions = []
    for n in range(2, through + 1):
        factorial *= n
        core.add_factor(n, exponents_b)
        if n < 4:
            continue
        primes = [p for p in all_primes if p <= n]
        e = core.exp(n, 2) - 2
        exponents = [core.exp(n, p) for p in primes]
        assert e == exponents_b[2] - 2
        assert exponents == [exponents_b[p] for p in primes]
        blocks = [p**a for p, a in zip(primes, exponents, strict=True)]
        h = factorial // 4
        active = (1 << len(primes)) - 1
        odd = sum(1 << j for j, a in enumerate(exponents) if a & 1)
        equations = []
        forced = []
        full = []
        free = 0
        for i, prime in enumerate(primes):
            off = masks_a[i] & odd
            c = (c_mask >> i) & 1
            diagonal = (off.bit_count() ^ ((e & 1) * (l_mask >> i & 1)) ^ c) & 1
            diagonal_b = int(core.jacobi(-(h // blocks[i]), prime) == -1)
            row = (masks_b[i] & odd) | (diagonal_b << i)
            assert row == off | (diagonal << i)
            full.append((row, c))
            if odd >> i & 1:
                equations.append((row, c))
            elif diagonal:
                forced.append((i, off, c))
            else:
                free |= 1 << i
                equations.append((off, c))
        if e >= 2:
            equations.append((c_mask & odd, 1))
            full.append((c_mask & odd, 1))
        if e >= 3:
            equations.append((l_mask & odd, 0))
            full.append((l_mask & odd, 0))
        free_factors = [(primes[j], exponents[j]) for j in core.bits(free)]
        free_blocks = [blocks[j] for j in core.bits(free)]
        v = prod(free_blocks)
        fixed_product = h // v
        fixed = [(2, 1 << e)] + [
            (primes[j], blocks[j]) for j in core.bits(active ^ free)
        ]
        modulus = 1
        prefix = []
        prefix_primes = []
        for prime, block in fixed:
            if modulus * modulus > v:
                break
            modulus *= block
            prefix.append(block)
            prefix_primes.append(prime)
        assert fixed_product == prod(block for _, block in fixed)
        assert modulus * modulus > v  # No fallback was used in N4.40.
        row_stages: Counter[str] = Counter()
        row_cores = row_candidates = row_duplicates = row_solutions = 0
        for negative in (0, 1):
            sign = 1 - 2 * negative
            _, projected_words = core.eliminate(
                [(row, negative * c) for row, c in equations], odd
            )
            words_a = sorted(
                word
                | sum(
                    1 << j
                    for j, row, c in forced
                    if ((word & row).bit_count() ^ negative * c) & 1
                )
                for word in projected_words
            )
            _, words_b = core.eliminate(
                [(row, negative * c) for row, c in full], active ^ free, False
            )
            assert words_a == words_b
            for word in words_a:
                row_cores += 1
                a = prod(blocks[j] for j in core.bits(word))
                b = fixed_product // a
                assert a * b * v == h
                assert gcd(a, b) == gcd(a * b, v) == 1
                residues = core.residues_a(a, b, v, sign, modulus)
                assert residues == core.residues_b(a, b, v, sign, prefix)
                trivial_core = sign == 1 and a == 1
                candidate_set = set()
                stage_list = []
                raw_passes = 0
                for orientation, residue in enumerate(residues):
                    stage = classify_a(residue, v)
                    assert stage == classify_b(residue, v, free_factors)
                    stages[stage] += 1
                    row_stages[stage] += 1
                    if n >= 8:
                        high_stages[stage] += 1
                    if not trivial_core:
                        nontrivial_stages[stage] += 1
                    stage_list.append(stage)
                    if stage in ("nondivisor", "nonunitary"):
                        small_failures.append(
                            {
                                "n": n,
                                "sign": sign,
                                "fixed_odd_primes": [
                                    primes[j] for j in core.bits(word)
                                ],
                                "orientation": "u" if orientation == 0 else "v",
                                "stage": stage,
                                "A": str(a),
                                "B": str(b),
                                "V": str(v),
                                "modulus": str(modulus),
                                "prefix_primes": prefix_primes,
                                "free_prime_exponents": free_factors,
                                "residue": str(residue),
                                "V_mod_residue": str(v % residue),
                                "residue_is_square": isqrt(residue) ** 2 == residue,
                                "trivial_core": trivial_core,
                            }
                        )
                    if stage == "passed":
                        raw_passes += 1
                        candidate_set.add(residue if orientation == 0 else v // residue)
                assert candidate_set == core.candidates(v, residues)
                if n <= brute_through:
                    assert candidate_set == core.direct(
                        a, b, v, sign, modulus, free_blocks
                    )
                    totals["brute_free_assignments"] += 1 << len(free_blocks)
                row_duplicates += raw_passes - len(candidate_set)
                row_candidates += len(candidate_set)
                if not trivial_core:
                    core_records.append(
                        {
                            "n": n,
                            "sign": sign,
                            "fixed_odd_primes": [primes[j] for j in core.bits(word)],
                            "u_stage": stage_list[0],
                            "v_stage": stage_list[1],
                            "candidate_count": len(candidate_set),
                        }
                    )
                for u in sorted(candidate_set):
                    d, even = a * u, b * (v // u)
                    assert d * even == h
                    assert gcd(d, even) == 1
                    assert (d - even - sign) % modulus == 0
                    exact = d - even == sign
                    assert exact == (
                        (d + even) ** 2 == factorial + 1 and (d > even) == (sign == 1)
                    )
                    if 8 <= n <= 3000:
                        assert (sign, d, even) == (1, 1, h)
                    if n <= 7:
                        controls.append(
                            {
                                "n": n,
                                "sign": sign,
                                "D": d,
                                "E": even,
                                "exact": exact,
                                "u": u,
                                "v": v // u,
                            }
                        )
                    if exact:
                        row_solutions += 1
                        solutions.append([n, d + even])
        root = isqrt(factorial + 1)
        assert row_solutions == int(root * root == factorial + 1)
        if 8 <= n <= 3000:
            assert row_candidates == 1
        totals["indices"] += 1
        totals["signed_cores"] += row_cores
        totals["unitary_assignments"] += row_candidates
        totals["duplicate_passes"] += row_duplicates
        totals["exact_pairs"] += row_solutions
        index_records.append(
            {
                "n": n,
                "cores": row_cores,
                "stages": counts(row_stages),
                "duplicates": row_duplicates,
                "unitary_assignments": row_candidates,
                "solutions": row_solutions,
            }
        )
        if n % 500 == 0:
            print(f"through {n}: {totals['signed_cores']} signed cores", flush=True)
    report: dict[str, object] = {
        "schema_version": 1,
        "range": {"from": 4, "through": through, "brute_through": brute_through},
        "methods": {
            "shared": (
                "N4.40 projected/full character equations and CRT helpers; "
                "same mathematical reduction"
            ),
            "terminal_a": (
                "ordered positivity, integer square, remainder, Euclidean gcd"
            ),
            "terminal_b": (
                "positivity, integer square root, extraction of every free "
                "prime valuation; no remainder by V or gcd"
            ),
            "exact_crosscheck": (
                "signed gap equality compared with (D+E)^2=n!+1 "
                "and independent isqrt(n!+1)"
            ),
        },
        "totals": dict(totals),
        "terminal_predicate_controls": predicate_controls,
        "all_residue_stages": counts(stages),
        "nontrivial_core_residue_stages": counts(nontrivial_stages),
        "n_at_least_8_residue_stages": counts(high_stages),
        "small_failures": small_failures,
        "nontrivial_cores": core_records,
        "control_assignments": controls,
        "solutions": solutions,
        "indices": index_records,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                key: report[key]
                for key in (
                    "totals",
                    "all_residue_stages",
                    "nontrivial_core_residue_stages",
                    "n_at_least_8_residue_stages",
                    "solutions",
                )
            },
            indent=2,
            sort_keys=True,
        )
    )
    return report


if __name__ == "__main__":
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=3000)
    parser.add_argument("--brute-through", type=int, default=50)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.through < 4 or not 3 <= args.brute_through <= args.through:
        parser.error("require 4<=through and 3<=brute-through<=through")
    run(args.through, args.brute_through, args.output)
