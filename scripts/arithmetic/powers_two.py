"""Verify the field-squares offsets by two independent prime and residue tests."""

# --- Imports --- #
import argparse
import re
from collections.abc import Iterator
from dataclasses import dataclass
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path

# --- Configuration --- #
MANUSCRIPT = Path("docs/research/2026-12-12-field-squares.md")
FIRST_EXPONENT = 3
LAST_EXPONENT = 128
OFFSETS_SHA256 = "ddb415099e481a32ca35ea957d740e8627ed167ed18d3cd4bab2866cfdb29b05"

# -- Full-order search limits -- #
TRIAL_LIMIT = 100
CYCLE_STEPS = 2_400
GENERATOR_LIMIT = 40

# -- Prime divisor bound search limits -- #
DIRECT_LIMIT = 1_000
BLOCK_SHIFTS = (3, 7, 5, 11, 1)
BLOCK_LIMIT = 8_192
BASE_LIMIT = 99

# --- Types --- #


################################################################
@dataclass(frozen=True)
class Witness:
    """The actual residue of (2^a)! + 1 and its quadratic character modulo p."""

    exponent: int
    offset: int
    prime: int
    residue: int
    character: int


# --- Input --- #


################################################################
def parse_offsets(text: str) -> tuple[int, ...]:
    """Bind the sequence of decimal offsets independently of its line breaks."""
    tables = re.findall(r"^offsets = \[([^\]]*)\]$", text, flags=re.MULTILINE)
    if len(tables) != 1:
        raise ValueError("expected exactly one offsets table")
    if not re.fullmatch(r"(?:\s*[0-9]{1,4}\s*,)+\s*", tables[0], flags=re.ASCII):
        raise ValueError("expected decimal offsets with trailing commas")
    offsets = tuple(int(field) for field in tables[0].split(",")[:-1])
    if len(offsets) != LAST_EXPONENT - FIRST_EXPONENT + 1:
        raise ValueError("wrong number of offsets")
    if any(r <= 0 or r % 2 for r in offsets):
        raise ValueError("offsets must be positive and even")
    canonical = ",".join(map(str, offsets)).encode("ascii")
    if sha256(canonical).hexdigest() != OFFSETS_SHA256:
        raise ValueError("offset SHA-256 mismatch")
    return offsets


# --- Method A, one element of full order and Euler's criterion --- #


################################################################
def cycle_divisor(x: int) -> int:
    """Split by comparing a quadratic orbit at speeds one and two."""
    slow = fast = 2
    for _ in range(CYCLE_STEPS):
        slow = (slow * slow + 1) % x
        fast = ((fast * fast + 1) ** 2 + 1) % x
        divisor = gcd(slow - fast, x)
        if 1 < divisor < x:
            return divisor
    raise ArithmeticError(f"cycle split failed for {x}")


