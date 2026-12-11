"""Check an integer certificate for the signed-rank kernel, independently twice."""

# --- Imports --- #
from fractions import Fraction

# --- Configuration --- #
HALF = [
    8,
    0,
    8,
    -3,
    -2,
    -7,
    -4,
    0,
    0,
    0,
    -14,
    -11,
    -19,
    -23,
    -3,
    2,
    8,
    14,
    22,
    35,
    59,
    86,
    109,
    135,
    166,
    195,
    226,
    257,
    289,
    321,
    355,
    387,
    418,
    448,
    476,
    505,
    533,
    560,
    588,
    614,
    640,
    663,
    687,
    710,
    733,
    754,
    775,
    795,
    815,
    833,
    851,
    867,
    883,
    898,
    912,
    924,
    937,
    947,
    957,
    966,
    974,
    981,
    987,
    991,
    995,
    998,
    999,
    1000,
]
TARGET = Fraction(8107, 10000)


# --- Helpers --- #


################################################################
def direct(values: list[int]) -> list[int]:
    """Compute nonnegative lags by summing shifted products."""
    sums = []
    for h in range(len(values)):
        value = sum(v * values[i] for i, v in enumerate(values[h:]))
        sums.append(value)
    return sums


################################################################
def packed(values: list[int]) -> list[int]:
    """Recover the same lags from one integer product in a balanced base."""
    bound = sum(v**2 for v in values)
    base = 2 * bound + 1
    normal = sum(v * base**i for i, v in enumerate(values))
    reverse = sum(v * base**i for i, v in enumerate(reversed(values)))
    digits = []
    product = normal * reverse
    for _ in range(2 * len(values) - 1):
        digit = (product + bound) % base - bound
        digits.append(digit)
        product = (product - digit) // base
    if product:
        raise ArithmeticError("Unpacked degree was too small")
    return digits[len(values) - 1 :]


################################################################
def moments(values: list[int]) -> tuple[int, int, int]:
    """Evaluate the exact integral, thrice the norm and thirty times the cap."""
    correlations = direct(values)
    if correlations != packed(values):
        raise ArithmeticError("Autocorrelation methods disagree")
    total = sum(values) ** 2
    norm = 2 * correlations[0] + correlations[1]
    absolute = 14 * correlations[0] + 61 * abs(correlations[1])
    absolute += 60 * sum(i * abs(v) for i, v in enumerate(correlations) if i > 1)
    return total, norm, absolute


################################################################
def log_lower(a: int) -> Fraction:
    """Truncate the positive series for log a."""
    z = Fraction(a - 1, a + 1)
    return 2 * sum((z**i / i for i in range(1, 61, 2)), Fraction(0))


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify the rational ratio and a control with the sign changes removed."""
    a = log_lower(2) + log_lower(3) / 2
    for half in (HALF, list(map(abs, HALF))):
        values = half + half[-2::-1]
        total, norm, absolute = moments(values)
        ratio = Fraction(90 * total**2, 4 * norm * absolute)
        print(total, norm, absolute, int(ratio * 10**12), ratio > TARGET)
        if half == HALF:
            if ratio <= Fraction(8107017514, 10**10):
                raise ArithmeticError("Signed profile misses the required ratio")
            general = 2 / (3 * a**2 * ratio)
            biased = 4 / (3 * ratio)
            if general >= Fraction(532706, 10**6) or biased >= Fraction(1644666, 10**6):
                raise ArithmeticError("Rational coefficient exceeds reported cap")
            print(
                "Upper bounds scaled by 10^12",
                int(10**12 * general) + 1,
                int(10**12 * biased) + 1,
            )
        elif ratio >= Fraction(80828, 10**5):
            raise ArithmeticError("Expected the absolute-value profile to fail")


if __name__ == "__main__":
    main()
