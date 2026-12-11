"""Rational endpoint checks for the summed-height extension (no float tests)."""

# --- Imports --- #
from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def require(c: bool, label: str) -> None:
    """Print a certificate label after verifying its inequality."""
    if not c:
        raise ValueError(label)
    print(label + ": OK")


################################################################
@cache
def unit_log(x: Q) -> tuple[Q, Q]:
    """Enclose the logarithm on [1, 2] using the rational atanh series."""
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    s = 2 * sum((t ** (2 * k + 1) / Q(2 * k + 1) for k in range(64)), Q(0))
    return s, s + 2 * t**129 / (129 * (1 - t * t))


################################################################
@cache
def log_bounds(x: int | Q) -> tuple[Q, Q]:
    """Enclose a positive rational logarithm by dyadic range reduction."""
    x = Q(x)
    assert x > 0
    if x < 1:
        a, b = log_bounds(1 / x)
        return -b, -a
    k = 0
    while x > 2:
        x /= 2
        k += 1
    scale = 2**56
    y = Q((x * scale).__floor__(), scale)
    a = unit_log(y)[0]
    b = unit_log(min(Q(2), y + Q(1, scale)))[1]
    c, d = unit_log(Q(2))
    return a + k * c, b + k * d


################################################################
def lo(x: int | Q) -> Q:
    """Return the certified lower bound for a logarithm."""
    return log_bounds(x)[0]


################################################################
def hi(x: int | Q) -> Q:
    """Return the certified upper bound for a logarithm."""
    return log_bounds(x)[1]


################################################################
def vf(n: int, p: int) -> int:
    """Return the exponent of p in n factorial."""
    v = 0
    while n:
        n //= p
        v += n
    return v


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify and print the scalar endpoint checks for the height estimates."""
    l2, l3, l5 = lo(2), lo(3), lo(5)
    require(
        l2 > Q(693, 1000)
        and hi(2) < Q(694, 1000)
        and l3 > Q(1098, 1000)
        and hi(3) < Q(1099, 1000)
        and l5 > Q(1609, 1000),
        "base logarithms",
    )
    require(
        hi(230) < Q(11, 2) and 230 / lo(230) ** 3 < 7 and 2 / l2**3 < 7,
        "small prime weights",
    )
    require(
        sum(all(p % d for d in range(2, isqrt(p) + 1)) for p in range(2, 231)) == 50,
        "prime count through 230",
    )
    require(
        24 * 350 * Q(11, 2) ** 2 * 55**2 < 10**9 - 1 and hi(10**9) + Q(3, 2) < 55,
        "small height endpoint",
    )
    require(Q(10**9) / l2 < 2**31, "small exponent box")
    require(
        10**4 / hi(10**4) ** 3 > 2 / l2**3
        and lo(10**4) > 9
        and hi(2500) + Q(3, 2) < 10,
        "general height endpoint",
    )
    require(hi(2 / l2) + Q(2, 5) < Q(3, 2), "height parameter")
    for p, c in ((2, 209), (3, 50), (5, 18)):
        require(Q(24 * p) / lo(p) ** 4 < c, f"local constant p={p}")
        require(
            hi(10**4) / lo(p) + 1 + (2 if p == 2 else 0) < Q(100, p - 1),
            f"Legendre endpoint p={p}",
        )
        require(Q(p - 1) * c / Q(99, 100) < 212, f"generic coefficient p={p}")
    require(hi(5000 / l2) + hi(hi(5)) + Q(2, 5) < 10, "generic local parameter")
    L = hi(2 * 10**8)
    require(212 * L**2 * (2 * L + 10) ** 2 < 2 * 10**8, "generic cutoff 2e8")
    require(
        hi(2500) + hi(2 / (l2 * l3)) + hi(hi(3)) + Q(2, 5) < Q(93, 10),
        "split local parameter",
    )
    for p, N, C in ((2, 8 * 10**6, 209), (3, 4 * 10**6, 50)):
        L = hi(N)
        B = 2 * L + hi(L) + Q(93, 10)
        require(C * hi(3) * L * B**2 < Q(99, 100) * N / (p - 1), f"split cutoff p={p}")
    require(
        2500 * (13 * 10**6) ** 2 * hi(13 * 10**6) / l2 < 10**22,
        "split inherited exponent box",
    )
    L = hi(2 * 10**8)
    require(
        hi(2500) + 2 * L + hi(L) < 71 * l2 and hi(2500) + 2 * L + hi(L) < 45 * l3,
        "common exponent lifting",
    )
    require(
        2 * L + hi(2500 / l5) + hi(hi(24)) + Q(64, 100) < 48 and 15 * hi(24) < 48,
        "composite parameter",
    )
    require(72 * 48**2 / lo(24) ** 4 < 1630, "composite coefficient")
    L = hi(10**6)
    require(4890 * L**2 + 3 * L / l2 + 240 < 10**6, "composite cutoff 1e6")
    require(2500 * 10**12 * L / l2 < 2**56, "million exponent box")
    require(2500 * 10**10 * hi(10**5) / l2 < 2**67, "hundred thousand exponent box")
    require(2500 * 10**16 * hi(10**8) / l2 < 10**22, "pure inherited exponent box")
    require(
        vf(101, 2) - 2 == 95 and vf(101, 3) == 48 and vf(304, 2) - 2 >= 296,
        "fixed depths",
    )
    for n in (440, 441):
        require(
            2 ** (vf(n, 2) - 2) * 3 ** vf(n, 3) > 2**736 * n**4 + 1,
            f"pure height crossing {n}",
        )
    require(442**4 < 2 * 440**4, "pure crossing propagation")
    require(
        4 * (184 * hi(2) + hi(439)) + 1 < 536 and 800 * l2 > 536 and 500 * l3 > 536,
        "pure finite box",
    )
    # Conservative bounds: 6^(9/2) < 6^4*(5/2), log(1000)<7.
    cap = (
        Q(14, 10)
        * 30**9
        * 6**4
        * Q(5, 2)
        * hi(2)
        * hi(3)
        * hi(1000) ** 4
        * (1 + 74 * hi(2))
    )
    require(cap < 2**74 * l2, "six-prime real height box")
    require(comb(167, 3) == 762355 and comb(166, 2) == 13695, "triple counts")
    require(44**8 * 16 * 4 < 10**15, "three-logarithm constant bound")
    L = hi(10**24)
    require(
        32 * 10**15 * L**3 * (hi(12 * 10**15) + 2 * L + 3 * hi(L)) < 10**24,
        "three-logarithm generic cutoff",
    )


if __name__ == "__main__":
    main()
