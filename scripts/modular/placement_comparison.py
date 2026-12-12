"""Cross the prescribed character with fourth powers on all support primes."""

# --- Imports --- #
import sys
from dataclasses import dataclass
from hashlib import sha256
from itertools import product
from math import factorial, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from conic_affine import alternative
from conic_points import check
from order_ranks import Primes, floor_exponent, row_solutions, sieve, trial_primes
from quartic_placements import FIRST, LAST, Result, collect


# --- Types --- #
################################################################
@dataclass(frozen=True)
class Comparison:
    """The free primes, maximum and actual solutions in one retained pattern."""

    free: Primes
    maximum: int
    selected: tuple[int, ...]
    full: tuple[int, ...]
    # At B>1 also verify the order and all failing selected rows on every word.
    details: tuple[tuple[int, bool, Primes], ...]


# --- Method A, evaluations on an affine basis --- #
################################################################
def signs(exponents: dict[int, int], fixed: set[int], p: int, free: Primes) -> int:
    """Evaluate the constant bit and the single flips of the row at p."""

    def value(extra: int) -> int:
        own = p in fixed or p == extra
        modulus = 16 if p == 2 else p
        r = -1 if own else 1
        for q, e in exponents.items():
            if (q in fixed or q == extra) != own:
                r = r * pow(q, e, modulus) % modulus
        if p == 2:
            check(r % 8 == 1, "invalid dyadic square")
            return int(r % 16 != 1)
        bit = pow(r, (p - 1) // 4, p)
        check(bit in (1, p - 1), "invalid odd square")
        return int(bit != 1)

    base = value(0)
    return base + sum((base ^ value(q)) << j for j, q in enumerate(free, 1))


################################################################
def upper(word: int, free: Primes, blocks: dict[int, int]) -> int:
    """Decode a vector with the constant coefficient in the lowest bit."""
    return prod(blocks[p] for j, p in enumerate(free, 1) if word >> j & 1)


################################################################
def affine(item: Result, b: int, side: int, mark: int) -> Comparison:
    """Build the fourth-power rows and project to free-prime products."""
    check(item.n >= FIRST, "invalid index")
    primes = sieve(item.n)
    rows = alternative(item.core, primes, 0)
    free = rows.higher
    forced = {p for p in primes[1:] if pow(b, p // 2, p) != 1}
    check(mark > 0 and prod(rows.boundary) % mark == 0, "invalid boundary mark")
    fixed = forced | {p for p in rows.boundary if mark % p == 0}
    if side:
        fixed.add(2)
    check(fixed.isdisjoint(free), "invalid fixed prime")
    exponents = {p: floor_exponent(item.n, p) - 2 * int(p == 2) for p in primes}
    blocks = {p: p**e for p, e in exponents.items()}
    constant = prod(blocks[p] for p in fixed)
    maximum = constant * prod(blocks[p] for p in free)
    mask = (2 << len(free)) - 1
    selected = {}
    more = [signs(exponents, fixed, 2, free)]
    for p in primes:
        if p % 4 != 1:
            continue
        row = signs(exponents, fixed, p, free)
        if item.core % p == 0:
            selected[p] = row
        else:
            more.append(row)

    def survivors(equations: list[int]) -> tuple[int, ...]:
        return tuple(
            sorted(
                constant * upper(w, free, blocks)
                for w in row_solutions(mask, equations)
                if w & 1
            )
        )

    simple = list(selected.values())
    details = []
    if b != 1:
        target = factorial(item.n) // 4
        for w in range(1, mask + 1, 2):
            u = constant * upper(w, free, blocks)
            bad = tuple(p for p, r in selected.items() if (w & r).bit_count() % 2)
            details.append((u, u * u > target, bad))
    return Comparison(
        free,
        maximum,
        survivors(simple),
        survivors(simple + more),
        tuple(sorted(details)),
    )


# --- Method B, direct products and fourth roots --- #
################################################################
def direct(item: Result, b: int, side: int, mark: int) -> Comparison:
    """Recover free bits by square tables and enumerate products without ranks."""
    n = item.n
    # Fix: factoring a zero target for n=2 or 3 would never terminate.
    check(n >= FIRST, "invalid index")
    primes = trial_primes(n)
    target = factorial(n) // 4
    remaining = target
    blocks = {}
    free = []
    high = 1
    fourth = {}
    selected = []
    for p in primes:
        power = 1
        e = 0
        while remaining % p == 0:
            power *= p
            remaining //= p
            e += 1
        blocks[p] = power
        if p == 2:
            if side:
                high *= power
            continue
        fourth[p] = {r**4 % p for r in range(1, p)}
        if e % 2 and p % 4 == 1:
            selected.append(p)
        square = {r * r % p for r in range(1, p)}
        lo = b % p in square
        hi = (-(item.core // b)) % p in square
        check(lo or hi, "no local square")
        if lo and hi and 2 in square:
            free.append(p)
        elif hi and (not lo or mark % p == 0):
            high *= power

    check(remaining == 1, "missing block")
    maximum = 0
    passed = []
    full = []
    details = []
    for flips in product((False, True), repeat=len(free)):
        u = high
        for p, flip in zip(free, flips, strict=True):
            if flip:
                u *= blocks[p]
        maximum = max(maximum, u)
        d = u - target // u
        if b != 1:
            bad = tuple(p for p in selected if d % p not in fourth[p])
            details.append((u, d > 0, bad))
        if all(d % p in fourth[p] for p in selected):
            passed.append(u)
            if d % 16 == 1 and all(d % p in table for p, table in fourth.items()):
                full.append(u)
    return Comparison(
        tuple(free),
        maximum,
        tuple(sorted(passed)),
        tuple(sorted(full)),
        tuple(sorted(details)),
    )


# --- Aggregation --- #
################################################################
def run(records: list[Result]) -> None:
    """Compare the full sets and report the row obstructions in increasing order."""
    digest = sha256()
    base = nonbase = passed = full = ordered = 0
    print("n B free-upper ordered failed")
    for item in records:
        check(item.classes <= 2, "unexpected dimension")
        for b, _, after in item.words:
            for side, mark in sorted(after):
                result = affine(item, b, side, mark)
                check(
                    result == direct(item, b, side, mark),
                    f"different allocations at n={item.n}, B={b}",
                )
                data = (
                    item.n,
                    b,
                    side,
                    mark,
                    result.free,
                    result.maximum,
                    result.selected,
                    result.full,
                    result.details,
                )
                digest.update((repr(data) + "\n").encode("ascii"))
                if b == 1:
                    base += 1 << len(result.free)
                    check(4 * result.maximum**2 < factorial(item.n), "ordered square")
                    passed += len(result.selected)
                    full += len(result.full)
                else:
                    check(not result.selected, "nontrivial survivor")
                    for u, good, failed in result.details:
                        nonbase += 1
                        ordered += int(good)
                        mark_free = prod(p for p in result.free if u % p == 0)
                        print(item.n, b, mark_free, int(good), *failed)
    print("square total, selected, full", base, passed, full)
    print("nonsquare total, ordered", nonbase, ordered)
    print("SHA-256", digest.hexdigest())


if __name__ == "__main__":
    run(collect(LAST))
