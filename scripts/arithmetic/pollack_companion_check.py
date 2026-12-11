"""Finite test of the squarefree-companion negative-norm construction."""

# --- Imports --- #
import json
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from math import isqrt, prod

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def factors(n: int) -> dict[int, int]:
    """Return the prime exponents of a positive integer by trial division."""
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        out[n] = 1
    return out


# --- Computation --- #


################################################################
def scan(limit: int) -> dict[str, object]:
    """Verify companion witnesses and count them by valuation category."""
    hist: Counter[str] = Counter()
    h = sha256()
    max_valuation = 0
    for p in range(5, limit + 1, 2):
        if p % 8 not in (5, 7) or factors(p) != {p: 1}:
            continue
        f = factors(p + 2)
        t = prod(q ** (r // 2) for q, r in f.items())
        if t == 1:
            continue
        d = p * (p + 2) // (t * t)
        x = isqrt(d)
        N = d - x * x
        A = N if N % 2 else N // 2
        assert 0 < N < p
        assert A % 2 == 1
        fq = factors(A)
        signs = {q: pow(-p, (q - 1) // 2, q) for q in fq}
        assert all(v in (1, q - 1) for q, v in signs.items())
        assert sum(fq[q] for q in fq if signs[q] == q - 1) % 2 == 1
        q = min(q for q in fq if signs[q] == q - 1)
        r = f.get(q, 0)
        unit = -(p + 2) // q**r
        assert r % 2 or pow(unit, (q - 1) // 2, q) == q - 1
        assert sum((p + 2) // q**i for i in range(1, r + 2)) > r
        hist[
            "raw_prime" if r == 0 else "odd_valuation" if r % 2 else "square_factor"
        ] += 1
        max_valuation = max(max_valuation, r)
        h.update(f"{p},{t},{d},{x},{N},{q},{r}\n".encode())
    return {
        "limit": limit,
        "count": sum(hist.values()),
        "categories": dict(hist),
        "max_valuation": max_valuation,
        "sha256": h.hexdigest(),
    }


# --- Entry point --- #
if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=100000)
    print(json.dumps(scan(parser.parse_args().limit), indent=2, sort_keys=True))
