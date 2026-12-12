"""Exercise norm certificates, both filtration methods and small direct controls."""

# --- Imports --- #
from dataclasses import replace
from math import gcd
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
DRIVER = run_path(str(ROOT / "scripts/modular/ramified_depth.py"))
A = DRIVER["lifts"]
B = DRIVER["tree"]
PRIMES = DRIVER["sieve"](73)
ROOTS: dict[int, dict[int, int]] = {}
for p in PRIMES[1:]:
    ROOTS[p] = {i**2 % p: i for i in range(1, p // 2 + 1)}


# --- Ideal arithmetic --- #


################################################################
def test_primitive_orientation() -> None:
    """The two ideals above 11 in the golden ratio field are different."""
    f = A.field(5, PRIMES, ROOTS)
    first, other = A.Ideal(11, 4), A.Ideal(11, 8)
    unit = A.Ideal(1, 0)
    assert A.compose(f, first, other) == unit
    doubled = A.compose(f, first, first)
    assert doubled.t == 121
    assert doubled.r % 11 == 4
    assert A.quotient_root(f, first, 1, (4, -1), 1) == unit
    with pytest.raises(ArithmeticError, match="outside ideal"):
        A.quotient_root(f, other, 1, (4, -1), 1)
    with pytest.raises(ArithmeticError, match="wrong norm"):
        A.quotient_root(f, first, 1, (4, -1), 2)
    assert B.next_ideal(5, (11, 4), 1, (7, -1), 2) == (1, 0)
    with pytest.raises(ArithmeticError, match="oriented"):
        B.next_ideal(5, (11, 8), 1, (7, -1), 2)


################################################################
def test_bad_radicand_and_lattice() -> None:
    """An incomplete ramified list and a bad determinant must be rejected."""
    with pytest.raises(ArithmeticError, match="bad radicand"):
        A.field(35, (2, 3, 5), ROOTS)
    f = A.field(35, PRIMES, ROOTS)
    with pytest.raises(ArithmeticError, match="index"):
        A.normalize(f, [(2, 0), (1, 1)], 3)
    with pytest.raises(ArithmeticError, match="nonroot"):
        A.normalize(f, [(3, 0), (1, 1)], 3)
    with pytest.raises(ArithmeticError, match="index"):
        B.reconstruct([(2, 0), (1, 1)], 1, 0, 35)


################################################################
def test_initial_relations_and_failure_is_fatal() -> None:
    """A missing point must never be treated as a failed divisibility test."""
    f = A.field(2, PRIMES, ROOTS)
    assert A.span(A.initial(f)) == (2,)
    with patch.object(A, "SEARCH", (0,)), pytest.raises(ArithmeticError, match="norm"):
        A.initial(f)
    search = B.build(2, PRIMES)
    with (
        patch.object(B, "COEFFICIENTS", (0,)),
        pytest.raises(ArithmeticError, match="unresolved"),
    ):
        B.extend(search, (1, 0), 2, 1)


# --- Local quotients --- #


################################################################
@pytest.mark.parametrize(
    ("d", "p", "x", "y", "digits"),
    [(33, 2, 9, 1, 10), (33, 2, 9, -1, 9), (5, 11, 7, 1, 1), (5, 11, 7, -1, 1)],
)
def test_split_nonunits(d: int, p: int, x: int, y: int, digits: int) -> None:
    """Remove valuations separately, including the split dyadic prime."""
    f = A.field(d, PRIMES, ROOTS)
    modulus = p**digits
    root = A.split_root(f, p, modulus)
    assert root is not None
    pair = (x - y, 2 * y)
    assert A.norm(f, pair) % p == 0
    left = A.angular(f, pair, p, modulus, root)
    start = 3 if p == 2 else ROOTS[p][d % p]
    u, v = B.components(d, ((x, y),), p, digits, start)
    assert left == (u * pow(v, -1, modulus) % modulus, 0)
    assert A.evaluate(f, ((pair, -1),), p, modulus) == (
        v * pow(u, -1, modulus) % modulus,
        0,
    )
    assert gcd(u * v, p) == 1


################################################################
def test_ramified_sign_without_the_label() -> None:
    """Changing the recorded word alone cannot change a local order measurement."""
    f = A.field(6, PRIMES, ROOTS)
    lift = A.Lift(3, (((3, 1), 1),), A.Ideal(1, 0))
    assert A.local_height(f, lift, 3) == 1
    assert A.local_height(f, replace(lift, word=1), 3) == 1
    assert A.local_height(f, replace(lift, terms=(((3, 1), 2),)), 3) == 0
    with (
        patch.object(A, "evaluate", return_value=(0, 1)),
        pytest.raises(ArithmeticError, match="ramified sign"),
    ):
        A.local_height(f, lift, 3)


################################################################
def test_dyadic_odd_powers() -> None:
    """The two outputs at seven may be inverses, and must have the same depth."""
    assert DRIVER["canonical"](35, (2, 3)) == DRIVER["canonical"](35, (2, 1))
    assert DRIVER["canonical"](35, (2, 1)) != DRIVER["canonical"](35, (3, 0))
    with pytest.raises(ArithmeticError, match="zero element"):
        A.angular(A.field(35, PRIMES, ROOTS), (0, 0), 2, 4, None)
    with pytest.raises(ArithmeticError, match="valuation"):
        B.valuation(0, 2)


# --- Integrated comparisons --- #


################################################################
def test_all_small_and_first_deep_cases(capsys: pytest.CaptureFixture[str]) -> None:
    """Include the falsely surviving depth at 11 and the class ambiguities at 40,59."""
    rows = DRIVER["collect"](59)
    by_n = {row.n: row for row in rows}
    assert [r.n for r in rows if r.assigned] == [4, 5, 7]
    assert by_n[11].heights == (2, 0, 0, 1)
    assert by_n[11].depth == 5
    assert [len(x) for x in by_n[40].layers] == [3, 3, 1]
    assert by_n[40].layers[-1] == (7511,)
    assert [len(x) for x in by_n[59].layers] == [3, 3, 3, 1]
    assert by_n[59].layers[-1] == (19422151,)
    assert by_n[58].depth == 10
    DRIVER["report"](rows)
    assert "matching depth [4, 5, 7, 11]" in capsys.readouterr().out
    with pytest.raises(ArithmeticError, match="direct dyadic"):
        DRIVER["direct"](replace(by_n[11], depth=4), DRIVER["sieve"](11))


################################################################
def test_arithmetic_disagreement() -> None:
    """Reject the wrong 2-adic reading and conflicting input factorizations."""
    with pytest.raises(ArithmeticError, match="factorial disagreement"):
        DRIVER["compare"](4, (2, 3), {2: 3}, ROOTS)
    with (
        patch.object(B, "at_two", return_value=(2, (1, 0))),
        pytest.raises(ArithmeticError, match="heights or depth"),
    ):
        DRIVER["collect"](4)
    with pytest.raises(ArithmeticError, match="range"):
        DRIVER["collect"](737)


################################################################
def test_lookahead_and_exact_count() -> None:
    """The projected dimension is the number of norm solves at each step."""
    d = 35
    f = A.field(d, PRIMES, ROOTS)
    with patch.object(A, "solve", wraps=A.solve) as solve:
        groups, heights, depth, _, count = A.profile(f, PRIMES)
    assert groups == [(14,)]
    assert count == solve.call_count
    assert count >= max(heights)
    assert depth == 3
    with (
        patch.object(B, "extend", return_value=None),
        pytest.raises(ArithmeticError, match="principal chain ended"),
    ):
        B.measures(B.build(d, PRIMES), PRIMES, groups)
