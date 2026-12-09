"""Verify factorial depths at 2 and 3 for squarefree Pell kernels through a million."""

import sys
from collections import Counter
from math import factorial, isqrt, lcm, prod
from pathlib import Path

# Allow both a project checkout and the repository's isolated-Python invocation.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pell_local_ranks import seed_depth

from brocard_tools.numbers import factorial_valuation, primes_up_to

LIMIT = 1_000_000
PRIMES = primes_up_to(61)
type Profile = tuple[int, int, int, int, int, int]


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def pell_unit(d: int) -> tuple[int, int]:
    """Recover the least norm-one unit at the end of one continued-fraction period."""
    root = isqrt(d)
    m, denominator, digit = 0, 1, root
    old_x, x, old_y, y = 0, 1, 1, 0
    while True:
        old_x, x = x, digit * x + old_x
        old_y, y = y, digit * y + old_y
        m = denominator * digit - m
        denominator = (d - m * m) // denominator
        if denominator == 1:
            norm = x * x - d * y * y
            require(abs(norm) == 1, "check failed: abs(norm) == 1")
            if norm == -1:
                return 2 * x * x + 1, 2 * x * y
            return x, y
        digit = (root + m) // denominator


def required(n: int, two_in_d: int, three_in_d: int) -> tuple[int, int]:
    """Convert the factorial depths to depths in the second Pell coordinate."""
    return (
        (factorial_valuation(n, 2) - two_in_d + 1) // 2,
        (factorial_valuation(n, 3) - three_in_d + 1) // 2,
    )


def least_index(profile: Profile, n: int) -> int:
    """Return the least index simultaneously attaining the two specified depths."""
    r2, b2, r3, b3, d2, d3 = profile
    w2, w3 = required(n, d2, d3)
    return lcm(
        r2 * 2 ** max(0, w2 - b2) if w2 else 1,
        r3 * 3 ** max(0, w3 - b3) if w3 else 1,
    )


