"""Exact finite checks for the J8 smooth-part construction (no abc tests).

Python 3.12+; no dependencies. Run from any directory. Prints JSON evidence.
"""

# --- Imports --- #
import hashlib
import json
import math
from fractions import Fraction
from functools import cache
from typing import NamedTuple

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
type Values = tuple[tuple[int, int], ...]


################################################################
class Construction(NamedTuple):
    """Exact parameters of one two-sided construction."""

    factorial: int
    h: int
    quotient: int
    primorial: int
    scale: int
    Q: int
    P: int
    J: int
    lift: int
    residue: int
    modulus: int
    lower: int
    upper: int
    gcd: int


# --- Helpers --- #


################################################################
def digit_state(n: int, p: int, k: int) -> tuple[int, int]:
    """Compute the valuation and unsigned digit-product state."""
    e, w, z = 0, 0, 1
    while n:
        n, d = divmod(n, p)
        e = (e + d * w) % (2 * k)
        z = z * math.factorial(d) % p
        w = (p * w + 1) % (2 * k)
    return e, z


################################################################
def quotient_state(n: int, p: int, k: int) -> tuple[int, int]:
    """Compute the valuation and unit via successive Wilson blocks."""
    e, u = 0, 1
    while n:
        n, d = divmod(n, p)
        e += n
        u = u * (-1 if n % 2 else 1) * math.prod(range(1, d + 1)) % p
    return e % (2 * k), u


################################################################
def unit_state(n: int, p: int, k: int) -> tuple[int, int]:
    """Convert the unsigned digit product to the factorial unit."""
    e, z = digit_state(n, p, k)
    return e, (-1 if e % 2 else 1) * z % p


################################################################
def completion(
    prefix: int, p: int, k: int, target_e: int, target_z: int
) -> tuple[int, int]:
    """Complete low digits to a prescribed valuation/product state."""
    mod, period, w = 2 * k, 1, 1
    while w:
        w = (p * w + 1) % mod
        period += 1
    length = period * (p + mod)
    n = prefix * p**length
    _, z = digit_state(n, p, k)
    a = target_z * pow(z, -1, p) % p
    n += a + sum((a - 1) * p**j for j in range(1, p - 1))
    e, z = digit_state(n, p, k)
    assert z == target_z
    r = (target_e - e) % mod
    positions = [j for j in range(p - 1, length) if j % period == 1 % period]
    assert len(positions) >= mod - 1
    n += sum(p**j for j in positions[:r])
    assert prefix * p**length <= n < (prefix + 1) * p**length
    return n, length


