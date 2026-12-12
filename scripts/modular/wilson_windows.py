"""Replay Wilson runs and the two reflected quartic tests with exact integers.

Run python3 -I scripts/modular/wilson_windows.py from the repository root.
Wilson rows use j=0,...,31 with n=p-1-j at least four. Reflected rows use
p=1 mod 4, h=(p-1)/2, |s|<=9, |s|<h and h+s at least four.
"""

# --- Imports --- #
from math import factorial, isqrt
from typing import NamedTuple

# --- Configuration --- #
PRIME_BOUND = 3_000
SHIFT_BOUND = 9
WILSON_WIDTH = 32
MINIMUM_INDEX = 4
FIRST_PAIRED_SHIFT = 4
KNOWN_SOLUTIONS = ((4, 5), (5, 11), (7, 71))
WILSON_CONTROLS = ((12, 29), (15, 37), (23, 59), (29, 37), (100, 139))

# -- Reported finite totals -- #
EXPECTED_PRIMES = 430
EXPECTED_WILSON = (13_527, 12)
EXPECTED_REFLECTED = (3_972, 234, 1_729, 17)


# --- Types --- #


################################################################
class Reflected(NamedTuple):
    """Factorial residue and the strict A_s and broad B_s tests at both signs."""

    residue: int
    strict: bool
    broad: bool


# --- Prime and square tests --- #


################################################################
def require(condition: bool, label: str) -> None:
    """Keep checks active in optimized Python and report the failing case."""
    if not condition:
        raise ArithmeticError(f"Witness check failed at {label}")


################################################################
def trial_prime(number: int) -> bool:
    """Check all possible small divisors."""
    return number >= 2 and all(number % q for q in range(2, isqrt(number) + 1))


################################################################
def sieve(limit: int) -> list[int]:
    """Build a prime list for comparison with trial division."""
    eligible = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if eligible[p]:
            for multiple in range(p * p, limit + 1, p):
                eligible[multiple] = False
    return [p for p in range(2, limit + 1) if eligible[p]]


