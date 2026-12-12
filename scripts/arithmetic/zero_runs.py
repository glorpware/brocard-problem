"""Translate R3 lifetimes, verify three roots and optionally rebuild the minima."""

# --- Imports --- #
import argparse
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from math import factorial, gcd, isqrt
from pathlib import Path
from typing import TypedDict

# --- Configuration --- #
FIRST_TARGET = 4
FIRST_LEVEL = 4
LAST_LEVEL = 170
WITNESS_LEVEL = 850
EVIDENCE = Path("docs/evidence")

# -- Published project inputs -- #
BOUNDARY_FILE = "r3-four-step-boundary.json"
BOUNDARY_HASH = "15da9e3e802b747f38a268c87bdab1915f8802f9a1f834b05bfac23a335b924b"
PROFILE_FILE = "r3-lifetime-frontier-170-summary.json"
PROFILE_HASH = "fe08bf9fa099e0d3620cd8f112bc5ca6049248ce4d9f79503895d043f499e1af"
EIGHT_FILE = "r3-eight-step-witness.json"
EIGHT_HASH = "60c5fee9cefd7ae9d0b082425626a148595050191bb1df0c3370d91fb3263d3a"

# --- Types --- #


################################################################
@dataclass(frozen=True)
class Lifetime:
    """Target, starting levels and delays including the failed step."""

    target: int
    start: int
    anchor: int
    pronic: int
    square: int


################################################################
@dataclass(frozen=True)
class Witness:
    """Last level, false targets, carry parity, failure remainder and next digits."""

    level: int
    first: int
    last: int
    parity: int
    remainder: int
    digits: tuple[int, ...]


################################################################
class Boundary(TypedDict):
    """Fields used from the hash-pinned R3.30 computation."""

    moduli: list[dict[str, str | int]]


################################################################
class Profile(TypedDict):
    """Fields used from the hash-pinned R3.33 computation."""

    death_delays_4_to_290: str
    witness_213: dict[str, str | int]
    sha256_canonical_minima: str


################################################################
class Eight(TypedDict):
    """Fields used from the hash-pinned R3.38 computation."""

    chosen_primes: list[int]
    root_sha256: str


# --- First profile, translated from the two R3 searches --- #


################################################################
def pinned_file(name: str, expected: str) -> bytes:
    """Reject changed bytes before interpreting any input fields."""
    data = (EVIDENCE / name).read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"Check the digest of {name}")
    return data


