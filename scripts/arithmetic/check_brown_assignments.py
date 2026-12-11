"""Exact finite diagnostics for C8/C7; these are not a Brown search or a proof."""

# --- Imports --- #
import json
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd, prod

# --- Helpers --- #


################################################################
def prime_powers(number: int) -> list[int]:
    """Factor a positive integer into its complete, pairwise coprime powers."""
    factors = []
    prime = 2
    while prime * prime <= number:
        power = 1
        while number % prime == 0:
            number //= prime
            power *= prime
        if power > 1:
            factors.append(power)
        prime += 1
    if number > 1:
        factors.append(number)
    return factors


################################################################
def valuation(number: int, prime: int) -> int:
    """Return the valuation of a nonzero integer, including negative integers."""
    assert number != 0
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


################################################################
def rational_valuation(number: Fraction, prime: int) -> int:
    """Return the valuation of a nonzero rational."""
    return valuation(number.numerator, prime) - valuation(number.denominator, prime)


################################################################
def check_assignments() -> dict[str, int]:
    """Compare factor-assignment products with independent integer gcds."""
    pairs = 0
    for modulus in range(2, 129):
        powers = prime_powers(modulus)
        assert prod(powers) == modulus
        roots = [
            u for u in range(-64, 65) if u not in (-1, 0) and u * (u + 1) % modulus == 0
        ]
        for u, v in combinations(roots, 2):
            if u * (u + 1) == v * (v + 1):
                continue
            same = prod(q for q in powers if (u % q == 0) == (v % q == 0))
            crossed = prod(q for q in powers if (u % q == 0) != (v % q == 0))
            assert same == gcd(modulus, abs(u - v))
            assert crossed == gcd(modulus, abs(u + v + 1))
            assert same * crossed == modulus
            assert u != v
            assert u + v + 1 != 0
            pairs += 1
    return {
        "moduli": 127,
        "signed_root_range_min": -64,
        "signed_root_range_max": 64,
        "distinct_product_pairs": pairs,
    }


################################################################
def check_square_gcd() -> dict[str, int]:
    """Check all four sign choices when consecutive products divide exactly."""
    ratios = 0
    signed_pairs = 0
    for a, b in combinations(range(1, 201), 2):
        small, large = a * (a + 1), b * (b + 1)
        if large % small:
            continue
        ratio = large // small
        ratios += 1
        cap = ratio * (a + 1) + b
        for u, v in product((a, -a - 1), (b, -b - 1)):
            residual = ratio * u - v
            common = gcd(abs(u), abs(v))
            assert residual == v * v - ratio * u * u
            assert residual != 0
            assert residual % (common * common) == 0
            assert common * common <= abs(residual) <= cap
            signed_pairs += 1
    assert gcd(-3, -6) ** 2 == abs(5 * (-3) - (-6)) == 9
    return {
        "positive_root_min": 1,
        "positive_root_max": 200,
        "integral_ratios": ratios,
        "signed_pairs": signed_pairs,
    }


################################################################
def check_factorial_boundaries() -> dict[str, object]:
    """Check the known roots, a real row collision, and exact integer margins."""
    roots = {4: 2, 5: 5, 7: 35}
    for index, a in roots.items():
        assert 4 * a * (a + 1) == factorial(index)
        assert (2 * a + 1) ** 2 == factorial(index) + 1
    powers = prime_powers(factorial(5) // 4)
    assert [5 % q == 0 for q in powers] == [35 % q == 0 for q in powers]
    assert gcd(30, 35 - 5) == 30
    checked = 0
    for n in range(64, 100001):
        quotient, direct = n, 0
        while quotient:
            quotient //= 2
            direct += quotient
        assert direct == n - n.bit_count()
        # log(2)>2/3 makes this a sufficient exact test for w_2>=n/2.
        assert 4 * (direct - 2) >= 3 * n
        # log(2)<1 makes this a sufficient exact test for E<=n/4.
        assert Fraction(n, 10) + 4 <= Fraction(n, 4)
        checked += 1
    return {
        "known_indices": [4, 5, 7],
        "collision_core": 5,
        "collision_indices": [5, 7],
        "margin_range": [64, 100000],
        "margin_cases": checked,
    }


################################################################
def check_polynomial_traps() -> dict[str, object]:
    """Replay repeated-root counts and the local lemma at three bad primes."""
    zero_root_cases = 0
    for prime in (2, 3, 5, 7):
        for exponent in range(1, 7):
            modulus = prime**exponent
            actual = sum(x * x % modulus == 0 for x in range(modulus))
            assert actual == prime ** (exponent // 2)
            zero_root_cases += 1
    unit_root_cases = 0
    for exponent in range(3, 13):
        modulus = 2**exponent
        assert sum((x * x - 1) % modulus == 0 for x in range(modulus)) == 4
        unit_root_cases += 1

    # P=(2x-1)^2(3x+1), d=3, c=1, D=30. The primes 2,3,5
    # cover leading coefficients, derivatives and the inter-factor resultant.
    roots = ((Fraction(1, 2), 2), (Fraction(-1, 3), 1))
    high_cases = dict.fromkeys((2, 3, 5, 7), 0)
    for prime in high_cases:
        bad_depth = valuation(30, prime)
        loss = 4 * bad_depth
        for x in range(-500, 501):
            value = (2 * x - 1) ** 2 * (3 * x + 1)
            depth = valuation(value, prime)
            if depth <= 6 * bad_depth:
                continue
            candidates = [
                (root, multiplicity)
                for root, multiplicity in roots
                if rational_valuation(root, prime) >= 0
                and rational_valuation(Fraction(x) - root, prime)
                >= Fraction(depth, multiplicity) - loss
            ]
            assert candidates
            high_cases[prime] += 1
    assert all(high_cases.values())
    return {
        "pure_square_congruences": zero_root_cases,
        "four_dyadic_unit_root_cases": unit_root_cases,
        "local_polynomial": "(2x-1)^2(3x+1)",
        "local_integer_range": [-500, 500],
        "high_valuation_cases_by_prime": high_cases,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print a reproducible summary after every assertion passes."""
    report = {
        "scope": "finite diagnostics; no extension of the Brown search range",
        "assignments": check_assignments(),
        "square_gcd": check_square_gcd(),
        "factorial_boundaries": check_factorial_boundaries(),
        "polynomial_traps": check_polynomial_traps(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
