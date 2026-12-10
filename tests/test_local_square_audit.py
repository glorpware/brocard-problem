"""Independent regression checks for the local-square audit and singular lifts."""

import ast
import json
import runpy
import subprocess
import sys
from math import factorial
from pathlib import Path
from typing import Any

import pytest

REPOSITORY = Path(__file__).resolve().parents[1]
SCRIPT = REPOSITORY / "scripts" / "modular" / "local_square_audit.py"
DATA = REPOSITORY / "docs" / "data" / "b3-local-square-audit-1000.json"


def load_script() -> dict[str, Any]:
    """Load the audit without invoking its command-line entry point."""
    return runpy.run_path(str(SCRIPT))


def test_stripping_a_square_factor_cannot_reject_the_known_solution() -> None:
    """The k=6, p=11 exceptional prime sees zero, despite the kernel symbol -1."""
    audit = load_script()
    p = 11
    squares = {x * x % p for x in range(p)}
    actual = factorial(5) + 1
    tail = factorial(5)
    assert actual == 121
    assert tail * (tail + 1) % p == 0
    assert 30 % p not in squares
    assert audit["exact_profile"](actual, p) == (True, True, True, 2, 1)
    assert audit["wilson_profile"](5, p, squares) == (True, True, True, 2, 1)


@pytest.mark.parametrize(
    ("n", "p", "unit", "residue"),
    [(23, 47, 19, 41971), (562, 563, 290, 91921010)],
)
def test_even_valuations_with_nonsquare_units_fail_at_the_cube(
    n: int, p: int, unit: int, residue: int
) -> None:
    """Each singular example passes p² but fails p³ by an explicit unit test."""
    audit = load_script()
    value = factorial(n) + 1
    squares = {x * x % p for x in range(p)}
    assert value % (p * p) == 0
    assert value % (p**3) == residue == unit * p * p
    assert unit not in squares
    expected = (True, True, False, 2, unit)
    assert audit["exact_profile"](value, p) == expected
    assert audit["wilson_profile"](n, p, squares) == expected


def test_prime_square_profiles_match_all_residues_directly() -> None:
    """Enumerating every square modulo p² independently checks both first layers."""
    audit = load_script()
    for p in (11, 13, 17, 19):
        squares = {x * x % p for x in range(p)}
        squares_squared = {x * x % (p * p) for x in range(p * p)}
        for n in range(4, p):
            value = factorial(n) + 1
            profile = audit["wilson_profile"](n, p, squares)
            assert profile.prime == (value % p in squares)
            assert profile.prime_square == (value % (p * p) in squares_squared)


def test_first_layer_survivors_and_committed_data_reproduce() -> None:
    """Both methods replay every profile in the committed 8..1000 certificate."""
    audit = load_script()
    computed = audit["survey"](1000)
    assert computed == json.loads(DATA.read_text(encoding="utf-8"))
    assert computed["survivors"] == {
        "prime": [12, 14, 15, 23],
        "prime_square": [12, 15, 23],
        "all_prime_powers": [12, 15, 23],
    }
    assert computed["counts"]["pairs"] == 72_576
    assert computed["integer_square_indices"] == []


def test_method_disagreement_is_fatal() -> None:
    """A wrong second method cannot produce a verified survey."""
    audit = load_script()
    survey = audit["survey"]
    survey.__globals__["wilson_profile"] = lambda n, p, squares: None
    with pytest.raises(ValueError, match="local methods differ at n=8"):
        survey(8)


def test_verification_survives_optimized_python(tmp_path: Path) -> None:
    """Optimized execution retains checks and produces the same finite data."""
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
    output = tmp_path / "audit.json"
    result = subprocess.run(
        [
            sys.executable,
            "-O",
            "-I",
            str(SCRIPT),
            "--limit",
            "24",
            "--output",
            str(output),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(output.read_text(encoding="utf-8")) == load_script()["survey"](24)


def test_invalid_range_is_refused() -> None:
    """The advertised audit begins at eight; lower upper bounds are invalid."""
    with pytest.raises(ValueError, match="at least 8"):
        load_script()["survey"](7)
