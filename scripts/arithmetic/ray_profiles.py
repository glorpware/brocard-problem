"""Check odd-prime ray scores by direct norm search and decorated reduction."""

# --- Imports --- #
from dataclasses import dataclass
from functools import cache
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
FIRST = 4
LAST = 19
MAX_COEFFICIENT = 700000
POWER_MULTIPLIERS = (1, 2, 3, 4, 8)
DYADIC_MODULUS = 4
MAXIMAL_DYADIC_START = 6

# --- Types --- #
type Pair = tuple[int, int]
type Powers = dict[int, int]


################################################################
@dataclass(frozen=True)
class Field:
    """A positive fundamental discriminant, and the positive generator as half-pair."""

    discriminant: int
    trace: int
    coefficient: int


# --- Helpers --- #


################################################################
def ensure(condition: bool, message: str) -> None:
    """Fail closed even with optimized Python."""
    if not condition:
        raise ArithmeticError(message)


################################################################
def two_adic(x: int) -> int:
    """Return the exponent of two in a positive integer."""
    ensure(x > 0, "positive integer needed")
    return (x & -x).bit_length() - 1


################################################################
def trial_factor(x: int) -> Powers:
    """Factor one of the small diagnostic inputs."""
    factors: Powers = {}
    trial = 2
    while trial * trial <= x:
        while x % trial == 0:
            x //= trial
            factors[trial] = factors.get(trial, 0) + 1
        trial += 1
    if x > 1:
        factors[x] = 1
    return factors


