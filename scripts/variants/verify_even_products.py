"""Independently verify the even-product square-bracket certificates.

This program imports no code from the certificate generator. It rebuilds the
product polynomial by a balanced multiplication tree, translates polynomials
by Horner substitution, and checks all coefficient identities. Its finite
sieve uses periodic byte patterns intersected as large integers; modular
square tests use Euler's criterion at independently trial-divided primes.
Surviving products use balanced multiplication and a binary square root.

The committed summary is docs/data/h3-even-product-verification.json. The program
refuses to overwrite a file, so regenerate into a new one and compare:

    python scripts/variants/verify_even_products.py \
        docs/data/h3-even-product-certificates.json --output /tmp/h3-verified.json
    cmp /tmp/h3-verified.json docs/data/h3-even-product-verification.json
"""

import argparse
import hashlib
import json
from collections.abc import Iterator
from itertools import pairwise
from pathlib import Path
from typing import Any


def convolution(left: list[int], right: list[int]) -> list[int]:
    """Multiply coefficient lists using diagonal sums."""
    return [
        sum(
            left[i] * right[n - i]
            for i in range(max(0, n - len(right) + 1), min(n + 1, len(left)))
        )
        for n in range(len(left) + len(right) - 1)
    ]


def product_polynomial(first: int, last: int) -> list[int]:
    """Build product(a+j, first <= j < last) by balanced recursion."""
    if first == last:
        return [1]
    if first + 1 == last:
        return [first, 1]
    middle = (first + last) // 2
    return convolution(
        product_polynomial(first, middle), product_polynomial(middle, last)
    )


def horner_translate(coefficients: list[int], offset: int) -> list[int]:
    """Substitute a=t+offset using repeated multiplication by t+offset."""
    result = [coefficients[-1]]
    for coefficient in reversed(coefficients[:-1]):
        result = convolution(result, [offset, 1])
        result[0] += coefficient
    return result


def integer_list(record: dict[str, Any], key: str) -> list[int]:
    """Read a nonempty coefficient list without accepting floating values."""
    result = record[key]
    if not isinstance(result, list) or not result:
        raise ValueError(f"{key} must be a nonempty integer list")
    if any(type(x) is not int for x in result):
        raise ValueError(f"{key} contains noninteger entries")
    return result


def verify_tail(record: dict[str, Any]) -> None:
    """Check every identity and strict positivity required by the tail proof."""
    length = record["length"]
    scale = record["denominator"]
    cutoff = record["cutoff"]
    sign = record["residual_sign"]
    if any(type(v) is not int for v in (length, scale, cutoff, sign)):
        raise ValueError("certificate parameters must be integers")
    if length < 2 or length % 2 or scale < 1 or cutoff < 1 or sign not in (-1, 1):
        raise ValueError("invalid certificate parameters")
    z = integer_list(record, "numerator")
    residual = integer_list(record, "residual")
    f = product_polynomial(0, length)
    f[0] += 1
    zz = convolution(z, z)
    size = max(len(f), len(zz), len(residual))
    for i in range(size):
        expected = scale * scale * (f[i] if i < len(f) else 0)
        expected -= zz[i] if i < len(zz) else 0
        if expected != (residual[i] if i < len(residual) else 0):
            raise ValueError("polynomial residual identity failed")
    magnitude = [sign * c for c in residual]
    gap = [2 * c for c in z]
    gap[0] += sign
    if len(magnitude) > len(gap):
        gap.extend([0] * (len(magnitude) - len(gap)))
    for j, coefficient in enumerate(magnitude):
        gap[j] -= coefficient
    for name, polynomial in (("numerator", z), ("magnitude", magnitude), ("gap", gap)):
        shifted = horner_translate(polynomial, cutoff)
        claimed = integer_list(record, "translated_" + name)
        if shifted != claimed:
            raise ValueError(f"translated {name} identity failed")
        if shifted[0] <= 0 or any(c < 0 for c in shifted[1:]):
            raise ValueError(f"translated {name} does not prove strict positivity")


