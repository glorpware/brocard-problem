"""Compare two integer certificates for even radicands and the PRO-03 pairs."""

# --- Imports --- #
from collections.abc import Iterator
from dataclasses import dataclass
from math import factorial, isqrt, prod

# --- Configuration --- #
FIRST = 4
PAIR_LIMIT = 500
ORDER_LIMIT = 10_000

# --- Types --- #


################################################################
@dataclass(frozen=True)
class Pair:
    """One exact square divisor, the old prime tests and the restricted product."""

    n: int
    p: int
    d: int
    index_bound: int
    support: int
    coarse_passes: bool
    tested: tuple[int, ...]
    unresolved: tuple[int, ...]
    blocks: tuple[tuple[int, int], ...]
    capacity: int
    excludes_square: bool


################################################################
@dataclass(frozen=True)
class Bounds:
    """The two sufficient tests simultaneous over all even radicands."""

    largest: int
    lower: int
    eligible: tuple[int, ...]
    capacity: int
    excludes_odd: bool
    excludes_square: bool


################################################################
@dataclass(frozen=True)
class Row:
    """All data compared at a factorial, including the complete list of pairs."""

    n: int
    target: int
    valuations: tuple[tuple[int, int], ...]
    bounds: Bounds
    pairs: tuple[Pair, ...]


# --- Method one, direct products and Euler's criterion --- #


################################################################
def trial_primes(limit: int) -> list[int]:
    """Test each candidate against all possible small divisors."""
    primes = []
    for p in range(2, limit + 1):
        if all(p % divisor for divisor in range(2, isqrt(p) + 1)):
            primes.append(p)
    return primes


################################################################
def legendre(n: int, p: int) -> int:
    """Return the factorial exponent at a prime."""
    exponent = 0
    while n:
        n //= p
        exponent += n
    return exponent


