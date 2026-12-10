"""Claim A6.5: how large the fundamental Pell solution is for n! = D * Y^2.

With D squarefree, a solution of n! + 1 = m^2 is a solution of m^2 - D * Y^2 = 1. For
each n this script walks the continued fraction of sqrt(D) until it meets the
fundamental solution or passes sqrt(n! + 1), then tests whether some power of the
fundamental solution has second coordinate Y.

Run from the repository root:
    uv run python scripts/arithmetic/pell_fundamental.py --output FILE.sqlite3
        (default --limit 1000)
"""

# --- Imports --- #
import argparse
import math
import shlex
import sys
from collections import Counter
from pathlib import Path

from brocard_tools.datasets import write_dataset
from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #
COLUMNS = (
    ("n", "INTEGER PRIMARY KEY"),
    ("d_bits", "INTEGER"),
    ("y_bits", "INTEGER"),
    ("steps", "INTEGER"),
    ("fundamental_x", "TEXT"),
    ("fundamental_y", "TEXT"),
    ("state", "TEXT"),
    ("pell_index", "INTEGER"),
)


# --- Pell --- #


################################################################
def fundamental_bounded(
    d: int, max_x: int | None
) -> tuple[tuple[int, int] | None, int]:
    """Return the fundamental Pell solution and step count, with an optional x cap.

    The fundamental solution is a convergent of sqrt(d), and convergent numerators
    increase, so the walk can stop at the first numerator above `max_x`.
    """
    a0 = math.isqrt(d)
    if a0 * a0 >= d:
        raise ValueError(f"{d} is a square")
    m, denominator, a = 0, 1, a0
    p_previous, p = 0, 1
    q_previous, q = 1, 0
    steps = 0
    while True:
        p_previous, p = p, a * p + p_previous
        q_previous, q = q, a * q + q_previous
        steps += 1
        if max_x is not None and p > max_x:
            return None, steps
        if p * p - d * q * q == 1:
            return (p, q), steps
        m = denominator * a - m
        denominator = (d - m * m) // denominator
        a = (a0 + m) // denominator


################################################################
def result_row(n: int, primes: list[int]) -> tuple[object, ...]:
    """Compute one row of the table for n."""
    factorial = math.factorial(n)
    d = math.prod(p for p in primes if p <= n and factorial_valuation(n, p) % 2)
    y_target = math.isqrt(factorial // d)
    if d * y_target * y_target != factorial:
        raise AssertionError("n! != D * Y^2")
    max_x = math.isqrt(factorial + 1)
    found, steps = fundamental_bounded(d, max_x)
    index: int | None = None
    if found is None:
        state = "fundamental_too_large"
    elif y_target % found[1]:
        state = "fundamental_y_not_divisor"
    else:
        x1, y1 = found
        x, y, k = x1, y1, 1
        while y < y_target:
            x, y = x * x1 + d * y * y1, x * y1 + y * x1
            k += 1
        if y == y_target:
            if x * x != factorial + 1:
                raise AssertionError("Pell power does not solve the equation")
            state, index = "solution", k
        else:
            state = "not_a_pell_power"
    # Cross-check against the integer square root.
    if (state == "solution") != (max_x * max_x == factorial + 1):
        raise AssertionError(f"disagrees with the square test at {n}")
    x_text = None if found is None else str(found[0])
    y_text = None if found is None else str(found[1])
    return (
        n,
        d.bit_length(),
        y_target.bit_length(),
        steps,
        x_text,
        y_text,
        state,
        index,
    )


# --- Running --- #


################################################################
def main(argv: list[str] | None = None) -> int:
    """Run the experiment for 4 <= n <= limit and write the dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.limit < 4:
        parser.error("--limit must be at least 4")
    primes = primes_up_to(arguments.limit)
    rows = [result_row(n, primes) for n in range(4, arguments.limit + 1)]
    command = shlex.join(sys.argv[1:] if argv is None else argv)
    write_dataset(
        arguments.output,
        COLUMNS,
        rows,
        {"script": "scripts/arithmetic/pell_fundamental.py", "arguments": command},
    )
    print(dict(Counter(str(row[6]) for row in rows)))
    print(
        "small fundamental solutions at n =",
        [row[0] for row in rows if row[6] != "fundamental_too_large"],
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
