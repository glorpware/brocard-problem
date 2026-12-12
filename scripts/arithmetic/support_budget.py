"""Locate prime support cutoffs with two independent integer computations."""

# --- Imports --- #
from bisect import bisect_right
from dataclasses import dataclass
from itertools import product
from math import gcd, isqrt, prod

# --- Configuration --- #
CUTOFFS = (10_000, 100_000, 1_000_000, 1_000_000_000)
POWERS = (1, 2)
OMISSIONS = ((), (2,), (3,), (2, 3))
PRIME_LIMIT = 118_000

# -- Natural logarithms by a positive series -- #
SERIES_SCALE = 10**14
SERIES_TERMS = 13
TAIL_UNITS = 2

# -- Binary logarithms by successive squaring -- #
BINARY_DIGITS = 44
GUARD_BITS = 112
E_DENOMINATOR = 1_000_000
E_LOWER = 2_718_281
E_UPPER = 2_718_282

# --- Types --- #
type Interval = tuple[int, int]


################################################################
@dataclass(frozen=True)
class Crossing:
    """First prefix of allowed primes above the budget, with its last two primes."""

    count: int
    previous: int
    prime: int


# --- Method one, sieve and prefix sums of natural logarithms --- #


################################################################
def reduced_log(a: int, b: int) -> int:
    """Round each of the first series terms down for 1 <= a/b <= 2."""
    x = a - b
    y = a + b
    total = 0
    for j in range(1, 2 * SERIES_TERMS, 2):
        total += (2 * SERIES_SCALE * x**j) // (j * y**j)
    return total


################################################################
def natural_log(value: int) -> Interval:
    """Enclose the scaled natural logarithm of a positive integer."""
    exponent = value.bit_length() - 1
    lower = exponent * reduced_log(2, 1) + reduced_log(value, 1 << exponent)
    width = (exponent + 1) * (SERIES_TERMS + TAIL_UNITS)
    return lower, lower + width


################################################################
def sieve_costs(limit: int) -> dict[int, Interval]:
    """Enclose each scaled cost 2 log(p)/(p-1) in increasing prime order."""
    composite = bytearray(limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if not composite[p]:
            for multiple in range(p * p, limit + 1, p):
                composite[multiple] = 1

    costs = {}
    for p in range(2, limit + 1):
        if composite[p]:
            continue
        low, high = natural_log(p)
        costs[p] = 2 * low // (p - 1), -(-2 * high // (p - 1))
    return costs


################################################################
def series_crossing(
    costs: dict[int, Interval], n: int, power: int, omitted: tuple[int, ...]
) -> Crossing:
    """Find the crossing by bisection and certify the strict reverse inequality."""
    lower = [0]
    upper = [0]
    primes = [0]  # Prefix zero has no last prime.
    for p, (low, high) in costs.items():
        if p not in omitted:
            lower.append(lower[-1] + low)
            upper.append(upper[-1] + high)
            primes.append(p)

    target_low, target_high = natural_log(n)
    count = bisect_right(lower, (target_high - SERIES_SCALE) // power)
    if count == len(lower):
        raise ArithmeticError(f"Insufficient sieve range for {n}, {power}, {omitted}")
    if count == 0 or SERIES_SCALE + power * upper[count - 1] >= target_low:
        raise ArithmeticError(f"Unresolved series crossing for {n}, {power}, {omitted}")
    return Crossing(count, primes[count - 1], primes[count])


# --- Method two, trial division and binary logarithms --- #


################################################################
def binary_log_floor(value: int) -> int:
    """Determine the scaled binary logarithm's floor, failing on any doubtful bit."""
    result = value.bit_length() - 1
    scale = 1 << (result + GUARD_BITS)
    lower = upper = value << GUARD_BITS
    for _ in range(BINARY_DIGITS):
        lower = lower * lower // scale
        upper = (upper * upper + scale - 1) // scale
        result *= 2
        if lower >= 2 * scale:
            result += 1
            lower //= 2
            upper = (upper + 1) // 2
        elif upper >= 2 * scale:
            raise ArithmeticError(f"Unresolved binary digit for {value}")
    return result


################################################################
def trial_logs(limit: int) -> dict[int, int]:
    """Independently find the primes and the scaled log base two of each square."""
    logs = {}
    for p in range(2, limit + 1):
        if all(p % divisor for divisor in range(2, isqrt(p) + 1)):
            logs[p] = binary_log_floor(p * p)
    return logs


################################################################
def binary_crossing(
    logs: dict[int, int], n: int, power: int, omitted: tuple[int, ...]
) -> Crossing:
    """Spend the log base two budget one prime at a time until strictly negative."""
    target = binary_log_floor(n * E_DENOMINATOR)
    lower = target - binary_log_floor(E_UPPER) - 1
    upper = target + 1 - binary_log_floor(E_LOWER)
    forbidden = prod(omitted)
    previous = count = 0
    for p, log_square in logs.items():
        if gcd(p, forbidden) != 1:
            continue
        count += 1
        lower -= (power * (log_square + 1) + p - 2) // (p - 1)
        upper -= power * log_square // (p - 1)
        if upper < 0:
            return Crossing(count, previous, p)
        if lower <= 0:
            raise ArithmeticError(f"Unresolved binary crossing for {n}, {power}, {p}")
        previous = p
    raise ArithmeticError(f"Insufficient trial range for {n}, {power}, {omitted}")


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the exact crossings only after both methods agree on every row."""
    costs = sieve_costs(PRIME_LIMIT)
    logs = trial_logs(PRIME_LIMIT)
    if tuple(costs) != tuple(logs):
        raise ArithmeticError("Prime lists disagree")
    lines = ["n power omitted support_bound previous_prime crossing_prime"]
    for n, power, omitted in product(CUTOFFS, POWERS, OMISSIONS):
        first = series_crossing(costs, n, power, omitted)
        second = binary_crossing(logs, n, power, omitted)
        if first != second:
            raise ArithmeticError(f"Disagreement for {n}, {power}, {omitted}")
        label = ",".join(map(str, omitted)) or "-"
        lines.append(
            f"{n} {power} {label} {first.count} {first.previous} {first.prime}"
        )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