################################################################
def factor_candidates(x: int) -> tuple[int, ...]:
    """Split the whole input with multiplicities, leaving primality to the caller."""
    if x < 1:
        raise ValueError("factorization needs a positive integer")
    if x == 1:
        return ()
    for d in range(2, TRIAL_LIMIT + 1):
        if x % d == 0:
            return (d, *factor_candidates(x // d))
    if pow(2, x - 1, x) == 1:
        return (x,)
    divisor = cycle_divisor(x)
    return factor_candidates(divisor) + factor_candidates(x // divisor)


################################################################
def prove_full_order(p: int) -> None:
    """Recursively certify every prime factor of p-1 and a generator modulo p."""
    if p < 2:
        raise ValueError("prime candidate below two")
    if p == 2:
        return
    factors = factor_candidates(p - 1)
    if prod(factors) != p - 1 or any(q < 2 or q >= p for q in factors):
        raise ArithmeticError(f"incorrect full factorization at {p=}")
    distinct = set(factors)
    for q in distinct:
        prove_full_order(q)
    for base in range(2, GENERATOR_LIMIT + 1):
        if pow(base, p - 1, p) != 1:
            continue
        if all(pow(base, (p - 1) // q, p) != 1 for q in distinct):
            return
    raise ArithmeticError(f"no full-order certificate at {p=}")


################################################################
def by_full_order(a: int, r: int) -> Witness:
    """Reflect the even tail and apply Euler's criterion after clearing a square."""
    p = 2**a + r + 1
    prove_full_order(p)
    reflected = 1
    for j in range(2, r + 1):
        reflected = reflected * j % p
    scaled = reflected * (reflected - 1)
    sign = pow(scaled, (p - 1) // 2, p)
    residue = (1 - pow(reflected, p - 2, p)) % p
    return Witness(a, r, p, residue, -1 if sign == p - 1 else sign)


# --- Method B, lower bounds for prime divisors and Jacobi reciprocity --- #


################################################################
def block_divisor(x: int) -> int:
    """Compare successive orbit points with a checkpoint renewed in doubling blocks."""
    for shift in BLOCK_SHIFTS:
        point = 3
        length = 1
        while length <= BLOCK_LIMIT:
            checkpoint = point
            for _ in range(length):
                point = (point * point + shift) % x
                divisor = gcd(point - checkpoint, x)
                if 1 < divisor < x:
                    return divisor
            length *= 2
    raise ArithmeticError(f"block split failed for {x}")


################################################################
def partial_factors(x: int) -> Iterator[int]:
    """Supply candidate factors lazily until the caller has enough proven factors."""
    if x < 1:
        raise ValueError("factorization needs a positive integer")
    for d in range(2, DIRECT_LIMIT):
        while x % d == 0:
            yield d
            x //= d
        if x == 1:
            return
    if pow(3, x - 1, x) == 1:
        yield x
        return
    divisor = block_divisor(x)
    yield from partial_factors(divisor)
    yield from partial_factors(x // divisor)


################################################################
def prove_divisor_bound(p: int) -> None:
    """Force every prime divisor of p to exceed the integer square root of p."""
    if p < 2:
        raise ValueError("prime candidate below two")
    if p <= DIRECT_LIMIT:
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            raise ArithmeticError(f"trial divisor at {p=}")
        return
    proven = 1
    tested: set[int] = set()
    for q in partial_factors(p - 1):
        if not 1 < q < p or (p - 1) % (proven * q):
            raise ArithmeticError(f"incorrect partial factorization at {p=}")
        if q not in tested:
            prove_divisor_bound(q)
            for base in range(2, BASE_LIMIT + 1):
                if pow(base, p - 1, p) != 1:
                    continue
                power = pow(base, (p - 1) // q, p)
                if gcd(power - 1, p) == 1:
                    break
            else:
                raise ArithmeticError(f"missing prime divisor bound at {p=}, {q=}")
            tested.add(q)
        proven *= q
        if proven * proven > p:
            return
    raise ArithmeticError(f"insufficient partial factorization at {p=}")


################################################################
def jacobi(value: int, denominator: int) -> int:
    """Evaluate the Jacobi symbol by stripping twos and interchanging odd arguments."""
    if denominator <= 0 or denominator % 2 == 0:
        raise ValueError("Jacobi denominator must be positive and odd")
    sign = 1
    value %= denominator
    while value:
        if value % 2 == 0:
            value //= 2
            if denominator % 8 in (3, 5):
                sign = -sign
        else:
            if value % 4 == denominator % 4 == 3:
                sign = -sign
            value, denominator = denominator % value, value
    return sign if denominator == 1 else 0


################################################################
def by_divisor_bound(n: int, r: int) -> Witness:
    """Divide by the literal product of n+1 through p-1, then use reciprocity."""
    if n <= 0 or n & (n - 1):
        raise ValueError("index must be a power of two")
    p = n + 1 + r
    prove_divisor_bound(p)
    tail = prod(range(n + 1, p))
    residue = (1 - pow(tail, -1, p)) % p
    return Witness(n.bit_length() - 1, r, p, residue, jacobi(residue, p))


# --- Comparison and reporting --- #


################################################################
def audit(text: str) -> tuple[Witness, ...]:
    """Compare both methods at each exact exponent and require a nonresidue."""
    offsets = parse_offsets(text)
    rows = []
    n = 8
    for a, r in enumerate(offsets, FIRST_EXPONENT):
        first = by_full_order(a, r)
        second = by_divisor_bound(n, r)
        if first != second or (first.exponent, first.offset) != (a, r):
            raise ArithmeticError(f"methods disagree at {a=}, {r=}")
        if first.character != -1 or not 0 < first.residue < first.prime:
            raise ArithmeticError(f"no nonresidue at {a=}, {r=}")
        rows.append(first)
        n *= 2
    return tuple(rows)


################################################################
def main() -> None:
    """Report the exact range and a digest over all certified rows."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    source = parser.parse_args().root / MANUSCRIPT
    rows = audit(source.read_text(encoding="utf-8"))
    digest = sha256()
    for row in rows:
        line = (
            f"{row.exponent} {row.offset} {row.prime} {row.residue} {row.character}\n"
        )
        digest.update(line.encode("ascii"))
    offsets = [row.offset for row in rows]
    print(f"a={rows[0].exponent}..{rows[-1].exponent} nonresidues={len(rows)}")
    print(f"max_offset={max(offsets)} offset_sum={sum(offsets)}")
    print(f"rows_sha256={digest.hexdigest()}")


# --- Entry point --- #

if __name__ == "__main__":
    main()
