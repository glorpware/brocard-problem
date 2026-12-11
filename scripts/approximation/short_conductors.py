"""Check differencing, CRT collisions, and smooth sets on exact small grids."""

# --- Imports --- #

import itertools
import math
from collections import Counter
from collections.abc import Iterator, Sequence

# --- Configuration --- #

# Terminal primes, differencing primes, averaging width, and interval length.
GRIDS = (
    ((5,), (), 5, 23),
    ((5,), (3,), 6, 25),
    ((5, 7), (3, 11), 35, 405),
    ((11,), (3, 5, 7), 11, 107),
    # Fix: tiny grids let every positive-depth shift be bad with no failure.
    # These grids make the collision and complete-sum bounds nontrivial.
    ((11, 13), (3,), 149, 450),
    ((73,), (3, 5), 74, 370),
)
CHARACTER_LIMIT = 4000
CHARACTER_THRESHOLD = 7
TEST_LENGTH = 600


# --- Types --- #

type Factors = tuple[int, ...]


# --- Character arithmetic --- #


################################################################
def require(condition: bool, detail: str) -> None:
    """Stop at a failed control, including when optimization is enabled."""
    if not condition:
        raise ArithmeticError(detail)


################################################################
def subsets(items: Sequence[int]) -> Iterator[Factors]:
    """Enumerate all subsets of a sequence of distinct primes."""
    for size in range(len(items) + 1):
        yield from itertools.combinations(items, size)


################################################################
def character(factors: Factors) -> list[int]:
    """Compute one period of the Jacobi symbol from prime-field square tables."""
    residues = []
    for p in factors:
        residues.append({x * x % p for x in range(1, p)})
    period = []
    for x in range(math.prod(factors)):
        value = 1
        for p, squares in zip(factors, residues, strict=True):
            if x % p == 0:
                value = 0
            elif x % p not in squares:
                value = -value
        period.append(value)
    return period


################################################################
def sum_at_shifts(table: Sequence[int], shifts: Sequence[int], upper: int) -> int:
    """Sum a product of translated Jacobi symbols on a prefix."""
    size = len(table)
    return sum(
        math.prod(table[(x + shift) % size] for shift in shifts)
        for x in range(1, upper + 1)
    )


# --- Differencing --- #


################################################################
def signed_relations(terminal: Factors, steps: Factors, width: int) -> Counter[int]:
    """Check collisions by enumerating signed linear relations on the steps."""
    dimension = len(steps)
    frequency: Counter[int] = Counter()
    vectors = []
    for signs in itertools.product((-1, 0, 1), repeat=dimension):
        if any(signs):
            vectors.append([a * b for a, b in zip(signs, steps, strict=True)])
    for point in itertools.product(range(1, width + 1), repeat=dimension):
        sums = [math.sumprod(row, point) for row in vectors]
        divisor = 1
        for p in terminal:
            if any(value % p == 0 for value in sums):
                divisor *= p
        frequency[divisor] += 1
    return frequency


################################################################
def check_grid(
    terminal: Factors, steps: Factors, width: int, length: int
) -> tuple[int, int]:
    """Traverse the whole tree and check differencing and CRT collision bounds."""
    modulus = math.prod(terminal)
    depth = len(steps)
    require(width >= modulus, "terminal modulus condition")
    require(all(p * width <= length for p in steps), "shift condition")
    tables = [character(terminal + steps[j:]) for j in range(depth + 1)]
    collisions: Counter[int] = Counter()

    ################################################################
    def visit(level: int, shifts: list[int]) -> int:
        """Check each inequality and return the exact signed sum at this node."""
        upper = max(0, length - max(shifts))
        total = sum_at_shifts(tables[level], shifts, upper)
        if level == depth:
            bad = []
            for p in terminal:
                if len({s % p for s in shifts}) != len(shifts):
                    bad.append(p)
            product = math.prod(bad)
            collisions[product] += 1
            complete = sum_at_shifts(tables[level], shifts, modulus)
            bound = (2**depth) ** (2 * len(terminal)) * modulus * product
            require(complete * complete <= bound, "complete-sum estimate")
            require(
                abs(total) * modulus <= length * abs(complete) + modulus**2, "remainder"
            )
            return total
        child_sum = 0
        for h in range(1, width + 1):
            delta = h * steps[level]
            extended = shifts + [s + delta for s in shifts]
            child_sum += abs(visit(level + 1, extended))
        require(
            width * total**2 <= 2 * length**2 + 4 * length * child_sum,
            "differencing inequality",
        )
        return total

    visit(0, [0])
    count = width**depth
    require(collisions.total() == count, "terminal count")
    require(collisions == signed_relations(terminal, steps, width), "signed collisions")
    for subset in subsets(terminal):
        divisor = math.prod(subset)
        hits = sum(
            value for product, value in collisions.items() if product % divisor == 0
        )
        require(
            hits * divisor <= count * 2**depth * 4 ** (depth * len(subset)),
            "collision probability",
        )
    return count, count - collisions[1]