def squarefree_mask() -> bytearray:
    """Sieve out all multiples of squares."""
    mask = bytearray([1]) * (LIMIT + 1)
    for k in range(2, isqrt(LIMIT) + 1):
        mask[k * k :: k * k] = bytes(LIMIT // (k * k))
    return mask


def strip_small(x: int, n: int) -> int:
    """Remove the prime divisors through n, for n at most 63."""
    for p in PRIMES:
        if p > n:
            break
        while x % p == 0:
            x //= p
    return x


def small_kernels() -> dict[int, int]:
    """Enumerate squarefree products of primes at most 61 with their largest prime."""
    largest = {1: 1}
    for p in PRIMES:
        largest.update({d * p: p for d in largest if d * p <= LIMIT})
    del largest[1]
    return largest


def verify_modular_tail(x: int, y: int, moduli: tuple[int, ...]) -> None:
    """Independently exclude every admissible k for all n from 32 to 127."""
    # The target for each k is taken at the *first* n allowing that index.
    # All targets are divisible by 2^8 3^4. Screen most fields modulo it.
    small = 2**8 * 3**4
    trace = (2 * x) % small
    previous, current = 0, y % small
    for _ in moduli:
        if not current:
            break
        previous, current = current, (trace * current - previous) % small
    else:
        return
    modulus = lcm(*moduli)
    trace = (2 * x) % modulus
    previous, current = 0, y % modulus
    for target in moduli:
        require(current % target != 0, "check failed: current % target != 0")
        previous, current = current, (trace * current - previous) % modulus


def small_solutions(
    d: int, largest: int, x: int, y: int, profile: Profile
) -> dict[int, set[int]]:
    """Compare the least-index test with direct factorial divisibility at every k."""
    found: dict[int, set[int]] = {}
    for n in range(max(largest, 4), 32):
        cap = max(12, (n + 1) // 2)
        first = least_index(profile, n)
        x_j, s_j = 1, 0
        target = prod(p ** factorial_valuation(n, p) for p in (2, 3))
        # Method B tests every admitted k, without an order or lifting formula.
        direct: set[int] = set()
        first_passes = False
        for k in range(1, cap + 1):
            x_j, s_j = x * x_j + d * y * s_j, x * s_j + y * x_j
            if strip_small(s_j, n) != 1:
                continue
            if k == first:
                first_passes = True
            if x_j % 2 and (x_j * x_j - 1) % target == 0:
                direct.add((x_j - 1) // 2)
        require(
            bool(direct) == first_passes, "check failed: bool(direct) == first_passes"
        )
        if direct:
            found[n] = direct
    return found


def single_two_indices(largest: int, x: int, y: int, profile: Profile) -> set[int]:
    """Test the least 2-compatible power for all n through 63."""
    r2, b2, _, _, d2, _ = profile
    by_index: dict[int, list[int]] = {}
    for n in range(max(4, largest), 64):
        w2 = (factorial_valuation(n, 2) - d2 + 1) // 2
        k = r2 * 2 ** max(0, w2 - b2)
        if k <= max(12, (n + 1) // 2):
            by_index.setdefault(k, []).append(n)
    admitted = set()
    previous, current = 0, y
    for k in range(1, max(by_index, default=0) + 1):
        for n in by_index.get(k, []):
            if strip_small(current, n) == 1:
                admitted.add(n)
        previous, current = current, 2 * x * current - previous
    return admitted


def main() -> None:
    """Enumerate every field, replay all local rejections, and classify the prefix."""
    smooth_kernels = small_kernels()
    solutions: dict[int, set[int]] = {}
    one_prime: set[int] = set()
    profiles: Counter[Profile] = Counter()
    # Independently build target moduli from exact factorials divided by
    # their squarefree kernel at p, without calling the valuation formula.
    targets = {}
    for d2 in (0, 1):
        for d3 in (0, 1):
            moduli = []
            for k in range(1, 65):
                n = max(32, 2 * k - 1)
                f = factorial(n)
                modulus = 1
                for p, ramified in ((2, d2), (3, d3)):
                    if ramified:
                        f //= p
                    while f % p == 0:
                        modulus *= p
                        f //= p
                        if f % p == 0:
                            f //= p
                require(
                    modulus % (2**8 * 3**4) == 0,
                    "check failed: modulus % (2**8 * 3**4) == 0",
                )
                moduli.append(modulus)
            targets[d2, d3] = tuple(moduli)
    for d, squarefree in enumerate(squarefree_mask()):
        if d < 2 or not squarefree:
            continue
        x, y = pell_unit(d)
        require(x * x - d * y * y == 1, "check failed: x * x - d * y * y == 1")
        d2, d3 = int(d % 2 == 0), int(d % 3 == 0)
        profile = (*seed_depth(x, y, 2), *seed_depth(x, y, 3), d2, d3)
        profiles[profile] += 1
        verify_modular_tail(x, y, targets[d2, d3])
        if d in smooth_kernels:
            one_prime.update(single_two_indices(smooth_kernels[d], x, y, profile))
            for n, neighbours in small_solutions(
                d, smooth_kernels[d], x, y, profile
            ).items():
                solutions.setdefault(n, set()).update(neighbours)
    # Method A uses the lifted exponents, even for nonsmooth kernels.
    last = max(
        n
        for n in range(4, 128)
        if any(least_index(t, n) <= max(12, (n + 1) // 2) for t in profiles)
    )
    count_last = sum(
        count
        for t, count in profiles.items()
        if least_index(t, last) <= max(12, (last + 1) // 2)
    )
    require(last == 31, "check failed: last == 31")
    require(
        max(t[1] for t in profiles) == 21,
        "check failed: max(t[1] for t in profiles) == 21",
    )
    require(
        max(t[3] for t in profiles) == 13,
        "check failed: max(t[3] for t in profiles) == 13",
    )
    require(profiles.total() == 607925, "check failed: profiles.total() == 607925")
    require(
        sorted(solutions) == [4, 5, 6, 7, 8],
        "check failed: sorted(solutions) == [4, 5, 6, 7, 8]",
    )
    require(
        sorted(one_prime) == [4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15],
        "check failed: sorted(one_prime) == [4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15]",
    )
    print(f"2-depth alone, admitted indices: {sorted(one_prime)}")
    print(f"{profiles.total()} squarefree kernels, {len(profiles)} depth profiles")
    print(f"Last index surviving the local cap: {last} ({count_last} kernels)")
    print("Maximum first vanishing depths: 21 at 2 and 13 at 3")
    for n in sorted(solutions):
        print(f"n={n}: lower neighbours {sorted(solutions[n])}")


if __name__ == "__main__":
    main()
