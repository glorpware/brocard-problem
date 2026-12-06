"""Claim A6.5: the Pell scan of A6.5 by a second stopping test.

Port of the conversation's C++ scan (edition II, `pell_scan.cpp`). It walks the
continued fraction of sqrt(D) and reads the norm of each convergent from the next
complete-quotient denominator, stopping when the convergent denominator exceeds Y.
`pell_fundamental.py` instead computes each norm directly and stops on the numerator.

Run from the repository root:
    uv run python scripts/arithmetic/pell_quotient.py --limit 5000 --output FILE.sqlite3
"""

# --- Imports --- #
import argparse
import math
import shlex
import sys
from pathlib import Path

from brocard_tools.datasets import write_dataset
from brocard_tools.numbers import primes_up_to

# --- Configuration --- #
COLUMNS = (
    ("n", "INTEGER PRIMARY KEY"),
    ("radicand_bits", "INTEGER"),
    ("square_part_bits", "INTEGER"),
    ("cf_steps", "INTEGER"),
    ("x1_within_bound", "TEXT"),
    ("y1_within_bound", "TEXT"),
    ("square", "INTEGER"),
)


# --- Scan --- #


################################################################
def bounded_solution(d: int, max_y: int) -> tuple[tuple[int, int] | None, int]:
    """Return the fundamental solution of x^2 - d*y^2 = 1 if y <= max_y, and the steps.

    The convergent with zero-based index j has norm (-1)^(j+1) * B_{j+1}, where B is
    the complete-quotient denominator; so the norm is +1 when j is odd and B is 1.
    """
    a0 = math.isqrt(d)
    shift, denominator, a = 0, 1, a0
    q_previous, q = 1, 0
    step = 0
    while True:
        step += 1
        q_previous, q = q, a * q + q_previous
        if q > max_y:
            return None, step
        shift = denominator * a - shift
        denominator = (d - shift * shift) // denominator
        if step % 2 == 0 and denominator == 1:
            square = d * q * q + 1
            x = math.isqrt(square)
            if x * x != square:
                raise AssertionError("the convergent is not a Pell solution")
            return (x, q), step
        a = (a0 + shift) // denominator


################################################################
def scan(limit: int) -> list[tuple[object, ...]]:
    """Return one row per n from 4 to `limit`, keeping n! = d * y^2 incrementally."""
    primes = primes_up_to(limit)
    odd_exponent: set[int] = set()
    d, y, factorial = 1, 1, 1
    rows: list[tuple[object, ...]] = []
    for n in range(2, limit + 1):
        factorial *= n
        remaining = n
        for p in primes:
            if p * p > remaining:
                break
            while remaining % p == 0:
                remaining //= p
                d, y = (d // p, y * p) if p in odd_exponent else (d * p, y)
                odd_exponent ^= {p}
        if remaining > 1:
            p = remaining
            d, y = (d // p, y * p) if p in odd_exponent else (d * p, y)
            odd_exponent ^= {p}
        if n < 4:
            continue
        if d * y * y != factorial:
            raise AssertionError("n! != d * y^2")
        found, steps = bounded_solution(d, y)
        root = math.isqrt(factorial + 1)
        square = root * root == factorial + 1
        if square and found is None:
            raise AssertionError(f"a solution was lost at {n}")
        rows.append(
            (
                n,
                d.bit_length(),
                y.bit_length(),
                steps,
                None if found is None else str(found[0]),
                None if found is None else str(found[1]),
                int(square),
            )
        )
    return rows


################################################################
def main(argv: list[str] | None = None) -> int:
    """Run the scan and write the dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=5000)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.limit < 4:
        parser.error("--limit must be at least 4")
    rows = scan(arguments.limit)
    command = shlex.join(sys.argv[1:] if argv is None else argv)
    write_dataset(
        arguments.output,
        COLUMNS,
        rows,
        {"script": "scripts/arithmetic/pell_quotient.py", "arguments": command},
    )
    print("solutions within the cap at n =", [row[0] for row in rows if row[4]])
    print("total convergents:", sum(int(str(row[3])) for row in rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
