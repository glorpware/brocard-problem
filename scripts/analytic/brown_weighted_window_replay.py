"""Finite exact controls for the sliding-window and repeated-root manuscripts.

The step weights are rational surrogates, not numerical evidence for an
asymptotic Brown count. No assertion is disabled under Python -O.
"""

# --- Imports --- #
import json
from collections.abc import Sequence
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import isqrt, lcm, prod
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
def primitives(steps: Steps, a: Q) -> tuple[Q, Q]:
    """Integral of f^2 and integral of the square of its primitive."""
    norm, energy, prefix = Q(0), Q(0), Q(0)
    for left, right, weight in steps:
        width = right - left
        norm += width * weight**2
        energy += (
            width * prefix**2 + prefix * weight * width**2 + weight**2 * width**3 / 3
        )
        prefix += width * weight
    require(steps[0][0] == 0 and steps[-1][1] == a, "step support")
    return norm, energy


################################################################
def sweep(points: Sequence[Q], steps: Steps, r: Q) -> Q:
    """Integral over anchors of the square of the truncated weighted sum."""
    events: dict[Q, Q] = {}
    for y in points:
        for left, right, weight in steps:
            end = min(right, r)
            if end <= left:
                continue
            events[y - end] = events.get(y - end, Q(0)) + weight
            events[y - left] = events.get(y - left, Q(0)) - weight
    area = Q(0)
    height = Q(0)
    previous = None
    for t, change in sorted(events.items()):
        if previous is not None:
            area += (t - previous) * height**2
        height += change
        previous = t
    require(height == 0, "unclosed sweep")
    return area


################################################################
# Both orders of each point pair matter at each fixed edge.
def integrated_sweep(points: Sequence[Q], steps: Steps, a: Q) -> Q | int:
    """Exact trapezoids: all crossings of fixed and moving interval ends."""
    edges = {Q(0), a}
    for left, right, _ in steps:
        edges.update((left, right))
    fixed = tuple(edges)
    for y in points:
        for z in points:
            for edge in fixed:
                value = y - z + edge
                if 0 < value < a:
                    edges.add(value)
    ordered_edges = sorted(edges)
    return sum(
        (right - left) * (sweep(points, steps, left) + sweep(points, steps, right)) / 2
        for left, right in pairwise(ordered_edges)
    )


################################################################
# The independent integral includes every ordered pair of points and steps.
def pair_integral(points: Sequence[Q], steps: Steps, a: Q) -> Q:
    """Independent pairwise integration, with no truncation sweep."""
    answer = Q(0)
    for y in points:
        for z in points:
            for lo, hi, f in steps:
                for l2, h2, g in steps:
                    left = max(y - hi, z - h2)
                    right = min(y - lo, z - l2)
                    if left < right:
                        answer += (
                            f
                            * g
                            * (right - left)
                            * (a - max(y, z) + (left + right) / 2)
                        )
    return answer


################################################################
def sliding_replay() -> dict[str, object]:
    """Compare sweep and pair integrals for seeded point sets."""
    rng = Random(20261211)
    a = Q(1)
    shapes = [(1,), (3, 1), (3, 2, 1, 0), (0, 1, 2, 3)]
    cases = 0
    ratios = []
    for shape in shapes:
        steps = [
            (Q(i, len(shape)), Q(i + 1, len(shape)), Q(w)) for i, w in enumerate(shape)
        ]
        norm, energy = primitives(steps, a)
        ratios.append(str(energy / norm))
        for size in range(0, 9):
            for _ in range(15):
                points = sorted(Q(v, 12) for v in rng.sample(range(49), size))
                sweep_total = integrated_sweep(points, steps, a)
                pairs = pair_integral(points, steps, a)
                require(sweep_total == pairs, "layer/pair integration mismatch")
                span = max(points) - min(points) if points else Q(0)
                require(
                    sweep_total * (span + a) >= size**2 * energy,
                    "integrated Cauchy bound",
                )
                cases += 1
    return {"cases": cases, "step_shapes": shapes, "exact_primitive_ratios": ratios}


################################################################
def primes_through(n: int) -> list[int]:
    """List primes through the inclusive upper bound by sieving."""
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p : n + 1 : p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


################################################################
def factorial_valuation(n: int, p: int) -> int:
    """Compute the exponent of p in n! by summing floor quotients."""
    result = 0
    while n:
        n //= p
        result += n
    return result


