"""U1.25. Verify the small-gap obstruction for pairs of reflected factorials.

Run python3 -I scripts/modular/reflected_gap.py from the project repository.
All arithmetic is integral. The discriminant is computed once by elimination
and separately from a matrix of Newton sums. Check a polynomial identity
and the entire prime certificate independently of how the factors were found.
"""

# --- Imports --- #
import json
from itertools import combinations
from math import gcd, prod
from pathlib import Path

# --- Configuration --- #
DATA = Path(__file__).resolve().parents[2] / "docs/data/u-reflected-gap.json"
LIMIT = 8


# --- First discriminant method --- #


################################################################
def elimination(rows: list[list[int]]) -> int:
    """Return a determinant by fraction-free elimination with row swaps."""
    n = len(rows)
    matrix = [row.copy() for row in rows]
    sign = previous = 1
    for k in range(n - 1):
        for pivot in range(k, n):
            if matrix[pivot][k]:
                break
        else:
            return 0
        if pivot != k:
            matrix[pivot], matrix[k] = matrix[k], matrix[pivot]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = matrix[k][k] * matrix[i][j] - matrix[i][k] * matrix[k][j]
                matrix[i][j], remainder = divmod(value, previous)
                if remainder:
                    raise ArithmeticError("nonintegral elimination step")
        previous = matrix[k][k]
    return sign * matrix[-1][-1]


################################################################
def sylvester(m: int) -> int:
    """Compute |Res(F,F')| using the shifted coefficient rows."""
    f = [1]
    for j in range(m):
        updated = [0] * (len(f) + 1)
        for i, value in enumerate(f):
            updated[i + 1] += value
            updated[i] -= j * (j + 1) * value
        f = updated
    f[0] -= 1
    derivative = [i * f[i] for i in range(1, m + 1)]
    rows = [[0] * i + f + [0] * (m - 2 - i) for i in range(m - 1)]
    rows.extend([0] * i + derivative + [0] * (m - 1 - i) for i in range(m))
    return abs(elimination(rows))


# --- Second discriminant method --- #


################################################################
def newton(m: int) -> int:
    """Square the Vandermonde determinant via traces and a subset expansion."""
    roots = [j * j + j for j in range(m)]
    # Coefficients in descending order, using elementary symmetric sums.
    a = [(-1) ** i * sum(map(prod, combinations(roots, i))) for i in range(m + 1)]
    a[m] -= 1
    trace = [m]
    for k in range(1, 2 * m - 1):
        term = k * a[k] if k <= m else 0
        trace.append(-term - sum(a[i] * trace[k - i] for i in range(1, min(m + 1, k))))
    # For each subset of columns expand along the last occupied row.
    table = [1]
    for mask in range(1, 1 << m):
        row = mask.bit_count() - 1
        entry = 0
        for col in range(m):
            if mask & (1 << col):
                term = trace[row + col] * table[mask ^ (1 << col)]
                entry += (-1) ** (mask >> (col + 1)).bit_count() * term
        table.append(entry)
    return abs(table[-1])


# --- Certificates --- #


################################################################
def binary_power(base: int, exponent: int, modulus: int) -> int:
    """Multiply from the high bit for a second modular exponent check."""
    value = 1
    for bit in bin(exponent)[2:]:
        value = value * value % modulus
        if bit == "1":
            value = value * base % modulus
    return value


################################################################
def integers(values: object) -> list[int]:
    """Accept only a list of integer coefficients or factors."""
    if not isinstance(values, list) or not all(type(v) is int for v in values):
        raise ValueError("invalid integer list")
    return values


################################################################
def verify_primes(records: dict[str, object], requested: set[int]) -> None:
    """Check orders modulo q and modulo every prime divisor of q in two ways."""
    complete = {2}
    required = requested - {2}
    for q in sorted(map(int, records)):
        row = records[str(q)]
        if not isinstance(row, list) or len(row) != 2 or type(row[0]) is not int:
            raise ValueError("invalid order witness")
        g, factors = row[0], integers(row[1])
        divisors = set(factors)
        if not (q > 2 and divisors <= complete and prod(factors) == q - 1):
            raise ValueError(f"invalid factorization of {q}-1")
        if pow(g, q - 1, q) != 1 or any(pow(g, (q - 1) // p, q) == 1 for p in divisors):
            raise ArithmeticError(f"Lucas order failed at {q}")
        if binary_power(g, q - 1, q) != 1 or any(
            gcd(binary_power(g, (q - 1) // p, q) - 1, q) != 1 for p in divisors
        ):
            raise ArithmeticError(f"prime divisor order failed at {q}")
        required.update(divisors - {2})
        complete.add(q)
    if required != complete - {2}:
        raise ValueError("missing or extraneous prime witnesses")


################################################################
def identity(m: int, left: list[int], right: list[int], target: int) -> None:
    """Check A F + B (F')² = target at more points than its degree."""
    if len(left) > 2 * m - 2 or len(right) > m:
        raise ValueError(f"degree limit exceeded at {m}")
    for t in range(3 * m - 2):
        terms = [t - j * (j + 1) for j in range(m)]
        f = prod(terms) - 1
        derivative = sum(prod(terms[:i] + terms[i + 1 :]) for i in range(m))
        a = sum(coeff * t**i for i, coeff in enumerate(left))
        b = sum(coeff * t**i for i, coeff in enumerate(right))
        if a * f + b * derivative**2 != target:
            raise ArithmeticError(f"bad identity at m={m}, t={t}")


################################################################
def verify(path: Path) -> list[int]:
    """Verify all cases, excluding all square factors at primes above the gap."""
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data["cases"]
    if not isinstance(rows, list) or len(rows) != LIMIT:
        raise ValueError("missing or extra gaps")
    required: set[int] = set()
    values = []
    for m, row in enumerate(rows, 1):
        factors = integers(row["factors"])
        value = prod(factors)
        if not value == sylvester(m) == newton(m):
            raise ArithmeticError(f"discriminant mismatch at {m}")
        identity(m, integers(row["left"]), integers(row["right"]), value)
        if any(q > 2 * m and value % (q * q) == 0 for q in factors):
            raise ArithmeticError(f"repeated factor above {2 * m}")
        required.update(factors)
        values.append(value)
    verify_primes(data["primes"], required)
    return values


# --- Entry point --- #
if __name__ == "__main__":
    for gap, discriminant in enumerate(verify(DATA), 1):
        print(f"gap {2 * gap}, absolute discriminant {discriminant}")
    print(f"All even gaps from 2 through {2 * LIMIT} checked.")
