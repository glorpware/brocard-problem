"""Exact finite controls for symmetric gap packing and multiplicity layers.

All tests use rational/integer arithmetic; no numerical PNT or asymptotic
claim is inferred from them. Checks remain active under Python -O.
"""

# --- Imports --- #
import json
from collections.abc import Sequence
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod
from random import Random

# --- Types --- #
type Steps = Sequence[tuple[Q, Q, Q]]


# --- Helpers --- #


################################################################
def require(condition: bool, label: str) -> None:
    """Raise a labeled error if a finite check fails."""
    if not condition:
        raise ValueError(label)


################################################################
def dot(a: tuple[Q, ...], b: tuple[Q, ...], masses: tuple[int, ...]) -> Q:
    """Compute the inner product with each label weighted by its multiplicity."""
    return sum((m * x * y for m, x, y in zip(masses, a, b, strict=False)), Q(0))


################################################################
def centered(label: int, masses: tuple[int, ...]) -> tuple[Q, ...]:
    """Center a label indicator after dividing by its mass."""
    d = sum(masses)
    return tuple(Q(int(i == label), m) - Q(1, d) for i, m in enumerate(masses))


################################################################
def projection(k: int, masses: tuple[int, ...]) -> tuple[Q, ...] | None:
    """Project onto the labels whose multiplicities divide k, if any."""
    d = sum(masses)
    dk = sum(m for m in masses if k % m == 0)
    if not dk:
        return None
    return tuple(Q(int(k % m == 0), dk) - Q(1, d) for m in masses)


################################################################
def projection_replay() -> dict[str, object]:
    """Check Gram entries and projections for the chosen multiplicity patterns."""
    shapes = ((1, 1), (2, 1, 1), (2, 3, 1), (3, 3, 1, 1), (4, 2, 1, 1, 1), (2, 3))
    pairs = labels = empty = weighted = 0
    for masses in shapes:
        d = sum(masses)
        rows = [centered(i, masses) for i in range(len(masses))]
        for i, j in product(range(len(masses)), repeat=2):
            require(
                dot(rows[i], rows[j], masses) == Q(int(i == j), masses[i]) - Q(1, d),
                "centered Gram",
            )
            pairs += 1
        for k in range(1, 25):
            allowed = [i for i, m in enumerate(masses) if k % m == 0]
            h = projection(k, masses)
            if not allowed:
                require(h is None, "empty degree")
                empty += 1
                continue
            if h is None:
                raise ValueError("missing projection for allowed labels")
            dk = sum(masses[i] for i in allowed)
            eta = Q(1, dk) - Q(1, d)
            require(dot(h, h, masses) == eta, "projection norm")
            for i in allowed:
                require(dot(rows[i], h, masses) == eta, "common projection")
                labels += 1
            for i, j in product(allowed, repeat=2):
                # Unequal rational weights; includes the same-label case
                # and the case where some available labels are unoccupied.
                r = tuple(
                    Q(2, 7) * a + Q(5, 7) * b
                    for a, b in zip(rows[i], rows[j], strict=False)
                )
                require(
                    dot(r, h, masses) == eta and dot(r, r, masses) >= eta,
                    "weighted projection",
                )
                weighted += 1
    return {
        "gram_pairs": pairs,
        "eligible_labels": labels,
        "empty_label_cases": empty,
        "weighted_projections": weighted,
        "patterns": shapes,
        "k_range": [1, 24],
    }