################################################################
@cache
def data(n: int, ref: bool) -> tuple[int, Values]:
    """Compute factorial and valuations by trial factors or sieve/Legendre."""
    if ref:
        f = 1
        values: dict[int, int] = {}
        for i in range(2, n + 1):
            f *= i
            j, p = i, 2
            while p * p <= j:
                while j % p == 0:
                    values[p] = values.get(p, 0) + 1
                    j //= p
                p += 1
            if j > 1:
                values[j] = values.get(j, 0) + 1
        return f, tuple(sorted(values.items()))
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes((n - p * p) // p + 1)
    pairs = []
    for p in range(2, n + 1):
        if sieve[p]:
            e, j = 0, n
            while j:
                j //= p
                e += j
            pairs.append((p, e))
    return math.factorial(n), tuple(pairs)


################################################################
def root(x: int, k: int, ref: bool) -> int:
    """Compute the floor of a positive integer root by two methods."""
    if k == 1:
        return x
    if ref:
        lo, hi = 0, 1 << ((x.bit_length() + k - 1) // k)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if mid**k <= x:
                lo = mid
            else:
                hi = mid
        return lo
    r = 1 << ((x.bit_length() + k - 1) // k)
    while True:
        s = ((k - 1) * r + x // r ** (k - 1)) // k
        if s >= r:
            return r
        r = s


################################################################
def prime_power(T: int, p: int, fraction: Fraction, ref: bool) -> int:
    """Return p times the largest p-power at most T**fraction."""
    bound = root(T**fraction.numerator, fraction.denominator, ref)
    value = 1
    while value * p <= bound:
        value *= p
    return p * value


################################################################
def lift(Y: int, k: int, p: int, P: int, ref: bool) -> int:
    """Lift the smallest root modulo p to a root of Y+P modulo p*P."""
    x = next(a for a in range(1, p) if pow(a, k, p) == Y % p)
    modulus, target = p, p * P
    while modulus < target:
        if ref:
            x = next(
                x + j * modulus
                for j in range(p)
                if pow(x + j * modulus, k, p * modulus) == (Y + P) % (p * modulus)
            )
            modulus *= p
        else:
            modulus = min(modulus * modulus, target)
            correction = (pow(x, k, modulus) - (Y + P)) * pow(
                k * pow(x, k - 1, modulus), -1, modulus
            )
            x = (x - correction) % modulus
    return x


################################################################
def crt(pairs: list[tuple[int, int]], ref: bool) -> tuple[int, int]:
    """Compute the canonical residue by a direct or incremental CRT."""
    if ref:
        S = math.prod(mod for _, mod in pairs)
        r = sum(a * (S // mod) * pow(S // mod, -1, mod) for a, mod in pairs)
        return r % S, S
    r, S = 0, 1
    for a, mod in pairs:
        r += S * ((a - r) * pow(S, -1, mod) % mod)
        S *= mod
    return r, S


################################################################
def construct(
    n: int,
    k: int,
    p: int,
    gamma: Fraction,
    u: Fraction,
    v: Fraction,
    w: Fraction,
    ref: bool,
) -> tuple[Construction | None, str]:
    """Construct both signs or record the exact reason for finite ineligibility."""
    q = 2
    F, values = data(n, ref)
    ev = dict(values)
    e = ev[p]
    if e % k or not any(pow(a, k, p) == (F // p**e) % p for a in range(1, p)):
        return None, "local"
    h = math.prod(
        r ** (s // k if r in (p, q) else math.floor(gamma * s / k)) for r, s in values
    )
    Y = F // h**k
    t0 = root(Y, k, ref)
    R = math.prod(r for r, _ in values)
    T = t0 // (4 * p * q * n * R)
    if T < 1:
        return None, "scale"
    Q = prime_power(T, q, u, ref)
    P = prime_power(T, p, v, ref)
    J = root(T**w.numerator, w.denominator, ref)
    a = lift(Y, k, p, P, ref)
    pairs = [(Q, q * Q), (a, p * P), *((1, r) for r, _ in values if r not in (p, q))]
    r, S = crt(pairs, ref)
    lo = r + S * ((t0 - S * J - r) // S)
    hi = r + S * (-((r - t0 - S * J - 1) // S))
    g = h**k * q ** (ev[q] % k)
    return Construction(F, h, Y, R, T, Q, P, J, a, r, S, lo, hi, g), "ok"


################################################################
def smooth_part(z: int, values: Values) -> int:
    """Extract the full part supported on the listed primes."""
    part = 1
    for p, _ in values:
        while z % p == 0:
            part *= p
            z //= p
    return part


# --- Verification --- #


################################################################
def certify(row: Construction, n: int, k: int, p: int) -> None:
    """Check exact arithmetic conclusions and two-sided gap bounds."""
    F, h, Y, R, _, Q, P, J, a, r, S, lo, hi, g = row
    assert h**k * Y == F
    assert S == R * Q * P
    assert S * J * 4 * n <= root(Y, k, False)
    assert pow(a, k, p * P) == (Y + P) % (p * P)
    _, values = data(n, False)
    t0 = root(Y, k, False)
    assert t0**k < Y < (t0 + 1) ** k
    for t, sign in ((lo, -1), (hi, 1)):
        m = h * t
        D = sign * (m**k - F)
        assert t > 0
        assert t % S == r
        assert D > 0
        if sign == 1:
            assert t0 + S * J + 1 <= t <= t0 + S * (J + 1)
        else:
            assert t0 - S * (J + 1) + 1 <= t <= t0 - S * J
        assert math.gcd(F, m**k) == g == math.gcd(F, D)
        assert smooth_part(m, values) == h * Q
        assert smooth_part(D, values) == g * P
        assert D**k * 2 ** (k * (k - 1)) >= (k * h * S * J) ** k * F ** (k - 1)
        assert D**k * 2 ** (k * (k - 1)) <= (
            2 * k * 3 ** (k - 1) * h * S * J
        ) ** k * F ** (k - 1)


# --- Entry point --- #


################################################################
def main() -> None:
    """Run finite checks with two arithmetic paths and print their shared digest."""
    states = 0
    completions = 0
    configs = ((3, 2), (5, 3), (3, 4), (3, 5), (5, 6), (3, 8), (7, 9))
    for p, k in configs:
        e, u0 = 0, 1
        for n in range(20001):
            if n:
                j = n
                while j % p == 0:
                    j //= p
                    e += 1
                u0 = u0 * j % p
            assert unit_state(n, p, k) == quotient_state(n, p, k) == (e % (2 * k), u0)
            states += 1
        for prefix in (0, 1, 2, 7, 42, 999, 10**30 + 123):
            for a in range(2 * k):
                for z in range(1, p):
                    n, _ = completion(prefix, p, k, a, z)
                    assert digit_state(n, p, k) == (a, z)
                    assert quotient_state(n, p, k) == (a, (-1 if a % 2 else 1) * z % p)
                    completions += 1
    allocations = [
        (Fraction(a), Fraction(b), Fraction(c))
        for a, b, c in (
            (0, 0, 0),
            (1, 0, 0),
            (0, 1, 0),
            (0, 0, 1),
            ("1/2", "1/2", 0),
            ("1/4", "1/4", "1/2"),
            ("1/3", "1/3", 0),
        )
    ]
    gammas = list(map(Fraction, ("0", "1/4", "1/2", "3/4")))
    counts = {"ok": 0, "scale": 0, "local": 0}
    digest = hashlib.sha256()
    index_set = [*range(40, 241, 4), 300, 400, 500, 750, 1000, 1500]
    powers = ((2, 3), (3, 5), (4, 3), (5, 3))
    for n in index_set:
        for k, p in powers:
            for gamma in gammas:
                for u, v, w in allocations:
                    primary, status = construct(n, k, p, gamma, u, v, w, False)
                    reference, other = construct(n, k, p, gamma, u, v, w, True)
                    assert status == other
                    assert primary == reference
                    counts[status] += 1
                    if primary is not None:
                        certify(primary, n, k, p)
                        line = "|".join(format(z, "x") for z in (n, k, p, *primary))
                        digest.update((line + "\n").encode())
    result = {
        "local_configurations": configs,
        "local_state_checks": states,
        "suffix_completions": completions,
        "indices": index_set,
        "degree_prime_pairs": powers,
        "gammas": [str(x) for x in gammas],
        "allocations": [[str(x) for x in t] for t in allocations],
        "construction_statuses": counts,
        "signed_gaps": 2 * counts["ok"],
        "exact_success_stream_sha256": digest.hexdigest(),
        "scope": (
            "Finite exact identities and comparisons only; "
            "scale/local skips are not failures. "
            "No abc or limiting claims tested."
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