################################################################
def direct_bounds(target: int, exponents: dict[int, int]) -> Bounds:
    """Use the squarefree kernel and form the unavoidable blocks directly."""
    kernel = prod(p for p, e in exponents.items() if e % 2)
    blocks = [p**e for p, e in exponents.items() if p != 2 and e % 2]
    largest = max(blocks, default=1)
    lower = 2 ** exponents[2] * prod(blocks) // largest
    eligible = []
    capacity = 1
    for p, e in exponents.items():
        if p > 2 and e % 2 == 0 and pow(-kernel, (p - 1) // 2, p) == 1:
            eligible.append(p)
            capacity *= p ** (e // 2)
    small = 4 * capacity**2 * (capacity**2 - 1) < target
    return Bounds(largest, lower, tuple(eligible), capacity, lower**3 > target, small)


################################################################
def direct_pair(n: int, target: int, exponents: dict[int, int], c: int, p: int) -> Pair:
    """Remove p squared and compute every quantity in the resulting order."""
    d = c // p**2
    sign = 1 if pow(d, (p - 1) // 2, p) == 1 else -1
    bound = (p - sign) // 2
    support = prod(q**e for q, e in exponents.items() if d % q == 0)
    coarse = support**2 > 4 * target
    tested = tuple(q for q in exponents if bound % q == 0)
    unresolved = []
    for q in tested:
        if q == 2:
            passed = coarse
        else:
            lost = q ** exponents[q] if d % q == 0 else 1
            passed = (support // lost) ** q > target
        if not passed:
            unresolved.append(q)
    blocks = []
    for q, e in exponents.items():
        if q != 2 and d % q and e % 2 == 0 and pow(-d, (q - 1) // 2, q) == 1:
            blocks.append((q, e // 2))
    capacity = prod(q**a for q, a in blocks)
    small = 4 * capacity**2 * (capacity**2 - 1) < target
    return Pair(
        n,
        p,
        d,
        bound,
        support,
        coarse,
        tested,
        tuple(unresolved),
        tuple(blocks),
        capacity,
        small,
    )


################################################################
def direct(n: int, primes: list[int], pair_limit: int) -> Row:
    """Compute one row from scratch, finding the pairs by exact divisibility."""
    target = factorial(n)
    exponents = {p: legendre(n, p) for p in primes if p <= n}
    bounds = direct_bounds(target, exponents)
    pairs = []
    if n <= pair_limit:
        c = target // factorial(n // 2) ** 2
        for p in exponents:
            if p != 2 and c % p**2 == 0 and c % p**3:
                pairs.append(direct_pair(n, target, exponents, c, p))
    return Row(n, target, tuple(exponents.items()), bounds, tuple(pairs))


# --- Method two, cumulative stripped units and carries --- #


################################################################
def square_tables(limit: int) -> dict[int, bytearray]:
    """Sieve the primes and tabulate the nonzero squares by multiplication."""
    composite = bytearray(limit + 1)
    tables = {}
    for p in range(2, limit + 1):
        if composite[p]:
            continue
        for multiple in range(2 * p, limit + 1, p):
            composite[multiple] = 1
        table = bytearray(p)
        for x in range(1, p):
            table[x * x % p] = 1
        tables[p] = table
    return tables


################################################################
def advance(
    n: int,
    tables: dict[int, bytearray],
    exponents: dict[int, int],
    units: dict[int, int],
) -> None:
    """Multiply each stripped factorial by the corresponding stripped part of n."""
    for p in exponents:
        part = n
        while part % p == 0:
            exponents[p] += 1
            part //= p
        units[p] = units[p] * part % p
    if n in tables:
        exponents[n] = 1
        # The first stripped factorial at p is (p-1)!, which is -1 modulo p.
        units[n] = n - 1


################################################################
def cumulative_bounds(
    target: int,
    exponents: dict[int, int],
    tables: dict[int, bytearray],
    units: dict[int, int],
) -> Bounds:
    """Divide away optional blocks, using the literal stripped factorial signs."""
    largest = 1
    optional = 1
    eligible = []
    capacity = 1
    for p, e in exponents.items():
        if p == 2:
            continue
        if e % 2:
            largest = max(largest, p**e)
            continue
        block = p ** (e // 2)
        optional *= block * block
        if tables[p][-units[p] % p]:
            eligible.append(p)
            capacity *= block
    complement = optional * largest
    lower = target // complement
    odd = lower * lower > complement
    small = (2 * capacity * capacity - 1) ** 2 < target + 1
    return Bounds(largest, lower, tuple(eligible), capacity, odd, small)


################################################################
def carries(n: int, p: int) -> int:
    """Count the odd quotients in the Legendre sum."""
    total = 0
    power = p
    while power <= n:
        total += (n // power) % 2
        power *= p
    return total


################################################################
def torus_bound(p: int, unit: int) -> int:
    """Count norm-one pairs modulo p and divide out the two scalar signs."""
    count = 0
    for x in range(p):
        for y in range(p):
            if (x * x - unit * y * y) % p == 1:
                count += 1
    return count // 2


################################################################
def prime_factors(number: int) -> list[int]:
    """Extract distinct prime divisors by division, including the final prime."""
    factors = []
    divisor = 2
    while number > 1:
        if number % divisor == 0:
            factors.append(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor += 1
    return factors


################################################################
def carry_pairs(
    n: int,
    target: int,
    exponents: dict[int, int],
    units: dict[int, int],
    eligible: tuple[int, ...],
) -> tuple[Pair, ...]:
    """Construct the pairs from carries and restrict the global eligible list."""
    counts = {p: carries(n, p) for p in exponents}
    pairs = []
    for p, count in counts.items():
        if p == 2 or count != 2:
            continue
        retained = {q for q, c in counts.items() if c and q != p}
        d = prod(q ** counts[q] for q in retained)
        complement = prod(q**e for q, e in exponents.items() if q not in retained)
        support = target // complement
        coarse = support > 4 * complement
        bound = torus_bound(p, units[p])
        tested = tuple(prime_factors(bound))
        unresolved = []
        for q in tested:
            if q == 2:
                passed = coarse
            else:
                loss = exponents[q] if q in retained else 0
                passed = support**q > target * q ** (q * loss)
            if not passed:
                unresolved.append(q)
        blocks = tuple((q, exponents[q] // 2) for q in eligible if q not in retained)
        capacity = isqrt(prod(q ** (2 * a) for q, a in blocks))
        small = (2 * capacity**2 - 1) ** 2 < target + 1
        pairs.append(
            Pair(
                n,
                p,
                d,
                bound,
                support,
                coarse,
                tested,
                tuple(unresolved),
                blocks,
                capacity,
                small,
            )
        )
    return tuple(pairs)


################################################################
def sweep(limit: int, pair_limit: int) -> Iterator[Row]:
    """Visit each factorial in order, updating the valuation and unit arrays."""
    tables = square_tables(limit)
    exponents: dict[int, int] = {}
    units: dict[int, int] = {}
    target = 1
    for n in range(2, limit + 1):
        target *= n
        advance(n, tables, exponents, units)
        if n < FIRST:
            continue
        bounds = cumulative_bounds(target, exponents, tables, units)
        pairs: tuple[Pair, ...] = ()
        if n <= pair_limit:
            pairs = carry_pairs(n, target, exponents, units, bounds.eligible)
        yield Row(n, target, tuple(exponents.items()), bounds, pairs)


# --- Comparison and report --- #


################################################################
def audit(limit: int, pair_limit: int) -> list[Pair]:
    """Require full row equality and both simultaneous inequalities at every n."""
    if not FIRST <= pair_limit <= limit:
        raise ValueError("require 4 <= pair_limit <= limit")
    primes = trial_primes(limit)
    pairs = []
    for n, row in zip(range(FIRST, limit + 1), sweep(limit, pair_limit), strict=True):
        if direct(n, primes, pair_limit) != row:
            raise ArithmeticError(f"disagreement at n={n}")
        if not row.bounds.excludes_odd or not row.bounds.excludes_square:
            raise ArithmeticError(f"inconclusive uniform tests at n={n}")
        for pair in row.pairs:
            if (pair.capacity % pair.p == 0) != (pair.index_bound % 2 == 0):
                raise ArithmeticError(f"inconsistent character at {(n, pair.p)}")
            if not pair.excludes_square:
                raise ArithmeticError(f"inconclusive square test at {(n, pair.p)}")
            if any(q != 2 for q in pair.unresolved):
                raise ArithmeticError(f"inconclusive odd prime at {(n, pair.p)}")
            pairs.append(pair)
    return pairs


################################################################
def main() -> None:
    """Print counts and the restricted prime blocks for the old residual cases."""
    pairs = audit(ORDER_LIMIT, PAIR_LIMIT)
    automatic = sum(row.index_bound == 1 for row in pairs)
    residual = [row for row in pairs if row.unresolved]
    additional = len(pairs) - automatic - len(residual)
    even = sum(row.index_bound % 2 == 0 for row in pairs)
    coarse = sum(row.coarse_passes for row in pairs)
    count = ORDER_LIMIT - FIRST + 1
    print(f"n={FIRST}..{ORDER_LIMIT} both uniform tests passed at {count}")
    print(
        f"n={FIRST}..{PAIR_LIMIT} pairs={len(pairs)} coarse={coarse} even_bound={even}"
    )
    print(f"automatic={automatic} additional={additional} unresolved={len(residual)}")
    print(f"square exclusions={len(pairs)} including all {even} even bounds")
    print("n p M (prime, half-exponent) bits(Phi(K)) bits(F)")
    for row in residual:
        value = 4 * row.capacity**2 * (row.capacity**2 - 1)
        print(
            row.n,
            row.p,
            row.index_bound,
            row.blocks,
            value.bit_length(),
            factorial(row.n).bit_length(),
        )


if __name__ == "__main__":
    main()
