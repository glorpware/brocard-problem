"""Recheck both signed mirror cubics and the odd-power bound after A8.80.

The full range of this computation depends on the archived two-method
capacity screen. This program only recomputes its survivors and small controls.
"""

# --- Imports --- #
import argparse
from dataclasses import dataclass
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path

# --- Configuration --- #

# -- A8.80 inputs -- #
PRODUCER = Path("scripts/arithmetic/trace_capacity.cpp")
SURVIVORS = Path("docs/data/A8-trace-survivors-100m.txt")
RESIDUALS = Path("docs/data/A8-trace-residual.csv")
PRODUCER_SHA256 = "05509862f563b8a5c6781d360701cc98870f5ebaf7402d277252213be2b249cf"
SURVIVORS_SHA256 = "d4552024b1c1ec7cbb7979fa5294c7e9ff2080c358e9dfa8f54131a182cb8a37"
RESIDUALS_SHA256 = "0ccf03469e3a3194dd43d313f181906687a7ba8727b69d1c1b5bc0582c44423e"
SCREEN_START = 4
SCREEN_END = 100_000_000
FIRST_FACTORIAL = 2
FIRST_MIRROR_LEVEL = 9

# -- Independent exact bounds -- #
LEGENDRE_SCALE = 4
UPDATE_SCALE = 32
PRIME_WINDOW = 256
SIGNS = (1, -1)

# --- Types --- #
type Polynomial = tuple[int, int, int]
X: Polynomial = (0, 1, 0)


################################################################
@dataclass(frozen=True)
class Check:
    """First rejecting primes at one index and two lower bounds for the log margin."""

    n: int
    positive: int
    negative: int
    legendre: int
    updated: int


# --- Pinned input --- #


################################################################
def checked_contents(path: Path, expected: str) -> bytes:
    """Require the exact archived bytes before interpreting any data."""
    data = path.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return data


################################################################
def read_screen(root: Path) -> tuple[list[int], dict[int, int]]:
    """Check the producer and its archived output without compiling or running C++."""
    checked_contents(root / PRODUCER, PRODUCER_SHA256)
    data = checked_contents(root / SURVIVORS, SURVIVORS_SHA256)
    residuals = checked_contents(root / RESIDUALS, RESIDUALS_SHA256)
    survivors = [int(line) for line in data.splitlines()]
    indices = [*range(1, SCREEN_START), *survivors]
    legacy: dict[int, int] = {}
    for n, line in zip(indices, residuals.splitlines(), strict=True):
        index, p, gap = map(int, line.split(b","))
        if index != n or gap != p - n:
            raise ValueError(f"inconsistent A8.80 residual at {n=}")
        if n >= FIRST_FACTORIAL:
            legacy[n] = p
    return survivors, legacy


# --- Method A: trial division, Legendre sums and exhaustive substitution --- #


################################################################
def trial_prime(p: int) -> bool:
    """Decide primality by trial division through the integer square root."""
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


################################################################
def legendre_margin(n: int, primes: list[int]) -> int:
    """Bound 4 log2(C³/(4 n!)) from below using a sorted list through n."""
    lower = upper = 2 * LEGENDRE_SCALE
    for p in primes:
        if p > n:
            break
        exponent = 0
        quotient = n // p
        while quotient:
            exponent += quotient
            quotient //= p
        power = p**LEGENDRE_SCALE
        upper += exponent * (power - 1).bit_length()
        if p <= 3 or exponent % 2:
            lower += exponent * (power.bit_length() - 1)
    return 3 * lower - upper


################################################################
def by_substitution(n: int, sign: int, window: int) -> int:
    """Find the first prime above n with no solution to z²(z-3) = 4 sign n!."""
    for p in range(n + 1, n + window + 1):
        if not trial_prime(p):
            continue
        # Wilson gives n! = -1 / ((n+1)...(p-1)). The sign is independent of n.
        tail = prod(range(n + 1, p))
        target = -4 * sign * pow(tail, -1, p) % p
        if all(z * z * (z - 3) % p != target for z in range(p)):
            return p
    raise ArithmeticError(f"no substitution witness at {n=}, {sign=}, {window=}")


# --- Method B: factor updates, forward products and finite-field arithmetic --- #


################################################################
def largest_factors(limit: int) -> list[int]:
    """Sieve the largest prime divisor of each integer from 2 through limit."""
    factors = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if factors[p]:
            continue
        for multiple in range(p, limit + 1, p):
            factors[multiple] = p
    return factors


################################################################
def update_margins(indices: list[int], factors: list[int]) -> dict[int, int]:
    """Bound 32 log2(C³/(4 n!)) using individual factors of each next integer."""
    targets = set(indices)
    exponents = [0] * (max(targets) + 1)
    margins: dict[int, int] = {}
    lower = upper = 2 * UPDATE_SCALE
    for n in range(2, max(targets) + 1):
        upper += (n**UPDATE_SCALE - 1).bit_length()
        number = n
        while number > 1:
            p = factors[number]
            old = exponents[p]
            weight = (p**UPDATE_SCALE).bit_length() - 1
            # At 2 and 3 every factor contributes. Else a parity change removes
            # the entire old odd block or inserts the entire new one.
            if p in (2, 3):
                lower += weight
            elif old % 2:
                lower -= old * weight
            else:
                lower += (old + 1) * weight
            exponents[p] += 1
            number //= p
        if n in targets:
            margins[n] = 3 * lower - upper
    return margins


