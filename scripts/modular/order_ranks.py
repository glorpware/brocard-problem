"""Cross-check projected Legendre systems for real and imaginary orders."""

# --- Imports --- #
from dataclasses import dataclass
from math import factorial, isqrt, prod

# --- Configuration --- #
FIRST = 4
LAST = 8192
LEVELS = (2, 3, 4)
KNOWN = {4: 3, 5: 6, 7: 14}


# --- Types --- #
type Primes = tuple[int, ...]
type Words = frozenset[int]


################################################################
@dataclass(frozen=True)
class Profile:
    """Compare actual squarefree products, including the possible extra 2."""

    d: int
    mass_ok: bool
    base: Words
    selected: tuple[Words, ...]
    conductors: tuple[int, ...]


# --- Helpers --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Raise on a mismatch even under optimization."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def sieve(limit: int) -> Primes:
    """Use a sieve for the first prime stream."""
    good = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if good[p]:
            for multiple in range(p * p, limit + 1, p):
                good[multiple] = False
    return tuple(p for p in range(2, limit + 1) if good[p])


################################################################
def trial_primes(limit: int) -> Primes:
    """Use trial division for the second prime stream."""
    return tuple(
        p for p in range(2, limit + 1) if all(p % q for q in range(2, isqrt(p) + 1))
    )


################################################################
def positions(mask: int) -> list[int]:
    """Recover the prime indices of one bit vector."""
    indices: list[int] = []
    while mask:
        indices.append(mask.bit_length() - 1)
        mask ^= 1 << indices[-1]
    return indices


# --- First method, rows from tables of squares --- #


