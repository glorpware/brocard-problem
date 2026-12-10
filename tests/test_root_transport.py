"""Independent small exhaustive checks of the factorial-root path experiment."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "models"))
try:
    import root_transport
    import root_transport_boundary
finally:
    sys.path.pop(0)


def test_both_residue_methods_against_exhaustive_enumeration() -> None:
    """Check complete residue sets, including the exceptional step through eight."""
    for h, modulus, lifted in root_transport.lifted_roots(9):
        expected = [x for x in range(modulus) if x * (x + 1) % modulus == 0]
        assert root_transport.crt_roots(h) == (modulus, expected)
        assert lifted == expected


def test_anchor_is_minimal_and_has_no_nonzero_lift() -> None:
    """The exact anchor brackets each target and excludes every nonzero digit."""
    values = root_transport.factorial_moduli(120)
    for n in range(4, 121):
        h = root_transport.anchor(n, values)
        assert values[h] ** 2 >= math.factorial(n) // 4
        assert h == 4 or values[h - 1] ** 2 < math.factorial(n) // 4
        assert values[h] * (values[h] + 1) > values[n]


def test_lifetimes_and_inclusive_solution_boundary() -> None:
    """Exact known solutions survive; one explicit path lives for three steps."""
    values = root_transport.factorial_moduli(25)
    for n, h, x in ((4, 4, 2), (5, 4, 5), (7, 6, 35)):
        assert x * (x + 1) == values[n]
        assert root_transport.death_by_quotient(x, h, n, values[h]) == 0
        assert root_transport.death_by_modulus(x, h, n, values) == 0
    x = 591349760000
    assert x * (x + 1) <= values[25]
    assert all(x * (x + 1) % values[k] == 0 for k in range(16, 20))
    assert x * (x + 1) % values[20] != 0
    assert root_transport.death_by_quotient(x, 16, 25, values[16]) == 20
    assert root_transport.death_by_modulus(x, 16, 25, values) == 20


def test_complete_small_scan_against_integer_square_root() -> None:
    """Compare surviving paths with an independent direct square test."""
    results = root_transport.scan(40)
    expected = []
    for n in range(4, 41):
        f = math.factorial(n)
        m = math.isqrt(f + 1)
        if m * m == f + 1:
            expected.append([n, m])
    report = root_transport.report(40, results)
    assert report["solution_pairs"] == expected == [[4, 5], [5, 11], [7, 71]]
    assert report["maximum_death_delay"] == 4
    assert report["maximum_delay_targets"] == [25]
    assert next(row for row in results if row.n == 12).candidate_count == 0


def test_gray_minimum_against_direct_residue_enumeration() -> None:
    """The streaming boundary method has correct positive minima on small moduli."""
    for n in range(4, 10):
        modulus = math.factorial(n) // 4
        roots = [x for x in range(modulus) if x * (x + 1) % modulus == 0]
        assert root_transport_boundary.minimum_by_gray(n) == (roots[1], len(roots))


def test_four_step_counterexample_at_138() -> None:
    """A fixed exact witness survives four transitions and dies on the fifth."""
    verified = root_transport_boundary.verify_witness()
    values = root_transport.factorial_moduli(138)
    x = root_transport_boundary.WITNESS
    assert verified["death_delay"] == 5
    assert root_transport.anchor(138, values) == 80
    assert root_transport.death_by_quotient(x, 80, 138, values[80]) == 85
    assert root_transport.death_by_modulus(x, 80, 138, values) == 85
