"""Claims H3.18 and H3.21: a third finite check of the even-product exclusions.

For each length in the certificate file that has a finite part, this program checks
again that no start a in that part makes a(a+1)...(a+k-1) + 1 a square. It shares no
code with even_product_certificates.py or verify_even_products.py, and it differs from
both in two ways that matter:

1. Its primes are disjoint from the 64 primes those programs use: the primes in
   (k, 2k], then primes above the largest prime in the certificate.
2. It uses few primes, so many starts survive the modular filter, and every survivor
   gets an exact integer square-root test. The other two programs remove every start
   modulo some prime and never reach their exact test on the large ranges.

It reads only the lengths, cutoffs, coefficient lists and prime lists from the
certificate file. For the sparse length (H3.21) it recomputes the bound C and the
exceptional progressions from the coefficients. It fails if its solutions differ from
the recorded ones.

    python scripts/variants/even_product_third_check.py [CERTIFICATES]
"""

# --- Imports --- #
import argparse
import json
from collections.abc import Iterator
from dataclasses import dataclass
from math import isqrt, prod
from pathlib import Path

# --- Configuration --- #
DEFAULT_CERTIFICATES = (
    Path(__file__).resolve().parents[2] / "docs/data/h3-even-product-certificates.json"
)
INTERVAL_METHOD = "byte_stride_sieve_then_direct_product_isqrt"
PROGRESSION_METHOD = "residue_progression_sieve_then_direct_product_isqrt"
# Starts sieved per pass; 4 MiB of flags.
SEGMENT_SIZE = 1 << 22
# Fourteen primes leave between one start in 180 and one in 2,500 for the exact test.
INTERVAL_PRIME_COUNT = 14
PROGRESSION_PRIME_COUNT = 20


# --- Types --- #


################################################################
@dataclass(frozen=True)
class Certificate:
    """The parts of one certificate record that this check reads."""

    length: int
    denominator: int
    cutoff: int
    numerator: tuple[int, ...]
    residual: tuple[int, ...]
    method: str
    used_primes: frozenset[int]
    solutions: tuple[tuple[int, int], ...]


################################################################
@dataclass(frozen=True)
class Outcome:
    """What one finite check covered and found."""

    starts: int
    largest_start: int
    exact_tested: int
    solutions: tuple[tuple[int, int], ...]


# --- Reading the certificate file --- #


################################################################
def as_int(value: object) -> int:
    """Return an exact integer; reject floats, booleans and everything else."""
    if type(value) is not int:
        raise ValueError(f"expected an integer, got {value!r}")
    return value


################################################################
def as_int_tuple(value: object) -> tuple[int, ...]:
    """Return a tuple of exact integers from a JSON list."""
    if not isinstance(value, list):
        raise ValueError("expected a list of integers")
    return tuple(as_int(entry) for entry in value)


################################################################
def as_pairs(value: object) -> tuple[tuple[int, int], ...]:
    """Return the recorded (start, root) pairs."""
    if not isinstance(value, list):
        raise ValueError("expected a list of solutions")
    pairs = []
    for entry in value:
        start, root = as_int_tuple(entry)
        pairs.append((start, root))
    return tuple(pairs)


################################################################
def read_certificates(path: Path) -> list[Certificate]:
    """Read every record that has a finite part."""
    document: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, dict) or document.get("format_version") != 1:
        raise ValueError("unsupported certificate format")
    if document.get("coefficient_order") != "ascending":
        raise ValueError("unsupported coefficient order")
    records: object = document.get("certificates")
    if not isinstance(records, list):
        raise ValueError("the certificate list is missing")
    certificates = []
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("a certificate record is not an object")
        finite: object = record.get("finite")
        if finite is None:
            continue
        if not isinstance(finite, dict):
            raise ValueError("a finite part is not an object")
        certificates.append(
            Certificate(
                length=as_int(record.get("length")),
                denominator=as_int(record.get("denominator")),
                cutoff=as_int(record.get("cutoff")),
                numerator=as_int_tuple(record.get("numerator")),
                residual=as_int_tuple(record.get("residual")),
                method=str(finite.get("method")),
                used_primes=frozenset(as_int_tuple(finite.get("primes"))),
                solutions=as_pairs(finite.get("solutions")),
            )
        )
    return certificates


# --- Modular tables --- #


################################################################
def is_prime(number: int) -> bool:
    """Decide primality by trial division."""
    if number < 2:
        return False
    return all(number % divisor for divisor in range(2, isqrt(number) + 1))


################################################################
def disjoint_primes(length: int, used: frozenset[int], count: int) -> list[int]:
    """Return odd primes above the length, none of them in the used set.

    The primes in (length, 2*length] come first; the other programs start above
    2*length. The rest follow the largest used prime.
    """
    primes = []
    for number in range(max(length, 2) + 1, 2 * length + 1):
        if is_prime(number) and number not in used:
            primes.append(number)
    candidate = max(used, default=2 * length) + 1
    while len(primes) < count:
        if candidate > 2 * length and is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes[:count]