################################################################
def translate(delays: str) -> list[Lifetime]:
    """Get both starting levels by direct factorial comparisons."""
    result = []
    for n, delay in enumerate(delays, FIRST_TARGET):
        height = isqrt(factorial(n) + 1)
        start = next(j for j in range(2, n + 1) if factorial(j) > height)
        threshold = factorial(n) // 4
        anchor = next(
            j
            for j in range(FIRST_LEVEL, n + 1)
            if (factorial(j) // 4) ** 2 >= threshold
        )
        square = 0 if n == FIRST_TARGET else int(delay) + anchor - start
        result.append(Lifetime(n, start, anchor, int(delay), square))
    return result


# --- Independent search in square coordinates --- #


################################################################
def shifts(level: int) -> list[int]:
    """Find increments flipping one odd sign modulo half the factorial."""
    modulus = factorial(level) // 2
    remaining = modulus
    while remaining % 2 == 0:
        remaining //= 2
    result = []
    for prime in range(3, level + 1, 2):
        block = 1
        while remaining % prime == 0:
            remaining //= prime
            block *= prime
        if block > 1:
            other = modulus // block
            result.append(other * ((-2 * pow(other, -1, block)) % block))
    return result


################################################################
def residues(start: int, increments: list[int], modulus: int) -> list[int]:
    """Enumerate all subset sums translated by the start."""
    result = [start]
    for step in increments:
        result += [(value + step) % modulus for value in result]
    return result


################################################################
def least_square(level: int) -> int:
    """Find the smallest representative above one by reflected cyclic distance."""
    if not FIRST_LEVEL <= level <= LAST_LEVEL:
        raise ValueError("Level outside the fixed search")
    modulus = factorial(level) // 2
    steps = shifts(level)
    left = residues(1, steps[1::2], modulus)
    right = sorted(residues(0, [-step for step in steps[::2]], modulus))

    # The unique forbidden pair (1, 0) needs both of its other neighbors.
    best = min(right[1] - 1, modulus + 1 - right[-1])
    right.append(modulus)
    for x in left[1:]:
        index = bisect_left(right, x)
        best = min(best, x - right[index - 1], right[index] - x)
    if best <= 1 or (best**2 - 1) % factorial(level):
        raise ArithmeticError(f"Bad square minimum at {level}")
    return best


################################################################
def direct(roots: list[int], last: int) -> list[Lifetime]:
    """Read off first empty square levels without using any R3 delays."""
    squares = [factorial(i) ** 2 for i in range(last + 1)]
    products = [r * r - 1 for r in roots]
    result = []
    for n in range(FIRST_TARGET, last + 1):
        value = factorial(n)
        start = bisect_right(squares, value + 1)
        anchor = bisect_left(squares, 4 * value, lo=FIRST_LEVEL)
        death = next(
            (j for j in range(start, len(roots)) if products[j] >= value), None
        )
        if death is None:
            raise ArithmeticError(f"Insufficient minima at target {n}")
        result.append(Lifetime(n, start, anchor, max(0, death - anchor), death - start))
    return result


################################################################
def rebuild(rows: list[Lifetime], digest: str, level: int = LAST_LEVEL) -> None:
    """Compare every recomputed minimum by digest and every delay directly."""
    # The first three entries are unused. At level three the only root above one is 5.
    roots = [0, 0, 0, 5]
    for j in range(FIRST_LEVEL, level + 1):
        roots.append(least_square(j))
    pronic = {str(j): str((roots[j] - 1) // 2) for j in range(FIRST_LEVEL, level + 1)}
    encoded = json.dumps(pronic, sort_keys=True, separators=(",", ":")).encode()
    if sha256(encoded).hexdigest() != digest:
        raise ArithmeticError("The minima digest disagrees with R3")
    if direct(roots, rows[-1].target) != rows:
        raise ArithmeticError("The two delay profiles disagree")


# --- Certificate reconstruction --- #


################################################################
def pronic_root(level: int, selected: list[int]) -> int:
    """Put the chosen Legendre blocks in x + 1 using a single CRT inverse."""
    modulus = factorial(level) // 4
    chosen = 1
    for p in selected:
        if not 2 <= p <= level:
            raise ValueError("Selected base outside the factorial")
        exponent = -2 if p == 2 else 0
        remaining = level
        while remaining:
            remaining //= p
            exponent += remaining
        chosen *= p**exponent
    other = modulus // chosen
    y = other * (-pow(other, -1, chosen) % chosen)
    return min(y, modulus - 1 - y)


################################################################
def square_root(level: int, selected: list[int]) -> int:
    """Factor half the factorial by division and attach the signs one by one."""
    root, modulus = 0, 1
    remaining = factorial(level) // 2
    for p in range(2, level + 1):
        block = 1
        while remaining % p == 0:
            remaining //= p
            block *= p
        if block > 1:
            sign = -1 if p in selected else 1
            step = ((sign - root) * pow(modulus, -1, block)) % block
            root += step * modulus
            modulus *= block
    return min(root, modulus - root)


################################################################
def from_square(r: int) -> Witness:
    """Find the exact interval by inequalities and test each next square literally."""
    product = r * r - 1
    level = FIRST_LEVEL
    if r <= 1 or product % factorial(level):
        raise ValueError("Expected a nontrivial square root at level four")
    while product % factorial(level + 1) == 0:
        level += 1
    first = level + 1
    while factorial(first) <= product:
        first += 1
    last = level
    power = factorial(level)
    while isqrt(factorial(last + 1) + 1) < power:
        last += 1
    if first > last:
        raise ValueError("The square has no false target interval")
    carry = product // power
    q = level + 1
    digits = tuple(d for d in range(q) if ((r + d * power) ** 2 - 1) % (q * power) == 0)
    return Witness(level, first, last, carry % 2, carry % q, digits)


################################################################
def from_pronic(x: int) -> Witness:
    """Divide the carry, bisect the targets and solve a linear congruence."""
    product = x * (x + 1)
    level = FIRST_LEVEL
    if x < 1 or product % (factorial(level) // 4):
        raise ValueError("Expected a positive pronic root at level four")
    carry = product // (factorial(level) // 4)
    while carry % (level + 1) == 0:
        level += 1
        carry //= level
    values = [factorial(i) // 4 for i in range(2 * level + 1)]
    first = bisect_right(values, product)
    last = bisect_left(values, (factorial(level) // 2) ** 2) - 1
    if first > last:
        raise ValueError("The pronic root has no false target interval")

    # These three failures are all at composite indices dividing the last factorial.
    q = level + 1
    linear = 2 * (2 * x + 1)
    common = gcd(linear, q)
    if factorial(level) % q or carry % common:
        raise ArithmeticError("Expected a solvable linear lift")
    step = q // common
    digit = -(carry // common) * pow(linear // common, -1, step) % step
    return Witness(
        level, first, last, carry % 2, carry % q, tuple(range(digit, q, step))
    )


################################################################
def certificates(boundary: Boundary, profile: Profile, eight: Eight) -> list[Witness]:
    """Cross-check two earlier record roots and the eight-step certificate."""
    selected = eight["chosen_primes"]
    x = pronic_root(WITNESS_LEVEL, selected)
    r = square_root(WITNESS_LEVEL, selected)
    if 2 * x + 1 != r or sha256(str(x).encode()).hexdigest() != eight["root_sha256"]:
        raise ArithmeticError("The two CRT reconstructions or the root hash disagree")
    roots = [
        int(boundary["moduli"][-1]["least_root"]),
        int(profile["witness_213"]["x"]),
        x,
    ]
    witnesses = []
    for candidate in roots:
        result = from_pronic(candidate)
        if result != from_square(2 * candidate + 1):
            raise ArithmeticError("The two witness checks disagree")
        witnesses.append(result)
    return witnesses


# --- Entry point --- #


################################################################
def main() -> None:
    """Report exact records and verify the evidence from the repository root."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="recompute through 170")
    args = parser.parse_args()
    boundary: Boundary = json.loads(pinned_file(BOUNDARY_FILE, BOUNDARY_HASH))
    profile: Profile = json.loads(pinned_file(PROFILE_FILE, PROFILE_HASH))
    eight: Eight = json.loads(pinned_file(EIGHT_FILE, EIGHT_HASH))
    rows = translate(profile["death_delays_4_to_290"])
    if args.rebuild:
        rebuild(rows, profile["sha256_canonical_minima"])
    witnesses = certificates(boundary, profile, eight)
    print("Targets", rows[0].target, rows[-1].target)
    print("Shifted anchors", sum(row.start != row.anchor for row in rows))
    for label, delays in (
        ("Pronic", [row.pronic for row in rows]),
        ("Square", [row.square for row in rows]),
    ):
        counts = Counter(delays)
        maximum = max(counts)
        print(label, "counts", *(counts[i] for i in range(maximum + 1)))
        pairs = enumerate(delays, FIRST_TARGET)
        print(label, "maxima", *(target for target, delay in pairs if delay == maximum))
    print("Records in the square convention")
    record = 0
    for row in rows:
        if row.square > record:
            record = row.square
            print(row.target, row.start, row.anchor, row.pronic, row.square)
    for witness in witnesses:
        print(witness)


if __name__ == "__main__":
    main()
