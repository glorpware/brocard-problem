"""Independent small-case checks for the square-cofactor computation."""

import runpy
from math import factorial, isqrt
from pathlib import Path
from typing import Any


def load_script() -> dict[str, Any]:
    """Load the standalone scan without requiring a package installation."""
    root = Path(__file__).resolve().parents[1]
    return runpy.run_path(str(root / "scripts/arithmetic/square_cofactor_scan.py"))


script = load_script()


def test_pell_algorithms_against_exhaustive_denominators() -> None:
    """Check all small nonsquare D and Y, including non-squarefree D."""
    for d in range(2, 90):
        if isqrt(d) ** 2 == d:
            continue
        for target in range(1, 60):
            expected = []
            for y in range(1, target + 1):
                if target % y:
                    continue
                x = isqrt(d * y * y + 1)
                if x * x == d * y * y + 1:
                    expected.append((target // y, x))
            expected.sort()
            assert script["quadratic_pell"](d, target)[0] == expected
            assert script["rational_pell"](d, target)[0] == expected


def test_decompositions_and_direct_divisors() -> None:
    """Factorials agree under incremental and Legendre decompositions."""
    primes = script["primes_up_to"](80)
    d, y = 1, 1
    exponents: dict[int, int] = {}
    for n in range(1, 81):
        d, y = script["update_split"](n, d, y, exponents)
        other_d, other_y, square_exponents = script["factorial_split"](n, primes)
        assert (d, y) == (other_d, other_y)
        assert d * y * y == factorial(n)
        if n < 4 or n > 35:
            continue
        assert (
            script["square_divisors"](factorial(n), square_exponents)
            == (script["quadratic_pell"](d, y)[0])
        )


def test_known_cofactor_families() -> None:
    """Recover all divisors of the known doubled Pell index at n=7 and n=10."""
    assert script["quadratic_pell"](35, 12)[0] == [(1, 71), (12, 6)]
    assert script["rational_pell"](7, 720)[0] == [(15, 127), (240, 8)]
    result = script["scan"](35, 35)
    assert result["solution_count"] == 16
    assert result["maximum_solutions_at_one_index"] == 2
    assert max(row["n"] for row in result["solutions"]) == 27


def test_rational_endpoint_and_no_early_divisor_inference() -> None:
    """The rational method handles the last admissible Pell denominator exactly."""
    # Pell D=2 has denominators 2,12,70,... .  Y=140 contains indices 1 and 3,
    # but not 2: missing a middle index cannot justify terminating a scan.
    assert script["quadratic_pell"](2, 140)[0] == [(2, 99), (70, 3)]
    assert script["rational_pell"](2, 140)[0] == [(2, 99), (70, 3)]
    assert script["rational_pell"](3, 1)[0] == [(1, 2)]


def test_admissible_indices_need_not_be_a_divisor_set() -> None:
    """For D=2,Y=420 the admissible indices are 1,2,3, without their lcm6."""
    # The denominators at indices 1,2,3,6 are respectively 2,12,70,13860.
    # Thus a general square-cofactor index set need not be the divisors of
    # its largest member; that statement needs Y itself to be a Pell coordinate.
    expected = [(6, 99), (35, 17), (210, 3)]
    assert script["quadratic_pell"](2, 420)[0] == expected
    assert script["rational_pell"](2, 420)[0] == expected
    assert 420 % 13860 != 0


def test_invalid_bounds() -> None:
    """Invalid domains cannot silently yield a certificate."""
    for algorithm in ("quadratic_pell", "rational_pell"):
        for d, target in ((1, 1), (4, 2), (3, 0), (-1, 1)):
            try:
                script[algorithm](d, target)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid Pell domain was accepted")
