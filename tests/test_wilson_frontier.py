"""Direct small factorial, primality, zero and fault controls for the frontier."""

# --- Imports --- #
import json
import sys
from math import factorial, isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "distances"))
try:
    import wilson_frontier as check
finally:
    sys.path.pop(0)

# --- Tests --- #


################################################################
@pytest.mark.parametrize("last", [111, 1600, 100000])
def test_sieve_and_lucas(last: int) -> None:
    """Compare every selected prime with ordinary trial division."""
    expected = [
        p
        for p in range(last + 1, last + check.PRIME_SPAN + 1)
        if all(p % d for d in range(2, isqrt(p) + 1))
    ]
    assert check.sieved_primes(last) == expected[: check.MAX_PRIMES]
    for p in expected[: check.MAX_PRIMES]:
        assert 1 < check.lucas_witness(p) < p


################################################################
@pytest.mark.parametrize("p", [9, 15, 25, 341, 561, 1729])
def test_pseudoprimes_rejected(p: int) -> None:
    """Divisibility and a Fermat test alone do not prove primality."""
    with pytest.raises(ArithmeticError, match="unproved prime"):
        check.lucas_witness(p)


################################################################
def test_bad_calls() -> None:
    """Reject invalid denominators, indices, and unsupported prime candidates."""
    with pytest.raises(ValueError, match="odd denominator"):
        check.jacobi(3, 10)
    with pytest.raises(ValueError, match="candidate"):
        check.lucas_witness(2)
    with pytest.raises(ValueError, match="nonempty"):
        check.verify(5, 4)
    with pytest.raises(ArithmeticError, match="invalid test primes"):
        check.verify(1, 1)


################################################################
@pytest.mark.parametrize("n", [4, 5, 7])
def test_known_roots_retained(n: int) -> None:
    """Never accept a zero residue or a square as an exclusion."""
    primes = check.sieved_primes(n)
    for method in (check.descending, check.ascending):
        with pytest.raises(ArithmeticError):
            method(n, n, primes)
    assert check.jacobi(factorial(n) + 1, isqrt(factorial(n) + 1)) == 0


################################################################
def test_direct_square_tables() -> None:
    """Check all witness positions against direct factorials and square sets."""
    first, last = 8, 250
    primes = check.sieved_primes(last)
    squares = [{a * a % p for a in range(p)} for p in primes]
    expected = bytearray()
    for n in range(first, last + 1):
        value = factorial(n) + 1
        expected.append(
            next(i + 1 for i, p in enumerate(primes) if value % p not in squares[i])
        )
    assert check.descending(first, last, primes) == expected
    assert check.ascending(first, last, primes) == expected


################################################################
def test_zero_at_upper_endpoint() -> None:
    """A first prime equal to last+1 gives a Wilson zero, requiring another."""
    record = check.verify(8, 1600)
    assert record["last_round_example"] == 1253
    assert record["sha256"] == (
        "3cd9d6600ecb6b8086640e112ce9c16bc6b34e66af650e96f427388279cfca0b"
    )
    assert check.ascending(1600, 1600, check.sieved_primes(1600))[0] > 1


################################################################
def test_corrupt_witness(monkeypatch: pytest.MonkeyPatch) -> None:
    """One inconsistent ordinal must fail before giving the block checksum."""
    monkeypatch.setattr(check, "ascending", lambda first, last, primes: bytearray([0]))
    with pytest.raises(ArithmeticError, match="incomplete or disagree"):
        check.verify(8, 8)


################################################################
def test_block_boundaries(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Block numbers are one-based, independent, and cannot be repeated."""
    monkeypatch.setattr(check, "FIRST", 8)
    monkeypatch.setattr(check, "WIDTH", 60)
    monkeypatch.setattr(sys, "argv", ["replay", "--blocks", "2", "1"])
    check.main()
    rows = [json.loads(row) for row in capsys.readouterr().out.splitlines()]
    assert [(row["first"], row["last"]) for row in rows] == [(68, 127), (8, 67)]
    monkeypatch.setattr(sys, "argv", ["replay", "--blocks", "1", "1"])
    with pytest.raises(SystemExit):
        check.main()
