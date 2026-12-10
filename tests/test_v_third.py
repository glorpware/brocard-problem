"""Targeted checks for the recursive descent and the finite sieves."""

# --- Imports --- #
import sys
from pathlib import Path

# --- Configuration --- #
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from v_cubic_kernel import primes_sieve
from v_cubic_tower import min_gcd, min_linear, row_ok, survey
from v_pell_conductors import scan as conductors
from v_square_shift_sieve import scan as shifts

sys.path.pop(0)


# --- Helpers --- #


################################################################
def mul(x: tuple[int, int], y: tuple[int, int], p: int) -> tuple[int, int]:
    """Multiply in F_p[omega], omega^2+omega+1=0."""
    a, b = x
    c, d = y
    return ((a * c - b * d) % p, (a * d + b * c - b * d) % p)


################################################################
def epow(x: tuple[int, int], k: int, p: int) -> tuple[int, int]:
    """Binary powering in the residue ring."""
    y = (1, 0)
    while k:
        if k & 1:
            y = mul(x, y, p)
        x = mul(x, x, p)
        k //= 2
    return y


################################################################
def norm(x: tuple[int, int], p: int) -> int:
    """Eisenstein norm reduced modulo p."""
    a, b = x
    return (a * a - a * b + b * b) % p


################################################################
def ratio(x: tuple[int, int], p: int) -> tuple[int, int]:
    """x/conj(x) = x^2/N(x)."""
    a, b = mul(x, x, p)
    inv = pow(norm(x, p), -1, p)
    return (a * inv % p, b * inv % p)


# --- Tests --- #


################################################################
def test_torus() -> None:
    """Exhaustively check torus parity at all small odd unramified primes."""
    for p in primes_sieve(61):
        if p <= 3:
            continue
        m = p - (1 if p % 3 == 1 else -1)
        qr = {j * j % p for j in range(1, p)}
        for a in range(p):
            for b in range(p):
                x = (a, b)
                w = norm(x, p)
                if not w:
                    continue
                assert epow(ratio(x, p), m // 2, p) == ((1 if w in qr else p - 1), 0)
                for k in (2, 4, 8, 16):
                    if row_ok(p, k) and epow(x, k, p)[1] == 0:
                        assert w in qr


################################################################
def test_affine() -> None:
    """Test the quartic-character lift on both orientations of two factors."""
    for p in primes_sieve(101):
        if p <= 3:
            continue
        m = p - (1 if p % 3 == 1 else -1)
        for k in (2, 4, 8):
            if m % (4 * k):
                continue
            for a, b in ((3, 1), (4, 1), (5, 2)):
                delta = (a, b)
                if not norm(delta, p):
                    continue
                for c, d in ((1, 0), (2, 1), (3, 2), (4, 3), (5, 4)):
                    eta = (c, d)
                    if not norm(eta, p):
                        continue
                    for t in (0, 1):
                        D = delta if t == 0 else ((a - b) % p, (-b) % p)
                        gam = mul(D, mul(eta, eta, p), p)
                        if epow(gam, k, p)[1] != 0:
                            continue
                        r = ratio(delta, p)
                        s = ratio(eta, p)
                        rhs = mul(epow(r, 3 * m // 4, p), epow(r, (m // 2) * t, p), p)
                        assert epow(s, m // 2, p) == rhs


################################################################
def test_allocations() -> None:
    """Enumerate all small valuations and both independent local tests."""
    for kind in (1, 2, 3):
        for e in range(1, 100):
            for k in (1, 2, 4, 8, 16, 32):
                for bit in (False, True):
                    for bad in (False, True):
                        assert min_gcd(kind, e, k, bit, bad) == min_linear(
                            kind, e, k, bit, bad
                        )


################################################################
def test_reproduction() -> None:
    """Small exact prefixes plus the first previously unresolved cubic index."""
    assert survey(4344, 4345)["unresolved"] == []
    assert conductors(100, 300)["counts"]
    report = shifts(500, 512)
    assert report[1]["hits"] == [(4, 5), (5, 11), (7, 71)]
    assert report[2]["hits"] == []
    assert report[12]["hits"] == [(7, 72)]
