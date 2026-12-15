"""Regenerate the 230 integer heights of C10.59 with a fixed-point search.

Run nice -n 19 ionice -c3 python3 -I scripts/analytic/spline_search.py.
The search only proposes a witness. The moment bounds and the independent
checks in signed_spline.py do not assume it converges or finds an optimum.
"""

# --- Imports --- #
import json
import runpy
from collections.abc import Sequence
from math import isqrt
from operator import mul
from pathlib import Path

# --- Configuration --- #

# -- Initial profile and scales -- #
SEED = Path(__file__).with_name("signed_rank_kernel.py")
INPUT_SCALE = 10**6
LIFT_SCALE = 10**4
OUTPUT_SCALE = 10**5
SCORE_SCALE = 10**15
PRECISION = 10**14

# -- Fixed schedule -- #
LENGTHS = (74, 82, 92)
REGULARIZATION = 5
ACTIVE_RADIUS = 1000
STEP_DIVISORS = (1, 2, 3, 5, 8, 16, 32, 64, 128, 256)


# --- Moments --- #


################################################################
def moments(half: list[int]) -> tuple[list[int], int, int, int]:
    """Return lags, height sum, three times the norm and thirty times the cap."""
    values = half + half[-2::-1]
    lags = [sum(map(mul, values, values[k:], strict=False)) for k in range(len(values))]
    norm = 2 * lags[0] + lags[1]
    cap = 14 * lags[0] + 61 * abs(lags[1])
    cap += 60 * sum(k * abs(a) for k, a in enumerate(lags[2:], 2))
    return lags, sum(values), norm, cap


################################################################
def score(half: list[int]) -> int:
    """Rank trial profiles by the scaled lower bound, rounded down."""
    _, total, norm, cap = moments(half)
    return 90 * total**4 * SCORE_SCALE // (4 * norm * cap)


# --- Linear system --- #


################################################################
def solve(rows: list[list[int]], rhs: list[int]) -> list[int]:
    """Eliminate in place with downward rounding at fixed precision."""
    n = len(rows)
    for i, row in enumerate(rows):
        pivot = row[i]
        if pivot <= 0:
            raise ArithmeticError(f"nonpositive pivot at {i}")
        for j in range(i + 1, n):
            target = rows[j]
            if target[i] == 0:
                continue
            scale = target[i] * PRECISION // pivot
            pairs = zip(target[i + 1 :], row[i + 1 :], strict=True)
            target[i + 1 :] = [x - scale * y // PRECISION for x, y in pairs]
            rhs[j] -= scale * rhs[i] // PRECISION
    result = [0] * n
    for i in reversed(range(n)):
        tail = sum(map(mul, rows[i][i + 1 :], result[i + 1 :], strict=True))
        result[i] = (rhs[i] - tail) // rows[i][i]
    return result


################################################################
def add_curvature(
    rows: list[list[int]], delta: list[int], numerator: int, denominator: int
) -> None:
    """Add a multiple of a rank-one matrix in the lower triangle."""
    for i, value in enumerate(delta):
        if value == 0:
            continue
        row = rows[i]
        factor = numerator * value
        for k, entry in enumerate(delta[: i + 1]):
            if entry:
                row[k] += factor * entry // denominator


# --- Proposal step --- #


################################################################
def changes(values: list[int], multiplicities: list[int], k: int) -> list[int]:
    """Differentiate lag k with respect to the independent left heights."""
    delta = []
    for i, copies in enumerate(multiplicities):
        left = values[i - k] if k <= i else 0
        right = values[i + k] if i + k < len(values) else 0
        delta.append(copies * (left + right))
    return delta


################################################################
def direction(half: list[int], resolution: int) -> list[int]:
    """Approximate a descent step on minus the logarithm of the cap ratio.

    Use sqrt(a² + e²) to smooth the sign of a lag a. For small lags keep
    its curvature term as well. Use a positive diagonal for the rest.
    """
    lags, total, norm, cap = moments(half)
    n = len(half)
    values = half + half[-2::-1]
    copies = [2] * (n - 1) + [1]
    energy = lags[0]
    epsilon = energy // resolution
    gradient = [-4 * energy * c * PRECISION // total for c in copies]
    rows = [[0] * n for _ in copies]
    for i, count in enumerate(copies):
        rows[i][i] = REGULARIZATION * count * PRECISION
    for k, a in enumerate(lags):
        delta = changes(values, copies, k)
        length = isqrt(a * a + epsilon * epsilon)
        sign = a * PRECISION // length if length else 0
        norm_weight = (2, 1)[k] if k < 2 else 0
        cap_weight = (14, 61)[k] if k < 2 else 60 * k
        scale = PRECISION * norm_weight * energy // norm
        scale += sign * cap_weight * energy // cap
        pairs = zip(gradient, delta, strict=True)
        gradient = [x + scale * y for x, y in pairs]
        if k and abs(a) < epsilon * ACTIVE_RADIUS:
            numerator = PRECISION * cap_weight * energy * epsilon**2
            add_curvature(rows, delta, numerator, cap * length**3)
    for i in range(n):
        for j in range(i):
            rows[j][i] = rows[i][j]
    return solve(rows, [-x for x in gradient])


################################################################
def search(half: list[int], stages: Sequence[int], attempts: int) -> list[int]:
    """Try several step lengths, restarting each stage at the best profile."""
    best_score = score(half)
    best = half
    for stage in stages:
        current = best
        current_score = best_score
        for attempt in range(attempts):
            delta = direction(current, 10**stage)
            trials = []
            for divisor in STEP_DIVISORS:
                pairs = zip(current, delta, strict=True)
                proposal = [x + 4 * step // divisor for x, step in pairs]
                trials.append((score(proposal), proposal))
            value, candidate = max(trials)
            if value > best_score:
                best = candidate
                best_score = value
            if attempt > 0 and value < current_score:
                break
            current = candidate
            current_score = value
    return best


# --- Generation --- #


################################################################
def interpolate(half: list[int]) -> list[int]:
    """Refine the mesh by 5/2 outward from the center, using zero beyond the end."""
    padded = [*reversed(half), 0, 0]
    result = []
    for i in range((5 * len(half) + 1) // 2):
        j, t = divmod(2 * i, 5)
        value = (5 - t) * padded[j] + t * padded[j + 1]
        result.append(value * LIFT_SCALE // 5)
    return result[::-1]


################################################################
def generate() -> list[int]:
    """Start at the C10.3 heights, extend the tails and refine once."""
    seed = runpy.run_path(str(SEED))["HALF"]
    half = search([int(x) * INPUT_SCALE for x in seed], range(4, 11), 10)
    for length in LENGTHS:
        extended = [0] * (length - len(half)) + half
        half = search(extended, range(5, 12), 16)
    refined = search(interpolate(half), range(6, 12), 10)
    center = refined[-1]
    return [(x * OUTPUT_SCALE + center // 2) // center for x in refined]


# --- Entry point --- #


################################################################
def main() -> None:
    """Write JSON to standard output with ten heights per line."""
    half = generate()
    lines = []
    for start in range(0, len(half), 10):
        group = half[start : start + 10]
        lines.append("  " + json.dumps(group)[1:-1])
    print("[\n" + ",\n".join(lines) + "\n]")


if __name__ == "__main__":
    main()
