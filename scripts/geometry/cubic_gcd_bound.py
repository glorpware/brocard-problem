"""Check the rational coefficient in the E1.10 cubic gcd bound.

Run: python3 scripts/geometry/cubic_gcd_bound.py
"""

from fractions import Fraction
from itertools import pairwise, product


def minimum_band_sum() -> Fraction:
    """Minimize the six-band sum over all corners of the endpoint error box."""
    errors = (Fraction(-1, 500), Fraction(1, 500))
    weights = [j % 3 for j in range(1, 7)]
    values = []
    for shifts in product(errors, repeat=6):
        # B(n/d)/n lies in [(1/6 - 1/500)/d, (1/6 + 1/500)/d].
        endpoints = [
            (Fraction(1, 6) + shift) / d for d, shift in enumerate(shifts, 1)
        ]
        # The sixth band has weight zero, so its lower endpoint drops out.
        endpoints.append(Fraction(0))
        band_masses = [high - low for high, low in pairwise(endpoints)]
        terms = [w * mass for w, mass in zip(weights, band_masses, strict=True)]
        values.append(sum(terms, Fraction(0)))
    tail_loss = Fraction(2, 3) * (Fraction(1, 2) + Fraction(1, 500)) / 7
    return min(values) - tail_loss


def main() -> None:
    """Check the independent closed-form coefficient and the threshold."""
    # Signed endpoint weights (1, 1, -2, 1, 1, -2) have weighted sums
    # 19/20 (signed) and 59/20 (absolute), with the d-th weight divided by d.
    closed_form = Fraction(19, 120) - Fraction(59, 10000) - Fraction(251, 5250)
    assert minimum_band_sum() == closed_form == Fraction(21971, 210000)
    assert closed_form - Fraction(1, 10) > Fraction(1, 250)
    threshold = 7_000_000
    assert threshold // 7 == 10**6 and threshold > 7**2
    assert 3**12 < 10**6 and 36 < 2**6  # e < 3 and e > 2 suffice.
    assert Fraction(threshold, 250) > 2
    print(f"E1.10 coefficient {closed_form}")
    print(f"log(h/I(h)^3) > n/10 for n >= {threshold:,}")


if __name__ == "__main__":
    main()
