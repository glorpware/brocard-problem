"""E1.6: exact rational checks for the conditional exponent cap.

Run: python3 scripts/geometry/abc_exponent_cap.py
Only the finite coefficient comparisons are checked here, not abc or Dusart's theorem.
"""

from fractions import Fraction
from itertools import pairwise
from math import lcm

A = Fraction(999, 1000)
DELTA = Fraction(1, 1000)
X0 = 3_594_641
J_MAX = 100
N0 = (J_MAX + 1) * X0
TARGET = Fraction(1, 125)


################################################################
def fractional_margin(k: int, j_max: int) -> Fraction:
    """Use direct rational arithmetic for the lower bound and endpoint errors."""
    b = A - Fraction(2, k)
    # k=7 represents all k>=7: the retained six valuations are <k.
    tail = b - 1 if k < 7 else Fraction(-1)
    result = (tail - DELTA * abs(tail)) / (j_max + 1)
    for j in range(1, j_max + 1):
        r = j % k if k < 7 else j
        weight = b * r - int(r > 0)
        result += weight / (j * (j + 1))
        result -= DELTA * abs(weight) * (Fraction(1, j) + Fraction(1, j + 1))
    return result


################################################################
def integer_margin(k: int, j_max: int) -> tuple[int, int]:
    """Independent evaluation: clear all denominators and collect endpoint weights."""
    scale = 1000 * k
    bnum = 999 * k - 2000
    modulus = lcm(*range(1, j_max + 2))
    # In integer units, the coefficient of theta(n/i) is the telescoping
    # difference of consecutive band weights; the last term includes the tail.
    weights = []
    for j in range(1, j_max + 1):
        r = j - (j // k) * k if k < 7 else j
        weights.append(bnum * r - (scale if r else 0))
    tail = bnum - scale if k < 7 else -scale
    coefficients = [weights[0]]
    coefficients.extend(v - u for u, v in pairwise(weights))
    coefficients.append(tail - weights[-1])
    # The first method uses separate errors for both endpoints of every band.
    # Its bound is slightly more conservative than using collected coefficients.
    main = sum(c * (modulus // i) for i, c in enumerate(coefficients, 1))
    endpoint_cost = abs(tail) * (modulus // (j_max + 1))
    for j, w in enumerate(weights, 1):
        endpoint_cost += abs(w) * (modulus // j + modulus // (j + 1))
    return 1000 * main - endpoint_cost, 1000 * scale * modulus


################################################################
def main() -> None:
    """Check the three uniform cases and the reduction of Dusart's error bound."""
    assert X0 > 2**21
    # log 2 > 2*(1/3+1/(3*3**3))=56/81, by the positive atanh series.
    assert (21 * Fraction(56, 81)) ** 2 > 200
    # Dusart Theorem 4.2 (k=2, eta=0.2) then yields |theta(x)-x|<x/1000.
    assert N0 == 363_058_741
    assert N0 > (J_MAX + 1) ** 2
    for k, j_max in ((5, J_MAX), (6, 6), (7, 6)):
        margin = fractional_margin(k, j_max)
        numerator, denominator = integer_margin(k, j_max)
        assert margin == Fraction(numerator, denominator)
        assert 125 * numerator > denominator
        assert margin > TARGET
        assert (A - Fraction(2, k)) * k > 1
        name = f"k={k}" if k < 7 else "all k>=7"
        print(
            f"{name}: exact margin > 1/125; floor(10^6 * margin) = "
            f"{margin.numerator * 10**6 // margin.denominator}"
        )
    print(f"Analytic starting index: {N0:,}; conditional index bound uses K(1/999).")


if __name__ == "__main__":
    main()
