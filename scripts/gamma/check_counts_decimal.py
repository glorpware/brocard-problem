"""Second method for claim K4.4: nearest-power counts from high-precision logarithms.

    python check_counts_decimal.py

With v the fractional part of log_b(n!), a power of b lies within d*n! exactly when
v <= -log_b(1-d) or v >= 1 - log_b(1+d). For n <= 100 the test is made with exact
integers instead. Above that, ln(n!) is accumulated at 50 digits and every phase must
stay further than 1e-30 from each threshold, far more than the rounding error.
Compares with fixed_base_counts.csv.
"""

# --- Imports --- #
import csv
from decimal import Decimal, localcontext
from pathlib import Path

# --- Configuration --- #
BASES = (2, 3)
LEVELS = ((1, 100), (1, 20), (1, 10), (1, 5), (1, 4), (1, 3), (2, 5), (1, 2))
CHECKPOINTS = (1000, 10000, 100000, 1000000)
EXACT_THROUGH = 100
MARGIN = Decimal("1e-30")


################################################################
def exact_hit(value: int, base: int, a: int, c: int) -> bool:
    """Whether some power of base is within (a/c)*value of value."""
    power = 1
    while power * base <= value:
        power *= base
    return c * min(value - power, base * power - value) <= a * value


################################################################
def count(checkpoints: tuple[int, ...]) -> dict[tuple[int, int, int], list[int]]:
    """Return {(n, a, c): [base 2, base 3, both]} at each checkpoint."""
    results = {}
    totals = [[0, 0, 0] for _ in LEVELS]
    with localcontext() as context:
        context.prec = 50
        logs = [Decimal(b).ln() for b in BASES]
        edges = [
            [
                (
                    -(1 - Decimal(a) / c).ln() / lb,
                    1 - (1 + Decimal(a) / c).ln() / lb,
                )
                for a, c in LEVELS
            ]
            for lb in logs
        ]
        total = Decimal(0)
        factorial = 1
        for n in range(1, max(checkpoints) + 1):
            total += Decimal(n).ln()
            if n <= EXACT_THROUGH:
                factorial *= n
                flags = [
                    [exact_hit(factorial, b, a, c) for a, c in LEVELS] for b in BASES
                ]
            else:
                flags = []
                for lb, table in zip(logs, edges, strict=True):
                    phase = total / lb % 1
                    row = []
                    for low, high in table:
                        # A threshold outside (0, 1) is never close to a phase.
                        assert abs(phase - low) > MARGIN, n
                        assert abs(phase - high) > MARGIN, n
                        row.append(phase <= low or phase >= high)
                    flags.append(row)
            for bucket, u, v in zip(totals, *flags, strict=True):
                bucket[0] += u
                bucket[1] += v
                bucket[2] += u and v
            if n in checkpoints:
                for (a, c), bucket in zip(LEVELS, totals, strict=True):
                    results[n, a, c] = list(bucket)
    return results


################################################################
def main() -> None:
    """Compare every row of the table."""
    with Path("fixed_base_counts.csv").open(newline="") as file:
        rows = {
            (int(r["indices"]), int(r["numerator"]), int(r["denominator"])): [
                int(r["base2"]),
                int(r["base3"]),
                int(r["both"]),
            ]
            for r in csv.DictReader(file)
        }
    assert count(CHECKPOINTS) == rows
    print(f"{len(rows)} rows agree; 10% at 10^6: {rows[10**6, 1, 10]}")
    assert rows[10**6, 1, 10][0] == 289359


if __name__ == "__main__":
    main()
