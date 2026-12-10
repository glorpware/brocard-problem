"""A10 continuation: first failed special-shift parameter for 16 <= n <= N."""

# --- Imports --- #
import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
type FailureRow = tuple[int, int, int, int, int]
type Minimum = tuple[int, int, int]


# --- Helpers --- #


################################################################
def trial_primes(limit: int) -> list[int]:
    """List primes through the limit by trial division."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


################################################################
def sieve_primes(limit: int) -> list[int]:
    """List primes through the limit by sieving multiples."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


################################################################
def nonsquare(x: int, p: int) -> bool:
    """Test for a nonzero quadratic nonresidue modulo an odd prime."""
    return pow(x % p, (p - 1) // 2, p) == p - 1


################################################################
def wilson_rows(p: int, limit: int) -> list[FailureRow]:
    """Find failed shifts and their depths by Wilson reduction."""
    bad = [e for e in (-1, 1) if nonsquare(2 * e, p)]
    if not bad:
        return []
    rows = []
    rfact = 1
    for n in range(p, min(3 * p - 1, limit) + 1):
        e = n // p
        if e == 2:
            rfact = rfact * (n - 2 * p or 1) % p
        if n < 16:
            continue
        for j in range(1, e + 1):
            u = j * p
            for sign in bad:
                if e == 1:
                    rows.append((n, u, sign, p, 2))
                    continue
                lead = (j * j - sign * rfact) % p
                if nonsquare(lead, p):
                    rows.append((n, u, sign, p, 3))
                elif lead == 0:
                    c = u * u + sign
                    h = c * c - factorial(n) - 1
                    assert h
                    v = 0
                    while h % p == 0:
                        h //= p
                        v += 1
                    assert v >= 3
                    if v % 2 or nonsquare(2 * sign * h, p):
                        rows.append((n, u, sign, p, v + 1))
    return rows


################################################################
def lift_rows(p: int, limit: int) -> list[FailureRow]:
    """Find failed shifts by independently lifting the factorial square root."""
    # Independent factorial recurrence and p-adic digit lifting, without Wilson.
    qr = {j * j % p for j in range(1, p)}
    rows = []
    modulus = p**3
    f = 1
    inv = (p + 1) // 2
    for n in range(1, min(3 * p - 1, limit) + 1):
        f = f * n % modulus
        if n < max(16, p):
            continue
        # Lift the unique root of n!+1 congruent to 1 modulo p.
        t = (f + 1) % modulus
        r = 1
        for power in (p, p * p):
            r += ((t - r * r) // power * inv % p) * power
        assert (r * r - t) % modulus == 0
        for j in range(1, n // p + 1):
            u = j * p
            for sign in (-1, 1):
                c = u * u + sign
                if (c + sign * r) % p in qr:
                    continue
                # The other branch is a nonresidue. Inspect the singular one.
                value = (c - sign * r) % modulus
                power = modulus
                root = r
                if value == 0:
                    target = factorial(n) + 1
                    assert c * c != target
                    while value == 0:
                        root += ((target - root * root) // power * inv % p) * power
                        power *= p
                        value = (c - sign * root) % power
                v = 0
                while value % p == 0:
                    value //= p
                    v += 1
                if v % 2 or value % p not in qr:
                    rows.append((n, u, sign, p, v + 1))
    return rows


# --- Computation --- #


################################################################
def run(limit: int) -> dict[str, object]:
    """Compare the obstruction rows and summarize the least failed parameters."""
    assert limit >= 16
    ps = trial_primes(limit)
    assert ps == sieve_primes(limit)
    minima: dict[int, list[Minimum | None]] = {s: [None] * (limit + 1) for s in (-1, 1)}
    failures: Counter[int] = Counter()
    levels: Counter[int] = Counter()
    digest = hashlib.sha256()
    count = 0
    for p in ps:
        if 3 * p <= 16:
            continue
        a, b = wilson_rows(p, limit), lift_rows(p, limit)
        assert a == b, (p, set(a) ^ set(b))
        for row in a:
            n, u, sign, _, depth = row
            digest.update((",".join(map(str, row)) + "\n").encode())
            failures[sign] += 1
            levels[depth] += 1
            count += 1
            old = minima[sign][n]
            if old is None or u < old[0]:
                minima[sign][n] = (u, p, depth)
    summaries = {}
    frontier = hashlib.sha256()
    for sign, values in minima.items():
        valid = [(n, v) for n, v in enumerate(values) if n >= 16 and v is not None]
        smallest: tuple[int, Minimum] | None
        largest: tuple[int, Minimum] | None
        if valid:
            smallest = min(valid, key=lambda x: Fraction(x[1][0], x[0]))
            largest = max(valid, key=lambda x: Fraction(x[1][0], x[0]))
        else:
            smallest = largest = None
        for n in range(16, limit + 1):
            frontier.update(f"{n},{sign},{values[n]}\n".encode())
        summaries[str(sign)] = {
            "indices_with_no_failure_u_le_n": [
                n for n in range(16, limit + 1) if values[n] is None
            ],
            "minimum_ratio_row": smallest,
            "maximum_ratio_row": largest,
            "n_at_most_half": sum(2 * v[0] <= n for n, v in valid),
            "n_strictly_below_half": sum(2 * v[0] < n for n, v in valid),
            "n_within_5_percent_of_n_over_3": sum(
                60 * v[0] <= 21 * n for n, v in valid
            ),
            "failure_rows": failures[sign],
            "sample": {
                str(n): values[n]
                for n in (16, 20, 50, 100, 500, 1000, 2000, 5000, 10000)
                if n <= limit
            },
        }
    return {
        "n": [16, limit],
        "u": "1..n",
        "row_order": "p,n,u,sign (stored n,u,sign,p,depth)",
        "failure_rows": count,
        "depth_histogram": dict(sorted(levels.items())),
        "row_sha256": digest.hexdigest(),
        "frontier_sha256": frontier.hexdigest(),
        "disagreements": 0,
        "by_sign": summaries,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the special-shift frontier summaries and digests."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=5000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = run(args.through)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
