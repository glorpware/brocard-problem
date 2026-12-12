"""Check both Wilson cluster verifiers against elementary finite oracles."""

# --- Imports --- #
import runpy
from itertools import combinations, product
from math import factorial, gcd, isqrt
from pathlib import Path

import pytest

# --- Configuration --- #
MODULAR = Path(__file__).resolve().parents[1] / "scripts/modular"
GLOBAL = runpy.run_path(str(MODULAR / "check_clusters.py"))
LOCAL = runpy.run_path(str(MODULAR / "crosscheck_clusters.py"))
DENOMINATOR_BOUND = 270
NUMERATOR_BOUND = 210
PRIME_LIMIT = 400
EXAMPLES = ((4, 5, 0), (5, 11, 0), (7, 13, 1), (167, 173, -1), (139, 149, 1))


# --- Independent arithmetic --- #


################################################################
def euler_product(a: int, n: int) -> int:
    """Evaluate small Jacobi symbols by trial division and Euler's criterion."""
    value = 1
    remainder = n
    for p in range(3, n + 1, 2):
        while remainder % p == 0:
            character = pow(a, (p - 1) // 2, p)
            value *= -1 if character == p - 1 else character
            remainder //= p
    assert remainder == 1
    return value


################################################################
def test_symbols() -> None:
    """Compare both methods with the Euler product for 28,350 small inputs."""
    for n in range(1, DENOMINATOR_BOUND, 2):
        for a in range(1, NUMERATOR_BOUND + 1):
            required = euler_product(a, n)
            assert GLOBAL["jacobi"](a, n) == required
            assert LOCAL["eisenstein"](a, n) == required


################################################################
def test_floor_sums() -> None:
    """Compare the Euclidean lattice recurrence with 194,880 literal sums."""
    for k, m, a, b in product(range(21), range(1, 30), range(20), range(16)):
        required = sum((a * i + b) // m for i in range(k))
        assert LOCAL["floor_sum"](k, m, a, b) == required


################################################################
def test_bad_denominators() -> None:
    """Reject the even and nonpositive cases outside the symbol domain."""
    for n in (0, 2, -3):
        with pytest.raises(ValueError, match="odd denominator"):
            GLOBAL["jacobi"](3, n)
        with pytest.raises(ValueError, match="lattice test"):
            LOCAL["eisenstein"](3, n)
    with pytest.raises(ValueError, match="positive divisor"):
        LOCAL["floor_sum"](7, 0, 1, 0)


################################################################
def test_wilson_transition() -> None:
    """Check hand examples and the neighboring factorial-divisor criterion."""
    for n, q, required in EXAMPLES:
        assert euler_product(factorial(n) + 1, q) == required
    for q in range(3, PRIME_LIMIT + 1, 2):
        if any(q % r == 0 for r in range(2, isqrt(q) + 1)):
            continue
        for j in range(1, q):
            left = (factorial(q - j) - (-1) ** (q - j)) % q == 0
            right = (factorial(j - 1) + 1) % q == 0
            assert left == right


# --- Certificate data and validation --- #


################################################################
def test_admissible_offsets() -> None:
    """Each supplied tuple omits a class modulo every prime through 50."""
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    assert GLOBAL["CERTIFICATES"] == LOCAL["CERTIFICATES"]
    for sign, offsets, _, table in GLOBAL["CERTIFICATES"]:
        diameter = {-1: 358, 1: 352}[sign]
        assert len(set(offsets)) == 50
        assert max(offsets) - min(offsets) == diameter
        assert len(table) == diameter // 2
        for p in primes:
            assert len({h % p for h in offsets}) < p


################################################################
def test_private_factors() -> None:
    """At diameter 8 only 11² and 71² survive as private factors."""
    base = 8 * factorial(8) * 2 * 7
    shifted, private, period = LOCAL["local_factors"](8)
    assert shifted == {2: 2, 4: 7, 6: 121, 8: 5041}
    assert private == {2: 1, 4: 1, 6: 121, 8: 5041}
    assert period == base
    shift, modulus = GLOBAL["reconstruct"](8, 41, (0, 0, 9, 23))
    assert modulus == base * 11**2 * 71**2
    assert (shift % base, shift % 121, shift % 5041) == (41, 9, 23)
    assert GLOBAL["private_part"](3**6 * 5, 3) == 5
    with pytest.raises(ValueError, match="positive factors"):
        GLOBAL["private_part"](0, 3)


################################################################
def test_minimal_certificate(monkeypatch: pytest.MonkeyPatch) -> None:
    """Gap 2 has W=2, with opposite signs at the upper residues 3 and 7."""
    direct = GLOBAL["check_signs"]
    local = LOCAL["verify_local"]
    monkeypatch.setitem(direct.__globals__, "SIZE", 2)
    monkeypatch.setitem(direct.__globals__, "WIDTHS", {-1: 2, 1: 2})
    monkeypatch.setitem(local.__globals__, "TARGET", 2)
    monkeypatch.setitem(local.__globals__, "LIMITS", {-1: 0, 1: 0})
    for sign, base in ((-1, 0), (1, 4)):
        assert direct(sign, (1, 3), base, (0,)) == (1, 6)
        assert local(sign, (1, 3), base, (0,)) == (2, 1, 6)
        with pytest.raises(ArithmeticError, match="Wilson symbol"):
            direct(-sign, (1, 3), base, (0,))
        with pytest.raises(ArithmeticError, match="Incorrect symbol"):
            local(-sign, (1, 3), base, (0,))
    with pytest.raises(ValueError, match="positive units"):
        direct(1, (1, 3), 1, (0,))
    with pytest.raises(ValueError, match="nonunit"):
        local(1, (1, 3), 1, (0,))


################################################################
def test_incomplete_certificates(monkeypatch: pytest.MonkeyPatch) -> None:
    """Both replays must reject a missing sign, offset or private residue."""
    sign, offsets, base, residues = GLOBAL["CERTIFICATES"][0]
    for script, method in ((GLOBAL, "check_signs"), (LOCAL, "verify_local")):
        main = script["main"]
        monkeypatch.setitem(
            main.__globals__, "CERTIFICATES", script["CERTIFICATES"][:1]
        )
        with pytest.raises(ValueError, match="Missing"):
            main()
        with pytest.raises(ValueError, match=r"offsets|candidates"):
            script[method](sign, offsets[:-1], base, residues)
        with pytest.raises(ValueError, match=r"private residue|missing representative"):
            script[method](sign, offsets, base, residues[:-1])


# --- Independent diameter obstruction --- #


################################################################
def compatible(subset: tuple[int, ...], sign: int) -> bool:
    """Test recent gaps directly with the four squarefree parts from the proof."""
    squarefree = {2: 2, 4: 42, 6: 30, 8: 35}
    for left, right in combinations(subset, 2):
        gap = right - left
        if gap <= 8 and euler_product(squarefree[gap], right) != sign:
            return False
    return True


################################################################
@pytest.mark.parametrize("sign", [-1, 1])
def test_brute_obstruction(sign: int, monkeypatch: pytest.MonkeyPatch) -> None:
    """Compare both searches with all subsets crossing the wheel boundary."""
    start, width, target = 839, 38, 6
    pool = [n for n in range(start, start + width + 1) if gcd(n, 840) == 1]
    viable = []
    for size in range(len(pool)):
        for tail in combinations(pool[1:], size):
            if compatible((start, *tail), sign):
                viable.append((start, *tail))
    rules = LOCAL["allowed_gaps"]()
    assert len(rules) == 192
    assert LOCAL["maximum_length"](pool, rules, sign) == max(map(len, viable))
    eligible = [subset for subset in viable if len(subset) >= target]
    omissions = set()
    for subset in eligible:
        omissions.update(set(range(11)) - {n % 11 for n in subset})
    search = GLOBAL["surviving_branches"]
    monkeypatch.setitem(search.__globals__, "SIZE", target)
    monkeypatch.setitem(search.__globals__, "FILTERS", {sign: (11,)})
    assert search(sign, start, width) == [int(bool(eligible)), len(omissions)]
    omit = LOCAL["omit_classes"]
    monkeypatch.setitem(omit.__globals__, "TARGET", target)
    assert len(omit([pool], 11, rules, sign)) == len(omissions)


################################################################
def test_nonprivate_factor(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keeping 7 both in 8! and 3!+1 breaks coprimality in the global CRT."""
    reconstruct = GLOBAL["reconstruct"]
    monkeypatch.setitem(reconstruct.__globals__, "private_part", lambda value, _: value)
    with pytest.raises(ArithmeticError, match="Shared prime"):
        reconstruct(8, 41, (0, 0, 9, 23))


################################################################
def test_nonunit_private_residue(monkeypatch: pytest.MonkeyPatch) -> None:
    """Both offsets pass the base wheel but t+11=121 fails the gap-six test."""
    local = LOCAL["verify_local"]
    monkeypatch.setitem(local.__globals__, "TARGET", 2)
    monkeypatch.setitem(local.__globals__, "LIMITS", {-1: 4})
    with pytest.raises(ValueError, match="progression at gap 6"):
        local(-1, (11, 17), 0, (0, 0, 110))


################################################################
def test_truncated_omissions(monkeypatch: pytest.MonkeyPatch) -> None:
    """At diameter 356 the wheel and 11 alone leave four surviving choices."""
    direct, local = GLOBAL["exclude_smaller"], LOCAL["exhaustive"]
    monkeypatch.setitem(direct.__globals__, "FILTERS", {-1: (11,)})
    monkeypatch.setitem(local.__globals__, "OMISSIONS", {-1: (11,)})
    for method in (direct, local):
        with pytest.raises(ArithmeticError, match="shorter tuples"):
            method(-1)
