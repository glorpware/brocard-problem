"""Exact finite checks for N4's joint shift/gcd law (standard library only).

No floating-point arithmetic is used. Formal integer weights replace log p
in the moment tests, so the finite identities are checked without evaluating
logarithms. Direct factor pairs and primitive quotient block allocations are
compared as exact rational ratios, including the odd-quotient parity case.
"""

# --- Imports --- #
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial, gcd, prod
from typing import Protocol

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def factor(value: int) -> dict[int, int]:
    """Trial-factor a positive integer."""
    out: dict[int, int] = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            value //= p
            out[p] = out.get(p, 0) + 1
        p += 1
    if value > 1:
        out[value] = 1
    return out


################################################################
def divisors(exponents: dict[int, int]) -> list[int]:
    """Enumerate all divisors once."""
    ds = [1]
    for p, e in exponents.items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds


################################################################
def local(a: int, special: bool) -> tuple[Q, Q, Q, Q]:
    """Closed E[A²], E[B], Var(B), Cov(A²,B); A=a-2J, B=local gcd exponent."""
    r = a // 2
    central = special and a % 2 == 0
    aa = Q(a * (a + 2), 3)
    if a % 2:
        absolute = Q(r + 1)
        mixed = -Q((r + 1) * r * (r + 2), 3)
    else:
        absolute = Q(2 * r * (r + 1), a + 1)
        mixed = -Q(2 * r**2 * (r + 1) ** 2, 3 * (a + 1))
    mean = (a - absolute) / 2
    second = (a * a - 2 * a * absolute + aa) / 4
    if central:
        mean += Q(1, a + 1)
        second += 1
        mixed -= aa / (a + 1)
    return aa, mean, second - mean**2, mixed


################################################################
def check_local(through: int) -> int:
    """Compare closed moments with direct finite sums, both parity modes."""
    for a in range(1, through + 1):
        for special in (False, True):
            data = [
                (a - 2 * j, min(j, a - j) + int(special and 2 * j == a))
                for j in range(a + 1)
            ]
            aa = Q(sum(x * x for x, _ in data), a + 1)
            mean = Q(sum(y for _, y in data), a + 1)
            var = Q(sum(y * y for _, y in data), a + 1) - mean**2
            cov = Q(sum(x * x * y for x, y in data), a + 1) - aa * mean
            assert sum(x for x, _ in data) == sum(x * y for x, y in data) == 0
            assert (aa, mean, var, cov) == local(a, special)
    return 2 * through


################################################################
def weight(value: int, primes: tuple[int, ...], power: int) -> int:
    """Replace each log p by p**power in the prime-log expression for value."""
    w = 0
    for p in primes:
        while value % p == 0:
            value //= p
            w += p**power
        if value == 1:
            break
    assert value == 1
    return w


################################################################
def quotient_ratios(f: int) -> set[tuple[int, Q]]:
    """Independently enumerate primitive quotients and their unordered block splits."""
    fs = factor(f)
    out: set[tuple[int, Q]] = set()
    for g in divisors({p: e // 2 for p, e in fs.items()}):
        assert f % (g * g) == 0
        quotient = f // (g * g)
        if quotient % 2 == 0:
            if quotient % 8:
                continue
            quotient //= 4
        blocks = [p**e for p, e in factor(quotient).items()]
        products = [1]
        for b in blocks:
            products += [d * b for d in products]
        for a in products:
            c = quotient // a
            if a < c:
                out.add((g, Q(c, a)))
    return out


# --- Types --- #


################################################################
class Digest(Protocol):
    """Hash-like sink for canonical records."""

    ################################################################
    def update(self, data: bytes) -> None:
        """Feed the next encoded row into the running digest."""
        ...


################################################################
def check_pairs(n: int, digest: Digest) -> tuple[int, int]:
    """Use actual gcds and exact ratios; compare weighted moments to local formulas."""
    f = factorial(n)
    h = f // 4
    es = factor(h)
    primes = tuple(es)
    # Two distinct formal prime weights exercise the mixed-moment identities.
    powers = (0, 1)
    wtotal = [weight(h, primes, power) for power in powers]
    raw: set[tuple[int, Q]] = set()
    sums = [[0, 0, 0, 0] for _ in powers]
    count = 0
    for u in divisors(es):
        v = h // u
        if u >= v:
            continue
        g = gcd(u + v, v - u)
        raw.add((g, Q(v, u)))
        count += 1
        for i, power in enumerate(powers):
            x = wtotal[i] - 2 * weight(u, primes, power)
            y = weight(g, primes, power)
            sums[i][0] += x * x
            sums[i][1] += y
            sums[i][2] += y * y
            sums[i][3] += x * x * y
    assert count == len(raw) == prod(e + 1 for e in es.values()) // 2
    assert raw == quotient_ratios(f)
    for i, power in enumerate(powers):
        xx, yy, y2, xxy = (Q(s, count) for s in sums[i])
        expected = [Q(0) for _ in range(4)]
        for p, a in es.items():
            aa, mean, var, cov = local(a, p == 2)
            w = p**power
            for j, v in enumerate((aa * w**2, mean * w, var * w**2, cov * w**3)):
                expected[j] += v
        assert [xx, yy, y2 - yy**2, xxy - xx * yy] == expected, (n, power)
    # Check the exact coefficient loss for the common-sign conditional coupling.
    for g in {g for g, _ in raw}:
        quotient = f // (g * g)
        k = quotient if quotient % 2 else quotient // 4
        ks = factor(k)
        assert all(0 <= e <= es[p] for p, e in ks.items())
        loss = prod(p ** (e - ks.get(p, 0)) for p, e in es.items())
        assert loss == h // k
        assert h % k == 0
        assert loss <= g * g
    # Canonical ASCII records, independent of hash/set iteration order.
    for g, ratio in sorted(raw):
        digest.update(
            f"{n},{g},{ratio.numerator},{ratio.denominator}\n".encode("ascii")
        )
    return count, len({g for g, _ in raw})


# --- Entry point --- #


################################################################
def main() -> None:
    """Reproduce the bounded certificate and its canonical SHA-256."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-through", type=int, default=2000)
    parser.add_argument("--pairs-through", type=int, default=24)
    args = parser.parse_args()
    if args.local_through < 1 or not 4 <= args.pairs_through <= 30:
        parser.error("require local-through >= 1 and 4 <= pairs-through <= 30")
    print("local moment comparisons:", check_local(args.local_through))
    digest = sha256()
    pairs = strata = 0
    for n in range(4, args.pairs_through + 1):
        c, s = check_pairs(n, digest)
        pairs += c
        strata += s
    print("range:", 4, args.pairs_through)
    print("exact pair/quotient ratios:", pairs)
    print("gcd strata with coefficient-loss check:", strata)
    print("global moment vectors:", 2 * (args.pairs_through - 3))
    print("SHA256:", digest.hexdigest())


if __name__ == "__main__":
    main()
