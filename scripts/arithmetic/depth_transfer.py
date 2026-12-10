"""Check the explicit constants in the two-prime determinant and growing support bounds.

Run with uv run --frozen python scripts/arithmetic/depth_transfer.py from the root.
All tests use integers or rational endpoints from convergent series. The interval
monotonicity arguments and the determinant proofs are in the research notes.
"""

from fractions import Fraction as F
from math import factorial

from smooth_height_certificates import log_bounds


def require(ok: bool, name: str) -> None:
    """Keep checks enabled under python -O."""
    if not ok:
        raise ArithmeticError(name)


def log_lo(x: F | int) -> F:
    """Return a lower rational bound on the natural logarithm."""
    return log_bounds(F(x))[0]


def log_hi(x: F | int) -> F:
    """Return an upper rational bound on the natural logarithm."""
    return log_bounds(F(x))[1]


def main() -> None:
    """Verify the outward inequalities and the limiting coefficient."""
    n = 10**8
    h = 124_000_000
    lo, hi = F("18.4"), F("18.5")
    require(lo < log_lo(n) < log_hi(n) < hi, "log n at threshold")
    require(F(".693") < log_lo(2) < log_hi(2) < F(".694"), "log 2")
    require(F("1.098") < log_lo(3) < log_hi(3) < F("1.099"), "log 3")
    require(log_lo(2) + log_lo(3) / 2 > F("1.242"), "height slope")
    require(F(".002") * n > 2 * hi + 3 * log_hi(2) + log_hi(3), "height offset")
    require(log_hi(10**6) < F("13.816") and F("2.237") ** 2 > 5, "height factors")
    bound = (
        F("1.4")
        * 30**8
        * 625
        * F("2.237")
        * F(".694")
        * F("1.099")
        * F("13.816") ** 2
        * (1 + 68 * F(".694"))
    )
    require(bound < F(".977") * 2**63, "sum of two exponents")
    print("Mixed exponent sum < 0.977 * 2^63 under the five-prime height bound")

    require(h / (F("6.1") * hi) > 1_000_001, "pure K floor")
    require(1_000_000 * F("6.2") > 1_000_001 * F("6.1"), "pure floor loss")
    require(F(h - 1, 3) - log_hi(2 * h) > 2 * h / F("6.1"), "pure depth")
    require(3 * F(".719") ** 2 > 2 * F(".694") * F("1.099"), "hexagon")
    require(F("1.793") < F(".01") * 200, "translation")
    require(F("1.46") < F("1.92") * F(".693") * F("1.098"), "coordinate width")
    require(F("1.92") * F("6.2") < 12, "pure log term")
    require(F(".73") ** 2 * F("2.5") < (F(".063") * F("6.1")) ** 2 * lo / 2, "T/h")
    e_lower = sum((F(1, factorial(k)) for k in range(8)), F(0))
    require(1 + 2 / e_lower + 2 * log_hi(80_000) / 40_000 < 2, "factorial cost")
    for left, right, z, ceiling in (
        ("9.2", "14", "1.42", "8.79"),
        ("14", "17", "3.25", "11.88"),
        ("17", "18", "5.50", "15.35"),
        ("18", "", "6.709", "17.18"),
    ):
        x, y = F(left), F(z)
        require(y**2 > 2, "small index")
        if right:
            end = F(right)
            require(log_hi(F("2.5") * end / y**2) < lo - end, "large index")
        else:
            require(y**2 > F("2.5") * x, "tail endpoint")
        require(F("1.46") * y + log_hi(12 * x) + 2 < F(ceiling) < x, "local gap")
        print(f"Pure case from lambda = {left}, endpoint RHS < {ceiling}")

    require(h / (F(".503") * hi**2) > 600_001, "growing K floor")
    require(600_000 * 504 > 600_001 * 503, "growing floor loss")
    require((4 + hi * log_hi(2 * h)) / h < F(".000004") < 4 - 2 / F(".503"), "depth")
    require(F(".504") < F("2.48") * F(".451") ** 2, "Z factor")
    require(F("1.92") * F(".504") < F(".968"), "log coefficient")
    require(F("1.46") * F(".451") + log_hi(2) / (40_000 * (lo / 2)) < 2, "separation")
    require(F("1.42") ** 2 > 2 and F("1.41") ** 2 < 2, "sqrt 2")
    small = F("1.46") * F("1.42") + log_hi(F("1.936") * (lo / 2) ** 2 / F("1.42"))
    require(small + 2 < lo / 2, "small z")
    require((F("1.46") * F("1.41") - 1) * (lo - 1) > 2, "negative L derivative")
    slope = F("1.46") * F(".451") - 1
    require(slope + 1 / lo < 0, "diagonal derivative")
    require(slope * lo + log_hi(F(".968") * lo / F(".451")) + 2 < F("-.60"), "diagonal")
    require(log_hi(F(".504") * lo**2 / (4 * F("2.48"))) < lo / 2, "left endpoint")
    require(F("1.24") / (log_hi(2) * log_hi(3)) > F("1.628"), "limiting constant")
    require(1 / log_hi(3) + 1 / (2 * log_hi(2)) > F("1.631"), "factorial limit")
    ab = F(".694") * F("1.099")
    require(625 * F(".01") * ab < 6, "six-family point count")
    require(6 * F(".081") ** 2 > F(".05") * ab, "three-family point count")
    require(F(5, 12) - F(1, 5) - F(1, 6) == F(1, 20), "six-family gap")
    require(F(1, 3) - F(".162") - F(1, 6) == F(7, 1500), "three-family gap")
    print("Growing support > log n / 4, limiting coefficients > 1.628 and 1.631")


if __name__ == "__main__":
    main()
