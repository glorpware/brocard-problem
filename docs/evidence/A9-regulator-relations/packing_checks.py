"""Exact scalar checks and small-field stress test for regulator packing."""

# --- Imports --- #
import json
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, lcm

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def cyclic_sum(order: tuple[int, ...]) -> int:
    """Sum the absolute differences around a closed permutation."""
    return sum(abs(a - b) for a, b in zip(order, order[1:] + order[:1], strict=True))


################################################################
def maximum_by_cuts(v: int) -> int:
    """Compute the maximal cyclic variation from the possible cut crossings."""
    return sum(2 * min(i, v - i) for i in range(1, v))


################################################################
def squarefree(d: int) -> bool:
    """Test for any nontrivial square divisor."""
    return all(d % (p * p) for p in range(2, isqrt(d) + 1))


################################################################
def rad(d: int) -> int:
    """Multiply the distinct prime divisors of the input."""
    r, p = 1, 2
    while p * p <= d:
        if d % p == 0:
            r *= p
            while d % p == 0:
                d //= p
        p += 1
    return r * d


################################################################
def fundamental(d: int) -> tuple[int, int]:
    """Return trace and norm of fundamental maximal-order unit."""
    q0 = 2 if d % 4 == 1 else 1
    s = isqrt(d)
    P, Q = (1, 2) if q0 == 2 else (0, 1)
    h0, h1, k0, k1 = 0, 1, 1, 0
    i = 0
    while True:
        a = (P + s) // Q
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        P = a * Q - P
        Q = (d - P * P) // Q
        i += 1
        if q0 == Q:
            t = 2 * h1 - k1 if q0 == 2 else 2 * h1
            sig = -1 if i % 2 else 1
            f = (
                h1 * h1 - h1 * k1 + (1 - d) // 4 * k1 * k1
                if q0 == 2
                else h1 * h1 - d * k1 * k1
            )
            assert f == sig
            return t, sig


################################################################
def packing_integer(delta: int, m: int, t: int, sig: int, v: int) -> bool:
    # 4**v * M**S * epsilon**2 >= delta**v, exact quadratic comparison.
    """Test the packing inequality after clearing radicals and denominators."""
    L: int = 4**v * m ** (v * v // 2)
    rhs: int = 2 * delta**v - L * (t * t - 2 * sig)
    return rhs <= 0 or L * L * t * t * (t * t - 4 * sig) >= rhs * rhs


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the packing checks calculations and report their results."""
    maxima = []
    for v in range(2, 11):
        a = max(cyclic_sum((0, *tail)) for tail in permutations(range(1, v)))
        b = maximum_by_cuts(v)
        assert a == b == v * v // 2
        maxima.append([v, a])
    # Certified log(2) interval from the positive atanh series.
    N = 12
    lo = 2 * sum((F(1, 3) ** (2 * i + 1) / (2 * i + 1) for i in range(N)), F(0))
    hi = lo + 2 * F(1, 3) ** (2 * N + 1) / ((2 * N + 1) * (1 - F(1, 9)))
    assert F(6931, 10000) < lo < hi < F(6932, 10000)
    assert 5 * F(6931, 10000) > 2 * F(10001, 10000) + 12 * F(122, 1000)
    assert 3 * F(6931, 10000) > 2 * F(5001, 10000) + 4 * F(269, 1000)
    # Abstract sharpness: all piecewise-linear distance constraints hold at
    # both rational endpoints, so they hold throughout the log(2) interval.
    # Verify a fixed branch of nearest-integer choices across both endpoints.
    sharp = []
    for k in (1, 2):
        endpoints = (F(6931, 10000), F(6932, 10000))
        angles = [(10 - d) / 24 if k == 1 else (d + 1) / 8 for d in endpoints]
        for j in range(1, 7):
            for ell in range(-1, 8):
                assert (j * angles[0] - F(ell, k)) * (j * angles[1] - F(ell, k)) >= 0
        for endpoint in endpoints:
            R = F(1, k)
            if k == 1:
                m = (5 * endpoint - 2) / 12
                angle = (10 - endpoint) / 24
            else:
                m = (3 * endpoint - 1) / 4
                angle = (endpoint + 1) / 8
            assert m > 0
            assert 0 < angle < R / 2
            for j in range(1, 7):
                # Distance to nearest multiple of R is the min over integers;
                # check each possible nearest integer for the whole interval.
                for ell in range(-1, 8):
                    assert j * m + 2 * abs(j * angle - ell * R) >= endpoint
                if j >= 6:
                    assert j * m >= endpoint
            sharp.append([k, str(endpoint), str(m), str(angle)])
    # Check all pairs of primes <=43 against the exact fixed-prime mass test.
    primes = [p for p in range(2, 44) if all(p % d for d in range(2, isqrt(p) + 1))]
    excluded = []
    for i, p in enumerate(primes):
        for q in primes[i + 1 :]:
            L = lcm(p - 1, q - 1)
            if p ** (L // (p - 1)) * q ** (L // (q - 1)) > 2**L:
                excluded.append([p, q])
    assert excluded == [[2, p] for p in primes[1:]] + [
        [3, p] for p in (5, 7, 11, 13, 17, 19)
    ] + [[5, 7]]
    # Stress test the non-conjugation-invariance condition by two exact
    # predicates on algebraic integers in the maximal integral basis.
    fields = elements = noninvariant = tests = 0
    for d in range(2, 301):
        if not squarefree(d):
            continue
        fields += 1
        half = d % 4 == 1
        delta = d if half else 4 * d
        t, sig = fundamental(d)
        rdelta = rad(delta)
        for a in range(-20, 21):
            for b in range(1, 21):
                elements += 1
                if half:
                    c = (d - 1) // 4
                    norm = a * a + a * b - c * b * b
                    s0 = a * a + c * b * b
                    s1 = 2 * a * b + b * b
                else:
                    norm = a * a - d * b * b
                    s0 = a * a + d * b * b
                    s1 = 2 * a * b
                M = abs(norm)
                invariant_a = s0 % M == 0 and s1 % M == 0
                g = gcd(a, b)
                invariant_b = rdelta % (M // (g * g)) == 0
                assert invariant_a == invariant_b, (d, a, b)
                if invariant_a:
                    continue
                noninvariant += 1
                for v in range(2, 11):
                    assert packing_integer(delta, M, t, sig, v), (d, a, b, v)
                    tests += 1
    # A concrete invariant ramified principal ideal invalidates the bound
    # if the hypothesis is deleted: alpha=12+sqrt(142), norm 2,
    # alpha^2/2=143+12sqrt(142) is a unit <286.
    assert 143**2 - 142 * 12**2 == 1
    assert 286**2 * 2**24 < 142**7
    print(
        json.dumps(
            {
                "cyclic_maxima": maxima,
                "log2_interval": ["6931/10000", "6932/10000"],
                "sharpness_endpoint_checks": sharp,
                "prime_pair_limit": 43,
                "excluded_pairs": excluded,
                "small_field_range": [2, 300],
                "fields": fields,
                "elements": elements,
                "noninvariant": noninvariant,
                "packing_tests": tests,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
