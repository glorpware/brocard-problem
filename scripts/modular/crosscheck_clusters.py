"""Audit Wilson certificates by local CRT and lattice-point parity.

Run python3 -I scripts/modular/crosscheck_clusters.py from the repository root.
Only the certificate data are shared with check_clusters.py.
"""

# --- Imports --- #
import math
from pathlib import Path
from runpy import run_path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cluster_data import CERTIFICATES
else:
    # Resolve the sibling file even in isolated Python, without changing sys.path.
    CERTIFICATES = run_path(str(Path(__file__).with_name("cluster_data.py")))[
        "CERTIFICATES"
    ]

# --- Configuration --- #
WHEEL = 840
OMISSIONS = {-1: (11, 13), 1: (11, 13, 17, 19)}
LIMITS = {-1: 356, 1: 350}
TARGET = 50
LAST_GAP = 8

# -- Independent checks against the reported rows -- #
EXPECTED_BITS = {-1: 205_890, 1: 198_337}
EXPECTED_BRANCHES = {-1: [55, 4, 0], 1: [28, 14, 6, 6, 0]}

# --- Types --- #
type Rules = dict[int, dict[int, int]]


# --- Jacobi symbols by lattice-point parity --- #


################################################################
def floor_sum(count: int, n: int, a: int, b: int) -> int:
    """Sum floor((a*i+b)/n) over i from zero through count minus one."""
    if count < 0 or n <= 0:
        raise ValueError("Expected a nonnegative count and positive divisor")
    total = 0
    while True:
        linear, a = divmod(a, n)
        constant, b = divmod(b, n)
        total += linear * count * (count - 1) // 2 + constant * count
        # Interchange the axes after counting all complete rows and columns.
        count, b = divmod(a * count + b, n)
        if count == 0:
            return total
        n, a = a, n


