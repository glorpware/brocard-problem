"""Compare the square relations of nearby factorial probes by two exact methods."""

# --- Imports --- #
from collections.abc import Iterator
from itertools import product
from math import factorial, isqrt, prod

# --- Configuration --- #
FIRST = 4
LAST = 12

# --- Types --- #
type Factors = dict[int, int]


# --- Helpers --- #


################################################################
def factor(value: int) -> Factors:
    """Factor a positive integer by trial division."""
    if value < 1:
        raise ValueError("positive input required")
    result: Factors = {}
    trial = 2
    while trial * trial <= value:
        while value % trial == 0:
            value //= trial
            result[trial] = result.get(trial, 0) + 1
        trial = 3 if trial == 2 else trial + 2
    if value > 1:
        result[value] = 1
    return result


################################################################
def modular_roots(n: int) -> Iterator[int]:
    """Enumerate all m in [2,n!] by the signs of m modulo blocks of n!/2."""
    if n < FIRST:
        raise ValueError("need a full dyadic sign")
    modulus = factorial(n) // 2
    blocks = [p**e for p, e in factor(modulus).items()]
    weights = [(modulus // t) * pow(modulus // t, -1, t) for t in blocks]
    residues = set()
    for signs in product((-1, 1), repeat=len(blocks)):
        residue = sum(x * y for x, y in zip(weights, signs, strict=True)) % modulus
        if residue in residues or (residue**2 - 1) % (2 * modulus):
            raise ArithmeticError("invalid root from the Chinese remainder theorem")
        residues.add(residue)
        if residue >= 2:
            yield residue
        yield residue + modulus


################################################################
def elimination(values: list[int]) -> set[int]:
    """Factor each probe and eliminate odd-valuation rows over the binary field."""
    rows: dict[int, int] = {}
    for bit, value in enumerate(values):
        for prime, exponent in factor(value).items():
            if exponent % 2:
                rows[prime] = rows.get(prime, 0) | (1 << bit)
    pivots: dict[int, int] = {}
    for row in rows.values():
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    answers = {0}
    for bit in range(len(values)):
        if bit in pivots:
            answers = {
                mask | (((mask & pivots[bit]).bit_count() % 2) << bit)
                for mask in answers
            }
        else:
            answers.update([mask | (1 << bit) for mask in answers])
    return answers


################################################################
def direct(n: int, m: int) -> set[int]:
    """Test every product using integer square roots and the shifted difference."""
    factors = [(m + a) ** 2 - (m**2 - 1) for a in range(2, n)]
    answers = set()
    for mask in range(1 << len(factors)):
        value = prod(x for i, x in enumerate(factors) if mask & (1 << i))
        if isqrt(value) ** 2 == value:
            answers.add(mask)
    return answers


################################################################
def check_signs(n: int, m: int, relations: set[int]) -> int:
    """Check multiplicativity on good coordinates before any linear extension."""
    total = 0
    for epsilon in (-1, 1):
        for p, exponent in factor(m - epsilon).items():
            modulus = 4 if p == 2 else p
            sign: dict[int, int] = {}
            for mask in relations:
                selected = [a for a in range(2, n) if mask & (1 << (a - 2))]
                if any(4 * (a + epsilon) ** 2 % p**exponent == 0 for a in selected):
                    continue
                bottom = prod(a + epsilon for a in selected)
                top = isqrt(prod(a * a + 2 * a * m + 1 for a in selected))
                while bottom % p == 0:
                    if top % p:
                        raise ArithmeticError("missing denominator factor")
                    top //= p
                    bottom //= p
                value = top * pow(bottom, -1, modulus) % modulus
                if value not in (1, modulus - 1):
                    raise ArithmeticError("unexpected sign residue")
                sign[mask] = 1 if value == 1 else -1
            for first, second in product(sign, repeat=2):
                if sign[first ^ second] != sign[first] * sign[second]:
                    raise ArithmeticError("local signs are not a character")
                total += 1
    return total


################################################################
def check_index(n: int) -> tuple[int, int, int, int, int]:
    """Compare complete kernels and count small examples, including exact solutions."""
    roots = 0
    dependent = 0
    dimension = 0
    signs = 0
    brown = 0
    for m in modular_roots(n):
        roots += 1
        values = [a * a + 2 * a * m + 1 for a in range(2, n)]
        relations = elimination(values)
        if relations != direct(n, m):
            raise ArithmeticError(f"relation spaces disagree at {(n, m)}")
        dependent += int(len(relations) > 1)
        dimension = max(dimension, len(relations).bit_length() - 1)
        signs += check_signs(n, m, relations)
        if m * m == factorial(n) + 1:
            if 1 not in relations:
                raise ArithmeticError("missing four-factor control")
            brown += 1
    return roots, dependent, dimension, signs, brown


# --- Entry point --- #


################################################################
def main() -> None:
    """Replay the finite comparison across the whole declared range."""
    print("n roots dependent maximum-nullity sign-products Brown")
    for n in range(FIRST, LAST + 1):
        print(n, *check_index(n))


if __name__ == "__main__":
    main()
