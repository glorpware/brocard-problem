"""Compare singular moving-prime square tests by two independent exact methods.

For every 4 <= n <= through, inspect odd primes n < p <= n + window.
Method A uses the exact complementary-tail identity and Wilson quotients;
method B evaluates n! forward modulo p**2 and uses quadratic reciprocity.
The output compares the *prime base offset* p-n, not the modulus p**2-n.
A zero residue modulo p is accepted by the ordinary prime test. A nonzero
multiple of p modulo p**2 is rejected by the prime-square test.

Run from the repository root, for example:
    python scripts/modular/prime_power_jets.py --through 100000 --window 256 \
        --output docs/data/u-prime-power-jets-100000.json
"""

import argparse
import json
from dataclasses import dataclass
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path


@dataclass
class Scan:
    """Store first witnesses and all singular events in a finite prime window."""

    prime: list[int]
    square: list[int]
    singular: list[tuple[int, int, int]]
    lifted: list[tuple[int, int]]


def sieve_primes(bound: int) -> list[int]:
    """Generate primes using a sieve, independently of the trial-division engine."""
    flags = bytearray([1]) * (bound + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if flags[p]]


def trial_primes(bound: int) -> list[int]:
    """Generate primes by trial division through each candidate's square root."""
    return [2] + [
        p
        for p in range(3, bound + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    ]


def jacobi(a: int, b: int) -> int:
    """Compute an odd-denominator Jacobi symbol by quadratic reciprocity."""
    a %= b
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if b % 8 in (3, 5):
                sign = -sign
        if a % 4 == b % 4 == 3:
            sign = -sign
        a, b = b % a, a
    return sign if b == 1 else 0


def square_mod_prime_power(value: int, p: int, precision: int) -> bool:
    """Test a square residue modulo p**precision for a supplied prime p.

    Zero is a square at every finite precision. For a nonzero residue its
    valuation must be even. At odd p the remaining unit must be a quadratic
    residue modulo p; at p=2 it must be 1 modulo 2**min(3, remaining precision).
    """
    if p < 2 or precision < 1:
        raise ValueError("a prime p >= 2 and positive precision are required")
    residue = value % (p**precision)
    if residue == 0:
        return True
    valuation = 0
    while residue % p == 0:
        residue //= p
        valuation += 1
    if valuation % 2:
        return False
    if p == 2:
        return bool(residue % (2 ** min(3, precision - valuation)) == 1)
    return bool(pow(residue % p, (p - 1) // 2, p) == 1)


def product_blocks(bound: int, width: int) -> list[int]:
    """Precompute exact integer products, without using a prime modulus."""
    return [
        prod(range(start, start + width))
        for start in range(1, bound - width + 2, width)
    ]


def factorial_mod(n: int, modulus: int, blocks: list[int], width: int) -> int:
    """Compute n! modulo a modulus by exact fixed-width integer blocks."""
    complete = n // width
    value = 1
    for block in blocks[:complete]:
        value = value * (block % modulus) % modulus
    for j in range(complete * width + 1, n + 1):
        value = value * j % modulus
    return value


def wilson_tail_scan(through: int, window: int) -> Scan:
    """Use (n!+1)T = T-1+pW and Euler's criterion, with sieve primes."""
    primes = sieve_primes(through + window)
    # Independent half-factorial route: (p-1)! = (-1)^h (h!)² (2^p-1) mod p².
    # Reduce exact chunks in reverse, without the forward factorial routine.
    width = 128
    chunks = [
        prod(range(end, end - width, -1))
        for end in range(width, (through + window) // 2 + 1, width)
    ]
    result = Scan([0] * (through + 1), [0] * (through + 1), [], [])
    for p in primes:
        if p <= 4:
            continue
        modulus = p * p
        half = (p - 1) // 2
        count = half // width
        half_value = prod(range(half, count * width, -1)) % modulus
        for index in range(count - 1, -1, -1):
            half_value = (half_value * chunks[index]) % modulus
        sign = -1 if half % 2 else 1
        wilson_residue = sign * half_value**2 * (pow(2, p, modulus) - 1) % modulus
        if (wilson_residue + 1) % p:
            raise AssertionError("Wilson congruence failed for a sieve prime")
        quotient_digit = (wilson_residue + 1) // p
        tail = 1
        for k in range(min(window, p - 4)):
            n = p - k - 1
            if n <= through:
                numerator = (tail - 1 + p * quotient_digit) % modulus
                prime_residue = numerator % p
                if prime_residue == 0:
                    digit = (numerator // p) * pow(tail % p, -1, p) % p
                    if digit:
                        result.singular.append((n, p, digit))
                        if not result.square[n]:
                            result.square[n] = p
                    else:
                        result.lifted.append((n, p))
                elif not result.prime[n]:
                    # (n!+1)T² = (T-1+pW)T: the scale is a unit square.
                    scaled = prime_residue * (tail % p) % p
                    if pow(scaled, (p - 1) // 2, p) == p - 1:
                        result.prime[n] = p
                        if not result.square[n]:
                            result.square[n] = p
            tail = tail * (p - k - 1) % modulus
    result.singular.sort()
    result.lifted.sort()
    return result


def forward_scan(through: int, window: int) -> Scan:
    """Use direct factorial products and Jacobi symbols, with trial primes."""
    width = 256
    blocks = product_blocks(through, width)
    result = Scan([0] * (through + 1), [0] * (through + 1), [], [])
    for p in trial_primes(through + window):
        if p <= 4:
            continue
        first = max(4, p - window)
        last = min(through, p - 1)
        if first > last:
            continue
        modulus = p * p
        value = factorial_mod(first, modulus, blocks, width)
        for n in range(first, last + 1):
            residue = (value + 1) % modulus
            if residue % p == 0:
                digit = residue // p
                if digit:
                    result.singular.append((n, p, digit))
                    if not result.square[n]:
                        result.square[n] = p
                else:
                    result.lifted.append((n, p))
            elif not result.prime[n] and jacobi(residue, p) == -1:
                result.prime[n] = p
                if not result.square[n]:
                    result.square[n] = p
            value = value * (n + 1) % modulus
    result.singular.sort()
    result.lifted.sort()
    return result


def checked_examples() -> dict[str, int]:
    """Check local square criteria by enumeration and all tail identities small."""
    residues_checked = 0
    for p in (2, 3, 5, 7):
        for precision in range(1, 5):
            modulus = p**precision
            squares = {x * x % modulus for x in range(modulus)}
            for residue in range(modulus):
                if square_mod_prime_power(residue, p, precision) != (
                    residue in squares
                ):
                    raise AssertionError((p, precision, residue))
                residues_checked += 1
    identity_cases = 0
    first_digit_cases = 0
    for p in sieve_primes(113):
        quotient = (factorial(p - 1) + 1) // p
        for n in range(p):
            k = p - n - 1
            tail = prod(range(n + 1, p))
            if (factorial(n) + 1) * tail != tail - 1 + p * quotient:
                raise AssertionError((p, n, "exact tail identity"))
            signed_factorial = (-1) ** k * factorial(k)
            if (signed_factorial - 1) % p == 0:
                harmonic = sum(pow(j, -1, p) for j in range(1, k + 1)) % p
                digit = (quotient + (signed_factorial - 1) // p - harmonic) % p
                actual = ((factorial(n) + 1) // p) % p
                if digit != actual:
                    raise AssertionError((p, n, "harmonic first digit"))
                first_digit_cases += 1
            identity_cases += 1
    return {
        "exhaustive_local_square_residues": residues_checked,
        "exact_tail_identity_pairs": identity_cases,
        "harmonic_digit_pairs": first_digit_cases,
    }


def witness_summary(witnesses: list[int], through: int) -> dict[str, object]:
    """Summarize first prime bases and the largest base offset."""
    gaps = [p - n for n, p in enumerate(witnesses) if n >= 4 and p]
    largest = max(gaps, default=0)
    return {
        "no_witness": [n for n in range(4, through + 1) if not witnesses[n]],
        "maximum_prime_base_offset": largest,
        "indices_at_maximum": [
            n
            for n in range(4, through + 1)
            if witnesses[n] and witnesses[n] - n == largest
        ],
    }


def lift_certificate(
    n: int, p: int, precision: int = 6
) -> tuple[dict[str, object], int | None]:
    """Check higher singular lifts directly and by the complementary identity."""
    modulus = p**precision
    direct = 1
    for j in range(1, n + 1):
        direct = direct * j % modulus
    direct = (direct + 1) % modulus
    # The independent expression multiplies the full Wilson factorial backward.
    wilson = 1
    for j in range(p - 1, 0, -1):
        wilson = wilson * j % modulus
    tail = prod(range(n + 1, p)) % modulus
    complementary = (tail + wilson) * pow(tail, -1, modulus) % modulus
    if direct != complementary:
        raise AssertionError((n, p, "higher lift mismatch"))
    if not direct:
        # The precision must reach the first nonzero digit before any all-depth
        # conclusion. The positive integer n!+1 has finite valuation.
        return lift_certificate(n, p, precision * 2)
    decisions = [square_mod_prime_power(direct, p, j) for j in range(1, precision + 1)]
    valuation = 0
    unit = complementary
    while not unit % p:
        unit //= p
        valuation += 1
    rejects = valuation % 2 or jacobi(unit, p) == -1
    first_failure = valuation + 1 if rejects else None
    if decisions != [
        first_failure is None or j < first_failure for j in range(1, precision + 1)
    ]:
        raise AssertionError((n, p, "Euler and reciprocity lift decisions disagree"))
    return {
        "n": n,
        "p": p,
        "prime_base_offset": p - n,
        "precision": precision,
        "factorial_plus_one_residue": str(direct),
        "square_mod_p_powers": decisions,
        "valuation": valuation,
        "unit_mod_p": unit % p,
        "first_rejecting_precision_or_null_if_none": first_failure,
    }, first_failure


def scan(through: int, window: int, output: Path | None) -> dict[str, object]:
    """Compare all rows and singular events, then produce deterministic evidence."""
    if through < 4 or window < 1:
        raise ValueError("through must be >= 4 and window must be >= 1")
    checks = checked_examples()
    first = wilson_tail_scan(through, window)
    print("Complementary-tail method complete", flush=True)
    second = forward_scan(through, window)
    print("Independent forward method complete", flush=True)
    if first != second:
        raise AssertionError("the two complete scans disagree")
    for n, root in ((4, 5), (5, 11), (7, 71)):
        if n <= through and (
            factorial(n) + 1 != root * root or first.prime[n] or first.square[n]
        ):
            raise AssertionError((n, "a known Brown pair was rejected"))
    rows = "".join(
        f"{n},{first.prime[n]},{first.square[n]}\n" for n in range(4, through + 1)
    ).encode("ascii")
    singular_rows = "".join(
        f"{n},{p},{digit}\n" for n, p, digit in first.singular
    ).encode("ascii")
    improved = [
        n
        for n in range(4, through + 1)
        if first.square[n] and (not first.prime[n] or first.square[n] < first.prime[n])
    ]
    strict_examples = [n for n in improved if first.square[n] > n + 1][:12]
    # Every event outside this list is decided permanently by depth two.
    lifts: list[dict[str, object]] = []
    all_powers = first.square.copy()
    cubes = first.square.copy()
    reflected: list[dict[str, object]] = []
    for n, p in first.lifted:
        certificate, failure = lift_certificate(n, p)
        lifts.append(certificate)
        if failure is not None:
            if not all_powers[n] or all_powers[n] > p:
                all_powers[n] = p
            if failure <= 3 and (not cubes[n] or cubes[n] > p):
                cubes[n] = p
        k = p - n - 1
        # Only odd n,k give a +1/+1 reflection. Record all mirrors explicitly,
        # including k=0 and mirrors beyond the scan's offset window.
        reflected_certificate, _ = lift_certificate(k, p, 3)
        reflected.append(
            {
                "n": n,
                "p": p,
                "k": k,
                "self_reflected": n == k,
                "mirror_plus_one_valuation": reflected_certificate["valuation"],
                "mirror_plus_one_unit_mod_p": reflected_certificate["unit_mod_p"],
            }
        )
    all_depth_changes = [
        n for n in range(4, through + 1) if all_powers[n] != first.square[n]
    ]
    depths = sorted({1, 2, 4, 8, 16, 32, 64, 128, window} & set(range(1, window + 1)))
    certificate_indices = sorted(set(improved[:8] + strict_examples))
    certificates = [
        lift_certificate(n, first.square[n], 2)[0] for n in certificate_indices
    ]
    report: dict[str, object] = {
        "range": {"first_n": 4, "last_n": through, "maximum_p_minus_n": window},
        "scope": "Witness offsets compare prime bases p, not moduli p².",
        "methods": {
            "primary": (
                "Sieve primes; half-factorial Wilson quotient; tails; Euler test."
            ),
            "independent": (
                "Trial-division primes; forward factorial products; Jacobi reciprocity."
            ),
            "agreement": "All first-witness rows and all singular events agree.",
        },
        "small_checks": checks,
        "first_witness_rows_sha256": sha256(rows).hexdigest(),
        "first_witness_rows_format": "ASCII n,p_mod_p,p_mod_p_squared followed by LF",
        "ordinary_prime": witness_summary(first.prime, through),
        "prime_squared": witness_summary(first.square, through),
        "prime_cubed": witness_summary(cubes, through),
        "all_prime_powers": witness_summary(all_powers, through),
        "all_depth_first_witness_changes_beyond_square": [
            {"n": n, "prime_squared": first.square[n], "all_depths": all_powers[n]}
            for n in all_depth_changes
        ],
        "depth_three_and_all_depths_agree": cubes == all_powers,
        "reflections_of_all_p_squared_divisibility_events": reflected,
        "improved_first_prime_count": len(improved),
        "improved_at_offset_one": sum(first.square[n] == n + 1 for n in improved),
        "singular_valuation_one_events": len(first.singular),
        "singular_valuation_one_rows_sha256": sha256(singular_rows).hexdigest(),
        "singular_rows_format": "ASCII n,p,((n!+1)/p mod p) followed by LF",
        "p_squared_divisibility_events": len(first.lifted),
        "width_coverage": [
            {
                "prime_base_offset": depth,
                "ordinary_prime_exclusions": sum(
                    0 < first.prime[n] - n <= depth
                    for n in range(4, through + 1)
                    if first.prime[n]
                ),
                "all_depth_exclusions": sum(
                    0 < all_powers[n] - n <= depth
                    for n in range(4, through + 1)
                    if all_powers[n]
                ),
                "prime_squared_exclusions": sum(
                    0 < first.square[n] - n <= depth
                    for n in range(4, through + 1)
                    if first.square[n]
                ),
            }
            for depth in depths
        ],
        "selected_singular_certificates": certificates,
        "all_p_squared_divisibility_lift_certificates": lifts,
    }
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2) + "\n")
    return report


def main() -> None:
    """Parse the finite scan bounds and print the verified summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=100000)
    parser.add_argument("--window", type=int, default=256)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = scan(args.through, args.window, args.output)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