################################################################
def valuation(x: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    require(x != 0, "zero valuation input")
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


################################################################
def label_of(
    x: int, p: int, shape: tuple[tuple[int, int], ...]
) -> tuple[int, int | None]:
    """Return the product valuation and the active root index, if any."""
    v = [valuation(x - root, p) for root, _ in shape]
    active = [j for j, e in enumerate(v) if e]
    require(len(active) <= 1, "non-good prime")
    k = sum(e * m for e, (_, m) in zip(v, shape, strict=False))
    return k, active[0] if active else None


################################################################
def direct_layer_dot(
    k: int, i: int | None, other_depth: int, j: int | None, masses: tuple[int, ...]
) -> Q:
    """Sum centered inner products over the padded valuation layers."""
    if not k or not other_depth:
        return Q(0)
    if i is None or j is None:
        raise ValueError("positive depth without a label")
    # Explicit padded layers, independent of the closed min formula.
    a = centered(i, masses)
    b = centered(j, masses)
    zero = (Q(0),) * len(masses)
    return sum(
        (
            dot(a if t <= k else zero, b if t <= other_depth else zero, masses)
            for t in range(1, max(k, other_depth) + 1)
        ),
        Q(0),
    )


################################################################
# The diagonal and pair controls must use the same labels at each good prime.
def arithmetic_replay() -> dict[str, object]:
    """Compare padded layer sums with the closed overlap formula."""
    shapes = (
        ((0, 2), (-1, 1), (1, 1)),
        ((0, 3), (1, 1)),
        ((0, 2), (1, 3), (2, 1)),
        ((0, 2), (1, 3)),
    )
    pairs = diagonals = bad_skipped = 0
    rng = Random(1702)
    for shape in shapes:
        masses = tuple(m for _, m in shape)
        d = sum(masses)
        roots = {r for r, _ in shape}
        xs = [x for x in range(-60, 61) if x not in roots]
        for p in (2, 3, 5, 7, 11):
            if len({r % p for r in roots}) != len(roots):
                bad_skipped += 1
                continue
            data = {x: label_of(x, p, shape) for x in xs}
            for x, (k, label) in data.items():
                if k and label is None:
                    raise ValueError("missing active root")
                rad = prod(x - r for r, _ in shape)
                require(
                    valuation(rad, p)
                    == (Q(k, masses[label]) if label is not None else 0),
                    "radical-factor diagonal identity",
                )
                require(
                    direct_layer_dot(k, label, k, label, masses)
                    == valuation(rad, p) - Q(k, d),
                    "diagonal from radical",
                )
                diagonals += 1
            for _ in range(250):
                x, y = rng.sample(xs, 2)
                k, i = data[x]
                other_depth, j = data[y]
                mn = min(k, other_depth)
                match = Q(mn, masses[i]) if mn and i is not None and i == j else Q(0)
                closed = match - Q(mn, d)
                require(
                    direct_layer_dot(k, i, other_depth, j, masses) == closed,
                    "padded-layer overlap",
                )
                require(
                    match <= valuation(x - y, p), "same-label difference divisibility"
                )
                pairs += 1
    return {
        "padded_layer_pairs": pairs,
        "factor_diagonals": diagonals,
        "bad_prime_shape_pairs_skipped": bad_skipped,
        "x_range": [-60, 60],
        "primes": [2, 3, 5, 7, 11],
    }


################################################################
def step_partition(weights: tuple[int, ...]) -> list[tuple[Q, Q, Q]]:
    """Assign weights to equal subintervals of [-1, 1]."""
    m = len(weights)
    return [
        (Q(-1) + Q(2 * i, m), Q(-1) + Q(2 * (i + 1), m), Q(w))
        for i, w in enumerate(weights)
    ]


################################################################
def primitive_energy(steps: Steps) -> Q:
    """Integrate the squared centered primitive over the step intervals."""
    # (1/2) integral_{-1}^1 (total-2*primitive(r))^2 dr.
    total = sum((w * (b - a) for a, b, w in steps), Q(0))
    prefix = Q(0)
    energy = Q(0)
    for a, b, w in steps:
        width = b - a
        h = total - 2 * prefix
        energy += (
            h * h * width - 2 * h * w * width**2 + Q(4, 3) * w * w * width**3
        ) / 2
        prefix += w * width
    require(prefix == total and energy >= 0, "primitive energy")
    return energy


################################################################
# Each step can cross the sign split, so it contributes up to two intervals.
def signed_sweep(
    points: Sequence[Q],
    coefficients: Sequence[Q],
    steps: Steps,
    r: Q,
    split: Q,
    q0: Q,
    q1: Q,
) -> Q:
    """Integrate S_r(t)^2/q(t) exactly over anchor positions."""
    events = {split: Q(0)}
    for y, c in zip(points, coefficients, strict=False):
        for lo, hi, w in steps:
            # s_v(r)=-1 below r and +1 above r.
            for a, b, sign in ((lo, min(hi, r), -1), (max(lo, r), hi, 1)):
                if b <= a or not c or not w:
                    continue
                left, right = y - b, y - a
                value = c * w * sign
                events[left] = events.get(left, Q(0)) + value
                events[right] = events.get(right, Q(0)) - value
    height = area = Q(0)
    previous = None
    for t, change in sorted(events.items()):
        if previous is not None:
            area += (t - previous) * height**2 / (q0 if t <= split else q1)
        height += change
        previous = t
    require(height == 0, "unclosed signed sweep")
    return area


################################################################
# Every ordered point pair can introduce a crossing at every step boundary.
def integrated_sweep(
    points: Sequence[Q], coefficients: Sequence[Q], steps: Steps, split: Q, q0: Q, q1: Q
) -> Q:
    """Average signed sweep areas over the exact crossing intervals."""
    # Every ordering change of anchor endpoints, including the q split,
    # occurs at one of these rational r-values. Between them the area
    # is affine in r, so trapezoids are exact.
    edges = {Q(-1), Q(1)}
    fixed = {a for a, _, _ in steps} | {b for _, b, _ in steps}
    edges.update(fixed)
    for y in points:
        if -1 < y - split < 1:
            edges.add(y - split)
        for z in points:
            for v in fixed:
                r = y - z + v
                if -1 < r < 1:
                    edges.add(r)
    ordered_edges = sorted(edges)
    vals = [
        signed_sweep(points, coefficients, steps, r, split, q0, q1)
        for r in ordered_edges
    ]
    return sum(
        (
            (b - a) * (x + y) / 4
            for a, b, x, y in zip(
                ordered_edges, ordered_edges[1:], vals, vals[1:], strict=False
            )
        ),
        Q(0),
    )


################################################################
# Sum both orders of each point and step pair to include all cross terms.
def direct_pair_energy(
    points: Sequence[Q], coefficients: Sequence[Q], steps: Steps, split: Q, q0: Q, q1: Q
) -> Q:
    """Sum pair contributions by intersecting the translated intervals."""
    answer = Q(0)
    for y, c in zip(points, coefficients, strict=False):
        for z, d in zip(points, coefficients, strict=False):
            kernel = 1 - abs(y - z)
            for lo, hi, w in steps:
                for l2, h2, v in steps:
                    left = max(y - hi, z - h2)
                    right = min(y - lo, z - l2)
                    if left < right:
                        a = max(Q(0), min(right, split) - left)
                        b = (right - left) - a
                        answer += c * d * w * v * kernel * (a / q0 + b / q1)
    return answer


################################################################
def sliding_replay() -> dict[str, object]:
    """Compare signed sweep and pair energies on seeded point sets."""
    rng = Random(20261211)
    shapes = ((1,), (1, 3, 3, 1), (3, 2, 1, 0), (0, 1, 2, 3))
    cases = weighted_checks = signed_checks = 0
    for shape in shapes:
        steps = step_partition(shape)
        A = primitive_energy(steps)
        for size in range(0, 7):
            for trial in range(8):
                points = sorted(Q(v, 8) for v in rng.sample(range(33), size))
                coefs = (
                    [Q(1)] * size
                    if trial % 2 == 0
                    else [Q(rng.randint(-3, 4), 2) for _ in points]
                )
                left = (min(points) if points else Q(0)) - 1
                right = (max(points) if points else Q(0)) + 1
                split = (left + right) / 2
                q0, q1 = (Q(1), Q(1)) if trial % 4 < 2 else (Q(2), Q(3, 2))
                qmass = q0 * (split - left) + q1 * (right - split)
                sweep = integrated_sweep(points, coefs, steps, split, q0, q1)
                pairs = direct_pair_energy(points, coefs, steps, split, q0, q1)
                require(sweep == pairs, "signed integral vs direct pair kernel")
                require(
                    sweep * qmass >= sum(coefs) ** 2 * A, "weighted Cauchy inequality"
                )
                cases += 1
                weighted_checks += q0 != q1
                signed_checks += any(c < 0 for c in coefs)
    # Direct negative kernel control: the pointwise kernel is negative
    # at gaps in (1,2), but the integrated quadratic form is nonnegative.
    steps = step_partition((1,))
    require(
        direct_pair_energy([Q(0), Q(3, 2)], [Q(1), Q(1)], steps, Q(0), Q(1), Q(1))
        == Q(7, 2),
        "negative off-diagonal control",
    )
    return {
        "cases": cases,
        "nonconstant_q_cases": weighted_checks,
        "negative_coefficient_cases": signed_checks,
        "point_counts": [0, 6],
        "step_shapes": shapes,
    }


################################################################
def brown_replay() -> dict[str, object]:
    """Check the pair divisibilities and gap bound at known Brown indices."""
    known = []
    F = 1
    for n in range(1, 101):
        F *= n
        m = isqrt(F + 1)
        if m * m == F + 1:
            a = (m - 1) // 2
            x = a if a % 2 == 0 else -a - 1
            known.append((n, x, F // 4))
    require([n for n, _, _ in known] == [4, 5, 7], "known positive controls")
    checks = 0
    for (_i, u, T), (_j, v, U) in combinations(known, 2):
        for x, y in product((u, -u - 1), (v, -v - 1)):
            require(
                x * (x + 1) == T and y * (y + 1) == U and U % T == 0,
                "nested factorial roots",
            )
            a = gcd(T, x - y)
            b = gcd(T, x + y + 1)
            require(
                a * b == T and gcd(a, b) == 1 and 0 < a <= abs(x - y),
                "variable-anchor pair divisibility",
            )
            require(a * a <= 16 * U, "multiplicative gap bound")
            checks += 1
    return {
        "factorial_search_control_through": 100,
        "brown_indices": [n for n, _, _ in known],
        "signed_distinct_index_pairs": checks,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the symmetric packing checks as JSON."""
    print(
        json.dumps(
            {
                "projection": projection_replay(),
                "arithmetic": arithmetic_replay(),
                "sliding": sliding_replay(),
                "brown_control": brown_replay(),
                "status": "all exact finite checks passed",
            },
            sort_keys=True,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
