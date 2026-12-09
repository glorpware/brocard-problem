"""Compare the 2,3-adic rank formula with direct iteration for integer Pell units."""

from math import lcm


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def valuation(value: int, prime: int) -> int:
    """Exponent of a prime in a positive integer."""
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def seed_depth(x: int, y: int, prime: int) -> tuple[int, int]:
    """Rank modulo 2 or 3 and valuation of the first vanishing coefficient."""
    if y % prime == 0:
        return 1, valuation(y, prime)
    if prime == 2 or x % 3 == 0:
        return 2, valuation(2 * x * y, prime)
    return 3, valuation((4 * x * x - 1) * y, 3)


def scalar_rank(x: int, y: int, two: int, three: int) -> int:
    """Least positive exponent giving a scalar modulo 2**two * 3**three."""
    rank = 1
    for prime, exponent in ((2, two), (3, three)):
        if exponent > 0:
            first, depth = seed_depth(x, y, prime)
            rank = lcm(rank, first * prime ** max(0, exponent - depth))
    return rank


def direct_rank(x: int, y: int, d: int, modulus: int) -> int:
    """Multiply in the quadratic ring until the coefficient vanishes."""
    a, b = x % modulus, y % modulus
    index = 1
    while b:
        a, b = (x * a + d * y * b) % modulus, (y * a + x * b) % modulus
        index += 1
    return index


def squarefree_split(value: int) -> tuple[int, int]:
    """Return the squarefree radicand and integral square-root cofactor."""
    radicand, cofactor = value, 1
    divisor = 2
    while divisor * divisor <= radicand:
        while radicand % (divisor * divisor) == 0:
            radicand //= divisor * divisor
            cofactor *= divisor
        divisor += 1
    return radicand, cofactor


def main() -> None:
    """Check every seed trace and conductor exponent pair in the stated range."""
    checks = 0
    seeds = 0
    three_cases = set()
    for x in range(2, 151):
        d, y = squarefree_split(x * x - 1)
        require(x * x - d * y * y == 1, "check failed: x * x - d * y * y == 1")
        seeds += 1
        three_cases.add(seed_depth(x, y, 3)[0])
        for two in range(5):
            for three in range(5):
                modulus = 2**two * 3**three
                predicted = scalar_rank(x, y, two, three)
                actual = direct_rank(x, y, d, modulus)
                if actual != predicted:
                    raise ValueError(
                        f"rank formula gives {predicted}, direct iteration {actual}, "
                        f"at x={x}, y={y}, d={d}, modulus 2^{two}*3^{three}"
                    )
                checks += 1
    require(three_cases == {1, 2, 3}, "check failed: three_cases == {1, 2, 3}")
    require(
        seed_depth(5, 2, 3) == (3, 2), "check failed: seed_depth(5, 2, 3) == (3, 2)"
    )
    print(f"{checks} exact comparisons across {seeds} Pell units")


if __name__ == "__main__":
    main()