def trial_prime(number: int) -> bool:
    """Decide primality by trial division, without relying on stored labels."""
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def euler_table(coefficients: list[int], prime: int) -> bytes:
    """Evaluate the product polynomial and apply Euler's square criterion."""
    if prime == 2 or not trial_prime(prime):
        raise ValueError("the independent sieve requires an odd prime")
    reduced = [coefficient % prime for coefficient in coefficients]
    flags = []
    for residue in range(prime):
        value = 0
        for coefficient in reversed(reduced):
            value = (value * residue + coefficient) % prime
        flags.append(int(value == 0 or pow(value, (prime - 1) // 2, prime) == 1))
    return bytes(flags)


def balanced_product(first: int, last: int) -> int:
    """Multiply the integer interval [first,last) by a balanced tree."""
    if first == last:
        return 1
    if first + 1 == last:
        return first
    middle = (first + last) // 2
    return balanced_product(first, middle) * balanced_product(middle, last)


def binary_root(value: int) -> int:
    """Compute floor(sqrt(value)) by binary search without math.isqrt."""
    if value < 0:
        raise ValueError("negative square-root argument")
    low, high = 0, 1 << ((value.bit_length() + 1) // 2)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle * middle <= value:
            low = middle
        else:
            high = middle
    return high if high * high <= value else low


def recurrence_solutions(length: int, stop: int) -> list[list[int]]:
    """Check every start with sliding products and the independent root."""
    value = balanced_product(1, length + 1)
    solutions = []
    for start in range(1, stop):
        root = binary_root(value + 1)
        if root * root == value + 1:
            solutions.append([start, root])
        quotient, remainder = divmod(value, start)
        if remainder:
            raise ArithmeticError("nonintegral product recurrence")
        value = quotient * (start + length)
    return solutions


def verify_residue_bound(record: dict[str, Any]) -> None:
    """Check every coefficient hypothesis of the denominator refinement."""
    bound = record["residue_bound"]
    threshold = bound["threshold"]
    scale = record["denominator"]
    z = integer_list(record, "numerator")
    residual = integer_list(record, "residual")
    if type(threshold) is not int or threshold < 1 or bound["classes"] != scale:
        raise ValueError("invalid residue-bound parameters")
    if (
        len(residual) >= len(z)
        or any(c <= 0 for c in z)
        or any(c > 0 for c in residual)
        or not any(c < 0 for c in residual)
        or 2 * z[0] <= scale
    ):
        raise ValueError("residue-bound sign or constant hypothesis failed")
    if any(
        2 * threshold * z[j + 1] < -coefficient
        for j, coefficient in enumerate(residual)
    ):
        raise ValueError("residue-bound coefficient domination failed")


def difference_progressions(record: dict[str, Any]) -> Iterator[tuple[int, int, int]]:
    """Generate class remainders by forward differences, without Horner evaluation."""
    scale = record["denominator"]
    threshold = record["residue_bound"]["threshold"]
    z = record["numerator"]
    values = [
        sum(coefficient * a**j for j, coefficient in enumerate(z)) % scale
        for a in range(len(z))
    ]
    differences = []
    while values:
        differences.append(values[0])
        values = [(right - left) % scale for left, right in pairwise(values)]
    for residue in range(scale):
        remainder = differences[0] or scale
        first = residue or scale
        numerator = threshold - remainder * first
        divisor = remainder * scale
        count = max(0, -(-numerator // divisor))
        if count:
            last = first + (count - 1) * scale
            if not last * remainder < threshold <= (last + scale) * remainder:
                raise ArithmeticError("sparse progression endpoint failed")
        elif first * remainder < threshold:
            raise ArithmeticError("nonempty progression was omitted")
        yield first, remainder, count
        for j in range(len(differences) - 1):
            differences[j] = (differences[j] + differences[j + 1]) % scale


def independent_sparse(
    record: dict[str, Any],
    primes: list[int],
    segment_size: int,
    dense_primes: int,
) -> dict[str, Any]:
    """Verify every exceptional arithmetic progression using periodic masks."""
    verify_residue_bound(record)
    if segment_size < 1 or not 1 <= dense_primes <= len(primes):
        raise ValueError("invalid sparse sieve parameters")
    length, scale = record["length"], record["denominator"]
    f = product_polynomial(0, length)
    f[0] += 1
    tables = [euler_table(f, p) for p in primes]
    dense = []
    for p, table in zip(primes[:dense_primes], tables[:dense_primes], strict=True):
        inverse = pow(scale, -1, p)
        period = bytes(table[t * scale % p] for t in range(p))
        dense.append((p, inverse, period))
    remaining = list(
        reversed(
            list(
                zip(
                    primes[dense_primes:],
                    tables[dense_primes:],
                    strict=True,
                )
            )
        )
    )
    survivors = []
    solutions = []
    screened = maximum = 0
    digest = hashlib.sha256()
    for first, remainder, count in difference_progressions(record):
        digest.update(f"{first}:{remainder}:{count}\n".encode("ascii"))
        screened += count
        if count:
            maximum = max(maximum, first + (count - 1) * scale)
        for begin in range(0, count, segment_size):
            start = first + begin * scale
            size = min(segment_size, count - begin)
            bits = int.from_bytes(b"\x01" * size, "little")
            for p, inverse, period in reversed(dense):
                offset = start * inverse % p
                rotated = period[offset:] + period[:offset]
                pattern = (rotated * ((size + p - 1) // p))[:size]
                bits &= int.from_bytes(pattern, "little")
            flags = bits.to_bytes(size, "little")
            offset = flags.find(1)
            while offset >= 0:
                candidate = start + offset * scale
                if all(table[candidate % p] for p, table in remaining):
                    survivors.append(candidate)
                    value = balanced_product(candidate, candidate + length) + 1
                    root = binary_root(value)
                    if root * root == value:
                        solutions.append([candidate, root])
                offset = flags.find(1, offset + 1)
    return {
        "screened_count": screened,
        "maximum_candidate": maximum,
        "progression_sha256": digest.hexdigest(),
        "modular_survivors": sorted(survivors),
        "solutions": sorted(solutions),
    }


def independent_interval(
    length: int,
    stop: int,
    primes: list[int],
    segment_size: int = 1 << 20,
    dense_primes: int = 12,
) -> tuple[list[int], list[list[int]]]:
    """Cover [1,stop) by periodic-mask intersections and exact survivor tests."""
    if length < 1 or stop < 1 or segment_size < 1:
        raise ValueError("length, stop and segment size must be positive")
    if not 1 <= dense_primes <= len(primes):
        raise ValueError("invalid dense-prime count")
    f = product_polynomial(0, length)
    f[0] += 1
    tables = [euler_table(f, p) for p in primes]
    survivors = []
    solutions = []
    dense_pairs = list(
        reversed(
            list(
                zip(
                    primes[:dense_primes],
                    tables[:dense_primes],
                    strict=True,
                )
            )
        )
    )
    remaining_pairs = list(
        reversed(
            list(
                zip(
                    primes[dense_primes:],
                    tables[dense_primes:],
                    strict=True,
                )
            )
        )
    )
    # A different segment size and reverse prime order need not match the
    # generator's traversal, only the complete covered interval and result.
    for first in range(1, stop, segment_size):
        size = min(segment_size, stop - first)
        bits = int.from_bytes(b"\x01" * size, "little")
        for p, table in dense_pairs:
            offset = first % p
            period = table[offset:] + table[:offset]
            pattern = (period * ((size + p - 1) // p))[:size]
            bits &= int.from_bytes(pattern, "little")
        flags = bits.to_bytes(size, "little")
        index = flags.find(1)
        while index >= 0:
            start = first + index
            permitted = True
            for p, table in remaining_pairs:
                if not table[start % p]:
                    permitted = False
                    break
            if permitted:
                survivors.append(start)
                value = balanced_product(start, start + length) + 1
                root = binary_root(value)
                if root * root == value:
                    solutions.append([start, root])
            index = flags.find(1, index + 1)
    return survivors, solutions


def verify_record(
    record: dict[str, Any], direct_limit: int = 100_000
) -> dict[str, Any]:
    """Verify a tail and, when present, its complete finite calculation."""
    verify_tail(record)
    if record.get("residue_bound") is not None:
        verify_residue_bound(record)
        if "candidate_count" in record["residue_bound"]:
            count = sum(count for _, _, count in difference_progressions(record))
            if count != record["residue_bound"]["candidate_count"]:
                raise ValueError("recorded sparse candidate count disagrees")
    length, cutoff = record["length"], record["cutoff"]
    finite = record.get("finite")
    summary = {"length": length, "tail_verified": True, "finite_verified": False}
    if finite is None:
        return summary
    primes = integer_list(finite, "primes")
    if finite["method"] == "byte_stride_sieve_then_direct_product_isqrt":
        if (finite["first"], finite["stop"], finite["screened_count"]) != (
            1,
            cutoff,
            cutoff - 1,
        ):
            raise ValueError("finite coverage does not match the tail cutoff")
        survivors, solutions = independent_interval(
            length,
            cutoff,
            primes,
            max(1, finite["segment_size"] - 19),
            finite["dense_primes"],
        )
    elif finite["method"] == "residue_progression_sieve_then_direct_product_isqrt":
        if (
            finite["threshold"] != record["residue_bound"]["threshold"]
            or finite["classes"] != record["denominator"]
        ):
            raise ValueError("sparse coverage parameters disagree")
        result = independent_sparse(
            record,
            primes,
            max(1, finite["segment_size"] - 19),
            finite["dense_primes"],
        )
        for key in ("screened_count", "maximum_candidate", "progression_sha256"):
            if result[key] != finite[key]:
                raise ValueError(f"sparse coverage {key} disagrees")
        if (
            "candidate_count" in record["residue_bound"]
            and result["screened_count"] != record["residue_bound"]["candidate_count"]
        ):
            raise ValueError("sparse candidate count disagrees")
        survivors, solutions = result["modular_survivors"], result["solutions"]
    else:
        raise ValueError("unknown finite checking method")
    if survivors != finite["modular_survivors"] or solutions != finite["solutions"]:
        raise ValueError("independent finite check disagrees")
    if cutoff - 1 <= direct_limit:
        direct = recurrence_solutions(length, cutoff)
        if direct != solutions:
            raise ValueError("full recurrence check disagrees with modular sieve")
        if "direct_solutions" in finite and direct != finite["direct_solutions"]:
            raise ValueError("independent full finite scans disagree")
    summary.update(
        {
            "finite_verified": True,
            "modular_survivors": survivors,
            "solutions": solutions,
            "cutoff": cutoff,
            "screened_count": finite["screened_count"],
            "finite_method": finite["method"],
        }
    )
    return summary


def main() -> None:
    """Read and independently check a generated certificate document."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--direct-limit", type=int, default=100_000)
    args = parser.parse_args()
    if args.output is not None and args.output.exists():
        raise FileExistsError(args.output)
    document = json.loads(args.certificate.read_text(encoding="utf-8"))
    if (
        document.get("format_version") != 1
        or document.get("coefficient_order") != "ascending"
    ):
        raise ValueError("unsupported certificate format")
    summaries = []
    for record in document["certificates"]:
        summary = verify_record(record, args.direct_limit)
        summaries.append(summary)
        print(json.dumps(summary), flush=True)
    if args.output is not None:
        with args.output.open("x", encoding="utf-8") as handle:
            json.dump(
                {"method": "independent_integer_mask_verifier", "results": summaries},
                handle,
                indent=2,
            )
            handle.write("\n")


if __name__ == "__main__":
    main()
