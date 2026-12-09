"""Second interval method: direct Stirling enclosures and integer-in-interval decisions.

For x > 0, after the four correction terms displayed in stirling_part,
0 < R(x) < 1/(1188*x^9). See NIST DLMF 5.11.1 and 5.11(ii).
One exact-integer anchor ln(128!) eliminates the constant ln(2*pi)/2.
Every other factorial logarithm is evaluated directly, without a running sum.
"""

from decimal import ROUND_CEILING, ROUND_FLOOR, Context, Decimal
from math import factorial

from k4_common import BASES, TOLERANCES, exact_event

Interval = tuple[Decimal, Decimal]


class StirlingLog:
    """Outward Decimal intervals and a different logarithmic event criterion."""

    def __init__(self, precision: int = 40, anchor: int = 128) -> None:
        """Build directed contexts and calibrate the common Stirling constant."""
        if precision < 12 or anchor < 2:
            raise ValueError("Require precision >= 12 and anchor >= 2.")
        self.down = Context(prec=precision, rounding=ROUND_FLOOR)
        self.up = Context(prec=precision, rounding=ROUND_CEILING)
        self.nearest = Context(prec=precision)
        self.anchor = anchor
        self.fallbacks: list[tuple[int, int, int, int]] = []
        self.max_width = Decimal(0)
        anchor_constant = self.subtract(
            self.log_integer(factorial(anchor)), self.stirling_part(anchor)
        )
        remainder = self.rational(1, 1188 * anchor**9)
        self.constant = (
            self.down.subtract(anchor_constant[0], remainder[1]),
            anchor_constant[1],
        )
        self.base_logs = {base: self.log_integer(base) for base in BASES}
        self.offsets: dict[tuple[int, int, int], tuple[Interval, Interval]] = {}
        for base in BASES:
            for numerator, denominator in TOLERANCES:
                self.offsets[base, numerator, denominator] = (
                    self.divide(
                        self.subtract(
                            self.log_integer(denominator - numerator),
                            self.log_integer(denominator),
                        ),
                        self.base_logs[base],
                    ),
                    self.divide(
                        self.subtract(
                            self.log_integer(denominator + numerator),
                            self.log_integer(denominator),
                        ),
                        self.base_logs[base],
                    ),
                )

    def log_integer(self, value: int) -> Interval:
        """Enclose ln(value) by neighbors of the correctly rounded result."""
        if value < 1:
            raise ValueError("The logarithm argument must be positive.")
        if value == 1:
            return Decimal(0), Decimal(0)
        answer = self.nearest.ln(Decimal(value))
        return self.nearest.next_minus(answer), self.nearest.next_plus(answer)

    def rational(self, numerator: int, denominator: int) -> Interval:
        """Convert an exact rational outward under the two directed contexts."""
        if denominator <= 0:
            raise ValueError("Require a positive denominator.")
        a, b = Decimal(numerator), Decimal(denominator)
        return self.down.divide(a, b), self.up.divide(a, b)

    def add(self, left: Interval, right: Interval) -> Interval:
        """Add two enclosing intervals with outward rounding."""
        return self.down.add(left[0], right[0]), self.up.add(left[1], right[1])

    def subtract(self, left: Interval, right: Interval) -> Interval:
        """Subtract two enclosing intervals with outward rounding."""
        return self.down.subtract(left[0], right[1]), self.up.subtract(
            left[1], right[0]
        )

    def scale(self, value: Interval, positive: Decimal) -> Interval:
        """Multiply an interval by an exact positive decimal."""
        if positive < 0:
            raise ValueError("The scale must be nonnegative.")
        return self.down.multiply(value[0], positive), self.up.multiply(
            value[1], positive
        )

    def divide(self, numerator: Interval, denominator: Interval) -> Interval:
        """Divide an arbitrary interval by a strictly positive interval."""
        if denominator[0] <= 0:
            raise ValueError("The denominator interval must be strictly positive.")
        lower_den = denominator[0] if numerator[0] < 0 else denominator[1]
        upper_den = denominator[1] if numerator[1] < 0 else denominator[0]
        return self.down.divide(numerator[0], lower_den), self.up.divide(
            numerator[1], upper_den
        )

    def stirling_part(self, n: int) -> Interval:
        """Evaluate (n+1/2)ln(n)-n and four signed correction terms."""
        factor = Decimal(f"{n}.5")  # Exact; independent of the ambient context.
        result = self.subtract(
            self.scale(self.log_integer(n), factor), (Decimal(n), Decimal(n))
        )
        result = self.add(result, self.rational(1, 12 * n))
        result = self.subtract(result, self.rational(1, 360 * n**3))
        result = self.add(result, self.rational(1, 1260 * n**5))
        return self.subtract(result, self.rational(1, 1680 * n**7))

    def factorial_log(self, n: int) -> Interval:
        """Enclose ln(n!) directly; there is no dependence on earlier indices."""
        if n < 1:
            raise ValueError("The K4 sampling convention is n >= 1.")
        if n <= self.anchor:
            result = self.log_integer(factorial(n))
        else:
            lo, hi = self.add(self.stirling_part(n), self.constant)
            remainder_hi = self.rational(1, 1188 * n**9)[1]
            result = lo, self.up.add(hi, remainder_hi)
        self.max_width = max(self.max_width, self.up.subtract(result[1], result[0]))
        return result

    def event(
        self, n: int, base: int, numerator: int, denominator: int, phase: Interval
    ) -> bool:
        """Test whether [log_b((1-d)n!), log_b((1+d)n!)] contains j >= 0."""
        if not 0 <= numerator < denominator:
            raise ValueError("Require a rational tolerance in [0, 1).")
        key = base, numerator, denominator
        if key in self.offsets:
            minus, plus = self.offsets[key]
        else:
            log_base = self.base_logs.get(base) or self.log_integer(base)
            minus = self.divide(
                self.subtract(
                    self.log_integer(denominator - numerator),
                    self.log_integer(denominator),
                ),
                log_base,
            )
            plus = self.divide(
                self.subtract(
                    self.log_integer(denominator + numerator),
                    self.log_integer(denominator),
                ),
                log_base,
            )
        left_lo, left_hi = self.add(phase, minus)
        right_lo, right_hi = self.add(phase, plus)
        certain_first = max(0, int(left_hi.to_integral_value(rounding=ROUND_CEILING)))
        certain_last = int(right_lo.to_integral_value(rounding=ROUND_FLOOR))
        if certain_first <= certain_last:
            return True
        possible_first = max(0, int(left_lo.to_integral_value(rounding=ROUND_CEILING)))
        possible_last = int(right_hi.to_integral_value(rounding=ROUND_FLOOR))
        if possible_first > possible_last:
            return False
        self.fallbacks.append((n, base, numerator, denominator))
        return exact_event(n, base, numerator, denominator)

    def mask(self, n: int) -> int:
        """Encode sixteen events from directly evaluated factorial-log intervals."""
        log_factorial = self.factorial_log(n)
        result = 0
        for base_index, base in enumerate(BASES):
            phase = self.divide(log_factorial, self.base_logs[base])
            for index, tolerance in enumerate(TOLERANCES):
                if self.event(n, base, *tolerance, phase):
                    result |= 1 << (base_index * len(TOLERANCES) + index)
        return result
