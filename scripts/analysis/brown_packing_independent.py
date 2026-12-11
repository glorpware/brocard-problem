#!/usr/bin/env python3
"""Independent, exact, finite replay of the C9 arithmetic ingredients.

This implementation was written before inspecting the producer's synthetic or
arithmetic replay.  It uses only the Python standard library, integer arithmetic,
and fractions.Fraction.  It proves no unbounded assertion and extends no Brocard
search range.  The sign-packing implementation counts pairwise disagreements;
it does not compute the squared norm used in the written proof.

Run from any directory with Python 3.10+; deterministic JSON is written to stdout.
"""

# --- Imports --- #
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import factorial, gcd, prod
from pathlib import Path

# --- Configuration --- #

ASSERTIONS: Counter[str] = Counter()


# --- Helpers --- #


################################################################
def require(condition: bool, section: str, detail: object) -> None:
    """Keep checks active even when the interpreter is invoked with -O."""
    ASSERTIONS[section] += 1
    if not condition:
        raise ArithmeticError(f"{section}: {detail!r}")


################################################################
def valuation(value: int | Fraction, prime: int) -> int:
    """Direct rational valuation; zero is deliberately outside this domain."""
    fraction = Fraction(value)
    if fraction == 0:
        raise ValueError("The finite valuation routine does not accept zero")
    numerator = abs(fraction.numerator)
    denominator = fraction.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


################################################################
def prime_blocks(number: int) -> tuple[tuple[int, int], ...]:
    """Trial factorization, retaining one complete prime power per prime."""
    if number < 1:
        raise ValueError(number)
    remaining = number
    blocks = []
    candidate = 2
    while candidate * candidate <= remaining:
        block = 1
        while remaining % candidate == 0:
            block *= candidate
            remaining //= candidate
        if block > 1:
            blocks.append((candidate, block))
        candidate += 1
    if remaining > 1:
        blocks.append((remaining, remaining))
    return tuple(blocks)


################################################################
def block_side(root: int, block: int) -> int:
    """Identify which of the two consecutive factors contains the block."""
    left = root % block == 0
    right = (root + 1) % block == 0
    require(left != right, "arithmetic", ("unique block side", root, block))
    return 0 if left else 1


################################################################
def check_product_pair(a: int, b: int, base: int, counts: Counter[str]) -> None:
    """All signs and four full-block intersections for one positive pair."""
    section = "arithmetic"
    first = a * (a + 1)
    second = b * (b + 1)
    require(0 < a < b and second % first == 0, section, (a, b))
    ratio = second // first
    require(ratio > 1, section, ("ratio", a, b, ratio))
    require(first % base == second % base == 0, section, ("base", base))
    blocks = prime_blocks(base)
    require(prod(block for _, block in blocks) == base, section, "factorization")
    counts["base_pair_contexts"] += 1
    counts["full_blocks_in_pair_contexts"] += len(blocks)

    # Partition each entire prime power by the factor it divides.  Four
    # intersections must partition the original base, without lost/reused mass.
    intersections: dict[tuple[int, int], int] = dict.fromkeys(
        product((0, 1), (0, 1)), 1
    )
    for _, block in blocks:
        intersections[block_side(a, block), block_side(b, block)] *= block
    require(prod(intersections.values()) == base, section, "intersection product")
    for first_block, second_block in combinations(intersections.values(), 2):
        require(gcd(first_block, second_block) == 1, section, "disjoint blocks")

    f_value = ratio * a - b
    j_value = ratio * a + b + 1
    require(f_value > 0 and j_value > 0, section, ("positive F,J", a, b))
    expected_absolute = {
        (0, 0): f_value,
        (1, 1): f_value + ratio - 1,
        (0, 1): j_value,
        (1, 0): j_value + ratio - 1,
    }
    for left, right in product((0, 1), repeat=2):
        u = a if left == 0 else -a - 1
        v = b if right == 0 else -b - 1
        multiple = ratio * u - v
        common = gcd(u, v)
        intersection = intersections[left, right]
        counts["signed_pair_checks"] += 1
        counts["intersection_square_checks"] += 1
        require(u * (u + 1) == first, section, ("first signed root", u))
        require(v * (v + 1) == second, section, ("second signed root", v))
        require(multiple == v * v - ratio * u * u, section, "gcd identity")
        require(multiple != 0, section, ("nonzero multiple", u, v, ratio))
        require(multiple % (common * common) == 0, section, "gcd squared")
        require(abs(multiple) == expected_absolute[left, right], section, "sign table")
        require(common % intersection == 0, section, "intersection divides gcd")
        require(multiple % (intersection * intersection) == 0, section, "block square")
        require(
            common * common <= abs(multiple) <= ratio * (a + 1) + b,
            section,
            "uniform signed height",
        )

        agreement = 1
        for _, block in blocks:
            side_u = block_side(u, block)
            side_v = block_side(v, block)
            require(
                block_side(-u - 1, block) == 1 - side_u,
                section,
                "complementary signed block",
            )
            if side_u == side_v:
                agreement *= block
        require(u != v, section, "distinct signed roots")
        require((u - v) % agreement == 0, section, "agreement divides difference")
        require(agreement <= abs(u - v), section, "agreement height")


