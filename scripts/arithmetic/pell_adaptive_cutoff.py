"""A6.34: exact certificate for the adaptive odd-valuation mass bound.

All numerical decisions below use integers or fractions. The program checks
bounds supplied by the written analytic argument, not the analytic theorems.
"""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from itertools import pairwise
from math import isqrt, prod

# Upper bound for log(2), certified below; exponentials are rounded outwards.
LOG2_UP = Q(693148, 10**6)
ROUND = 10**15
EPS = Q(1, 10**6)
# (lower log n, upper log n or None, fixed H bits or 0 for adaptive, grid)
SCHEDULE = (
    (7440, 7450, 0, 1200),
    (7450, 7500, 0, 1200),
    (7500, 7750, 0, 1200),
    (7750, 8000, 0, 1200),
    (8000, 8250, 12, 2400),
    (8250, 8750, 12, 2400),
    (8750, 9250, 11, 2400),
    (9250, None, 11, 2400),
)


def ceil(x: Q) -> int:
    """Return the least integer greater than or equal to the rational input."""
    return -(-x.numerator // x.denominator)


def ceil_root(x: Q, d: int) -> int:
    """Least nonnegative integer y with y**d >= x, by exact bisection."""
    assert x >= 0
    assert d > 0
    lo, hi = 0, 1 << ((max(1, ceil(x)).bit_length() + d - 1) // d)
    while lo < hi:
        m = (lo + hi) // 2
        if m**d >= x:
            hi = m
        else:
            lo = m + 1
    return lo


def log2_checks() -> None:
    """Verify the rational logarithm and exponential constants."""
    z = Q(1, 3)
    terms = 12
    low = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q())
    high = low + 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    assert Q(693, 1000) < low
    assert high < LOG2_UP < Q(7, 10)
    R = Q(55666305, 10**7)
    assert Q(1210961, 10000) ** 2 < Q(923, 100) ** 2 * R**3
    assert Q(8476, 10000) ** 2 * R < 4


@lru_cache(maxsize=100_000)
def expneg(x: Q) -> Q:
    """Upper bound exp(-x) for nonnegative rational x (positive Taylor terms)."""
    assert x >= 0
    k = x // LOG2_UP
    if k >= 140:
        return Q(1, 2**140)
    r = x - k * LOG2_UP
    term = total = Q(1)
    for i in range(1, 9):
        term *= r / i
        total += term
    return Q(ceil(Q(2**128, 2**k) / total), 2**128)


@lru_cache(None)
def constants(m: int, j: int, d: int, H: int) -> tuple[Q, Q, int, int, int]:
    """Uniform lower and upper derivative coefficients, then A,B,C."""
    v = prod(range(j, j + d))
    retain = Q(1, 2) if j < m else Q(1)
    expand = Q(3, 2) if j < m else Q(1)
    lam = retain * min(Q(v, 2 ** (j + d + 1)), Q(v * j, 2 ** (j + d + 2)))
    up = expand * Q(v * j, 2)
    # Higher derivative ratios <= H/P times this sum; P>=2^16 H.
    ratios = sum(
        (Q(prod(range(i, i + d)) * i, v * j) for i in range(j + 1, m + 1)), Q()
    )
    assert ratios <= 2**15
    if d == 1:
        return lam, up, 0, 0, ceil(1 / lam)
    D = 2**d
    # Arias de Reyna (19): A_d<8, B_d<6, C_d<11; Lemma 10 (14) for d=2.
    A = (
        2
        if d == 2
        else max(2 * (d + 2), ceil_root(8 ** (D // 2) * 2 * up / lam, D // 2))
    )
    B = ceil_root(6 ** (D - 2) * up**2 / lam * 2 ** (j + d) * H, D - 2)
    C = ceil_root(11 ** (D // 2) / lam, D // 2)
    return lam, up, A, B, C


def terms(
    m: int, j: int, a: Q, b: Q, d: int, H: int, t0: int
) -> list[tuple[Q, Q]] | None:
    """(coefficient at t0, exponential saving) for one weighted dyadic block.

    Each coefficient at t>=t0 is <= its listed value times (t/t0)^3.
    A uniform power 3 safely handles log factors and the harmonic pair loss.
    """
    _, up, A, B, C = constants(m, j, d, H)
    z = b * t0 + 1
    D = 2**d
    if d == 1:
        # Pure reciprocal phase with monotone derivative, magnitude <= 1/2.
        v = a * (j + Q(1, 2)) - 1
        if j < m or v <= 0 or up * 2 ** (j + 1) * H * expneg(v * t0) > Q(1, 2):
            return None
        s3 = 1 - j * b
        out = [(3 * z * z * ceil_root(2 * C * (1 + z), 2), s3 / 2), (2 * z * z * C, s3)]
    else:
        beta = Q(2, D)
        s1 = a / 2 if d == 2 else a / D
        s2 = (a * (j + Q(d, 2)) - 1) / (D - 2)
        s3 = (1 - j * b) * beta
        G1 = 16 if d == 2 else 4 + 6 * D
        G2 = 4 + Q(12 * (D - 2), d)
        out = [
            (z * min(G1, 3 * z) * ceil_root(Q(A), 2), s1 / 2),
            (z * min(G2, 3 * z) * ceil_root(Q(B), 2), s2 / 2),
            (3 * z * z * ceil_root(Q(2 * C) / (1 - beta), 2), s3 / 2),
            (2 * z * z * A, s1),
            (2 * z * z * B, s2),
            (2 * z * z * C, s3),
        ]
    # Diagonal pairs; removal of proper prime powers.
    out.extend([(6 * z * z, a / 8), (6 * z * z, a / 2)])
    return out


def mode_error(m: int, j: int, a: Q, b: Q, H: int, t0: int, eta: Q | None) -> Q | None:
    """Minimize rigorous upper error over derivative orders 1..7."""
    best = None
    count = Q(3, 2) * (b - a) + Q(2, t0)
    for d in range(1, 8):
        ts = terms(m, j, a, b, d, H, t0)
        shift = eta if eta is not None else Q(0)
        if ts is None or any((s - shift) * t0 < 3 for _, s in ts):
            continue
        # All positive terms are monotone after division by t:
        # base block count/t <= count, extra segments/t <= exp(eta*t)/t0.
        v = sum((c * expneg(s * t0) * count for c, s in ts), Q())
        if eta is not None:
            v += sum((c * expneg((s - eta) * t0) / t0 for c, s in ts), Q())
        if best is None or v < best:
            best = v
    return best


def coefficient(m: int, j: int, H: int, hbits: int) -> Q:
    """Compute the rational weight of mode j in the parity approximation."""
    e0 = Q(2, H + 1)
    B = Q(4, 3) * (1 + Q(7 * hbits, 20))
    factor: Q = (1 + e0) ** (j - 1) * (1 - e0) * 2 ** (m - j) / 2
    if j == 1:
        factor += B**m / 2
    return factor


def cell(r: int, a: Q, b: Q, H: int, hbits: int, t0: int) -> tuple[Q, int]:
    """Try full parity approximation or keeping the last floor term exact."""
    best = Q(0), 0
    for m in range(r, max(0, r - 2), -1):
        eta = None if m == r else 1 - r * a
        if eta is not None and eta >= a / 8:
            continue
        c0 = 1 - (1 + Q(2, H + 1)) ** m / 2
        assert c0 > 0
        main = c0 * ((1 - EPS) * (b - a) - 2 * EPS / t0)
        if main <= 0:
            continue
        loss = Q(0)
        for j in range(1, m + 1):
            err = mode_error(m, j, a, b, H, t0, eta)
            if err is None:
                loss = main + 1
                break
            loss += coefficient(m, j, H, hbits) * err
            if loss >= main:
                break
        value = main - loss
        if value > best[0]:
            best = value, m
    return best


def top_options(grid: int, t0: int, t1: int) -> list[tuple[Q, Q]]:
    """Direct upper-band options, each valid for t0 <= log n <= t1."""
    assert t0 <= t1
    options = [(Q(1), Q(0))]
    for i in range(98 * grid // 100, grid):
        a = Q(i, grid)
        eta = 1 - a
        if a * t0 < 100 or eta * t0 < 6:
            continue
        # E_theta(x) <= 9.23 (log x)^(3/2) exp(-.8476 sqrt(log x)).
        # Convexity of eta*t - .8476 sqrt(a*t): maximum at an endpoint.
        errors = []
        for t in (t0, t1):
            root = Q(
                isqrt((a * t * 10**6).numerator // (a * t * 10**6).denominator), 1000
            )
            exponent = Q(8476, 10000) * root - eta * t
            if exponent <= 0:
                break
            errors.append(Q(923, 100) * t1 * ceil_root(Q(t1), 2) * expneg(exponent))
        if len(errors) == 2:
            # Trapezoidal bound H_h >= log(h+1)+1/2-1/(2(h+1)), h>=50.
            value = eta / 2 - (Q(105, 1000) + max(errors)) / t0
            if value > 0:
                options.append((a, value))
    return options


def verify(t0: int, t1: int | None, hbits: int, grid: int) -> Q:
    """Certify a lower normalized mass uniformly on [t0,t1] or [t0,infinity)."""
    assert t0 >= 1000
    assert 0 <= hbits <= 16
    assert grid % 12 == 0
    bits = (hbits,) if hbits else (6, 8, 10, 12, 14, 16)
    # Nonempty dyadic P >= n^(1/4)/2 >= 2^16 H.
    assert Q(t0, 4) > Q(17 + max(bits)) * LOG2_UP
    assert Q(t0, 4) > 90  # RR x0=10^30, log 10<3
    options = top_options(grid, t0, t1) if t1 is not None else [(Q(1), Q(0))]
    cells = []
    # grid divisible by 12, so each exact valuation boundary is on the grid.
    for r in range(1, 4):
        for i in range(grid // (r + 1), grid // r):
            a, b = Q(i, grid), Q(i + 1, grid)
            val, m, _ = max((*cell(r, a, b, 2**hb - 1, hb, t0), hb) for hb in bits)
            if m:
                cells.append((r, b, Q((val * ROUND) // 1, ROUND), m))
    # Optimize top band without overlapping the reciprocal-weight cells.
    top, lower = max(
        (
            (a, v + sum((x[2] for x in cells if x[0] != 1 or x[1] <= a), Q()))
            for a, v in options
        ),
        key=lambda x: x[1],
    )
    counts = [0, 0, 0]
    exact = [0, 0, 0]
    bmax = Q(0)
    for r, b, _, m in cells:
        if r == 1 and b > top:
            continue
        counts[r - 1] += 1
        exact[r - 1] += int(m < r)
        bmax = max(bmax, b)
    assert bmax < 1
    assert 2 * expneg((1 - bmax) * t0) <= Q(1, 100)
    lower -= Q(1, 100 * t0)  # Legendre replacement on cells; top is exact.
    # For finite t<=t1, W/n>=t/3-1 suffices (the k=3 case adds the 2-block).
    # For the unbounded tail use the stronger slope >=1/3.
    target = Q(1, 3) - (Q(1, t1) if t1 is not None else 0)
    margin = lower - target
    print(
        "interval",
        t0,
        t1,
        "Hbits",
        bits,
        "grid",
        grid,
        "top",
        top,
        "cells",
        counts,
        "last-term-exact",
        exact,
        "margin floor(1e9*)",
        margin * 10**9 // 1,
        flush=True,
    )
    return margin


def main() -> None:
    """Run a trial interval or certify the full adaptive schedule."""
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--trial", nargs=4, type=int, metavar=("T0", "T1", "HBITS", "GRID")
    )
    args = parser.parse_args()
    log2_checks()
    if args.trial:
        t0, t1, hbits, grid = args.trial
        print("margin", verify(t0, t1 or None, hbits, grid))
        return
    # Scalar final steps for all t>=7440.  n=e^t>=t^2/2.
    t0 = SCHEDULE[0][0]
    assert Q(3, 1000) * t0 / 2 > 2  # t+1 < .003 n
    assert Q(1, 100) * t0 / 2 > 4  # 4t < n/100
    assert Q(69, 100) - 1 > -Q(99, 300)
    assert Q(t0, 12) > Q(101, 100)
    assert sum(Q(6) ** i / prod(range(1, i + 1)) for i in range(5)) > 102
    assert SCHEDULE[-1][1] is None
    assert all(x[1] == y[0] for x, y in pairwise(SCHEDULE))
    for interval in SCHEDULE:
        assert verify(*interval) > 0, interval
    print("PASS: all log n >= 7440, conditional on the written analytic estimates")


if __name__ == "__main__":
    main()