# --- Family of characters --- #


################################################################
def eligible(d: int) -> Factors | None:
    """Factor, reject squares and small prime factors, then test the positive run."""
    factors = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            factors.append(p)
            d //= p
            if d % p == 0:
                return None
        p += 1
    if d > 1:
        factors.append(d)
    if min(factors) <= CHARACTER_THRESHOLD:
        return None
    for u in range(2, CHARACTER_THRESHOLD + 1):
        sign = math.prod(1 if pow(u, (p - 1) // 2, p) == 1 else -1 for p in factors)
        if sign != 1:
            return None
    return tuple(factors)


################################################################
def smooth(x: int) -> bool:
    """Test for prime factors at most the positive-run threshold."""
    for p in range(2, CHARACTER_THRESHOLD + 1):
        while x % p == 0:
            x //= p
    return x == 1


################################################################
def check_family() -> tuple[int, int, int]:
    """Check all common test entries and pair correlations by inclusion-exclusion."""
    family = []
    for d in range(2, CHARACTER_LIMIT + 1):
        factors = eligible(d)
        if factors is not None:
            family.append(factors)
    tables = [character(f) for f in family]
    test_set = [x for x in range(1, TEST_LENGTH + 1) if smooth(x)]
    for table in tables:
        require(all(table[x % len(table)] == 1 for x in test_set), "common test set")
    common = 0
    diagonal = sum(
        sum(table[x % len(table)] ** 2 for x in range(1, TEST_LENGTH + 1))
        for table in tables
    )
    off_diagonal = 0
    # The four loops follow the pair, inclusion-exclusion term, argument, and
    # local factors of the same symbol. Retain all indices for the direct check.
    for i, j in itertools.combinations(range(len(family)), 2):
        u, v = tables[i], tables[j]
        actual = sum(u[x % len(u)] * v[x % len(v)] for x in range(1, TEST_LENGTH + 1))
        shared = sorted(set(family[i]) & set(family[j]))
        common += int(bool(shared))
        q_primes = tuple(sorted(set(family[i]) ^ set(family[j])))
        require(bool(q_primes), "distinct conductors")
        predicted = 0
        for subset in subsets(shared):
            divisor = math.prod(subset)
            partial = 0
            for y in range(1, TEST_LENGTH // divisor + 1):
                symbol = 1
                for p in q_primes:
                    value = pow(y * divisor, (p - 1) // 2, p)
                    symbol *= -1 if value == p - 1 else value
                partial += symbol
            predicted += (-1) ** len(subset) * partial
        require(actual == predicted, "common-factor inclusion-exclusion")
        off_diagonal += 2 * actual
    direct = sum(
        sum(t[x % len(t)] for t in tables) ** 2 for x in range(1, TEST_LENGTH + 1)
    )
    require(direct == diagonal + off_diagonal, "second moment")
    require(direct >= len(test_set) * len(family) ** 2, "test vector")
    require(common > 0, "exercise noncoprime conductors")
    return len(family), len(test_set), common


# --- Entry point --- #


################################################################
def main() -> None:
    """Report terminal shifts, collision counts, and character controls."""
    controls = [check_grid(*grid) for grid in GRIDS]
    print(
        f"{sum(x for x, _ in controls)} terminal polynomials, "
        f"{sum(y for _, y in controls)} bad"
    )
    count, tests, shared = check_family()
    print(f"{count} characters, {tests} smooth arguments, {math.comb(count, 2)} pairs")
    print(f"{shared} pairs share a prime factor")


if __name__ == "__main__":
    main()
