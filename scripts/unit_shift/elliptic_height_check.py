"""Reproduce the exact diagnostics for R1.36 and R1.39 through R1.41.

Run from the repository root with
    python3 -I scripts/unit_shift/elliptic_height_check.py
"""

from fractions import Fraction
from math import factorial, gcd


def factors(n: int) -> dict[int, int]:
    """Factor the small positive control integers by trial division."""
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


def valuation(n: int, p: int) -> int:
    """Return the exponent of p in a nonzero signed integer."""
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def twice_depth(n: int, p: int, cap: int) -> int:
    """Encode a capped half-integral depth as an integer, including at zero."""
    return cap if n == 0 else min(2 * valuation(n, p), cap)


def step(m: int, u: int, v: int) -> tuple[int, int, int]:
    """Double a projective coordinate and return its primitive pair and gcd."""
    a = (u * u - v * v) ** 2
    b = 4 * u * v * (u * u + 2 * m * u * v + v * v)
    g = gcd(a, b)
    return a // g, b // g, g


def check_transitions() -> tuple[int, int, int, int]:
    """Compare the actual gcd and next depth with the local formulas."""
    odd = dyadic = ties = extra = 0
    for m in range(3, 170, 2):
        bad = factors(m * m - 1)
        for u in range(-24, 25):
            for v in range(10):
                if gcd(u, v) != 1:
                    continue
                new_u, new_v, g = step(m, u, v)
                remaining = g
                for p, e in bad.items():
                    observed = valuation(g, p)
                    remaining //= p**observed
                    if p == 2:
                        t = -1 if (m - 1) % 4 == 0 else 1
                        cap = valuation(m + t, p) + 1
                        depth = twice_depth(u - t * v, p, cap)
                        assert observed == (2 + depth if u * v % 2 else 0)
                        assert twice_depth(new_u - t * new_v, p, cap) <= 2 * depth
                        dyadic += 1
                    else:
                        t = -1 if (m - 1) % p == 0 else 1
                        depth = twice_depth(u - t * v, p, e)
                        assert observed == depth
                        assert twice_depth(new_u - t * new_v, p, e) == 2 * min(
                            depth, e - depth
                        )
                        if 2 * depth == e:
                            ties += 1
                            if ((new_u - t * new_v) * g) % p ** (e + 1) == 0:
                                extra += 1
                        odd += 1
                assert remaining == 1
    assert 0 < extra < ties
    return odd, dyadic, ties, extra


def check_affine_twists() -> int:
    """Compare two ordinary rational tangents to projective duplication."""
    count = 0
    for m in (3, 5, 11, 17, 29, 71, 161, 163):
        for a in range(-8, 9):
            if abs(a) < 2:
                continue
            d = a * (a * a + 2 * m * a + 1)
            x, y = Fraction(d * a), Fraction(d * d)
            u, v = a, 1
            for _ in range(2):
                assert y * y == x * (x * x + 2 * m * d * x + d * d)
                slope = (3 * x * x + 4 * m * d * x + d * d) / (2 * y)
                new_x = slope * slope - 2 * m * d - 2 * x
                y = slope * (x - new_x) - y
                x = new_x
                u, v, _ = step(m, u, v)
                assert x / d == Fraction(u, v)
                count += 1
    return count


def orbit_loss(m: int, b: int, p: int, e: int) -> Fraction:
    """Sum gcd costs using the periodic tail at the first repeated depth."""
    t = -1 if (m - 1) % p == 0 else 1
    u, v = b, 1
    seen: dict[int, tuple[int, Fraction]] = {}
    total = Fraction()
    j = 0
    while True:
        depth = twice_depth(u - t * v, p, e)
        if depth in seen:
            first, prefix = seen[depth]
            return prefix + (total - prefix) / (1 - Fraction(1, 4 ** (j - first)))
        seen[depth] = j, total
        u, v, g = step(m, u, v)
        j += 1
        total += Fraction(valuation(g, p), 4**j)


def factorial_root(f: int, negative: set[int]) -> int:
    """Build a Chinese remainder control with exactly the factorial valuations."""
    m, modulus = 0, 1
    for p, e in factors(f).items():
        t = -1 if p in negative else 1
        mod = p ** (e if p == 2 else e + 1)
        residue = -t + (2 ** (e - 1) if p == 2 else p**e)
        m += modulus * ((residue - m) * pow(modulus, -1, mod) % mod)
        modulus *= mod
    m += modulus
    q, remainder = divmod(m * m - 1, f)
    assert remainder == 0
    assert gcd(q, f) == 1
    return m


def check_endpoints() -> int:
    """Compare signed sums of measured gcd losses to the predicted coefficient."""
    count = 0
    controls = [(m, factors(m * m - 1)) for m in (5, 11, 17, 29, 55, 71, 161, 163, 971)]
    f = factorial(12)
    for negative in ({2, 5, 11}, {3, 7}):
        m = factorial_root(f, negative)
        # Through 13 we only need these primes; the cofactor can be large.
        bad = {
            p: valuation(m * m - 1, p)
            for p in (3, 5, 7, 11, 13)
            if (m * m - 1) % p == 0
        }
        controls.append((m, bad))
    for m, bad in controls:
        for p in (3, 5, 7, 11, 13):
            e = bad.get(p, 0)
            total = Fraction()
            for a in range(2, 13, 2):
                if e:
                    total += orbit_loss(m, -a, p, e) - orbit_loss(m, a, p, e)
                endpoint = a + 1
                if endpoint in (3, 5, 7, 11, 13):
                    expected = Fraction()
                    if endpoint == p and e:
                        coefficient = Fraction(1, 4) if e == 1 else Fraction(e - 1, e)
                        expected = coefficient if (m + 1) % p == 0 else -coefficient
                    assert total == expected
                    count += 1
    return count


def main() -> None:
    """Run each diagnostic and report its range in individual comparisons."""
    odd, dyadic, ties, extra = check_transitions()
    tangents = check_affine_twists()
    endpoints = check_endpoints()
    print(f"Odd-prime transitions {odd}; dyadic transitions {dyadic}")
    print(f"Valuation ties {ties}; ties with further cancellation {extra}")
    print(f"Affine doublings {tangents}; prime endpoint coefficients {endpoints}")


if __name__ == "__main__":
    main()
