"""Finite coefficient test for the positive curve at B = 4096.

Run python3 -I scripts/geometry/frey_central_sum.py from the project root.
One implementation counts square roots and uses the Euler recurrence.
The second extracts a polynomial coefficient modulo each odd good prime
and multiplies prime-power polynomials in closed form. Both check all
prefixes with integer arithmetic. The analytic implication is separate.
"""

# --- Imports --- #
from fractions import Fraction
from math import comb, floor, isqrt

# --- Configuration --- #
LIMIT = 12_800
SCALE = 4096


# --- Direct counts and recurrence --- #


################################################################
def count_trace(p: int) -> int:
    """Return the local coefficient from the fibers of x(x+a)(x+b)."""
    b = 4096**2
    if p == 2:
        return 0
    if (b - 1) % p == 0:
        return 1
    roots = [0] * p
    for y in range(p):
        roots[y * y % p] += 1
    a = (b - 1) % p
    affine = sum(roots[x * (x + a) * (x + a + 1) % p] for x in range(p))
    return p - affine


################################################################
def recurrence(limit: int) -> list[int]:
    """Expand the Euler product using a prime divisor sieve."""
    if limit < 1:
        raise ValueError("positive cutoff required")
    divisor = [0] * (limit + 1)
    values = [0, 1] + [0] * (limit - 1)
    for n in range(2, limit + 1):
        if not divisor[n]:
            values[n] = count_trace(n)
            for m in range(n * n, limit + 1, n):
                divisor[m] = n
            continue
        p = divisor[n]
        m = n // p
        values[n] = values[p] * values[m]
        if m % p == 0 and (4096**2 - 1) % p and p != 2:
            values[n] -= p * values[m // p]
    return values


# --- Coefficient extraction and direct multiplication --- #


################################################################
def binomial_trace(p: int) -> int:
    """Recover a good odd prime trace from the even lift of one residue."""
    if p == 2:
        return 0
    if 16_777_215 % p == 0:
        return 1
    # For m=(p-1)/2, take the z^(2m) coefficient in (z(z-1)(z-2^24))^m.
    m = (p - 1) // 2
    b = pow(2, 24, p)
    choose = power = total = 1
    for j in range(1, m + 1):
        choose = choose * (m + 1 - j) * pow(j, -1, p) % p
        power = power * b % p
        total = (total + choose * choose * power) % p
    residue = (-total if m % 2 else total) % p
    return residue - p if residue % 2 else residue


################################################################
def expansion(limit: int) -> list[int]:
    """Factor each index independently and use sums for the local powers."""
    if limit < 1:
        raise ValueError("positive cutoff required")
    trace: dict[int, int] = {}
    values = [0]
    for n in range(1, limit + 1):
        if not n % 2:
            values.append(0)
            continue
        remaining = n
        value = 1
        p = 3
        while remaining > 1:
            if p > isqrt(remaining):
                p = remaining
            if remaining % p:
                p += 2
                continue
            exponent = 0
            while remaining % p == 0:
                remaining //= p
                exponent += 1
            if p not in trace:
                trace[p] = binomial_trace(p)
            # The local denominator is 1 - a_p T + c T^2.
            c = p if 89_478_480 % p else 0
            value *= sum(
                comb(exponent - j, j) * (-c) ** j * trace[p] ** (exponent - 2 * j)
                for j in range(exponent // 2 + 1)
            )
            p += 2
        values.append(value)
    return values


# --- Comparison --- #


################################################################
def verify(first: list[int], second: list[int]) -> tuple[int, int]:
    """Compare all terms and scaled lower sums, rejecting a short certificate."""
    if len(first) != LIMIT + 1 or len(second) != LIMIT + 1:
        raise ValueError("wrong endpoints")
    if first[:2] != [0, 1] or second[:2] != [0, 1]:
        raise ValueError("wrong initial values")
    direct = independent = 0
    minimum = SCALE
    for n in range(1, LIMIT + 1):
        if first[n] != second[n]:
            raise ArithmeticError(f"coefficient mismatch at {n}")
        direct += (SCALE * first[n]) // n
        independent += floor(Fraction(4096 * second[n], n))
        if direct != independent:
            raise ArithmeticError(f"floor mismatch at {n}")
        if direct < SCALE:
            raise ArithmeticError(f"prefix too small at {n}")
        minimum = min(minimum, direct)
    return minimum, direct


################################################################
def main() -> None:
    """Check the finite criterion and print the lower-sum endpoints."""
    minimum, last = verify(recurrence(LIMIT), expansion(LIMIT))
    print(f"Two exact methods agree through {LIMIT}. Scale {SCALE}.")
    print(f"Minimum prefix {minimum}. Last prefix {last}.")


if __name__ == "__main__":
    main()
