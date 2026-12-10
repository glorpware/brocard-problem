"""Compare prime, prime-square and complete p-adic Brocard sieves on (n,2n].

Method A uses exact factorial integers, an Eratosthenes sieve and Euler's
criterion. Method B uses trial primes, Wilson complementary tails, explicit
quadratic-residue sets and adaptive modular factorial valuations. The complete
profiles must agree, including their valuations and unit residues. A bounded
computation does not prove Brocard's conjecture.

The profile hash covers ASCII lines n,p,b1,b2,b3,v,u with booleans spelled
True or False and LF endings, ordered by n and then p. The output option is
explicit; running without it changes no file.
"""

import argparse
import json
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path
from typing import NamedTuple

BASE_COMMIT = "560e24a4f789da5a76ce2b73696b039e8d1effcf"
TEST_NAMES = ("prime", "prime_square", "all_prime_powers")


class LocalProfile(NamedTuple):
    """Square tests followed by the exact p-adic valuation and unit residue."""

    prime: bool
    prime_square: bool
    all_prime_powers: bool
    valuation: int
    unit: int


def sieve(limit: int) -> list[int]:
    """Return primes through limit by the sieve of Eratosthenes."""
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def trial_primes(limit: int) -> list[int]:
    """Return primes through limit by trial division, independently of the sieve."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


def exact_profile(a: int, p: int) -> LocalProfile:
    """Test a positive integer at an odd prime by exact division and Euler."""
    if a < 1 or p < 3 or p % 2 == 0:
        raise ValueError("a must be positive and p must be an odd prime")
    unit = a
    valuation = 0
    while unit % p == 0:
        unit //= p
        valuation += 1
    square_unit = pow(unit % p, (p - 1) // 2, p) == 1
    return LocalProfile(
        valuation > 0 or square_unit,
        valuation >= 2 or (valuation == 0 and square_unit),
        valuation % 2 == 0 and square_unit,
        valuation,
        unit % p,
    )


def mod_factorial(n: int, modulus: int) -> int:
    """Multiply the factors of n! forward modulo a positive modulus."""
    if n < 0 or modulus < 1:
        raise ValueError("n must be nonnegative and the modulus must be positive")
    result = 1 % modulus
    for integer in range(2, n + 1):
        result = result * integer % modulus
    return result


def wilson_profile(n: int, p: int, squares: set[int]) -> LocalProfile:
    """Test n!+1 at prime p>n using Wilson tails and adaptive modular products."""
    if n < 0 or p <= n or p < 3 or p % 2 == 0:
        raise ValueError("p must be an odd prime above the nonnegative index n")
    gap = p - n
    tail = 1
    for integer in range(2, gap):
        tail = tail * integer % p
    residue = (1 + (-1 if gap % 2 else 1) * pow(tail, -1, p)) % p
    if residue:
        good = residue in squares
        return LocalProfile(good, good, good, 0, residue)
    power = 2
    while True:
        modulus = p**power
        residue = (mod_factorial(n, modulus) + 1) % modulus
        if residue:
            valuation = power - 1
            unit = residue // p**valuation
            return LocalProfile(
                True,
                valuation >= 2,
                valuation % 2 == 0 and unit in squares,
                valuation,
                unit,
            )
        power += 1


def compare_profile(n: int, p: int) -> LocalProfile:
    """Independently check one profile and reject every disagreement."""
    first = exact_profile(factorial(n) + 1, p)
    second = wilson_profile(n, p, {x * x % p for x in range(p)})
    if first != second:
        raise ValueError(f"local methods differ at n={n}, p={p}: {first}, {second}")
    return first


def examples() -> list[dict[str, object]]:
    """Give root certificates and first prime-base obstructions for four indices."""
    result: list[dict[str, object]] = []
    for n in (12, 14, 15, 23):
        a = factorial(n) + 1
        rows: list[dict[str, object]] = []
        for p in trial_primes(2 * n):
            if p <= n:
                continue
            profile = compare_profile(n, p)
            rows.append(
                {
                    "p": p,
                    "residue": a % p,
                    "roots_mod_p": [x for x in range(p) if x * x % p == a % p],
                    "valuation": profile.valuation,
                    "unit": profile.unit,
                    "square_in_Zp": profile.all_prime_powers,
                }
            )
        witnesses: dict[str, dict[str, int]] = {}
        for test, name in enumerate(TEST_NAMES):
            p = next(
                p
                for p in trial_primes(5 * n)
                if p > n and not exact_profile(a, p)[test]
            )
            profile = compare_profile(n, p)
            power = profile.valuation + 1
            witnesses[name] = {
                "least_prime_base": p,
                "first_failing_exponent": power,
                "first_failing_modulus": p**power,
                "residue": a % p**power,
            }
        result.append(
            {
                "n": n,
                "factorial_plus_one": str(a),
                "floor_sqrt": isqrt(a),
                "rows": rows,
                "first_witnesses_by_prime_base": witnesses,
            }
        )
    return result


def singular_examples() -> list[dict[str, int]]:
    """Check the even valuations with nonsquare units at 47 and 563."""
    result = []
    for n, p in ((23, 47), (562, 563)):
        profile = compare_profile(n, p)
        result.append(
            {
                "n": n,
                "p": p,
                "valuation": profile.valuation,
                "unit_mod_p": profile.unit,
                "residue_mod_p_cubed": (factorial(n) + 1) % p**3,
                "unit_euler_residue": pow(profile.unit, (p - 1) // 2, p),
            }
        )
    return result


def survey(limit: int) -> dict[str, object]:
    """Compare every complete profile on 8<=n<=limit and n<p<=2n."""
    if limit < 8:
        raise ValueError("the limit must be at least 8")
    primes_a = sieve(2 * limit)
    primes_b = trial_primes(2 * limit)
    if primes_a != primes_b:
        raise ValueError("the two prime generators disagree")
    squares = {p: {x * x % p for x in range(p)} for p in primes_b if p > 7}
    survivors: dict[str, list[int]] = {name: [] for name in TEST_NAMES}
    counts = {
        "pairs": 0,
        "zero_residues": 0,
        "valuation_one": 0,
        "even_valuation_unit_nonsquare": 0,
    }
    zero_rows: list[dict[str, int | bool]] = []
    integer_squares = []
    digest = sha256()
    a_factorial = factorial(7)
    for n in range(8, limit + 1):
        a_factorial *= n
        a = a_factorial + 1
        if isqrt(a) ** 2 == a:
            integer_squares.append(n)
        all_pass = [True, True, True]
        for p in primes_a:
            if not n < p <= 2 * n:
                continue
            first = exact_profile(a, p)
            second = wilson_profile(n, p, squares[p])
            if first != second:
                raise ValueError(f"local methods differ at n={n}, p={p}")
            line = f"{n},{p}," + ",".join(map(str, first)) + "\n"
            digest.update(line.encode("ascii"))
            for test in range(3):
                all_pass[test] = all_pass[test] and bool(first[test])
            counts["pairs"] += 1
            if first.valuation > 0:
                counts["zero_residues"] += 1
                zero_rows.append(
                    {
                        "n": n,
                        "p": p,
                        "valuation": first.valuation,
                        "unit": first.unit,
                        "local_square": first.all_prime_powers,
                    }
                )
                if first.valuation == 1:
                    counts["valuation_one"] += 1
                elif first.valuation % 2 == 0 and not first.all_prime_powers:
                    counts["even_valuation_unit_nonsquare"] += 1
        for name, good in zip(TEST_NAMES, all_pass, strict=True):
            if good:
                survivors[name].append(n)
    return {
        "schema_version": 1,
        "repository_base_commit": BASE_COMMIT,
        "range": [8, limit],
        "counts": counts,
        "survivors": survivors,
        "integer_square_indices": integer_squares,
        "profile_rows_sha256": digest.hexdigest(),
        "zero_rows": zero_rows,
        "examples": examples(),
        "singular_lift_examples": singular_examples(),
        "methods": [
            "exact factorials, Eratosthenes sieve, Euler criterion",
            "Wilson tails, trial primes, square sets, adaptive modular valuation",
        ],
    }


def main() -> None:
    """Run the two local-sieve computations and optionally write verified JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.limit < 8:
        parser.error("--limit must be at least 8")
    result = survey(args.limit)
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf-8")
    summary = {
        key: value
        for key, value in result.items()
        if key not in {"zero_rows", "examples"}
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
