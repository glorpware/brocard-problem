#!/usr/bin/env python3
"""Independent exact finite diagnostics; no search or all-range proof certificate.

Written from the two integrated manuscripts before opening packing-check.py.
Default output is deterministic JSON. Python's standard library is sufficient.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys


def vp(n, p):
    assert n != 0
    n, e = abs(n), 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def sign_case(rows, weights, aligned_weight, bound=None):
    """Evaluate pairs via direct disagreements, independently of Gram expansion."""
    k, total = len(rows), sum(weights)
    inner, disagreements = [], []
    for a, b in combinations(rows, 2):
        disagree = sum(weight for weight, x, y in zip(weights, a, b) if x != y)
        disagreements.append(disagree)
        inner.append(total - 2 * disagree)
    coordinate_disagreements = sum(
        weight * sum(row[j] == 1 for row in rows) * sum(row[j] == -1 for row in rows)
        for j, weight in enumerate(weights)
    )
    assert sum(disagreements) == coordinate_disagreements
    norm = sum(weight * sum(row[j] for row in rows) ** 2 for j, weight in enumerate(weights))
    assert norm == k * total + 2 * sum(inner)
    assert norm >= k * k * aligned_weight
    assert coordinate_disagreements <= (k * k // 4) * (total - aligned_weight)
    if k % 2:
        assert norm >= k * k * aligned_weight + total - aligned_weight
    e = bound if bound is not None else (max(inner) if inner else aligned_weight - 1)
    assert all(x <= e for x in inner)
    tested = e < aligned_weight
    equality = False
    if tested:
        lhs = k * (k - 1) * (total - e)
        rhs = 4 * (k * k // 4) * (total - aligned_weight)
        assert lhs <= rhs
        equality = lhs == rhs
        delta = aligned_weight - e
        if k:
            assert k * delta <= total - e
        if k >= 2 and k % 2 == 0:
            assert (k - 1) * delta <= total - aligned_weight
        if k >= 3 and k % 2:
            assert k * delta <= total - aligned_weight
        cap = max(1, 2 * ((total - e) // (2 * delta)))
        assert k <= cap
    return tested, equality, e


def sign_checks():
    patterns = [(1,) + x for x in product((-1, 1), repeat=3)]
    profiles = [(0, 0, 0), (0, 1, 1), (1, 2, 3), (2, 2, 2), (3, 5, 7)]
    counts, admitted, equalities = Counter(), Counter(), Counter()
    for k in range(8):
        for indices in combinations_with_replacement(range(8), k):
            rows = [patterns[i] for i in indices]
            for w, residual in product((1, 2, 5), profiles):
                tested, equality, _ = sign_case(rows, (w,) + residual, w)
                counts[k] += 1
                admitted[k] += tested
                equalities[k] += tested and equality
    balanced = []
    for k in range(2, 11):
        subsets = list(combinations(range(k), k // 2))
        residual_mass = k - 1 if k % 2 == 0 else k
        weight = F(residual_mass, len(subsets))
        rows = [(1,) + tuple(1 if i in subset else -1 for subset in subsets) for i in range(k)]
        tested, equality, e = sign_case(rows, [F(1)] + [weight] * len(subsets), F(1), F(0))
        assert tested and equality
        balanced.append({"K": k, "residual_mass": residual_mass,
                         "residual_coordinates": len(subsets), "pair_bound": str(e),
                         "parity_bound_equality": equality,
                         "universal_integer_cap": residual_mass + 1})
    # Sharp integer cap, including the singleton regime, on a rational grid.
    sharp_cases = 0
    for w, delta, residual in product((F(1), F(3, 2)), (F(1, 2), F(1), F(2)), (F(0), F(1, 2), F(1), F(2), F(5))):
        e, total = w - delta, w + residual
        k = max(1, 2 * ((total - e) // (2 * delta)))
        if k == 1:
            rows, weights = [(1, 1)], [w, residual]
        else:
            subsets = list(combinations(range(k), k // 2))
            rows = [(1,) + tuple(1 if i in s else -1 for s in subsets) for i in range(k)]
            weights = [w] + [residual / len(subsets)] * len(subsets)
        sign_case(rows, weights, w, e)
        sharp_cases += 1
    return {"families_by_K": dict(counts), "E_below_w_by_K": dict(admitted),
            "disagreement_bound_equalities_by_K": dict(equalities),
            "balanced_equality_examples": balanced, "sharp_cap_rational_grid_cases": sharp_cases,
            "scope": "All multisets of K <= 7 rows of three residual signs, five nonnegative residual weight profiles, three positive aligned weights; duplicates included."}


def arithmetic_checks():
    count, signs, examples = 0, Counter(), []
    for u in range(-150, 151):
        if u in (0, -1):
            continue
        for v in range(-600, 601):
            r, rem = divmod(v * (v + 1), u * (u + 1))
            if rem or r <= 1:
                continue
            g, target = gcd(u, v), r * u - v
            assert target == v * v - r * u * u
            assert target != 0 and target % (g * g) == 0
            signs[("negative" if u < 0 else "positive") + "/" + ("negative" if v < 0 else "positive")] += 1
            if len(examples) < 8:
                examples.append({"u": u, "v": v, "R": r, "gcd": g, "Ru_minus_v": target})
            count += 1
    degenerate = 0
    for u, v, r in product((-1, 0), (-1, 0), range(2, 21)):
        target, g = r * u - v, gcd(u, v)
        assert target == v * v - r * u * u
        if g:
            assert target % (g * g) == 0
        else:
            assert target == 0
        if u:
            assert target != 0
        degenerate += 1
    return {"nondegenerate_integer_ratio_pairs": count, "sign_quadrants": dict(signs),
            "degenerate_quadratic_cases": degenerate, "examples": examples,
            "bounds": {"u": [-150, 150], "v": [-600, 600]},
            "scope": "Exact gcd-square and nonvanishing tests; g=0 treated by divisibility convention, u=0 excluded from the nonvanishing assertion."}


def brown_checks():
    roots = {n: (isqrt(factorial(n) + 1) - 1) // 2 for n in (4, 5, 7)}
    for n, a in roots.items():
        assert (2 * a + 1) ** 2 == factorial(n) + 1
        assert a * (a + 1) == factorial(n) // 4
    windows, pair_cases, valuation_cases = [], 0, 0
    for base in range(4, 8):
        blocks = {p: p ** e for p, e in factor(factorial(base) // 4).items()}
        indices = [n for n in roots if n >= base]
        oriented = {}
        for n in indices:
            a = roots[n]
            choices = (a, -a - 1)
            x, = [x for x in choices if x % blocks[2] == 0]
            oriented[n] = x
            for z in choices:
                for q in blocks.values():
                    assert (z % q == 0) != ((z + 1) % q == 0)
        for i, j in combinations(indices, 2):
            for x, y in product((roots[i], -roots[i] - 1), (roots[j], -roots[j] - 1)):
                agree = prod(q for q in blocks.values() if (x % q == 0) == (y % q == 0))
                assert x != y and (x - y) % agree == 0
                pair_cases += 1
        windows.append({"base": base, "blocks": blocks, "oriented_representatives": oriented})
    intersections = []
    for i, j in combinations(roots, 2):
        a, c, r = roots[i], roots[j], factorial(j) // factorial(i)
        b, d = a + 1, c + 1
        gs = [gcd(a, c), gcd(a, d), gcd(b, c), gcd(b, d)]
        targets = [r * a - c, r * a + d, r * b + c, r * b - d]
        assert prod(gs) == factorial(i) // 4
        for g, target in zip(gs, targets):
            assert target > 0 and target % (g * g) == 0
        rr, ss = c // (gs[0] * gs[2]), d // (gs[1] * gs[3])
        assert rr * ss == r and gcd(rr, ss) == 1
        for g, extra, target in zip(gs, (rr, ss, rr, ss), targets):
            assert target % (g * g * extra) == 0
        intersections.append({"indices": [i, j], "gcds": gs, "positive_targets": targets})
        for x, y in product((a, -a - 1), (c, -c - 1)):
            difference, other = x - y, x + y + 1
            assert difference * other == (factorial(i) // 4) * (1 - r)
            for p, exponent in factor(factorial(i) // 4).items():
                assert not (difference % p == 0 and other % p == 0)
                expected = exponent + vp(r - 1, p)
                same = (x % (p ** exponent) == 0) == (y % (p ** exponent) == 0)
                assert vp(difference if same else other, p) == expected
                valuation_cases += 1
    blocks5 = list(factor(30))
    row5 = [1 if 5 % p == 0 else -1 for p in blocks5]
    row7 = [1 if 35 % p == 0 else -1 for p in blocks5]
    assert row5 == row7 and 5 != 35
    return {"known_indices_only": [4, 5, 7], "windows": windows,
            "signed_difference_divisibility_cases": pair_cases,
            "signed_valuation_split_cases": valuation_cases,
            "four_intersections": intersections,
            "positive_row_collision_at_base_5": {"primes": blocks5, "row": row5, "representatives": [5, 35]},
            "scope": "Only the three supplied Brown indices; no Brown search performed."}


POLYS = [
    ("X^2", 1, [(0, 2)], {}),
    ("X^2(X-1)", 1, [(0, 2), (1, 1)], {}),
    ("X(X-2)", 1, [(0, 1), (2, 1)], {2: 1}),
    ("3X^2(X-2)", 3, [(0, 2), (2, 1)], {2: 2, 3: 1}),
]


def polynomial_checks():
    counterexamples = []
    for p, e in product((2, 3, 5), range(1, 7)):
        modulus = p ** e
        actual = sum(x * x % modulus == 0 for x in range(modulus))
        assert actual == p ** (e // 2)
        counterexamples.append({"p": p, "e": e, "root_classes": actual, "exceeds_degree": actual > 2})
    local_records, global_records = [], []
    for name, coefficient, roots, losses in POLYS:
        degree = sum(m for _, m in roots)
        evaluate = lambda x: coefficient * prod((x - a) ** m for a, m in roots)
        for p, e in product((2, 3, 5), range(1, 6)):
            modulus = p ** e
            residues = [x for x in range(modulus) if evaluate(x) % modulus == 0]
            witnesses = []
            for j in range(12):
                index = (j * len(residues) // 12) if len(residues) >= 12 else j % len(residues)
                x = residues[index] + modulus * (1 + j // len(residues))
                while evaluate(x) == 0 or x in witnesses:
                    x += modulus
                witnesses.append(x)
            effective = max(e - losses.get(p, 0), 0)
            groups = Counter()
            for x in witnesses:
                assert vp(evaluate(x), p) >= e
                a, multiplicity = max(roots, key=lambda am: vp(x - am[0], p))
                if effective:
                    assert multiplicity * vp(x - a, p) >= effective
                groups[a] += 1
            actual = sum(vp(y - x, p) for x, y in combinations(witnesses, 2))
            weighted = F(effective, 2) * sum(F(groups[a] * (groups[a] - 1), m) for a, m in roots)
            baseline = F(effective, 2) * (F(144, degree) - 12)
            assert actual >= weighted >= baseline
            gain_tested = False
            if len(roots) > 1 and p not in losses:
                a = max(groups, key=groups.get)
                m = dict(roots)[a]
                selected = [x for x in witnesses if max(roots, key=lambda am: vp(x - am[0], p))[0] == a]
                k = len(selected)
                gain_actual = sum(vp(y - x, p) for x, y in combinations(selected, 2))
                delta = F(1, m) - F(1, degree)
                lower = F(e, 2) * (F(k * k, degree) - k + delta * k * k + (1 - F(1, m)) * k)
                assert delta >= F(1, degree * (degree - 1))
                assert gain_actual >= lower == F(e * k * (k - 1), 2 * m)
                gain_tested = True
            local_records.append({"polynomial": name, "p": p, "e": e, "C_p": losses.get(p, 0),
                                  "actual_vp_V": actual, "multiplicity_lower_bound": str(weighted),
                                  "degree_lower_bound": str(baseline), "good_prime_gain_tested": gain_tested})
        prime_exponents = {2: 7, 3: 4, 5: 3}
        modulus = prod(p ** e for p, e in prime_exponents.items())
        witnesses = [modulus * t for t in range(1, 13)]
        vandermonde = prod(y - x for x, y in combinations(witnesses, 2))
        bounds = {p: F(max(e - losses.get(p, 0), 0), 2) * (F(144, degree) - 12) for p, e in prime_exponents.items()}
        denominator = lcm(*(bound.denominator for bound in bounds.values()))
        rhs = prod(p ** int(denominator * bound) for p, bound in bounds.items())
        assert vandermonde ** denominator >= rhs
        global_records.append({"polynomial": name, "witness_count": 12, "common_modulus": modulus,
                               "prime_exponents": prime_exponents, "fixed_losses": losses,
                               "exact_log_weighted_comparison": "V^L >= product(p^(L*b_p))",
                               "denominator_L": denominator, "bounds_b_p": {p: str(b) for p, b in bounds.items()},
                               "vandermonde_decimal_digits": len(str(vandermonde))})
    return {"repeated_root_modulus_counts": counterexamples, "local_vandermonde_samples": local_records,
            "log_weighted_exact_samples": global_records,
            "scope": "Exact finite valuations and integer-powered comparisons; local constants are supplied only for these factored example polynomials."}


def run():
    return {"status": "all finite assertions passed", "baseline": "1b9187c444631a7887f18b80a284ffe490832830",
            "epistemic_status": "Finite diagnostics do not establish any all-range theorem, asymptotic estimate, or finiteness result. Those require the manuscript proofs.",
            "independence": "Implementation completed and first run before inspection of packing-check.py or its results.",
            "weighted_signs": sign_checks(), "signed_arithmetic": arithmetic_checks(),
            "known_brown_pairs": brown_checks(), "polynomial_diagnostics": polynomial_checks()}


def compare_shared(path, independent):
    """Post-implementation comparison. Scope mirrors the supplied checker."""
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("supplied_packing_checker", path)
    shared = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shared)
    families = checks = equality_matches = 0
    for dimension in range(4):
        universe = [(1,) + signs for signs in product((-1, 1), repeat=dimension)]
        for weights in product((1, 2, 3), repeat=dimension + 1):
            total, aligned = sum(weights), weights[0]
            for mask in range(1 << len(universe)):
                rows = [row for j, row in enumerate(universe) if mask & (1 << j)]
                if len(rows) < 2:
                    errors = [F(aligned - 1), F(aligned) - F(7, 3)]
                else:
                    # Our route remains direct disagreement counting.
                    largest = max(total - 2 * sum(w for w, x, y in zip(weights, a, b) if x != y)
                                  for a, b in combinations(rows, 2))
                    if largest >= aligned:
                        continue
                    errors = [F(largest), F(largest + aligned, 2)]
                families += 1
                for error in errors:
                    admitted, equality, _ = sign_case(rows, weights, aligned, error)
                    assert admitted
                    assert equality == shared.verify(rows, weights, error)
                    checks += 1
                    equality_matches += equality
    shared_summary = shared.exhaustive_small_instances()
    assert families == shared_summary["admissible_families"]
    assert checks == shared_summary["exact_inequality_checks"]
    supplied_equalities = shared.equality_examples()["balanced_cut_equalities"]
    for ours, supplied in zip(independent["weighted_signs"]["balanced_equality_examples"], supplied_equalities):
        assert ours["K"] == supplied["rows"]
        assert ours["residual_coordinates"] + 1 == supplied["coordinates"]
        assert ours["residual_mass"] + 1 == F(supplied["M"])
        assert ours["parity_bound_equality"] == supplied["sharp_inequality_equality"]
    grid_cases = 0
    for aligned, delta, j in product((F(0), F(1), F(3)), (F(1, 3), F(1), F(2)), range(19)):
        residual, error = delta * F(j, 2), aligned - delta
        cap = max(1, 2 * ((residual + delta) // (2 * delta)))
        assert cap == shared.universal_cap(aligned + residual, aligned, error)
        if cap == 1:
            rows, weights = [(1, 1)], [aligned, residual]
        else:
            subsets = list(combinations(range(cap), cap // 2))
            rows = [(1,) + tuple(1 if i in subset else -1 for subset in subsets) for i in range(cap)]
            weights = [aligned] + [residual / len(subsets)] * len(subsets)
        _, equality, _ = sign_case(rows, weights, aligned, error)
        assert equality == shared.verify(rows, weights, error)
        grid_cases += 1
    return {"comparison_kind": "shared synthetic scope; comparison adapter written after inspecting supplied source",
            "source": str(path), "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "independent_initial_run_completed_before_source_inspection": True,
            "direct_disagreement_vs_shared_inner_product_checks": checks,
            "admissible_families": families, "equality_matches": equality_matches,
            "balanced_equality_examples_matched": len(supplied_equalities),
            "shared_cap_grid_cases": grid_cases,
            "all_comparisons_match": True,
            "not_replayed": "Decimal block diagnostics and full stdout were not replayed. Arithmetic and polynomial checks have no counterpart in supplied checker."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--compare", type=Path, help="Optional supplied checker, loaded only after all independent checks finish")
    args = parser.parse_args()
    result = run()
    if args.compare:
        result["shared_scope_comparison"] = compare_shared(args.compare, result)
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    data = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(data)
        print(json.dumps({"status": result["status"], "output": str(args.output),
                          "weighted_families": sum(result["weighted_signs"]["families_by_K"].values()),
                          "arithmetic_pairs": result["signed_arithmetic"]["nondegenerate_integer_ratio_pairs"]}))
    else:
        print(data, end="")
