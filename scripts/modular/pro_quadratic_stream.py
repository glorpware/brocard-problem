"""Compare both PRO-01 enumerations without loading a whole experiment in memory."""

# --- Imports --- #
import argparse
import hashlib
import json
from collections.abc import Iterator
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from pathlib import Path

# --- Configuration --- #
FIRST_CLEAR = 737
LIMIT = 32768
BROWN_CONTROLS = {4: (3,), 5: (2, 3), 7: (2, 7)}

# -- Three disjoint ranges, table hash then column hash -- #
STREAMS = (
    (
        1,
        8192,
        "227a8bd865eb52a37c0ec74fee5600c572d9771bf916934e9016293492297935",
        "8b21753f208b9084b88205d3acc00e4ff7a53dd6ab14050211899e47d3f0131e",
    ),
    (
        8193,
        16384,
        "16d4cf7e86fe57a5184667c189f28a7eb36006bd3db55517439ebce1482b891a",
        "600716fabb0e07d20b58f2d92140eb5d77a1f5e616444df4b491dcd8c9f9c4f3",
    ),
    (
        16385,
        LIMIT,
        "ae41720e9d8e9fb48a29797f0da7d27a6763ad42b7f1f0ac55b0a15ee28fe7b4",
        "1b12b3b7e1eb3de23dd63628f3aea50f9469d9847b1b3175d27cd875503c55a9",
    ),
)


# --- Types --- #
type Primes = tuple[int, ...]


################################################################
@dataclass(frozen=True)
class Margin:
    """Measured values at one index, with zero distance for an undetected word."""

    n: int
    words: int
    eligible: int
    distance: int
    prime: int
    position: int


# --- Parsing --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Keep record validation active under optimized Python."""
    if not ok:
        raise ValueError(message)