################################################################
# Use one window for all three tests so their endpoint conventions coincide.
def band_replay() -> dict[str, object]:
    """Compare prime bands with direct factorial valuations at window endpoints."""
    ps = primes_through(1024)
    windows = selected = endpoint_pairs = 0
    for n in range(32, 513):
        for h in sorted({0, 1, 2, n // 16, n // 8, n // 3, n}):
            # This finite replay additionally ensures p^2>n+h throughout
            # each selected band, even for these deliberately small anchors.
            kmax = min(n // (2 * max(h, 1)), isqrt(n + h) - 1)
            bands = {
                p: k
                for k in range(1, kmax + 1)
                for p in ps
                if k * p <= n and (k + 1) * p > n + h and p * p > n + h
            }
            direct = {
                p: factorial_valuation(n, p)
                for p in ps
                if p * p > n + h
                and 1 <= factorial_valuation(n, p) <= kmax
                and factorial_valuation(n, p) == factorial_valuation(n + h, p)
            }
            require(bands == direct, "prime-band membership mismatch")
            for p, k in bands.items():
                require(
                    all(
                        factorial_valuation(i, p) == k
                        for i in {n, n + h, (2 * n + h) // 2}
                    ),
                    "valuation not stable",
                )
                selected += 1
            for k in range(1, kmax + 1):
                # The exact half-open band includes the upper endpoint and
                # excludes the lower, even when either is an integer.
                lo, hi = (n + h) // (k + 1), n // k
                require(
                    all(
                        k * p <= n and (k + 1) * p > n + h
                        for p in range(lo + 1, hi + 1)
                    ),
                    "endpoint error",
                )
                require(
                    (k + 1) * lo <= n + h and k * (hi + 1) > n, "endpoint strictness"
                )
                endpoint_pairs += 1
            windows += 1
    return {
        "windows": windows,
        "selected_prime_occurrences": selected,
        "endpoint_pairs": endpoint_pairs,
        "anchor_range": [32, 512],
        "prime_limit": 1024,
    }


################################################################
def valuation(x: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    require(x != 0, "zero valuation input")
    out = 0
    while x % p == 0:
        x //= p
        out += 1
    return out


################################################################
# Each sample depends on the root set at this shape, prime and exact depth.
def collision_replay() -> dict[str, object]:
    """Test the collision bound for repeated roots at good primes."""
    rng = Random(1701)
    shapes = [
        ((0, 2), (-1, 1), (1, 1)),
        ((0, 3), (1, 1)),
        ((0, 2), (1, 3), (2, 1)),
        ((0, 2), (1, 3)),
    ]
    trials = omitted_cases = 0
    for shape in shapes:
        d = sum(e for _, e in shape)
        for p in (3, 5, 7):
            require(len({r % p for r, _ in shape}) == len(shape), "bad test prime")
            for k in range(1, 5):
                dk = sum(e for _, e in shape if k % e == 0)
                xs = [
                    x
                    for x in range(3, p ** (k + 1) + 3)
                    if valuation(prod((x - r) ** e for r, e in shape), p) == k
                ]
                require(bool(xs) == bool(dk), "root availability mismatch")
                if dk < d:
                    omitted_cases += 1
                if not xs:
                    continue
                for _ in range(20):
                    points = rng.sample(xs, rng.randint(1, min(9, len(xs))))
                    occup = {r: 0 for r, e in shape if k % e == 0}
                    for x in points:
                        labels = [(r, e) for r, e in shape if (x - r) % p == 0]
                        require(len(labels) == 1, "label uniqueness")
                        r, e = labels[0]
                        require(
                            k % e == 0 and valuation(x - r, p) == k // e,
                            "exact valuation label",
                        )
                        occup[r] += 1
                    actual = 2 * sum(
                        valuation(x - y, p) for x, y in combinations(points, 2)
                    )
                    local = k * sum(
                        Q(occup[r] * (occup[r] - 1), e) for r, e in shape if k % e == 0
                    )
                    K = len(points)
                    require(
                        actual >= local >= k * (Q(K * K, dk) - K),
                        "weighted collision inequality",
                    )
                    trials += 1
    return {
        "trials": trials,
        "omitted_label_cases": omitted_cases,
        "shapes": shapes,
        "primes": [3, 5, 7],
        "valuation_range": [1, 4],
    }


################################################################
def period_replay() -> list[dict[str, object]]:
    """Average the multiplicity gain over each complete period."""
    patterns = [(2, 1, 1), (3, 1), (2, 3, 1), (1, 1), (2, 3, 4, 1)]
    result = []
    for es in patterns:
        d = sum(es)
        period = lcm(*es)
        mean = (
            sum(
                (
                    Q(1, sum(e for e in es if k % e == 0)) - Q(1, d)
                    for k in range(1, period + 1)
                ),
                Q(0),
            )
            / period
        )
        result.append({"multiplicities": es, "period": period, "mean_gain": str(mean)})
    require(result[0]["mean_gain"] == "1/8", "doubled Pell mean")
    require(result[3]["mean_gain"] == "0", "simple roots have no surplus")
    return result


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the weighted window and repeated-root checks as JSON."""
    print(
        json.dumps(
            {
                "sliding": sliding_replay(),
                "stable_bands": band_replay(),
                "multiplicity": collision_replay(),
                "periods": period_replay(),
                "status": "all exact finite checks passed",
            },
            sort_keys=True,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
