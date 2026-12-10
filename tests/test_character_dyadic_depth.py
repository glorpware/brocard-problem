"""Regression checks for the sign-preserving character/dyadic certificate."""

# --- Imports --- #
import runpy
from math import factorial, prod
from pathlib import Path
from random import Random

# --- Configuration --- #
M = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/side/character_dyadic_depth.py")
)


# --- Tests --- #


################################################################
def test_small_indices_and_false_survivor() -> None:
    """The n=6 false positive vanishes when orientation size is retained."""
    for n, depth, size_depth in [
        (4, [1, 0], [1, 0]),
        (5, [0, 1], [0, 1]),
        (6, [2, 1], [0, 1]),
        (7, [2, 2], [0, 2]),
        (8, [0, 1], [0, 1]),
    ]:
        ps = M["primes_through"](n)
        a = M["legendre_exponents"](n, ps)
        f, cores, _ = M["projected"](ps, a, M["symbol_masks"](ps, False))
        bs = [p**e for p, e in zip(ps[1:], a[1:], strict=True)]
        assert M["product_depths"](bs, f, cores, a[0]) == depth
        assert M["log_depths"](bs, f, cores, a[0]) == depth
        sc = M["size_cores"](factorial(n) // 4, bs, f, cores)
        assert M["product_depths"](bs, f, sc, a[0]) == size_depth
        assert M["log_depths"](bs, f, sc, a[0]) == size_depth


################################################################
def test_base5_full_groups() -> None:
    """All 1 mod 4 residues have the claimed lifted discrete log."""
    for c in range(3, 11):
        for j in range(1 << (c - 2)):
            assert M["log5"](pow(5, j, 1 << c), c) == j


################################################################
def test_synthetic_mitm_against_direct_products() -> None:
    """Exercise both signs, all caps, repeated residues and empty-subset exclusion."""
    rng = Random(20261209)
    for c in range(1, 17):
        for f in range(8):
            for _ in range(5):
                bs = [rng.randrange(1, 128, 2) ** 2 for _ in range(f)]
                bs += [rng.randrange(1, 128, 2) for _ in range(2)]
                free = list(range(f))
                cores = [[0, 1 << f], [0, 1 << (f + 1), 3 << f]]
                expected = []
                for sign, xs in zip((1, -1), cores, strict=True):
                    best = 0
                    for x in xs:
                        for y in range(1 << f):
                            if x | y:
                                d = prod(
                                    b for j, b in enumerate(bs) if (x | y) >> j & 1
                                )
                                best = max(best, M["vcap"](d - sign, c))
                    expected.append(best)
                assert M["product_depths"](bs, free, cores, c) == expected
                assert M["log_depths"](bs, free, cores, c) == expected


################################################################
def test_projected_families_against_actual_factor_pairs() -> None:
    """Compare every assignment, not only the maximum depth, on small n."""
    for n in range(4, 36):
        ps = M["primes_through"](n)
        a = M["legendre_exponents"](n, ps)
        free, cores, _ = M["projected"](ps, a, M["symbol_masks"](ps, False))
        bs = [p**e for p, e in zip(ps[1:], a[1:], strict=True)]
        h = factorial(n) // 4
        free_masks = [0]
        for j in free:
            free_masks += [m | 1 << j for m in free_masks]
        for sign, xs in zip((1, -1), cores, strict=True):
            expected = set()
            for mask in range(1 << len(bs)):
                d = prod(b for j, b in enumerate(bs) if mask >> j & 1)
                e = h // d
                if all(
                    pow((-sign * e if d % p == 0 else sign * d) % p, (p - 1) // 2, p)
                    == 1
                    for p in ps[1:]
                ):
                    expected.add(mask)
            assert {x | z for x in xs for z in free_masks} == expected
