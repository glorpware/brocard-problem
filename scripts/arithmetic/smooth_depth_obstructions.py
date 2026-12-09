"""Reproduce the finite prime-power and squarefree cases of the two-depth problem."""

import sys
from math import factorial, isqrt
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from smooth_neighbour_profiles import TABLE_A


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def prime_factors(value: int) -> dict[int, int]:
    """Factor a positive integer by trial division."""
    factors: dict[int, int] = {}
    trial = 2
    while trial * trial <= value:
        while value % trial == 0:
            value //= trial
            factors[trial] = factors.get(trial, 0) + 1
        trial += 1
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def smooth(value: int, n: int) -> bool:
    """Test n-smoothness by stripping every integer through n."""
    for d in range(2, n + 1):
        while value % d == 0:
            value //= d
    return value == 1


def prime_power_pairs(n: int) -> list[int]:
    """Use Bang-Zsigmondy to enumerate prime bases and exponents at either sign."""
    f = factorial(n) // 4
    depth = 1
    for p in (2, 3):
        while f % p == 0:
            f //= p
            depth *= p
    pairs: set[int] = set()
    for q in range(2, n + 1):
        if any(q % d == 0 for d in range(2, isqrt(q) + 1)):
            continue
        for e in range(1, max(n - 1, 6) + 1):
            x = q**e
            for a in (x - 1, x):
                if a * (a + 1) % depth == 0 and smooth(a * (a + 1), n):
                    pairs.add(a)
    return sorted(pairs)


def height_scan(n: int) -> list[int]:
    """Independently scan all heights using Lehmer's complete 11-smooth bound."""
    limit = next(height for p, _, height in TABLE_A if p == 11)
    needed = prime_factors(factorial(n) // 4)
    pairs = []
    for a in range(1, limit + 1):
        x, y = prime_factors(a), prime_factors(a + 1)
        if len(x) != 1 and len(y) != 1:
            continue
        support = x | y
        if max(support) > n:
            continue
        if all(support.get(p, 0) >= needed.get(p, 0) for p in (2, 3)):
            pairs.append(a)
    return pairs


def main() -> None:
    """Check all finite exceptions and the exact endpoints used in the proofs."""
    for n in range(4, 12):
        pairs = prime_power_pairs(n)
        require(pairs == height_scan(n), "check failed: pairs == height_scan(n)")
        print(f"n={n}: prime-power lower neighbours {pairs}")
    primorial = 1
    weak = []
    for n in range(2, 64):
        if prime_factors(n) == {n: 1}:
            primorial *= n
        if n < 4:
            continue
        f = factorial(n) // 4
        d = 1
        for p in (2, 3):
            while f % p == 0:
                f //= p
                d *= p
        if d - 1 <= primorial // 6:
            require(d - 1 == primorial // 6, "check failed: d - 1 == primorial // 6")
            weak.append((n, d - 1))
    require(weak == [(5, 5), (7, 35)], "check failed: weak == [(5, 5), (7, 35)]")
    print(f"Same side and squarefree opposite: {weak}")
    require(
        2**192 * 3**97 > (1 << 328) * 199**2 + 1,
        "check failed: 2**192 * 3**97 > (1 << 328) * 199**2 + 1",
    )
    n = 264
    u = n - n.bit_count() - 2
    v = sum(n // 3**j for j in range(1, 7))
    require(
        (1 << u) * 3**v > (1 << 464) + 1,
        "check failed: (1 << u) * 3**v > (1 << 464) + 1",
    )


if __name__ == "__main__":
    main()
