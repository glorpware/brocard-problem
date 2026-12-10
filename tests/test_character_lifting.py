"""Exact regression checks for higher-order character lifting."""

# --- Imports --- #
import runpy
from math import factorial, prod
from pathlib import Path
from random import Random

# --- Configuration --- #
M = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/side/character_lifting.py")
)


# --- Tests --- #


################################################################
def test_carry_and_terminal_check() -> None:
    """Check the carry from adding two low bits modulo four."""
    # Modulo 2, 1+1 is zero. The final bit must still be checked
    # once the variables have been fixed; XOR is not addition mod 4.
    rows = [(4, [1, 1], 0)]
    cores, _ = M["lift"](rows, [1, 1], "A")
    assert cores == [[0, 3], [0, 3]]
    assert [x for x in cores[0] if x.bit_count() % 4 == 0] == [0]


################################################################
def test_forced_high_column() -> None:
    """Verify both methods force the high bit for both signs."""
    rows = [(4, [1, 2, 0], 2), (4, [1, 0, 2], 0)]
    for method in ("A", "B"):
        cores, trace = M["lift"](rows, [1, 2, 4], method)
        assert cores == [[0], [2]]
        assert [row[2] for row in trace] == [2, 0]


# --- Helpers --- #


################################################################
def _valid(rows: list[tuple[int, list[int], int]], x: int, neg: int) -> bool:
    """Check all rows for one signed binary assignment."""
    return all(
        (sum(c for j, c in enumerate(cs) if x >> j & 1) - neg * b) % d == 0
        for d, cs, b in rows
    )


################################################################
def test_synthetic_lifting_against_all_binary_assignments() -> None:
    """Compare lifting with exhaustive assignments on seeded systems."""
    rng = Random(20261210)
    for _ in range(500):
        r = rng.randrange(1, 8)
        es = [rng.randrange(1, 33) for _ in range(r)]
        rows = []
        for i in range(r):
            d = 1 << rng.randrange(1, 7)
            cs = [a * rng.randrange(d) % d for a in es]
            cs[i] = rng.randrange(d)
            rows.append((d, cs, rng.choice((0, d // 2))))
        d = 1 << rng.randrange(1, 7)
        rows.append((d, [a * rng.randrange(d) % d for a in es], 0))

        expected = [
            [x for x in range(1 << r) if _valid(rows, x, neg)] for neg in (0, 1)
        ]
        for method in ("A", "B"):
            cores, _ = M["lift"](rows, es, method)
            assert all(len(xs) == len(set(xs)) for xs in cores)
            actual = [
                [x for x in xs if _valid(rows, x, neg)] for neg, xs in enumerate(cores)
            ]
            assert actual == expected


################################################################
def test_factorial_sign_and_dyadic_rows() -> None:
    """Check both orientations against direct factorial-block enumeration."""
    ps = M["primes"](37)
    tables = M["tables"](ps)
    for n in range(4, 38):
        pp = [p for p in ps if p <= n]
        es = M["exponents"](n, pp)
        blocks = [p**a for p, a in zip(pp[1:], es[1:], strict=True)]
        h = factorial(n) // 4
        kmax = 1 + max(M["v2"](a) for a in es[1:])
        rows = M["rows_b"](pp, blocks, h, tables[: len(pp) - 1])
        rows += M["dyadic_rows"](pp, es, kmax)
        cores, _ = M["lift"](rows, es[1:], "B")
        got = M["finish"](cores, h, blocks, pp, es[0])[1]
        expected = []
        for neg, s in enumerate((1, -1)):
            for x in range(1, 1 << len(blocks)):
                d = prod(b for j, b in enumerate(blocks) if x >> j & 1)
                e = h // d
                if (d - s) % (1 << es[0]):
                    continue
                ok = True
                for p in pp[1:]:
                    q = p - 1
                    while q % 2 == 0:
                        q //= 2
                    unit = d * s if d % p else -e * s
                    if pow(unit, q, p) != 1:
                        ok = False
                        break
                if ok:
                    expected.append((neg, x))
        assert got == expected