################################################################
def sieve(limit: int) -> bytearray:
    """Build a bounded primality table independent of the two supplied programs."""
    prime = bytearray(b"\1") * (limit + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            for multiple in range(p * p, limit + 1, p):
                prime[multiple] = 0
    return prime


################################################################
def primes(raw: object, n: int, prime: bytearray) -> Primes:
    """Read an increasing list of prime divisors of n!."""
    if not isinstance(raw, list):
        raise ValueError(f"{n} expected a list of primes")
    previous = 1
    for p in raw:
        if type(p) is not int or not previous < p <= n or not prime[p]:
            raise ValueError(f"{n} invalid or repeated prime {p!r}")
        previous = p
    return tuple(raw)


################################################################
def compact(values: Primes) -> str:
    """Encode a sorted list using the precise Euler stream syntax."""
    return json.dumps(values, separators=(",", ":"))


################################################################
def check_index(n: int, line: str, columns: Iterator[str], prime: bytearray) -> Margin:
    """Compare a whole row of the square table with the next Euler records."""
    raw: object = json.loads(line)
    if not isinstance(raw, list) or len(raw) != 3:
        raise ValueError(f"{n} invalid table row")
    index, tests, vectors = raw
    ensure(type(index) is int and index == n, f"{n} unexpected table index")
    eligible = primes(tests, n, prime)
    ensure(not eligible or eligible[0] > 2, f"{n} even test prime")
    header = f"T {n} {compact(eligible)}\n"
    ensure(next(columns, "") == header, f"{n} different eligible lists")
    if not isinstance(vectors, list):
        raise ValueError(f"{n} missing vector list")
    count = len(vectors)
    ensure(count == 0 if n == 1 else count > 0, f"{n} missing principal relation")
    ensure((count + 1).bit_count() == 1, f"{n} impossible vector count")
    allowed = set(eligible)
    records: dict[Primes, Primes] = {}
    for pair in vectors:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError(f"{n} invalid vector")
        support = primes(pair[0], n, prime)
        rejects = primes(pair[1], n, prime)
        ensure(bool(support) and support not in records, f"{n} empty or repeated word")
        ensure(allowed.isdisjoint(support), f"{n} test divides a word")
        ensure(allowed.issuperset(rejects), f"{n} ineligible rejecting prime")
        records[support] = rejects

    # Column reduction may choose a different basis or enumerate in a different
    # order. A set of full records retains each word's association with its tests.
    expected = {
        f"V {n} {compact(word)} {compact(bad)}\n" for word, bad in records.items()
    }
    for _ in range(count):
        actual = next(columns, "")
        ensure(actual in expected, f"{n} missing, duplicate or disagreeing vector")
        expected.remove(actual)
    if n in BROWN_CONTROLS:
        ensure(records.get(BROWN_CONTROLS[n]) == (), f"{n} lost a known solution")

    distance = min(map(len, records.values()), default=0)
    first = max((bad[0] for bad in records.values() if bad), default=0)
    position = eligible.index(first) + 1 if first else 0
    return Margin(n, count, len(eligible), distance, first, position)


################################################################
def compare(
    table: Iterator[str], columns: Iterator[str], low: int, high: int
) -> list[Margin]:
    """Match every index and forbid an additional word before or after the trailer."""
    ensure(1 <= low <= high <= LIMIT, "invalid index range")
    prime = sieve(high)
    margins: list[Margin] = []
    for n in range(low, high + 1):
        line = next(table, "")
        ensure(bool(line), f"{n} missing table row")
        margins.append(check_index(n, line, columns, prime))
    ensure(not next(table, ""), "trailing table data")
    dimension = max((m.words + 1).bit_length() - 1 for m in margins)
    trailer = f"RANGE {low} {high} COUNT {len(margins)} MAX_NULLITY {dimension}\n"
    ensure(next(columns, "") == trailer, "wrong or missing Euler range")
    for line in columns:
        ensure(not line.startswith(("V ", "T ", "RANGE ")), "extra Euler record")
    return margins


# --- Reports --- #


################################################################
def report(margins: list[Margin]) -> None:
    """Give interval extrema and equality cases after comparison."""
    zeros = [m.n for m in margins if m.words and not m.distance]
    checked = [m for m in margins if m.n >= FIRST_CLEAR]
    ensure(all(m.eligible and m.words for m in checked), "empty case above 736")
    least = min(checked, key=lambda m: Fraction(m.distance, m.eligible))
    below = [m.n for m in checked if 9 * m.distance < m.eligible]
    equal = [m.n for m in checked if 9 * m.distance == m.eligible]
    print("range, words", margins[0].n, margins[-1].n, sum(m.words for m in margins))
    print("survivors, last", len(zeros), max(zeros, default=None))
    print("empty tests", sum(not m.eligible for m in margins))
    print("from", checked[0].n, "words", sum(m.words for m in checked))
    print("minimum", least)
    print("last first prime", max(checked, key=lambda m: m.prime))
    print("last position", max(checked, key=lambda m: m.position))
    print("below one ninth", below, "equal", equal)


################################################################
def verify(path: Path, expected: str) -> None:
    """Check all bytes, including the diagnostic trailer."""
    with path.open("rb") as stream:
        measured = hashlib.file_digest(stream, "sha256").hexdigest()
    ensure(measured == expected, f"{path} SHA-256 mismatch")


# --- Entry point --- #


################################################################
def main() -> None:
    """Read the three designated pairs of files from a replay directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    folder = parser.parse_args().directory
    total = 0
    for low, high, row_hash, column_hash in STREAMS:
        left = folder / f"rows{high}.jsonl"
        right = folder / f"columns{high}.txt"
        verify(left, row_hash)
        verify(right, column_hash)
        with (
            left.open(encoding="ascii") as rows,
            right.open(encoding="ascii") as columns,
        ):
            margins = compare(rows, columns, low, high)
        report(margins)
        total += sum(m.words for m in margins)
    print("all words", total)


if __name__ == "__main__":
    main()
