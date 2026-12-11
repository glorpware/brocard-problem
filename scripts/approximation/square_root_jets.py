"""Check the dyadic prefix determinant formulas by two integer constructions."""

# --- Imports --- #

import itertools
import math
from collections.abc import Sequence
from fractions import Fraction

# --- Configuration --- #

STRICT_CASES = (
    (1,),
    (2,),
    (1, 2),
    (2, 4, 24),
    (1, 4, 8, 48),
    (3, 12, 72, 144, 864),
)
BROWN_RATIOS = (1, 5, 210)
ODD_CASE = (1, 3)


# --- Helpers --- #


################################################################
def valuation(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    if not n:
        raise ValueError("An exact nonzero determinant is required.")
    return (n & -n).bit_length() - 1


################################################################
def taylor_catalan(r: int, n: int) -> list[int]:
    """Get the first n coefficients of the normalized square root."""
    series = [0]
    for j in range(1, n):
        catalan = math.comb(2 * j - 2, j - 1) // j
        series.append((-1) ** (j - 1) * catalan * r**j)
    return series


################################################################
def taylor_recursion(r: int, n: int) -> list[int]:
    """Recover the Taylor series from the defining quadratic equation."""
    series = [0]
    for j in range(1, n):
        square = sum(series[i] * series[j - i] for i in range(1, j))
        series.append((r if j == 1 else 0) - square)
    return series


################################################################
def multiply(p: Sequence[int], q: Sequence[int]) -> list[int]:
    """Multiply equally truncated polynomials through their common precision."""
    product = []
    for h in range(len(p)):
        product.append(sum(p[j] * q[h - j] for j in range(h + 1)))
    return product


################################################################
def matrix(ratios: tuple[int, ...]) -> list[list[int]]:
    """Construct the Taylor matrix for all binary subsets."""
    n = 2 ** len(ratios)
    columns = [[1] + [0] * (n - 1)]
    for r in ratios:
        series = taylor_catalan(r, n)
        if series != taylor_recursion(r, n):
            raise ArithmeticError("Catalan and recursive expansions disagree")
        columns += [multiply(column, series) for column in columns]
    return [list(row) for row in zip(*columns, strict=True)]


################################################################
def leading_minors(rows: list[list[int]]) -> list[int]:
    """Use fraction-free elimination without row exchanges on nonzero pivots."""
    work = [row.copy() for row in rows]
    n = len(rows)
    previous = 1
    determinants = []
    for i in range(n):
        pivot = work[i][i]
        if not pivot:
            raise ArithmeticError("Unexpected zero pivot")
        determinants.append(pivot)
        for j in range(i + 1, n):
            for h in range(i + 1, n):
                value = pivot * work[j][h] - work[i][h] * work[j][i]
                quotient, remainder = divmod(value, previous)
                if remainder:
                    raise ArithmeticError("Nonintegral elimination step")
                work[j][h] = quotient
        previous = pivot
    return determinants


################################################################
def radical_table(ratios: tuple[int, ...]) -> list[list[int]]:
    """Square each complete radical product, then undo the affine basis change."""
    n = 1 << len(ratios)
    columns: list[list[int]] = []
    for mask in range(n):
        radicand = [1] + [0] * (n - 1)
        for i, ratio in enumerate(ratios):
            if mask & (1 << i):
                for h in range(n - 1, 0, -1):
                    radicand[h] += 4 * ratio * radicand[h - 1]
        column = [1]
        for j in range(1, n):
            cross = sum(column[k] * column[j - k] for k in range(1, j))
            coefficient, remainder = divmod(radicand[j] - cross, 2)
            if remainder:
                raise ArithmeticError("Nonintegral square-root coefficient")
            column.append(coefficient)
        columns.append(column)

    for i in range(len(ratios)):
        for mask, column in enumerate(columns):
            if mask & (1 << i):
                lower = columns[mask ^ (1 << i)]
                for j, value in enumerate(lower):
                    column[j], remainder = divmod(column[j] - value, 2)
                    if remainder:
                        raise ArithmeticError("Nonintegral basis change")
    return [[column[h] for column in columns] for h in range(n)]


################################################################
def rational_minors(rows: list[list[int]]) -> list[int]:
    """Recover leading minors over the rationals using column elimination."""
    table = [list(map(Fraction, row)) for row in rows]
    product = Fraction(1)
    output: list[int] = []
    for i, row in enumerate(table):
        pivot = row[i]
        product *= pivot
        if not pivot or product.denominator != 1:
            raise ArithmeticError("Invalid rational prefix")
        output.append(product.numerator)
        for j in range(i + 1, len(rows)):
            factor = row[j] / pivot
            for other in table[i + 1 :]:
                other[j] -= factor * other[i]
    return output


################################################################
def recursive_determinant(rows: list[list[int]]) -> int:
    """Expand the last row, including zero and singular minors."""
    if not rows:
        return 1
    n = len(rows)
    return sum(
        (-1) ** (n - 1 + j)
        * value
        * recursive_determinant([row[:j] + row[j + 1 :] for row in rows[:-1]])
        for j, value in enumerate(rows[-1])
        if value
    )


################################################################
def direct_determinant(rows: list[list[int]]) -> int:
    """Evaluate small square determinants by their signed permutation expansion."""
    n = len(rows)
    total = 0
    for permutation in itertools.permutations(range(n)):
        term = 1
        for i, j in enumerate(permutation):
            term *= rows[i][j]
            for previous in permutation[:i]:
                if previous > j:
                    term = -term
        total += term
    return total


################################################################
def valuation_formula(ratios: tuple[int, ...], m: int) -> int:
    """Compute the predicted valuation for the nested ratio flag."""
    predicted = 0
    previous = 1
    for j, r in enumerate(ratios):
        b = sum(h >> j for h in range(m))
        predicted += b * valuation(r // previous)
        previous = r
    return predicted


################################################################
def factorial_ratios(indices: tuple[int, ...]) -> tuple[int, ...]:
    """Form the factorial ratios over the first index."""
    return tuple(math.factorial(i) // math.factorial(indices[0]) for i in indices)


# --- Checks --- #


################################################################
def check_prefixes(ratios: tuple[int, ...]) -> tuple[int, int]:
    """Compare exact determinants with the formula and small signed expansions."""
    rows = matrix(ratios)
    determinants = leading_minors(rows)
    if rational_minors(radical_table(ratios)) != determinants:
        raise ArithmeticError("Independent prefix determinant mismatch")
    direct = 0
    for m, determinant in enumerate(determinants, start=1):
        if valuation(determinant) != valuation_formula(ratios, m):
            raise ArithmeticError("Dyadic prefix valuation mismatch")
        if m <= 7:
            prefix = [row[:m] for row in rows[:m]]
            if determinant != direct_determinant(prefix):
                raise ArithmeticError("Determinant expansion disagrees")
            direct += 1
    return len(determinants), direct


################################################################
def check_minors(ratios: tuple[int, ...]) -> int:
    """Check all minors on the first m rows for a small strict case."""
    rows = matrix(ratios)
    other = radical_table(ratios)
    n = len(rows)
    count = 0
    for m in range(1, n + 1):
        bound = 2 ** valuation_formula(ratios, m)
        for columns in itertools.combinations(range(n), m):
            minor = []
            for row in rows[:m]:
                minor.append([row[j] for j in columns])
            replay = [[row[j] for j in columns] for row in other[:m]]
            actual = direct_determinant(minor)
            if recursive_determinant(replay) != actual:
                raise ArithmeticError("Independent minor mismatch")
            if actual % bound:
                raise ArithmeticError("Predicted minor divisor failed")
            count += 1
    return count


################################################################
def check_controls() -> None:
    """Exercise exact failures of a strictness-free valuation formula."""
    if factorial_ratios((4, 5, 7)) != BROWN_RATIOS:
        raise ArithmeticError("Incorrect Brown ratios")
    for ratios in (BROWN_RATIOS, ODD_CASE):
        prefix = [row[:3] for row in matrix(ratios)[:3]]
        actual = direct_determinant(prefix)
        if valuation(actual) == valuation_formula(ratios, 3):
            raise ArithmeticError("Odd ratio failed to break the formula")
    if direct_determinant([row[:3] for row in matrix(ODD_CASE)[:3]]) != -6:
        raise ArithmeticError("Incorrect odd-ratio control determinant")
    identical = [row[:3] for row in matrix((1, 1))[:3]]
    if direct_determinant(identical) != 0:
        raise ArithmeticError("Repeated roots should be singular")
    for n in range(1, 17):
        value = math.factorial(n) + 1
        if (math.isqrt(value) ** 2 == value) != (n in (4, 5, 7)):
            raise ArithmeticError("Incorrect small factorial classification")


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the tested ranges only after every identity passes."""
    strict = list(STRICT_CASES)
    for indices in ((4, 6, 8), (9, 12, 17, 25), (100, 103, 106, 109)):
        strict.append(factorial_ratios(indices))
    prefix_count = 0
    direct_count = 0
    for ratios in strict:
        prefixes, direct = check_prefixes(ratios)
        prefix_count += prefixes
        direct_count += direct
    all_minors = check_minors((1, 2, 8))
    check_controls()
    print(f"{prefix_count} prefix determinants, {direct_count} direct replays")
    print(f"{all_minors} minors at (1,2,8), all boundary controls passed")


if __name__ == "__main__":
    main()