################################################################
def count_factors(n: int) -> Powers:
    """Use Legendre's formula instead of trial-factorizing the factorial."""
    exponents: Powers = {}
    for p in range(2, n + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        quotient = n
        while quotient > 0:
            quotient //= p
            exponents[p] = exponents.get(p, 0) + quotient
    return exponents


################################################################
def find_generator(delta: int) -> Field:
    """Enumerate possible coefficients in order of increasing totally positive unit."""
    for b in range(1, MAX_COEFFICIENT + 1):
        target = delta * b * b + 4
        a = isqrt(target)
        if a * a == target:
            ensure((a - delta * b) % 2 == 0, "nonintegral half-pair")
            return Field(delta, a, b)
    raise ArithmeticError("increase coefficient cap")


################################################################
def residue_order(field: Field, modulus: int) -> int:
    """Compute generator order in the integral basis using repeated multiplication."""
    delta = field.discriminant
    linear = delta % 2
    constant = (delta - linear) // 4
    y = field.coefficient
    x = (field.trace - linear * y) // 2
    u, v = 1, 0
    for exponent in range(1, modulus * modulus + 1):
        u, v = (
            (x * u + constant * y * v) % modulus,
            (x * v + y * u + linear * y * v) % modulus,
        )
        if (u, v) == (1, 0):
            return exponent
    raise ArithmeticError("unit order exceeds residue ring size")


################################################################
def residue_group_size(delta: int, modulus: int) -> int:
    """Use the field splitting at p, including ramification and p=2."""
    if modulus == DYADIC_MODULUS:
        chi = {0: 0, 1: 1, 4: 0, 5: -1}[delta % 8]
        return 4 * (2 - chi)
    symbol = pow(delta, (modulus - 1) // 2, modulus)
    chi = -1 if symbol == modulus - 1 else symbol
    return (modulus - 1) * (modulus - chi)


# --- Independent lattice class count --- #


################################################################
@cache
def balanced_elements(field: Field, target_norm: int) -> tuple[Pair, ...]:
    """Enumerate generators in the norm shell up to signs and unit multiples."""
    delta = field.discriminant
    bound_square = abs(target_norm) * field.trace - 2 * target_norm
    bound = isqrt(bound_square // delta)
    elements: list[Pair] = []
    for b in range(bound + 1):
        test = delta * b * b + 4 * target_norm
        if test < 0:
            continue
        a = isqrt(test)
        if a * a != test or (a - delta * b) % 2:
            continue
        elements.append(((a - (delta % 2) * b) // 2, b))
        elements.append(((-a - (delta % 2) * b) // 2, b))
    return tuple(elements)


################################################################
def equivalent(field: Field, left: Pair, right: Pair) -> bool:
    """Check ordinary equivalence by principality of left times conjugate right."""
    a, b = left
    d, e = right
    delta = field.discriminant
    linear = delta % 2
    constant = (delta - linear) // 4
    norm = a * d
    columns = (
        (norm, 0),
        (a * (e + linear), -a),
        (d * b, d),
        (b * (e + linear) - constant, e - b),
    )
    for target in (norm, -norm):
        for u, v in balanced_elements(field, target):
            if all((x * v - y * u) % norm == 0 for x, y in columns):
                return True
    return False


################################################################
def lattice_classes(field: Field) -> tuple[int, int]:
    """Count ordinary classes using a box bound, and then account for signs."""
    delta = field.discriminant
    linear = delta % 2
    constant = (delta - linear) // 4
    representatives: list[Pair] = []
    tested = 0
    for a in range(1, isqrt(delta) + 1):
        for b in range(a):
            if (b * b + linear * b - constant) % a:
                continue
            tested += 1
            if not any(equivalent(field, (a, b), rep) for rep in representatives):
                representatives.append((a, b))
    factor = 1 if balanced_elements(field, -1) else 2
    return factor * len(representatives), tested


# --- Decorated reduction --- #


################################################################
def reduced_states(delta: int) -> dict[Pair, tuple[Pair, int]]:
    """Enumerate reduced forms with x=(b+sqrt(delta))/(2a) using exact inequalities."""
    states: dict[Pair, tuple[Pair, int]] = {}
    root = isqrt(delta)
    for a in range(1, root + 1):
        for b in range(abs(root - 2 * a), root + 1):
            numerator = delta - b * b
            if numerator % (4 * a) != 0 or gcd(a, b, numerator // (4 * a)) != 1:
                continue
            if (2 * a + b) ** 2 <= delta:
                continue
            if 2 * a > b and (2 * a - b) ** 2 >= delta:
                continue
            digit = (b + root) // (2 * a)
            next_b = 2 * a * digit - b
            next_a = (delta - next_b * next_b) // (4 * a)
            states[a, b] = ((next_a, next_b), digit)
    images = {image for image, digit in states.values()}
    ensure(bool(states) and set(states) == images, "incomplete reduction permutation")
    return states


################################################################
def two_steps(states: dict[Pair, tuple[Pair, int]]) -> dict[Pair, tuple[Pair, Pair]]:
    """Pair digits so that the conjugate of the multiplier is positive as well."""
    steps: dict[Pair, tuple[Pair, Pair]] = {}
    for state, (middle, digit) in states.items():
        end, last = states[middle]
        steps[state] = (end, (digit, last))
    return steps


################################################################
def cycle_count(permutation: dict[Pair, Pair]) -> int:
    """Count components of the bare permutation."""
    unseen = set(permutation)
    cycles = 0
    while unseen:
        start = next(iter(unseen))
        current = start
        while current in unseen:
            unseen.remove(current)
            current = permutation[current]
        ensure(current == start, "cycle failed to return")
        cycles += 1
    return cycles


################################################################
def mark_tables(
    delta: int, steps: dict[Pair, tuple[Pair, Pair]], mod: int
) -> dict[Pair, bytearray]:
    """Mark generators of each local ideal quotient, tested by the determinant."""
    tables: dict[Pair, bytearray] = {}
    for a, b in steps:
        c = (delta - b * b) // (4 * a)
        table = bytearray(mod * mod)
        for u in range(mod):
            for v in range(mod):
                norm = a * u * u + b * u * v - c * v * v
                table[mod * u + v] = int(gcd(norm, mod) == 1)
        ensure(sum(table) == residue_group_size(delta, mod), "fiber cardinality")
        tables[a, b] = table
    return tables


################################################################
def ray_cycles(
    delta: int, steps: dict[Pair, tuple[Pair, Pair]], mod: int
) -> tuple[int, int]:
    """Count lifted closed loops directly without a unit or regulator as input."""
    tables = mark_tables(delta, steps, mod)
    cycles = 0
    visited = 0
    for start, marks in tables.items():
        for index in range(mod * mod):
            if not marks[index]:
                continue
            cycles += 1
            state = start
            u, v = divmod(index, mod)
            while tables[state][mod * u + v]:
                tables[state][mod * u + v] = 0
                visited += 1
                state, digits = steps[state]
                for digit in digits:
                    u, v = v, (u + digit * v) % mod
            ensure(state == start and mod * u + v == index, "invalid marked cycle")
    return cycles, visited


# --- Factor labels and auxiliary checks --- #


################################################################
def principal_support(field: Field) -> int:
    """Test every ramified subset via positive norms with reduced generators."""
    delta = field.discriminant
    divisors = [1]
    relations: list[int] = []
    for p in trial_factor(delta):
        divisors.extend([q * p for q in divisors])
    for q in divisors[1:]:
        # Scaling by the positive unit and conjugating gives |b|²≤q(Tr η-2)/Δ.
        bound = isqrt((q * (field.trace - 2)) // delta)
        for b in range(bound + 1):
            target = delta * b * b + 4 * q
            a = isqrt(target)
            if a * a == target and (a - delta * b) % 2 == 0:
                relations.append(q)
                break
    ensure(len(relations) == 1, "wrong number of narrow principal subsets")
    return relations[0]


################################################################
def trace_generator_power(field: Field, exponent: int) -> int:
    """Compute the trace of a generator power using its characteristic relation."""
    u, v = 2, field.trace
    for _ in range(exponent):
        u, v = v, field.trace * v - u
    return u


################################################################
def full_exponent(field: Field, factorial_value: int) -> int:
    """Find the first return to the factorial order without ray input."""
    conductor = isqrt(4 * factorial_value // field.discriminant)
    x, y = field.trace, field.coefficient
    for exponent in range(1, conductor * conductor + 1):
        if y % conductor == 0:
            return exponent
        x, y = (
            (field.trace * x + field.discriminant * field.coefficient * y) // 2,
            (field.trace * y + field.coefficient * x) // 2,
        )
    raise ArithmeticError("missing scalar return")


################################################################
def check_tower(field: Field, n: int, scores: dict[int, int], h: int) -> None:
    """Compare the exact odd-prime assignments for a selection of positive powers."""
    t = two_adic(h)
    z = trace_generator_power(field, h >> t)
    parts = [z - 2, z + 2]
    for _ in range(t):
        parts.append(z * z)
        z = z * z - 2
    total = prod(parts)
    value = factorial(n)
    ensure(total == z * z - 4, "trace product")
    b = isqrt(total // (4 * value))
    ensure(total == 4 * value * b * b, "factorial coefficient")
    for p, score in scores.items():
        if p == 2:
            continue
        matches = [i for i, part in enumerate(parts) if part % p == 0]
        ensure(matches == [score], "two-adic level assigned to wrong trace factor")


################################################################
def check_claims(n: int, field: Field, scores: dict[int, int]) -> int:
    """Compare the labels, exact square test and ramified subset prediction."""
    all_powers = trial_factor(factorial(n))
    sizes = {p: p**e for p, e in all_powers.items() if p != 2}
    peak = max(scores[p] for p in sizes)
    upper = prod(sizes[p] for p in sizes if scores[p] == peak)
    lower = prod(sizes[p] for p in sizes if scores[p] != peak)
    d = 2 ** (all_powers[2] - 2)
    hit = upper == d * lower + 1 or d * upper == lower + 1
    target = factorial(n) + 1
    ensure(hit == (isqrt(target) ** 2 == target), "false Brown decision")
    if n >= MAXIMAL_DYADIC_START:
        candidate = prod(
            p**e for p, e in all_powers.items() if scores[p] == max(scores.values())
        )
        candidate //= 4 if scores[2] == max(scores.values()) else 1
        ensure((4 * candidate * (candidate - 1) == factorial(n)) == hit, "dyadic test")
    support = principal_support(field)
    # Odd signs alone do not detect a change of the ramified factor at two.
    expected = prod(p for p, e in trial_factor(field.trace + 2).items() if e % 2)
    ensure(support == expected, "ramified support")
    for p, e in all_powers.items():
        if p != 2 and e % 2 == 1:
            ensure((support % p == 0) == (scores[p] == 1), "ramified relation")
    h = full_exponent(field, factorial(n))
    for multiplier in POWER_MULTIPLIERS:
        check_tower(field, n, scores, h * multiplier)
    return int(hit)


# --- Entry point --- #


################################################################
def main() -> None:
    """Cross-check absolute and relative scores using independent data paths."""
    classes = 0
    marked = 0
    ray_numbers = 0
    count = 0
    state_count = 0
    ideal_count = 0
    for n in range(FIRST, LAST + 1):
        powers = count_factors(n)
        d = prod(p for p, e in powers.items() if e % 2 == 1)
        delta = d if d % 4 == 1 else 4 * d
        steps = two_steps(reduced_states(delta))
        state_count += len(steps)
        narrow = cycle_count({state: result[0] for state, result in steps.items()})
        classes += narrow
        field = find_generator(delta)
        independent, tested = lattice_classes(field)
        ideal_count += tested
        ensure(narrow == independent, "independent class number disagreement")
        scores: dict[int, int] = {}
        row: list[tuple[int, int, int]] = []
        for p in powers:
            if p == 2 and n < MAXIMAL_DYADIC_START:
                continue
            modulus = DYADIC_MODULUS if p == 2 else p
            rays, visited = ray_cycles(delta, steps, modulus)
            group = residue_group_size(delta, modulus)
            ensure(visited == len(steps) * group, "unexpected residue marks")
            order = residue_order(field, modulus)
            ensure(rays * order == group * independent, "ray counts disagree")
            scores[p] = two_adic(group) - two_adic(rays) + two_adic(narrow)
            row.append((p, rays, scores[p]))
            marked += visited
            ray_numbers += 1
        count += check_claims(n, field, scores)
        print(n, delta, narrow, row)
    ensure(count == 3, "known Brown controls")
    print("base states, ideals, classes, marked states, ray counts, powers, hits")
    powers_tested = len(POWER_MULTIPLIERS) * (LAST + 1 - FIRST)
    print(state_count, ideal_count, classes, marked, ray_numbers, powers_tested, count)


if __name__ == "__main__":
    main()