################################################################
def arithmetic_replay() -> dict[str, object]:
    """Check known Brown pairs and signed products with integral ratios."""
    counts: Counter[str] = Counter()
    known = ((4, 5), (5, 11), (7, 71))
    for index, square_root in known:
        require(
            square_root * square_root == factorial(index) + 1,
            "arithmetic",
            ("supplied known Brown solution", index),
        )
        a = (square_root - 1) // 2
        for anchor in range(4, index + 1):
            base = factorial(anchor) // 4
            counts["known_anchor_index_contexts"] += 1
            for signed_root in (a, -a - 1):
                counts["known_signed_root_contexts"] += 1
                require(
                    4 * signed_root * (signed_root + 1) == factorial(index),
                    "arithmetic",
                    "known signed product",
                )
                for _, block in prime_blocks(base):
                    side = block_side(signed_root, block)
                    require(
                        block_side(-signed_root - 1, block) == 1 - side,
                        "arithmetic",
                        "known root complement",
                    )
    for (i, m_i), (_j, m_j) in combinations(known, 2):
        for anchor in range(4, i + 1):
            counts["known_anchor_pair_contexts"] += 1
            check_product_pair(
                (m_i - 1) // 2, (m_j - 1) // 2, factorial(anchor) // 4, counts
            )

    witnesses = []
    for a in range(1, 65):
        first = a * (a + 1)
        for b in range(a + 1, 257):
            counts["synthetic_candidate_positive_pairs"] += 1
            if b * (b + 1) % first:
                continue
            counts["synthetic_product_equations"] += 1
            witnesses.append((a, b, b * (b + 1) // first))
            check_product_pair(a, b, first, counts)
    return {
        "known_solutions_only": [[n, m] for n, m in known],
        "synthetic_range": "1 <= a <= 64, a < b <= 256; R=b(b+1)/a(a+1) integral",
        "counts": dict(sorted(counts.items())),
        "accepted_positive_pairs_sha256": hashlib.sha256(
            json.dumps(witnesses, separators=(",", ":")).encode()
        ).hexdigest(),
    }


################################################################
def packing_replay() -> dict[str, object]:
    """Finite multiset census using distances and collision counts only."""
    counts: Counter[str] = Counter()
    by_dimension: Counter[str] = Counter()
    examples: dict[str, object] = {}
    for dimension in range(1, 5):
        patterns = tuple((1, *tail) for tail in product((-1, 1), repeat=dimension - 1))
        for size in range(7):
            for indices in combinations_with_replacement(range(len(patterns)), size):
                rows = tuple(patterns[index] for index in indices)
                plus_counts = tuple(
                    sum(row[column] == 1 for row in rows) for column in range(dimension)
                )
                pair_columns = [
                    tuple(
                        column
                        for column in range(dimension)
                        if first[column] != second[column]
                    )
                    for first, second in combinations(rows, 2)
                ]
                for weights in product((1, 2, 5), repeat=dimension):
                    counts["weighted_multisets"] += 1
                    by_dimension[str(dimension)] += 1
                    mass = sum(weights)
                    aligned = weights[0]
                    distances = [
                        sum(weights[column] for column in columns)
                        for columns in pair_columns
                    ]
                    direct_total = sum(distances)
                    collision_total = sum(
                        weights[column]
                        * plus_counts[column]
                        * (size - plus_counts[column])
                        for column in range(dimension)
                    )
                    capacity = (size * size // 4) * (mass - aligned)
                    require(
                        direct_total == collision_total,
                        "packing",
                        "pair collision identity",
                    )
                    require(
                        collision_total <= capacity,
                        "packing",
                        "balanced collision capacity",
                    )
                    if len(set(indices)) < size:
                        counts["multisets_with_duplicate_rows"] += 1

                    if size >= 2:
                        minimum = min(distances)
                        maximum_inner = mass - 2 * minimum
                        pair_count = size * (size - 1) // 2
                        require(
                            pair_count * minimum <= direct_total,
                            "packing",
                            "minimum pair distance",
                        )
                        require(
                            size * (size - 1) * (mass - maximum_inner) <= 4 * capacity,
                            "packing",
                            "parity packing inequality",
                        )
                        if maximum_inner >= aligned:
                            counts["hypothesis_E_less_than_w_not_satisfied"] += 1
                            continue
                        thresholds = (
                            Fraction(maximum_inner),
                            Fraction(maximum_inner + aligned, 2),
                        )
                    else:
                        thresholds = (Fraction(-mass - 1), Fraction(2 * aligned - 1, 2))
                    counts["admissible_weighted_multisets"] += 1
                    if size == 0:
                        counts["admissible_empty_multisets"] += 1
                    if size == 1:
                        counts["admissible_singleton_multisets"] += 1
                    for threshold in thresholds:
                        counts["admissible_threshold_checks"] += 1
                        require(
                            threshold < aligned, "packing", "strict aligned surplus"
                        )
                        require(
                            all(
                                mass - 2 * distance <= threshold
                                for distance in distances
                            ),
                            "packing",
                            "pairwise hypothesis",
                        )
                        require(
                            size * (aligned - threshold) <= mass - threshold,
                            "packing",
                            "weighted sign packing bound",
                        )
                        require(
                            size * (size - 1) * (mass - threshold) <= 4 * capacity,
                            "packing",
                            "threshold parity packing inequality",
                        )
                        if size > 1 and size % 2:
                            counts["odd_size_sharper_bound_checks"] += 1
                            require(
                                size * (aligned - threshold) <= mass - aligned,
                                "packing",
                                "odd sharper bound",
                            )
                        if threshold < 0:
                            counts["negative_E_checks"] += 1
                            if size > 1 and "negative_E" not in examples:
                                examples["negative_E"] = {
                                    "rows": rows,
                                    "weights": weights,
                                    "E": str(threshold),
                                    "K": size,
                                }
                        if (
                            size > 1
                            and size * (aligned - threshold) == mass - threshold
                        ):
                            counts["nontrivial_equality_cases"] += 1
    return {
        "range": (
            "dimensions 1..4; K=0..6; all row multisets aligned at +1 in coordinate 0"
        ),
        "coordinate_weights": [1, 2, 5],
        "method": (
            "direct weighted pair distances = coordinate disagreement collision counts"
        ),
        "counts": dict(sorted(counts.items())),
        "weighted_multisets_by_dimension": dict(sorted(by_dimension.items())),
        "examples": examples,
    }


# Coefficients are supplied independently of the rational root descriptions,
# in increasing powers of X.  In a pure power the last entry is its primitive
# factor's scalar c, used only for an additional multiplicity divisibility check.
POLYNOMIALS = (
    ("x(x+1)", (0, 1, 1), ((Fraction(0), 1), (Fraction(-1), 1)), None),
    ("x^2(x+1)", (0, 0, 1, 1), ((Fraction(0), 2), (Fraction(-1), 1)), None),
    ("x(x-2)", (0, -2, 1), ((Fraction(0), 1), (Fraction(2), 1)), None),
    (
        "(2x-1)^2(3x+1)",
        (1, -1, -8, 12),
        ((Fraction(1, 2), 2), (Fraction(-1, 3), 1)),
        None,
    ),
    ("x(x-6)", (0, -6, 1), ((Fraction(0), 1), (Fraction(6), 1)), None),
    (
        "(x-1)^2(x+4)^3",
        (64, -80, -20, 25, 10, 1),
        ((Fraction(1), 2), (Fraction(-4), 3)),
        None,
    ),
    ("x^2", (0, 0, 1), ((Fraction(0), 2),), 1),
    ("(x-2)^3", (-8, 12, -6, 1), ((Fraction(2), 3),), 1),
    ("3(2x-1)^4", (3, -24, 72, -96, 48), ((Fraction(1, 2), 4),), 3),
)


################################################################
def evaluate(coefficients: tuple[int, ...], x: int) -> int:
    """Evaluate a polynomial stored in increasing degree order."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * x + coefficient
    return result


################################################################
def polynomial_replay() -> dict[str, object]:
    """Check valuations of nonzero polynomial values on the integer grid."""
    counts: Counter[str] = Counter()
    per_polynomial: dict[str, object] = {}
    examples: dict[str, object] = {}
    primes = (2, 3, 5, 7)
    multipliers = (-12, -1, 1, 2, 6, 30)
    factorial_valuations = {
        (prime, n): valuation(factorial(n), prime)
        for prime in primes
        for n in range(1, 25)
    }
    for name, coefficients, roots, pure_constant in POLYNOMIALS:
        local: Counter[str] = Counter()
        degree = len(coefficients) - 1
        leading = coefficients[-1]
        values = {}
        require(
            sum(multiplicity for _, multiplicity in roots) == degree,
            "polynomial",
            ("degree", name),
        )
        for x in range(-64, 65):
            direct = evaluate(coefficients, x)
            factored = leading * prod(
                (Fraction(x) - root) ** multiplicity for root, multiplicity in roots
            )
            local["polynomial_value_checks"] += 1
            require(
                direct == factored, "polynomial", ("independent factorization", name, x)
            )
            if direct == 0:
                local["integer_roots_excluded"] += 1
            else:
                values[x] = direct
        if len(roots) == 1:
            require(
                Fraction(1, roots[0][1]) - Fraction(1, degree) == 0,
                "polynomial",
                "pure-power surplus is zero",
            )
            local["singleton_boundary_cases"] += 1

        constants = {}
        for prime in primes:
            separations = {
                (i, j): valuation(root_i - root_j, prime)
                for i, (root_i, _) in enumerate(roots)
                for j, (root_j, _) in enumerate(roots)
                if i != j
            }
            # Empty maximum is explicitly defined only for the separate
            # singleton boundary test; C9.4 itself assumes >=2 distinct roots.
            root_separation = max((0, *separations.values()))
            leading_valuation = valuation(leading, prime)
            distances = {}
            value_valuations = {}
            choices = {}
            for x, direct in values.items():
                current = tuple(
                    valuation(Fraction(x) - root, prime) for root, _ in roots
                )
                direct_valuation = valuation(direct, prime)
                distances[x] = current
                value_valuations[x] = direct_valuation
                maximizers = tuple(
                    i for i, distance in enumerate(current) if distance == max(current)
                )
                choices[x] = maximizers
                local["direct_valuation_identity_checks"] += 1
                require(
                    direct_valuation
                    == leading_valuation
                    + sum(
                        multiplicity * current[i]
                        for i, (_, multiplicity) in enumerate(roots)
                    ),
                    "polynomial",
                    ("valuation factorization", name, prime, x),
                )
                if len(maximizers) > 1:
                    local["tied_closest_root_points"] += 1
                if max(current) < 0:
                    local["negative_closest_root_valuations"] += 1
                for chosen in maximizers:
                    for other in range(len(roots)):
                        if other == chosen:
                            continue
                        local["other_root_separation_checks"] += 1
                        require(
                            current[other]
                            <= separations[chosen, other]
                            <= root_separation,
                            "polynomial",
                            ("other root separation", name, prime, x),
                        )
                    require(
                        direct_valuation
                        <= roots[chosen][1] * current[chosen]
                        + leading_valuation
                        + degree * root_separation,
                        "polynomial",
                        "closest root upper bound",
                    )
                if pure_constant is not None and pure_constant % prime:
                    local["pure_power_valuation_multiple_checks"] += 1
                    require(
                        direct_valuation % degree == 0,
                        "polynomial",
                        "primitive pure-power multiplicity",
                    )

            # Compute each actual integer-difference valuation directly once.
            difference_valuations = {
                (x, y): valuation(x - y, prime) for x, y in combinations(values, 2)
            }
            local["direct_difference_valuations"] += len(difference_valuations)
            for multiplier in multipliers:
                scalar_valuation = valuation(multiplier, prime)
                correction = max(
                    0, leading_valuation + degree * root_separation - scalar_valuation
                )
                constants[f"p={prime},s={multiplier}"] = correction
                if root_separation > 0:
                    local["bad_prime_collision_parameter_contexts"] += 1
                for n in range(1, 25):
                    factorial_value = factorial_valuations[prime, n]
                    numerator = factorial_value - correction
                    eligible = tuple(
                        x
                        for x in values
                        if value_valuations[x] >= scalar_valuation + factorial_value
                    )
                    local["local_divisibility_contexts"] += 1
                    local["eligible_integer_contexts"] += len(eligible)
                    if numerator < 0:
                        local["negative_threshold_contexts"] += 1
                    for tie_order in ("forward", "reverse"):
                        groups: dict[int, list[int]] = defaultdict(list)
                        for x in eligible:
                            chosen = choices[x][0 if tie_order == "forward" else -1]
                            multiplicity = roots[chosen][1]
                            local["single_integer_lower_bound_checks"] += 1
                            require(
                                multiplicity * distances[x][chosen] >= numerator,
                                "polynomial",
                                ("factorial root lower bound", name, prime, x, n),
                            )
                            groups[chosen].append(x)
                        for chosen, members in groups.items():
                            multiplicity = roots[chosen][1]
                            for x, y in combinations(members, 2):
                                actual = difference_valuations[x, y]
                                local["same_color_pair_lower_bound_checks"] += 1
                                require(
                                    multiplicity * actual >= numerator,
                                    "polynomial",
                                    (
                                        "same-root difference",
                                        name,
                                        prime,
                                        x,
                                        y,
                                        multiplier,
                                        n,
                                        tie_order,
                                    ),
                                )
                                if numerator < 0:
                                    local["negative_threshold_pair_checks"] += 1
                                    examples.setdefault(
                                        "negative_threshold",
                                        {
                                            "polynomial": name,
                                            "p": prime,
                                            "s": multiplier,
                                            "N": n,
                                            "x": x,
                                            "y": y,
                                            "root": str(roots[chosen][0]),
                                            "C_p": correction,
                                            "threshold": str(
                                                Fraction(numerator, multiplicity)
                                            ),
                                            "actual_difference_valuation": actual,
                                        },
                                    )
                                if len(choices[x]) > 1 or len(choices[y]) > 1:
                                    local["pair_checks_involving_a_tie"] += 1
                                    examples.setdefault(
                                        "tied_pair",
                                        {
                                            "polynomial": name,
                                            "p": prime,
                                            "s": multiplier,
                                            "N": n,
                                            "x": x,
                                            "y": y,
                                            "tie_order": tie_order,
                                            "root": str(roots[chosen][0]),
                                            "threshold": str(
                                                Fraction(numerator, multiplicity)
                                            ),
                                            "actual_difference_valuation": actual,
                                        },
                                    )
                                if numerator == multiplicity * actual:
                                    local["pair_bound_equalities"] += 1
        counts.update(local)
        per_polynomial[name] = {
            "counts": dict(sorted(local.items())),
            "C_p_by_s": constants,
        }
    return {
        "integer_range": [-64, 64],
        "primes": primes,
        "s_values": multipliers,
        "factorial_anchors_N": [1, 24],
        "tie_orders": ["forward", "reverse"],
        "premise": "v_p(P(x)) >= v_p(s) + v_p(N!), with P(x) != 0",
        "scope": (
            "six multi-root polynomials; three pure powers tested separately with A_p=0"
        ),
        "counts": dict(sorted(counts.items())),
        "examples": examples,
        "per_polynomial": per_polynomial,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the independent replay and assertion counts with a source hash."""
    arithmetic = arithmetic_replay()
    packing = packing_replay()
    polynomial = polynomial_replay()
    summary = {
        "status": "PASS",
        "independent_source_sha256": hashlib.sha256(
            Path(__file__).read_bytes()
        ).hexdigest(),
        "arithmetic": arithmetic,
        "packing": packing,
        "polynomial": polynomial,
        "assertion_counts": dict(sorted(ASSERTIONS.items())),
        "total_assertions": sum(ASSERTIONS.values()),
        "limitation": (
            "Finite exact checks only; no proof certification or "
            "Brocard search-range extension."
        ),
    }
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
