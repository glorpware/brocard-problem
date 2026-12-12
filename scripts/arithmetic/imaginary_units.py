"""Test local powers of the least unit for the seven cubic class survivors."""

# --- Imports --- #
import sys
from math import factorial, gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from imaginary_quotient import LAST, collect, ensure, valuations
from pell_external_conductors import fundamental

# --- Types --- #
type Pair = tuple[int, int]

# --- Configuration --- #
SURVIVORS = (17, 18, 26, 33, 43, 48, 49)


# --- Independent least unit --- #


################################################################
def enclosed(d: int) -> Pair:
    """Recover the initial convergents from common quotients of rational endpoints."""
    ensure(d > 1 and isqrt(d) ** 2 < d and d % 4 in {2, 3}, "integer order required")
    digits = 32
    while True:
        den = 1 << digits
        lo = isqrt(d * den**2)
        a, b, c, e = lo, den, lo + 1, den
        product = (1, 0, 0, 1)
        while b and e and a // b == c // e:
            q = a // b
            a, b = b, a % b
            c, e = e, c % e
            u, v, w, r = product
            product = (u * q + v, u, w * q + r, w)
            x, _, y, _ = product
            if (x + y) * (x - y) == 1 + (d - 1) * y * y:
                return x, y
        digits *= 2


# --- Method A. Lifting a residue cube --- #


################################################################
def repeated(d: int, x: int, y: int, a: int, modulus: int) -> Pair:
    """Raise to 3**a by iterating the cubic identity."""
    for _ in range(a):
        u, v = x * x, d * y * y
        x, y = x * (u + 3 * v) % modulus, y * (3 * u + v) % modulus
    return x, y


################################################################
def possible(d: int, unit: Pair, p: int, a: int) -> bool:
    """Try every residue in the quadratic algebra, relying on local extraction."""
    modulus = 3 ** (a + 1) if p == 3 else p
    goal = unit[0] % modulus, unit[1] % modulus
    return any(
        repeated(d, x, y, a, modulus) == goal for x in range(p) for y in range(p)
    )


# --- Method B. Quotient group powers --- #


################################################################
def product_power(d: int, x: int, y: int, e: int, modulus: int) -> Pair:
    """Multiply by the original pair e times, using the defining quadratic relation."""
    u, v = 1, 0
    x %= modulus
    y %= modulus
    for _ in range(e):
        u, v = (u * x + d * v * y) % modulus, (u * y + v * x) % modulus
    return u, v


################################################################
def local(d: int, unit: Pair, p: int, a: int) -> bool:
    """Use a full residue-ring search at three and group orders elsewhere."""
    if p == 3:
        mod = 3 ** (a + 1)
        goal = unit[0] % mod, unit[1] % mod
        return any(
            product_power(d, x, y, 3**a, mod) == goal
            for y in range(mod - 1, -1, -1)
            for x in range(mod - 1, -1, -1)
            if (x * x - d * y * y) % 3
        )
    if p == 2 or d % p == 0:
        return True
    order = p - 1 if pow(d, (p - 1) // 2, p) == 1 else p + 1
    test = order // gcd(order, 3**a)
    return product_power(d, *unit, test, p) == (1, 0)


# --- Cross-check --- #


################################################################
def compare(n: int, d: int) -> tuple[tuple[int, ...], ...]:
    """Record all rejecting primes through the first failing triadic level."""
    factors = valuations(n)
    ensure(prod(p for p, e in factors.items() if e % 2) == d, "wrong d")
    base = fundamental(d)
    other = enclosed(d)
    ensure(base == other and base[0] ** 2 - d * base[1] ** 2 == 1, "unit disagreement")
    u = factorial(n)
    primes = []
    e3 = 0
    for candidate in range(2, n + 1):
        if u % candidate == 0:
            primes.append(candidate)
            while u % candidate == 0:
                u //= candidate
                e3 += int(candidate == 3)
    ensure(e3 == factors[3] and primes == list(factors), "prime inputs disagree")
    levels = []
    for a in range(1, min(3, e3 // 2 - 1) + 1):
        first = tuple(p for p in factors if not possible(d, base, p, a))
        second = tuple(p for p in primes if not local(d, other, p, a))
        ensure(first == second, "local powers disagree")
        levels.append(first)
        if first:
            break
    return tuple(levels)


################################################################
def main() -> None:
    """Compare local powers on the independently reconstructed survivors."""
    rows = collect(LAST, recount=False)
    survivors = [r for r in rows if (r.steps[-1][1] if r.steps else r.initial) > 1]
    ensure(tuple(r.n for r in survivors) == SURVIVORS, "survivor list")
    print("n D 3-adic residues at first failure, rejected by level")
    for row in survivors:
        ensure(not row.cubic_root, "cubic root")
        levels = compare(row.n, row.d)
        ensure(bool(levels) and bool(levels[-1]), "survived through the last test")
        m = 3 ** (len(levels) + 1)
        x, y = enclosed(row.d)
        print(row.n, row.d, (x % m, y % m), levels)


if __name__ == "__main__":
    main()
