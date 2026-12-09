"""Method A: certified cumulative logarithms, summed as exact integers.

Decimal.ln is correctly rounded to nearest, ties to even. Its two neighboring
representable numbers enclose the exact logarithm. Converting those neighbors
outward to multiples of 10^-32 and summing integers introduces no hidden roundoff.
"""

from decimal import Context, Decimal

from k4_common import BASES, TOLERANCES, exact_event


class CumulativeLog:
    """Sequential factorial-log enclosures and the nearest-power event test."""

    def __init__(self, digits: int = 32, precision: int = 40) -> None:
        """Initialize an exact fixed-point accumulator and independent constants."""
        if digits < 4 or precision < digits + 4:
            raise ValueError("Require digits >= 4 and precision >= digits + 4.")
        self.scale = 10**digits
        self.context = Context(prec=precision)
        self.n = 0
        self.lower = 0
        self.upper = 0
        self.fallbacks: list[tuple[int, int, int, int]] = []
        self.base_logs = {base: self.log_integer(base) for base in BASES}
        self.minus_logs = {
            tolerance: self.log_ratio(tolerance[1], tolerance[1] - tolerance[0])
            for tolerance in TOLERANCES
        }
        self.plus_logs = {
            tolerance: self.log_ratio(tolerance[1] + tolerance[0], tolerance[1])
            for tolerance in TOLERANCES
        }

    def log_integer(self, value: int) -> tuple[int, int]:
        """Enclose scale*ln(value) by integers, using exact rational conversion."""
        if value < 1:
            raise ValueError("The logarithm argument must be a positive integer.")
        if value == 1:
            return 0, 0
        rounded = self.context.ln(Decimal(value))
        low_n, low_d = self.context.next_minus(rounded).as_integer_ratio()
        high_n, high_d = self.context.next_plus(rounded).as_integer_ratio()
        lower = self.scale * low_n // low_d
        upper = -(-self.scale * high_n // high_d)
        return lower, upper

    def log_ratio(self, numerator: int, denominator: int) -> tuple[int, int]:
        """Enclose a logarithm of a rational without rounding the rational."""
        num_lo, num_hi = self.log_integer(numerator)
        den_lo, den_hi = self.log_integer(denominator)
        return num_lo - den_hi, num_hi - den_lo

    def advance(self, n: int) -> tuple[int, int]:
        """Append ln(n) exactly; calls must visit 1, 2, ... in order."""
        if n != self.n + 1:
            raise ValueError("CumulativeLog must visit consecutive indices from 1.")
        lo, hi = self.log_integer(n)
        self.lower += lo
        self.upper += hi
        self.n = n
        return self.lower, self.upper

    def event(self, base: int, numerator: int, denominator: int) -> bool:
        """Certify the lower/upper nearest-power tests, or use exact integers."""
        if self.n < 1 or not 0 <= numerator < denominator:
            raise ValueError("Advance first and supply a tolerance in [0, 1).")
        if denominator + numerator >= base * (denominator - numerator):
            return True  # The adjacent logarithmic windows overlap.
        log_lo, log_hi = self.base_logs.get(base) or self.log_integer(base)
        k_lo = self.lower // log_hi
        k_hi = self.upper // log_lo
        if k_lo == k_hi:
            phase_lo = self.lower - k_lo * log_hi
            phase_hi = self.upper - k_lo * log_lo
            tolerance = numerator, denominator
            minus_lo, minus_hi = self.minus_logs.get(tolerance) or self.log_ratio(
                denominator, denominator - numerator
            )
            plus_lo, plus_hi = self.plus_logs.get(tolerance) or self.log_ratio(
                denominator + numerator, denominator
            )
            if phase_hi <= minus_lo or phase_lo >= log_hi - plus_lo:
                return True
            if phase_lo > minus_hi and phase_hi < log_lo - plus_hi:
                return False
        self.fallbacks.append((self.n, base, numerator, denominator))
        return exact_event(self.n, base, numerator, denominator)

    def mask(self, n: int) -> int:
        """Advance and encode the sixteen independently decided events."""
        self.advance(n)
        result = 0
        for base_index, base in enumerate(BASES):
            for index, tolerance in enumerate(TOLERANCES):
                if self.event(base, *tolerance):
                    result |= 1 << (base_index * len(TOLERANCES) + index)
        return result
