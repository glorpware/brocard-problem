"""Independent finite checks supporting the Brown packing manuscript.

This verifier constructs the roots of x(x+1)=0 modulo T by unitary divisors
and CRT. The arithmetic worker's replay instead enumerates all residues.
No finite experiment here is a proof of the asymptotic counting theorem.
"""

# --- Imports --- #
import json
from decimal import Decimal, localcontext
from itertools import combinations, product
from math import gcd, isqrt, prod

# --- Helpers --- #


################################################################
def blocks(value: int) -> list[int]:
    """Return the pairwise coprime maximal prime powers in a positive integer."""
    result = []
    divisor = 2
    while divisor * divisor <= value:
        power = 1
        while value % divisor == 0:
            value //= divisor
            power *= divisor
        if power > 1:
            result.append(power)
        divisor += 1
    if value > 1:
        result.append(value)
    return result


################################################################
def crt_assignment_replay(limit: int = 256) -> int:
    """Construct assignments first, independently of a residue scan."""
    pair_count = 0
    for modulus in range(1, limit + 1):
        powers = blocks(modulus)
        rows = []
        for flags in product((False, True), repeat=len(powers)):
            left = prod(q for q, flag in zip(powers, flags, strict=False) if flag)
            right = modulus // left
            root = 0 if right == 1 else left * (-pow(left, -1, right) % right)
            assert 0 <= root < modulus
            assert root * (root + 1) % modulus == 0
            rows.append((root, flags))
        assert len({x for x, _ in rows}) == len(rows)
        for (x, a), (y, b) in product(rows, repeat=2):
            common = prod(q for q, i, j in zip(powers, a, b, strict=False) if i == j)
            opposite = modulus // common
            assert common == gcd(modulus, x - y)
            assert opposite == gcd(modulus, x + y + 1)
            pair_count += 1
    return pair_count


################################################################
def signed_square_gcd_replay() -> int:
    """Test every signed root arising in the stated finite u,R rectangle."""
    count = 0
    for u in range(-100, 101):
        if u in (-1, 0):
            continue
        for ratio in range(2, 1001):
            discriminant = 4 * ratio * u * (u + 1) + 1
            root = isqrt(discriminant)
            if root * root != discriminant:
                continue
            for v in ((root - 1) // 2, -(root + 1) // 2):
                difference = ratio * u - v
                assert difference != 0
                assert difference == v * v - ratio * u * u
                assert difference % (gcd(u, v) ** 2) == 0
                count += 1
    return count


################################################################
# Keep the subset and ceiling loops together to count each family once.
def packing_replay() -> dict[str, int]:
    """Replay the worker's exact parameter domain using doubled ceilings."""
    tails = list(product((-1, 1), repeat=3))
    checks = 0
    eligible = 0
    for tail_weights in product((0, 1, 2), repeat=3):
        for aligned in (0, 1, 4):
            total = aligned + sum(tail_weights)
            for mask in range(256):
                chosen = [tails[j] for j in range(8) if mask & (1 << j)]
                k = len(chosen)
                if k < 2:
                    doubled_ceilings = [2 * aligned - 2]
                else:
                    ceiling = max(
                        aligned
                        + sum(
                            w * a * b
                            for w, a, b in zip(tail_weights, x, y, strict=False)
                        )
                        for x, y in combinations(chosen, 2)
                    )
                    if ceiling >= aligned:
                        continue
                    doubled_ceilings = [2 * ceiling, ceiling + aligned]
                eligible += 1
                for twice_e in doubled_ceilings:
                    denominator = 2 * aligned - twice_e
                    assert denominator > 0
                    assert k * denominator <= 2 * total - twice_e
                    if k >= 3 and k % 2:
                        assert k * denominator <= 2 * (total - aligned)
                    sharp = max(1, 2 * ((2 * total - twice_e) // (2 * denominator)))
                    assert k <= sharp
                    checks += 1
    return {"eligible_subsets": eligible, "exact_ceiling_checks": checks}


################################################################
def integer_cover_replay() -> dict[str, int | list[int]]:
    """Check exact consecutive endpoints; decimal logs only choose the size."""
    windows = 0
    singleton_last_blocks = 0
    with localcontext() as context:
        context.prec = 70
        log_two = Decimal(2).ln()
        for exponent in range(6, 61):
            anchor = 1 << exponent
            size = int(Decimal(anchor) / (10 * (exponent + 1) * log_two))
            assert Decimal(size) * 10 * (exponent + 1) * log_two <= anchor
            assert Decimal(size + 1) * 10 * (exponent + 1) * log_two > anchor
            count = (anchor + size) // (size + 1)
            endpoint = anchor - 1
            for j in range(count):
                start = anchor + j * (size + 1)
                diameter = min(size, 2 * anchor - 1 - start)
                assert start == endpoint + 1
                assert 0 <= diameter <= size
                assert Decimal(diameter) * 10 * Decimal(2 * start).ln() <= start
                endpoint = start + diameter
                windows += 1
            assert endpoint == 2 * anchor - 1
            singleton_last_blocks += diameter == 0
            assert count < 10 * (exponent + 1) * log_two + 1
    return {
        "dyadic_exponents": [6, 60],
        "windows": windows,
        "singleton_last_blocks": singleton_last_blocks,
    }


################################################################
def multiplicity_replay() -> int:
    """Catch the false full-depth root-count assertion for a repeated root."""
    checks = 0
    for prime in (2, 3, 5, 7):
        for depth in range(1, 6):
            modulus = prime**depth
            roots = [x for x in range(modulus) if x * x % modulus == 0]
            assert len(roots) == prime ** (depth // 2)
            assert all(x % (prime ** ((depth + 1) // 2)) == 0 for x in roots)
            checks += 1
    # log(3)/4 - log(2)/2 = log(3/4)/4 < 0, exactly because 3 < 4.
    assert 3 < 4
    return checks


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the finite verification record, with explicit ranges."""
    record = {
        "status": "all checks passed",
        "crt_moduli": [1, 256],
        "crt_ordered_root_pairs": crt_assignment_replay(),
        "signed_u_range": [-100, 100],
        "ratio_range": [2, 1000],
        "signed_square_gcd_cases": signed_square_gcd_replay(),
        "packing": packing_replay(),
        "integer_cover": integer_cover_replay(),
        "multiplicity_cases": multiplicity_replay(),
    }
    print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
