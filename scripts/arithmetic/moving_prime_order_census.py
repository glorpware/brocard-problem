"""Exact order-cap census: 100 <= n <= N, odd prime p <= n/3."""

# --- Imports --- #
import argparse
import json
from math import isqrt
from typing import Literal

# --- Helpers --- #


################################################################
def prime_list(n: int, sieve: bool) -> list[int]:
    """List primes through n by the requested independent method."""
    if not sieve:
        return [
            q for q in range(2, n + 1) if all(q % d for d in range(2, isqrt(q) + 1))
        ]
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes(len(range(p * p, n + 1, p)))
    return [p for p in range(2, n + 1) if flags[p]]


################################################################
def factors(m: int) -> list[int]:
    """List the distinct prime divisors of m."""
    out = []
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        if d * d > m:
            break
    return out + ([m] if m > 1 else [])


################################################################
def reduce_order(q: int, bound: int, modulus: int, divisors: list[int]) -> int:
    """Strip redundant prime factors from a verified order multiple."""
    if pow(q, bound, modulus) != 1:
        raise ValueError("not an order multiple")
    for ell in divisors:
        while bound % ell == 0 and pow(q, bound // ell, modulus) == 1:
            bound //= ell
    if pow(q, bound, modulus) != 1 or any(
        bound % ell == 0 and pow(q, bound // ell, modulus) == 1 for ell in divisors
    ):
        raise ValueError("order check failed")
    return bound


################################################################
def depth(n: int, p: int) -> int:
    """Sum floor quotients to obtain the valuation of n!."""
    s = 0
    while n:
        n //= p
        s += n
    return s


################################################################
def digit_depth(h: int, p: int) -> int:
    """Recover the valuation of (hp)! from the base-p digits of h."""
    m, s = h, 0
    while m:
        m, d = divmod(m, p)
        s += d
    return h + (h - s) // (p - 1)


################################################################
# Both order methods share the prime-pair loop and its exact interval limits.
def run(N: int, method: Literal["lte", "direct"]) -> dict[str, object]:
    """Enumerate admissible intervals using lifting or direct order reduction."""
    if N < 100:
        raise ValueError("N must be at least 100")
    ps = prime_list(N, method == "direct")
    pairs = passes = 0
    rows = []
    for p in ps:
        if p == 2:
            continue
        if p * 3 > N:
            break
        power, a = 1, 0
        while power * p <= N - 1:
            power *= p
            a += 1
        ds = factors(p - 1)
        for q in ps:
            if q == p:
                continue
            pairs += 1
            start = max(100, 3 * p, q)
            h0 = start // p
            if method == "lte":
                w, modulus = 1, p * p
                while pow(q, p - 1, modulus) == 1:
                    w += 1
                    modulus *= p
                if depth(start, p) > w + a:
                    continue
                passes += 1
                d = reduce_order(q, p - 1, p, ds)
                for h in range(h0, N // p + 1):
                    e = depth(h * p, p)
                    if e > w + a:
                        break
                    D = d * p ** max(0, e - w)
                    left = max(start, h * p, D + 1)
                    right = min(N, (h + 1) * p - 1)
                    if left <= right:
                        rows.append([p, q, e, D, left, right])
            else:
                # w=1 cannot give an order <= n-1 at n>=100, n>=3p.
                if pow(q, p - 1, p * p) != 1:
                    continue
                B = (p - 1) * power
                for h in range(h0, N // p + 1):
                    e = digit_depth(h, p)
                    # Grow precision by one digit so a failure at a small
                    # modulus never causes a huge modular exponentiation.
                    t = min(e, a + 3)
                    mod = p**t
                    while pow(q, B, mod) == 1 and t < e:
                        mod *= p
                        t += 1
                    if t != e or pow(q, B, mod) != 1:
                        break
                    if h == h0:
                        passes += 1
                    D = reduce_order(q, B, mod, ds + ([p] if a else []))
                    left = max(start, h * p, D + 1)
                    right = min(N, (h + 1) * p - 1)
                    if left <= right:
                        rows.append([p, q, e, D, left, right])
    return {
        "method": method,
        "N": N,
        "pairs": pairs,
        "budget_passes": passes,
        "intervals": sorted(rows),
    }


# --- Entry point --- #
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--N", type=int, default=100000)
    ap.add_argument("--method", choices=["lte", "direct"], required=True)
    args = ap.parse_args()
    print(json.dumps(run(args.N, args.method), indent=2, sort_keys=True))