################################################################
def multiply(left: Polynomial, right: Polynomial, p: int, target: int) -> Polynomial:
    """Multiply ascending coefficients modulo p and X³ - 3X² - target."""
    product = [0] * 5
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    # Reduce the fourth power first because it can contribute to the cube.
    for degree in (4, 3):
        product[degree - 1] += 3 * product[degree]
        product[degree - 3] += target * product[degree]
    return product[0] % p, product[1] % p, product[2] % p


################################################################
def power_of_x(exponent: int, p: int, target: int) -> Polynomial:
    """Exponentiate X in the cubic residue algebra by repeated squaring."""
    result: Polynomial = (1, 0, 0)
    base = X
    while exponent:
        if exponent % 2:
            result = multiply(result, base, p, target)
        base = multiply(base, base, p, target)
        exponent //= 2
    return result


################################################################
def irreducible(p: int, target: int) -> bool:
    """Test the monic cubic for irreducibility over the prime field."""
    # Dividing X^(p³) - X forces distinct factors of degrees one or three.
    # Excluding complete splitting leaves exactly a single cubic factor.
    return power_of_x(p**3, p, target) == X and power_of_x(p, p, target) != X


################################################################
def by_frobenius(n: int, sign: int, window: int, factors: list[int]) -> int:
    """Use sieve primes and direct factorial products for the first obstruction."""
    for p in range(n + 1, n + window + 1):
        if factors[p] != p:
            continue
        residue = 1
        for j in range(2, n + 1):
            residue = residue * j % p
        if irreducible(p, 4 * sign * residue % p):
            return p
    raise ArithmeticError(f"no Frobenius witness at {n=}, {sign=}, {window=}")


# --- Comparison and reporting --- #


################################################################
def audit(indices: list[int], window: int = PRIME_WINDOW) -> list[Check]:
    """Require both bounds and exact agreement on each signed first prime."""
    if not indices or indices != sorted(set(indices)) or indices[0] < FIRST_FACTORIAL:
        raise ValueError("expected strictly increasing indices starting at n >= 2")
    if window < 1:
        raise ValueError("expected a positive prime window")
    primes = [p for p in range(2, indices[-1] + 1) if trial_prime(p)]
    factors = largest_factors(indices[-1] + window)
    updates = update_margins(indices, factors)
    rows: list[Check] = []
    for n in indices:
        margin = legendre_margin(n, primes)
        if margin < 0 or updates[n] < 0:
            raise ArithmeticError(
                f"insufficient capacity at {n=}: {margin}, {updates[n]}"
            )
        witnesses: list[int] = []
        for sign in SIGNS:
            first = by_substitution(n, sign, window)
            second = by_frobenius(n, sign, window, factors)
            if first != second:
                raise ArithmeticError(
                    f"witness mismatch at {n=}, {sign=}: {first}, {second}"
                )
            witnesses.append(first)
        rows.append(Check(n, witnesses[0], witnesses[1], margin, updates[n]))
    return rows


################################################################
def match_legacy(rows: list[Check], legacy: dict[int, int]) -> None:
    """Reproduce the archived alternating signs on their overlap with our range."""
    # Substituting z = 1 - w negates (w-1)²(w+2), so even n needs the minus row.
    indexed = {r.n: r.positive if r.n % 2 else r.negative for r in rows}
    for n, p in legacy.items():
        if indexed.get(n) != p:
            raise ArithmeticError(f"A8.80 prime mismatch at {n=}, expected {p}")


################################################################
def witness_digest(pairs: list[tuple[int, int]]) -> str:
    """Hash the ASCII rows n,p in ascending n, each terminated by a newline."""
    encoded = "".join(f"{n},{p}\n" for n, p in pairs).encode("ascii")
    return sha256(encoded).hexdigest()


################################################################
def main() -> None:
    """Print the provenance, residual counts, conservative margins and row hashes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    root = parser.parse_args().root
    survivors, legacy = read_screen(root)
    controls = range(FIRST_FACTORIAL, FIRST_MIRROR_LEVEL + 1)
    rows = audit(sorted(set(survivors).union(controls)))
    match_legacy(rows, legacy)
    primary = [r for r in rows if r.n >= FIRST_MIRROR_LEVEL and r.n in legacy]
    even = sum(row.n % 2 == 0 for row in primary)
    print(f"A8.80 {SCREEN_START}..{SCREEN_END} archived survivors {len(survivors)}")
    print(f"last survivor {survivors[-1]}, SHA-256 {SURVIVORS_SHA256}")
    print(f"rechecked {len(rows)}, A8.80 primes matched {len(legacy)}")
    print(f"archived survivors with n >= 9: {len(primary)} including {even} even")
    print("minimum Legendre margin, n", min((r.legendre, r.n) for r in rows))
    print("minimum updated margin, n", min((r.updated, r.n) for r in rows))
    positive = [(r.n, r.positive) for r in rows]
    negative = [(r.n, r.negative) for r in rows]
    for name, pairs in (("plus", positive), ("minus", negative)):
        print(name, "largest gap, n, p", max((p - n, n, p) for n, p in pairs))
        print(name, "SHA-256", witness_digest(pairs))
    print(
        "plus survivors n >= 9 SHA-256",
        witness_digest([(r.n, r.positive) for r in primary]),
    )


# --- Entry point --- #


if __name__ == "__main__":
    main()
