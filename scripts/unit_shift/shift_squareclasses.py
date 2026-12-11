"""R1 finite checks: squareclass ranks and exact-cofactor sharing graphs."""

# --- Imports --- #
import json
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import factorial, gcd, isqrt

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def primes_up_to(n: int) -> list[int]:
    """Sieve the primes through n, inclusive."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


################################################################
def strip(x: int, p: int) -> tuple[int, int]:
    """Remove all powers of p and return the remaining factor and valuation."""
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return x, e


################################################################
def blocks(f: int, primes: list[int]) -> list[int]:
    """Extract the full prime-power block in f for each prime."""
    return [p ** strip(f, p)[1] for p in primes]


################################################################
def roots_a(f: int, ps: list[int]) -> list[int]:
    """Enumerate square roots of unity modulo f by iterative CRT."""
    # Iterative CRT on prime-power blocks, using roots of unity.
    roots, mod = [0], 1
    for p, b in zip(ps, blocks(f, ps), strict=True):
        local = [1, b - 1] if p != 2 else [1, b - 1, b // 2 + 1, b // 2 - 1]
        inv = pow(mod, -1, b)
        roots = [x + mod * ((y - x) * inv % b) for x in roots for y in local]
        mod *= b
    return sorted(roots)


################################################################
def roots_b(f: int, ps: list[int]) -> list[int]:
    """Recover the roots of unity from unitary divisors of f/4."""
    # Enumerate unitary divisors of f/4 and solve x(x+1)=0 independently.
    N = f // 4
    ds = [1]
    for b in blocks(N, ps):
        ds += [d * b for d in ds]
    rs = []
    for d in ds:
        c = N // d
        x = 0 if c == 1 else d * (-pow(d, -1, c) % c)
        rs += [2 * x + 1, 2 * x + 1 + f // 2]
    return sorted(rs)


################################################################
def sq(x: int) -> bool:
    """Test whether a nonnegative integer is a perfect square."""
    return isqrt(x) ** 2 == x


################################################################
def sf(x: int, ps: list[int]) -> int:
    """Extract the squarefree part using the supplied trial primes."""
    d = 1
    for p in ps:
        if p > x:
            break
        x, e = strip(x, p)
        if e % 2:
            d *= p
    return d * x


################################################################
def rank_a(rough: list[int], offsets: list[int], n: int) -> tuple[int, int]:
    """Return squareclass rank and shared-prime count by binary elimination."""
    # Factor only shared primes, identified by pairwise gcd. Private
    # prime parities collapse to singleton columns for nonsquare remainders.
    shared = set()
    for i, j in combinations(range(len(rough)), 2):
        g = gcd(rough[i], rough[j])
        if g > 1:
            assert n < g < n * n
            assert (offsets[i] * offsets[j] - 1) % g == 0
            shared.add(g)
    residual = rough.copy()
    columns = []
    for p in sorted(shared):
        mask, support = 0, 0
        for i, x in enumerate(residual):
            residual[i], e = strip(x, p)
            if e:
                support += 1
            if e % 2:
                mask |= 1 << i
        assert support == 2
        columns.append(mask)
    assert all(gcd(x, y) == 1 for x, y in combinations(residual, 2))
    columns += [1 << i for i, x in enumerate(residual) if not sq(x)]
    basis: dict[int, int] = {}
    for x in columns:
        while x:
            h = x.bit_length() - 1
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
    return len(basis), len(shared)


################################################################
def rank_b(values: list[int]) -> int:
    """Recover squareclass rank from the number of square subset products."""
    # Count square products of all subsets of the original values. No gcd,
    # shared-prime detection, or linear algebra is used in this method.
    products = [1]
    for h in values:
        products += [x * h for x in products]
    k = sum(sq(x) for x in products)
    assert k > 0
    assert k & (k - 1) == 0
    return len(values) - (k.bit_length() - 1)


################################################################
def candidate_scan(primes: list[int]) -> tuple[list[dict[str, object]], str]:
    """Compare root and rank computations for every tested lift through n=30."""
    out: list[dict[str, object]] = []
    digest = sha256()
    for n in range(12, 31):
        f = factorial(n)
        ps = [p for p in primes if p <= n]
        L = next(p for p in primes if 3 * p > n) - 2
        offsets = list(range(2, L + 1))
        roots = roots_a(f, ps)
        assert roots == roots_b(f, ps)
        assert len(roots) == 2 ** (len(ps) + 1)
        assert all(0 < x < f and (x * x - 1) % f == 0 for x in roots)
        groups = len({sf(a, ps) for a in offsets})
        rank_hist: Counter[int] = Counter()
        square_hist: Counter[int] = Counter()
        count = probes = shared_total = pair_checks = square_pairs = 0
        for m in roots[1:] + [x + f for x in roots]:
            assert m >= 2
            assert (m * m - 1) % f == 0
            values = [a * a + 2 * a * m + 1 for a in offsets]
            rough = []
            for a, h in zip(offsets, values, strict=True):
                G = 1
                for p in ps:
                    s = 1 if m % (4 if p == 2 else p) == 1 else -1
                    G *= p ** strip(a + s, p)[1]
                R = h
                for p in ps:
                    R, e = strip(R, p)
                    assert e % 2 == 0
                assert h == G * G * R
                assert (a * a - 1) % G == 0
                assert R > 1
                assert G == gcd(m + a, a * a - 1) == gcd(m + a, f)
                assert G * G == gcd(h, f) == gcd(h, m * m - 1)
                rough.append(R)
                if sq(h):
                    z = isqrt(h)
                    x, y = (m + a - z) // 2, (m + a + z) // 2
                    assert 2 * x == m + a - z
                    assert 2 * y == m + a + z
                    assert 4 * x * y == m * m - 1
                    g = gcd(x, y)
                    assert g == G
                    square_pairs += 1
            for i, j in combinations(range(len(values)), 2):
                g = gcd(rough[i], rough[j])
                a, b = offsets[i], offsets[j]
                if g > 1:
                    assert (4 * (m * m - 1) - (a - b) ** 2) % g == 0
                    assert not (sq(values[i]) and sq(values[j]))
                pair_checks += 1
            rank, shared = rank_a(rough, offsets, n)
            assert rank == rank_b(values)
            k = sum(sq(x) for x in values)
            assert k <= groups
            assert rank >= (len(values) - k + 1) // 2
            assert rank >= (len(values) - groups + 1) // 2
            rank_hist[rank] += 1
            square_hist[k] += 1
            count += 1
            probes += len(values)
            shared_total += shared
            digest.update(
                json.dumps([n, m, rank, k, shared], separators=(",", ":")).encode()
                + b"\n"
            )
        out.append(
            {
                "n": n,
                "L": L,
                "roots": len(roots),
                "candidates": count,
                "probes": probes,
                "pair_checks": pair_checks,
                "shared_primes": shared_total,
                "square_factor_pairs": square_pairs,
                "rank_hist": dict(sorted(rank_hist.items())),
                "square_hist": dict(sorted(square_hist.items())),
            }
        )
    return out, digest.hexdigest()


################################################################
def graph_scan(
    primes: list[int], limit: int = 600
) -> tuple[list[dict[str, object]], int]:
    """Verify the cofactor sharing graph at every index through the limit."""
    # A: largest-prime-factor sieve of offset products; B: direct gcd
    # with the factorial difference and repeated stripping by gcd with n!.
    max_L = next(p for p in primes if 3 * p > limit) - 2
    lpf = [0] * (max_L * max_L + 1)
    for p in primes:
        if p >= len(lpf):
            break
        for j in range(p, len(lpf), p):
            lpf[j] = p
    out: list[dict[str, object]] = []
    f = factorial(11)
    checks = 0
    for n in range(12, limit + 1):
        f *= n
        L = next(p for p in primes if 3 * p > n) - 2
        f4 = 4 * f
        A = []
        B = []
        for a in range(2, L + 1):
            for b in range(a + 1, L + 1):
                u = a * b - 1
                d = (b - a) ** 2
                p = lpf[u]
                if p > n and f4 % p == d % p:
                    A.append((a, b, p))
                g = gcd(u, f4 - d)
                while True:
                    h = gcd(g, f)
                    if h == 1:
                        break
                    g //= h
                if g > 1:
                    B.append((a, b, g))
                checks += 1
        assert A == B
        group = len({sf(a, primes) for a in range(2, L + 1)})
        nu = L - 1 - group
        # |E| bounds the matching number. This does not compute an
        # exact maximum matching.
        lower = max((nu + 1) // 2, nu - len(A))
        out.append(
            {
                "n": n,
                "L": L,
                "nu": nu,
                "edges": A,
                "rank_lower": lower,
                "distinct_rough_prime_lower": max(L // 2, L - 1 - len(A)),
            }
        )
    return out, checks


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the candidate and sharing-graph certificates as JSON."""
    primes = primes_up_to(50000)
    candidates, digest = candidate_scan(primes)
    graph, checks = graph_scan(primes)
    result = {
        "candidate_domain": (
            "n=12..30; every root m in [2,n!-1] and every lift r+n! "
            "of roots r in [1,n!-1]"
        ),
        "candidate_rows": candidates,
        "candidate_sha256": digest,
        "graph_domain": "n=12..600; exact cofactor 1; all 2<=a<b<=q_n-2",
        "graph_pair_checks": checks,
        "graph_rows": graph,
    }
    print(json.dumps(result, separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()