################################################################
def eisenstein(a: int, n: int) -> int:
    """Use Eisenstein's lattice count with an odd representative of the numerator."""
    if n <= 0 or n % 2 == 0 or a <= 0:
        raise ValueError("Invalid input to the lattice test")
    if math.gcd(a, n) != 1:
        return 0
    if a % 2 == 0:
        a += n
    count = floor_sum((n - 1) // 2, n, a, a)
    return 1 if count % 2 == 0 else -1


# --- Local verification --- #


################################################################
def local_factors(width: int) -> tuple[dict[int, int], dict[int, int], int]:
    """Recover the private moduli with pairwise gcds and a factorial recurrence."""
    factorial = 1
    shifted = {}
    for i in range(1, width + 1):
        factorial *= i
        if i % 2 == 1:
            shifted[i + 1] = factorial + 1
    base = 8 * factorial
    private = {}
    for gap, value in shifted.items():
        others = [f for k, f in shifted.items() if k != gap]
        part = value
        for other in [factorial, *others]:
            shared = math.gcd(part, other)
            while shared != 1:
                part //= shared
                shared = math.gcd(part, other)
        private[gap] = part
        base *= value // part
    return shifted, private, base


################################################################
def verify_local(
    sign: int, offsets: tuple[int, ...], b: int, table: tuple[int, ...]
) -> tuple[int, int, int]:
    """Check all pairs without reconstructing the global CRT representative."""
    if sign not in LIMITS:
        raise ValueError("Invalid certificate sign")
    if len(set(offsets)) != TARGET or len(offsets) != TARGET:
        raise ValueError("Wrong number of candidates")
    width = max(offsets) - min(offsets)
    if width != LIMITS[sign] + 2 or len(table) != width // 2:
        raise ValueError("Wrong width or missing representative")
    if list(offsets) != sorted(offsets) or any(h <= 0 or h % 2 == 0 for h in offsets):
        raise ValueError("Expected increasing positive odd candidates")
    shifted, private, base = local_factors(width)
    if any(math.gcd(b + h, base) != 1 for h in offsets):
        raise ValueError("Initial progression contains a nonunit")
    modulus = base
    checked = 0
    for gap, r in private.items():
        t = table[gap // 2 - 1]
        if math.gcd(modulus, r) != 1 or any(math.gcd(t + h, r) != 1 for h in offsets):
            raise ValueError(f"Incompatible progression at gap {gap}")
        modulus *= r
        w = (shifted[gap] - 1) * shifted[gap]
        step = 8 * w // r
        if base % step or math.gcd(step, r) != 1:
            raise ArithmeticError("Incompatible local period")
        # Work only in a period of the individual symbol.
        x = b % step
        x += step * ((t - x) * pow(step, -1, r) % r)
        for upper in offsets:
            if upper - gap not in offsets:
                continue
            if eisenstein(w, x + upper) != sign:
                raise ArithmeticError(f"Incorrect symbol at {upper}, gap {gap}")
            checked += 1
    if checked != math.comb(TARGET, 2):
        raise ArithmeticError("Missing comparisons")
    return width, checked, modulus.bit_length()


# --- Independent obstruction by finite-state optimization --- #


################################################################
def allowed_gaps() -> Rules:
    """Evaluate small rules at prime representatives using Euler's criterion."""
    results = {}
    for h in range(1, WHEEL):
        if math.gcd(h, WHEEL) > 1:
            continue
        p = h + WHEEL
        while any(p % u == 0 for u in range(2, math.isqrt(p) + 1)):
            p += WHEEL
        rules = {}
        for gap in range(2, LAST_GAP + 1, 2):
            factorial = math.factorial(gap - 1)
            w = factorial * (factorial + 1)
            symbol = pow(w, (p - 1) // 2, p)
            rules[gap] = -1 if symbol == p - 1 else symbol
        results[h] = rules
    return results


################################################################
def maximum_length(pool: list[int], rules: Rules, sign: int) -> int:
    """Scan left to right with the first location required."""
    states: dict[tuple[int, ...], int] = {(pool[0],): 1}
    for h in pool[1:]:
        after: dict[tuple[int, ...], int] = {}
        for recent, length in states.items():
            # Only selected locations within eight steps can forbid a future choice.
            kept = tuple(x for x in recent if h - x <= LAST_GAP)
            after[kept] = max(after.get(kept, 0), length)
            if all(rules[h % WHEEL][h - x] == sign for x in kept):
                joined = (*kept, h)
                after[joined] = max(after.get(joined, 0), length + 1)
        states = after
    return max(states.values())


################################################################
def omit_classes(
    pools: list[list[int]], p: int, rules: Rules, sign: int
) -> list[list[int]]:
    """Retain one pool per viable omission, including coincident pools."""
    survivors = []
    for pool in pools:
        for r in range(p):
            if pool[0] % p == r:
                continue
            smaller = [x for x in pool if x % p != r]
            if maximum_length(smaller, rules, sign) >= TARGET:
                survivors.append(smaller)
    return survivors


################################################################
def exhaustive(sign: int) -> list[int]:
    """Apply successive omitted residues and verify all endpoints die out."""
    rules = allowed_gaps()
    pools = []
    for start in rules:
        possible = range(start, start + LIMITS[sign] + 1)
        pool = [x for x in possible if x % WHEEL in rules]
        if maximum_length(pool, rules, sign) >= TARGET:
            pools.append(pool)
    counts = [len(pools)]
    for p in OMISSIONS[sign]:
        pools = omit_classes(pools, p, rules, sign)
        counts.append(len(pools))
    if pools:
        raise ArithmeticError("Some shorter tuples have not been excluded")
    return counts


# --- Entry point --- #


################################################################
def main() -> None:
    """Audit the local periods and exclude the smaller widths."""
    if len(CERTIFICATES) != 2 or {row[0] for row in CERTIFICATES} != {-1, 1}:
        raise ValueError("Missing certificate")
    for sign, offsets, base, residues in CERTIFICATES:
        width, pairs, bits = verify_local(sign, offsets, base, residues)
        survivors = exhaustive(sign)
        if bits != EXPECTED_BITS[sign] or survivors != EXPECTED_BRANCHES[sign]:
            raise ArithmeticError(f"Unexpected certificate counts for sign {sign}")
        print(sign, width, pairs, bits, survivors)


if __name__ == "__main__":
    main()