################################################################
def square_rows(primes: Primes) -> tuple[int, ...]:
    """Use 1 for a nonsquare unit and 0 for a square or the diagonal."""
    rows = [0]
    for p in primes[1:]:
        squares = {i * i % p for i in range(1, (p + 1) // 2)}
        rows.append(
            sum(1 << j for j, q in enumerate(primes) if q != p and q % p not in squares)
        )
    return tuple(rows)


################################################################
def row_solutions(mask: int, rows: list[int]) -> list[int]:
    """Eliminate largest bits and back-substitute to recover every word."""
    pivots = [0] * mask.bit_length()
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if not pivots[j]:
                pivots[j] = row
                break
            row ^= pivots[j]
    words = [0]
    for j in reversed(positions(mask)):
        if pivots[j]:
            words = [w | (((w & pivots[j]).bit_count() & 1) << j) for w in words]
        else:
            words += [w | (1 << j) for w in words]
    return words


################################################################
def floor_exponent(n: int, p: int) -> int:
    """Compute one Legendre valuation."""
    e = 0
    while n:
        n //= p
        e += n
    return e


################################################################
def by_rows(n: int, primes: Primes, table: tuple[int, ...]) -> Profile:
    """Use valuation floors, nonresidue parities and tests modulo 4, 8, 16."""
    exponents = [floor_exponent(n, p) for p in primes]
    active = [j for j, e in enumerate(exponents) if e & 1]
    d = prod(primes[j] for j in active)
    w = prod(primes[j] ** exponents[j] for j in active if j)
    dm = sum(1 << j for j in active)
    mask = dm | int(d % 4 == 3)
    base: list[int] = []
    tests: list[list[int]] = [[] for _ in LEVELS]
    conductors = [1] * len(LEVELS)
    for j, p in enumerate(primes[1:], 1):
        row = table[j]
        minus = ((row & dm).bit_count() + p // 2) % 2
        if exponents[j] & 1:
            base.append((row & mask) | (minus << j))
        elif not minus:
            order = p - (-1) ** (p // 2)
            for i, level in enumerate(LEVELS):
                if order % (1 << level) == 0:
                    tests[i].append(row & mask)
                    conductors[i] *= p
    values = {
        word: prod(primes[k] for k in positions(word))
        for word in row_solutions(mask, base)
    }
    passed = tuple(
        frozenset(
            d0
            for word, d0 in values.items()
            if all((word & row).bit_count() % 2 == 0 for row in extra)
        )
        for extra in tests
    )
    return Profile(
        d, w**4 > factorial(n), frozenset(values.values()), passed, tuple(conductors)
    )


# --- Second method, columns from Euler powers --- #


################################################################
def euler_columns(primes: Primes) -> tuple[int, ...]:
    """Build the off-diagonal column vectors by modular exponentiation."""
    return tuple(
        sum(
            1 << i
            for i, p in enumerate(primes)
            if p > 2 and pow(q, (p - 1) // 2, p) == p - 1
        )
        for q in primes
    )


################################################################
def column_solutions(pairs: list[tuple[int, int]]) -> set[int]:
    """Cancel the lowest bit and record column dependencies during reduction."""
    pivots: dict[int, tuple[int, int]] = {}
    kernel = {0}
    for j, column in pairs:
        selected = 1 << j
        while column:
            bit = column & -column
            if bit not in pivots:
                pivots[bit] = column, selected
                break
            row, word = pivots[bit]
            column ^= row
            selected ^= word
        if not column:
            kernel |= {w ^ selected for w in kernel}
    return kernel


################################################################
def ramified(primes: Primes, odd: list[int], d: int, table: tuple[int, ...]) -> Words:
    """Recover every passing product using exact diagonal cofactors."""
    columns = odd.copy()
    if d % 4 != 1:
        columns.insert(0, 0)
    active = sum(1 << j for j in odd)
    pairs: list[tuple[int, int]] = []
    for j in columns:
        p = primes[j]
        column = table[j] & active
        if p > 2 and pow(-(d // p), (p - 1) // 2, p) == p - 1:
            column |= 1 << j
        pairs.append((j, column))
    return frozenset(
        prod(p for j, p in enumerate(primes) if mask >> j & 1)
        for mask in column_solutions(pairs)
    )


################################################################
def by_columns(
    primes: Primes, table: tuple[int, ...], factors: dict[int, int], value: int
) -> Profile:
    """Use accumulated prime powers and direct symbols at each extra prime."""
    d = prod(p for p, e in factors.items() if e % 2)
    w = prod(p**e for p, e in factors.items() if p != 2 and e % 2)
    odd = [j for j, p in enumerate(primes) if j and factors[p] % 2]
    base = ramified(primes, odd, d, table)
    passed = [set(base) for _ in LEVELS]
    conductors = [1] * len(LEVELS)
    for p in primes[1:]:
        if d % p == 0:
            continue
        order = p - 1 if pow(d, (p - 1) // 2, p) == 1 else p + 1
        power = order & -order
        for i, level in enumerate(LEVELS):
            if power >= 2**level:
                conductors[i] *= p
                passed[i] = {k for k in passed[i] if pow(k, (p - 1) // 2, p) == 1}
    return Profile(
        d,
        w**3 > value // w,
        base,
        tuple(frozenset(v) for v in passed),
        tuple(conductors),
    )


################################################################
def update(factors: dict[int, int], n: int, primes: Primes) -> None:
    """Factor n by trial division and update the prime exponents of n!."""
    for p in primes:
        if p * p > n:
            break
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n > 1:
        factors[n] = factors.get(n, 0) + 1


# --- Comparisons and output --- #


################################################################
def verify(n: int, first: Profile, second: Profile) -> None:
    """Compare every kernel, including the trivial word and the controls."""
    ensure(first == second, f"row and column disagreement at {n}")
    f2, f3, f4 = first.selected
    ensure(1 in f2 <= f3 <= f4 <= first.base, "invalid containment")
    ensure(len(first.base) > 1, "missing principal relation")
    for group in (first.base, f2, f3, f4):
        ensure(len(group).bit_count() == 1, "invalid size")
    if n in KNOWN:
        ensure(KNOWN[n] in f3, "known distinguished class")
        if n != 7:
            ensure(KNOWN[n] in f2, "known nonsquare upper part")


################################################################
def report(label: str, counts: list[int]) -> None:
    """Print nontrivial counts, last index, nullity and total nonidentity words."""
    support = [i for i, count in enumerate(counts, FIRST) if count > 1]
    print(
        label,
        len(support),
        max(support, default=0),
        max(counts).bit_length() - 1,
        sum(counts) - len(counts),
    )


################################################################
def main() -> None:
    """Reconstruct the conductor systems independently at every integer."""
    left, right = sieve(LAST), trial_primes(LAST)
    rows, columns = square_rows(left), euler_columns(right)
    factors: dict[int, int] = {}
    value = 1
    counts: list[list[int]] = [[] for _ in range(5)]
    small: list[int] = []
    remaining: list[int] = []
    for n in range(2, LAST + 1):
        value *= n
        update(factors, n, right)
        if n < FIRST:
            continue
        first = by_rows(n, tuple(p for p in left if p <= n), rows)
        second = by_columns(tuple(sorted(factors)), columns, factors, value)
        verify(n, first, second)
        f2, f3, f4 = first.selected
        projected = frozenset(k for k in f2 if first.d % k == 0)
        for group, track in zip(
            (first.base, projected, f2, f3, f4), counts, strict=True
        ):
            track.append(len(group))
        if not first.mass_ok:
            small.append(n)
        if not first.mass_ok or len(f3) > 1:
            remaining.append(n)
    print("first, last, indices", FIRST, LAST, LAST + 1 - FIRST)
    print("system, nontrivial, last, max dimension, nonidentity total")
    for label, track in zip(
        ("base", "projected", "f2", "f3", "f4"), counts, strict=True
    ):
        report(label, track)
    print("W^4 at most n!", small)
    print("mass and f3 rank test survivors", len(remaining), remaining)


if __name__ == "__main__":
    main()
