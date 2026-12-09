"""Independent arithmetic regression checks for the A11 profile calculations."""

import math
import runpy
from fractions import Fraction
from pathlib import Path

import pytest

_script = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/arithmetic/dyadic_profiles.py")
)
legendre_groups = _script["legendre_groups"]
recurrence_groups = _script["recurrence_groups"]
verify_case = _script["verify_case"]
coefficient_enclosure = _script["coefficient_enclosure"]
exact_log_brackets = _script["exact_log_brackets"]


def test_direct_factorials() -> None:
    """Check both algorithms against literal factorials and trial divisions."""
    for n in range(1, 25):
        for scales in range(1, 4):
            groups = verify_case(n, scales, full=True)
            bound = n << (scales - 1)
            expected: list[list[int]] = [[] for _ in groups]
            for prime in range(2, bound + 1):
                if any(prime % d == 0 for d in range(2, math.isqrt(prime) + 1)):
                    continue
                profile = 0
                for scale in range(scales):
                    value, parity = math.factorial(n << scale), 0
                    while value % prime == 0:
                        value //= prime
                        parity ^= 1
                    profile = (profile << 1) | parity
                expected[profile].append(prime)
            assert groups == tuple(tuple(group) for group in expected)


def test_square_cutoff_is_strict() -> None:
    """At p^2=T the missing Legendre term can reverse the last parity."""
    assert 3 in legendre_groups(9, 1)[0]
    assert (9 // 3) % 2 == 1
    # The former third case (p=5, n=10, two scales) had T=20 < 25, so it never reached
    # the boundary. These two do: T=25=5^2 at one scale and T=4=2^2 at two scales.
    assert 5 in legendre_groups(25, 1)[0]
    assert (25 // 5) % 2 == 1
    assert 2 in legendre_groups(2, 2)[3]
    assert (4 // 2) % 4 == 2


def test_all_32_existing_profiles() -> None:
    """Reproduce the existing five-scale example in its stated prime band."""
    groups = verify_case(10000, 5)
    assert all(any(2500 < p <= 5000 for p in group) for group in groups)


def test_prime_universe_and_orientation() -> None:
    """Primes in (n,2n] contribute precisely to profile 01."""
    n = 100
    restricted = legendre_groups(n, 2)
    full = recurrence_groups(n, 2, full=True)
    assert all(restricted[r] == full[r] for r in (0, 2, 3))
    assert tuple(p for p in full[1] if p <= n) == restricted[1]
    assert all(n < p <= 2 * n for p in set(full[1]) - set(restricted[1]))


def test_coefficient_bounds() -> None:
    """Check exact enclosure compatibility and the four closed-form constants."""
    values = (
        2 - math.pi / 4 - 1.5 * math.log(2),
        math.pi / 4 + 0.5 * math.log(2) - 1,
        math.pi / 4 - 0.5 * math.log(2),
        1.5 * math.log(2) - math.pi / 4,
    )
    for scales in range(1, 6):
        bounds = [coefficient_enclosure(scales, r, 128) for r in range(1 << scales)]
        assert sum(low for low, _ in bounds) < 1 < sum(high for _, high in bounds)
        for r, (low, high) in enumerate(bounds):
            assert Fraction(1, 6 * (1 << (scales - 1))) < low < high
            fine_low, fine_high = coefficient_enclosure(scales, r, 256)
            assert low <= fine_low < fine_high <= high
            if scales == 2:
                # The exact rational enclosures are much wider than float roundoff.
                assert float(low) < values[r] < float(high)


def test_integer_log_bounds() -> None:
    """Compare summed prime bounds with the exact product's bit length."""
    for group in verify_case(200, 3):
        lower, upper = exact_log_brackets(group)
        product = math.prod(group)
        exact_floor = (product ** _script["LOG_SCALE"]).bit_length() - 1
        assert lower <= exact_floor <= upper


@pytest.mark.parametrize(("n", "scales"), [(0, 2), (1, 0), (1, 17), (-1, 1)])
def test_invalid_inputs(n: int, scales: int) -> None:
    """Prevent ambiguous zero-factorial and unsupported-width calculations."""
    with pytest.raises(ValueError, match="require n"):
        legendre_groups(n, scales)