################################################################
def residue_table(length: int, prime: int) -> bytes:
    """Mark the residues r for which r(r+1)...(r+length-1) + 1 is a square mod prime.

    A zero value counts as a square. A start with an unmarked residue cannot give an
    integer square.
    """
    marks = bytearray(prime)
    for residue in range(prime):
        value = 1
        for offset in range(length):
            value = value * (residue + offset) % prime
        value = (value + 1) % prime
        if value == 0 or pow(value, (prime - 1) // 2, prime) == 1:
            marks[residue] = 1
    return bytes(marks)


################################################################
def exact_root(length: int, start: int) -> int | None:
    """Return y if start(start+1)...(start+length-1) + 1 = y^2, else None."""
    value = prod(range(start, start + length)) + 1
    root = isqrt(value)
    if root * root == value:
        return root
    return None


# --- The two finite checks --- #


################################################################
def check_interval(
    length: int,
    stop: int,
    primes: list[int],
    segment_size: int = SEGMENT_SIZE,
) -> Outcome:
    """Check every start 1 <= a < stop: sieve by the primes, then test exactly."""
    tables = [residue_table(length, prime) for prime in primes]
    solutions = []
    exact_tested = 0
    for low in range(1, stop, segment_size):
        size = min(segment_size, stop - low)
        flags = bytearray(b"\x01") * size
        for prime, table in zip(primes, tables, strict=True):
            for residue in range(prime):
                if table[residue]:
                    continue
                first = (residue - low) % prime
                if first < size:
                    flags[first::prime] = bytes(len(range(first, size, prime)))
        position = flags.find(1)
        while position >= 0:
            exact_tested += 1
            root = exact_root(length, low + position)
            if root is not None:
                solutions.append((low + position, root))
            position = flags.find(1, position + 1)
    return Outcome(stop - 1, stop - 1, exact_tested, tuple(solutions))


################################################################
def domination_bound(certificate: Certificate) -> int:
    """Return C of H3.19 from the coefficients, after checking its hypotheses."""
    numerator, residual = certificate.numerator, certificate.residual
    if (
        len(residual) >= len(numerator)
        or any(coefficient <= 0 for coefficient in numerator)
        or any(coefficient > 0 for coefficient in residual)
        or not any(coefficient < 0 for coefficient in residual)
        or 2 * numerator[0] <= certificate.denominator
    ):
        raise ValueError("the hypotheses of H3.19 fail")
    # ceil(b / (2 z)) as -((-b) // (2 z)), with b = -coefficient >= 0.
    return max(
        -(coefficient // (2 * numerator[index + 1]))
        for index, coefficient in enumerate(residual)
    )


################################################################
def exceptional_progressions(certificate: Certificate) -> Iterator[range]:
    """Yield, per residue class modulo D, the starts a with a * s(a) < C."""
    modulus = certificate.denominator
    bound = domination_bound(certificate)
    for residue in range(modulus):
        value = 0
        for exponent, coefficient in enumerate(certificate.numerator):
            value += coefficient * pow(residue, exponent, modulus)
        step = value % modulus or modulus
        first = residue or modulus
        yield range(first, (bound - 1) // step + 1, modulus)


################################################################
def check_progressions(certificate: Certificate, primes: list[int]) -> Outcome:
    """Check every exceptional start: filter by the primes, then test exactly."""
    length = certificate.length
    filters = [(prime, residue_table(length, prime)) for prime in primes]
    starts = largest = exact_tested = 0
    solutions = []
    for progression in exceptional_progressions(certificate):
        starts += len(progression)
        if progression:
            largest = max(largest, progression[-1])
        for start in progression:
            if not all(table[start % prime] for prime, table in filters):
                continue
            exact_tested += 1
            root = exact_root(length, start)
            if root is not None:
                solutions.append((start, root))
    return Outcome(starts, largest, exact_tested, tuple(sorted(solutions)))


# --- Entry point --- #


################################################################
def main(argv: list[str] | None = None) -> int:
    """Run the third check on every finite part and print one JSON line each."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path, nargs="?")
    arguments = parser.parse_args(argv)
    path = arguments.certificates or DEFAULT_CERTIFICATES
    for certificate in read_certificates(path):
        if certificate.method == INTERVAL_METHOD:
            primes = disjoint_primes(
                certificate.length, certificate.used_primes, INTERVAL_PRIME_COUNT
            )
            outcome = check_interval(certificate.length, certificate.cutoff, primes)
        elif certificate.method == PROGRESSION_METHOD:
            primes = disjoint_primes(
                certificate.length, certificate.used_primes, PROGRESSION_PRIME_COUNT
            )
            outcome = check_progressions(certificate, primes)
        else:
            raise ValueError(f"unknown finite method {certificate.method!r}")
        if outcome.solutions != certificate.solutions:
            raise ArithmeticError(
                f"length {certificate.length}: solutions {outcome.solutions} "
                f"differ from the recorded {certificate.solutions}"
            )
        summary = {
            "length": certificate.length,
            "method": certificate.method,
            "starts": outcome.starts,
            "largest_start": outcome.largest_start,
            "primes": primes,
            "exact_tested": outcome.exact_tested,
            "solutions": outcome.solutions,
        }
        print(json.dumps(summary), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