################################################################
def euler(number: int, p: int) -> int:
    """Return the modular Euler power, keeping the zero case separate."""
    return pow(number, (p - 1) // 2, p)


# --- Reflection about the half-factorial --- #


################################################################
def coefficient(p: int, shift: int) -> int:
    """Compute c_s from odd factors without using the target factorial."""
    value = 1
    for j in range(1, abs(shift) + 1):
        value = value * (2 * j - 1) * pow(2, -1, p) % p
    if shift < 0:
        value = pow(value, -1, p) * (-1) ** abs(shift) % p
    return value


################################################################
def quadratic_method(r: int, p: int, roots: dict[int, int]) -> tuple[bool, bool]:
    """Return strict and broad exclusions for one chosen sign of r."""
    discriminant = (1 + r) % p
    if discriminant not in roots:
        return False, True
    root = roots[discriminant]
    # The quartic has a root iff at least one candidate for T² is a square.
    values = ((1 + root) * pow(2, -1, p), (1 - root) * pow(2, -1, p))
    excluded = all(euler(t, p) == p - 1 for t in values)
    return discriminant != 0 and excluded, excluded


################################################################
def reflected_reduction(p: int) -> dict[int, Reflected]:
    """Use Wilson on the half-factorial followed by the quadratic formula."""
    if p % 4 != 1:
        return {}
    h = (p - 1) // 2
    roots = {x * x % p: x for x in range(h + 1)}
    residues: dict[int, Reflected] = {}
    imaginary = 1
    for j in range(1, h + 1):
        imaginary = imaginary * j % p
    require(imaginary**2 % p == p - 1, f"half-factorial {p}")
    for shift in range(-SHIFT_BOUND, SHIFT_BOUND + 1):
        if h <= abs(shift) or h + shift < MINIMUM_INDEX:
            continue
        r = imaginary * coefficient(p, shift) % p
        a, b = quadratic_method(r, p, roots)
        a_other, b_other = quadratic_method(-r, p, roots)
        strict = a and a_other
        # The rational shift-three criterion excludes p dividing 2*3*5*17.
        if shift == 3 and p not in (5, 17):
            rational = euler(2, p) == euler(3, p) == euler(5, p)
            criterion = rational and euler(3 + imaginary, p) == p - 1
            require(strict == criterion, f"rational criterion {p}")
        residues[shift] = Reflected(r, strict, b and b_other)
    return residues


################################################################
def reflected_direct(p: int) -> dict[int, Reflected]:
    """Enumerate all T and squares modulo p and use the exact n!."""
    if p % 4 != 1:
        return {}
    quartic = {4 * t**2 * (t**2 - 1) % p for t in range(p)}
    nonzero_squares = {t**2 % p for t in range(1, p)}
    results: dict[int, Reflected] = {}
    h = (p - 1) // 2
    # Enumerate indices directly. The strict condition |s|<h excludes n=p-1.
    for n in range(
        max(MINIMUM_INDEX, h - SHIFT_BOUND), min(p - 1, h + SHIFT_BOUND + 1)
    ):
        f = factorial(n)
        excluded = f % p not in quartic and -f % p not in quartic
        ordinary = (1 + f) % p in nonzero_squares and (1 - f) % p in nonzero_squares
        if excluded and ordinary:
            for value in (1 + f, 1 - f):
                root = next(r for r in range(p) if (r * r - value) % p == 0)
                step = (value - root**2) // p * pow(2 * root, -1, p)
                lift = root + p * (step % p)
                require((value - lift**2) % (p * p) == 0, f"lift {p} {n}")
        results[n - h] = Reflected(f % p, excluded and ordinary, excluded)
    return results


# --- Wilson runs --- #


################################################################
def wilson(p: int) -> list[bool]:
    """Test the shifted Wilson rows j! (j! - (-1)^j) by Euler powers."""
    rows: list[bool] = []
    value = 1
    for j in range(min(WILSON_WIDTH, p - MINIMUM_INDEX)):
        if j:
            value = value * j % p
        rows.append(euler(value * (value - (-1) ** j), p) == p - 1)
    return rows


################################################################
def direct(p: int) -> list[bool]:
    """Enumerate all squares and directly evaluate n!+1 from largest n down."""
    squares = {x * x % p for x in range(p)}
    first = max(MINIMUM_INDEX, p - WILSON_WIDTH)
    return [(factorial(n) + 1) % p not in squares for n in reversed(range(first, p))]


################################################################
def longest_run(rows: list[bool]) -> int:
    """Count consecutive witnesses by maximal ending length."""
    best = current = 0
    for witnessed in rows:
        current = current + 1 if witnessed else 0
        best = max(best, current)
    return best


################################################################
def check_wilson(primes: list[int]) -> tuple[int, int]:
    """Compare every Wilson row and every prime's maximal witness run."""
    total = longest = 0
    for p in primes:
        if p <= MINIMUM_INDEX:
            continue
        rows = wilson(p)
        comparison = direct(p)
        total += len(rows)
        require(rows == comparison, f"Wilson rows {p}")
        require(not rows[0], f"Wilson boundary {p}")
        word = "".join("1" if flag else "0" for flag in comparison)
        length = longest_run(rows)
        require(length == max(map(len, word.split("0"))), f"run {p}")
        longest = max(longest, length)
    return total, longest


# --- Finite checks --- #


################################################################
def check_examples() -> None:
    """Check first witnesses and distinguish one-sided from two-sided exclusions."""
    for n, m in KNOWN_SOLUTIONS:
        require(factorial(n) + 1 == m**2, f"Brown pair {n} {m}")
    doubled = [n for n, m in KNOWN_SOLUTIONS if 2 * isqrt((m + 1) // 2) ** 2 == m + 1]
    require(doubled == [7], "doubled branch")
    require(factorial(7) == 4 * 6**2 * (6**2 - 1), "doubled branch at seven")
    for n, witness in WILSON_CONTROLS:
        require(witness > n and trial_prime(witness), f"witness primality {witness}")
        for p in range(n + 1, witness + 1):
            if trial_prime(p):
                negative = euler(factorial(n) + 1, p) == p - 1
                require(negative == (p == witness), f"first witness {n} {p}")
    require(4 * 17**2 * (17**2 - 1) % 137 == factorial(71) % 137 == 18, "root at 137")
    require(
        all((4 * t**2 * (t**2 - 1) + 18) % 137 for t in range(137)),
        "opposite residue at 137",
    )


################################################################
def check_reflected(primes: list[int]) -> tuple[int, int, int, list[tuple[int, int]]]:
    """Compare signs and shifts separately, then count simultaneous exclusions."""
    paired: list[tuple[int, int]] = []
    single: set[tuple[int, int]] = set()
    total = broad = 0
    for p in primes:
        result = reflected_reduction(p)
        require(result == reflected_direct(p), f"reflected rows {p}")
        total += len(result)
        for shift, row in result.items():
            broad += int(row.broad)
            if row.strict:
                single.add((p, shift))
        for shift in range(FIRST_PAIRED_SHIFT, SHIFT_BOUND + 1):
            if (p, shift) in single and (p, -shift) in single:
                paired.append((p, shift))
                require(p % 8 == 1, f"paired test {p} {shift}")
    require((53, 3) in single, "strict shift at 53")
    require((313, 4) in paired, "paired shift at 313")
    require((137, 3) not in single, "one-sided shift at 137")
    return total, len(single), broad, paired


# --- Entry point --- #


################################################################
def main() -> None:
    """Check the reported sample sizes and display all paired shifts."""
    check_examples()
    primes = sieve(PRIME_BOUND)
    trial = [p for p in range(2, PRIME_BOUND + 1) if trial_prime(p)]
    require(primes == trial and len(primes) == EXPECTED_PRIMES, "prime list")
    wilson_rows, longest = check_wilson(primes)
    reflected_rows, strict, broad, paired = check_reflected(primes)
    require((wilson_rows, longest) == EXPECTED_WILSON, "Wilson counts")
    totals = reflected_rows, strict, broad, len(paired)
    require(totals == EXPECTED_REFLECTED, "reflected counts")
    print(f"primes={len(primes)} wilson_rows={wilson_rows} longest_run={longest}")
    print(f"reflected_rows={reflected_rows} strict={strict} broad={broad}")
    print(f"paired={len(paired)} shifts={paired}")


if __name__ == "__main__":
    main()
