"""Rank saturation replay (exact arithmetic, no expanded large units).
Run with --input docs/data/pell-external-conductors.json --through 55.
Stop if the aggregate continued-fraction budget exceeds ten million steps.
"""

# --- Imports --- #
import argparse
import json
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from typing import TypedDict

# --- Types --- #

type Pair = tuple[int, int]


################################################################
class ConductorRow(TypedDict):
    """External conductor fields used to replay a rank calculation."""

    n: int
    D: int
    h: int
    base_class: int
    compatible: bool
    external_witness: int | None


# --- Helpers --- #


################################################################
def primes(n: int) -> list[int]:
    """List primes through the inclusive bound by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def leg(a: int, q: int) -> int:
    """Compute the Legendre symbol by Euler's criterion."""
    z = pow(a % q, (q - 1) // 2, q)
    return -1 if z == q - 1 else z


################################################################
def val(a: int, p: int) -> int:
    """Count the factors of p in the nonzero input."""
    assert a > 0
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


################################################################
def mul(u: Pair, v: Pair, D: int, M: int) -> Pair:
    """Multiply Pell coordinates modulo M."""
    x, y = u
    a, b = v
    return ((x * a + D * y * b) % M, (x * b + y * a) % M)


################################################################
def power(u: Pair, k: int, D: int, M: int) -> Pair:
    """Raise a Pell unit to a power by modular repeated squaring."""
    a = (1, 0)
    while k:
        if k & 1:
            a = mul(a, u, D, M)
        k //= 2
        u = mul(u, u, D, M)
    return a


################################################################
def strip(u: Pair, D: int, M: int, multiple: int) -> int:
    """Reduce a verified multiple to the first scalar return."""
    assert power(u, multiple, D, M)[1] == 0
    rem = multiple
    factors = []
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            factors.append(p)
            while rem % p == 0:
                rem //= p
        p += 1
    if rem > 1:
        factors.append(rem)
    for p in factors:
        while multiple % p == 0 and power(u, multiple // p, D, M)[1] == 0:
            multiple //= p
    assert power(u, multiple, D, M)[1] == 0
    assert all(
        power(u, multiple // p, D, M)[1] != 0 for p in factors if multiple % p == 0
    )
    return multiple


################################################################
def cf(D: int, M: int, budget: int) -> tuple[Pair, int]:
    """Compute the modular Pell unit and its continued fraction period."""
    root = isqrt(D)
    assert root * root != D
    m, d, a = 0, 1, root
    x0, x1, y0, y1 = 0, 1, 1, 0
    for k in range(1, budget + 1):
        x0, x1 = x1, (a * x1 + x0) % M
        y0, y1 = y1, (a * y1 + y0) % M
        m = d * a - m
        numerator = D - m * m
        assert numerator % d == 0
        d = numerator // d
        a = (root + m) // d
        if d == 1 and m == root:
            assert (x1 * x1 - D * y1 * y1 - (-1 if k % 2 else 1)) % M == 0
            u = (x1, y1)
            return (mul(u, u, D, M) if k % 2 else u), k
    raise RuntimeError(f"CF budget exhausted D={D}")


################################################################
def cap(D: int, C: int, q: int) -> int:
    """Refine the local rank bound using the square class C."""
    M = (q - leg(D, q)) // 2
    return M // 2 if M % 2 == 0 and leg(C, q) == 1 else M


################################################################
def audit(
    rows: list[ConductorRow], limit: int
) -> tuple[list[dict[str, int | str | None]], int]:
    """Replay each conductor profile and total the continued fraction steps."""
    P = primes(1000)
    result: list[dict[str, int | str | None]] = []
    steps = 0
    for row in rows:
        n, D0, h0, C0 = (int(row[k]) for k in ("n", "D", "h", "base_class"))
        if n > limit:
            continue
        F = factorial(n)
        small = [p for p in P if p <= n]
        D = prod(p for p in small if val(F, p) % 2)
        s = isqrt(F // D)
        assert D == D0
        assert D * s * s == F
        external = [q for q in P if q > n]
        M = 4 * s * F * prod(external)
        u, k = cf(D, M, min(5_000_000, 10_000_000 - steps))
        steps += k
        h = lcm(
            *(
                strip(u, D, p ** val(s, p), p ** val(s, p) * (p * p - 1))
                for p in small
                if s % p == 0
            )
        )
        C = prod(p for p in small if p != 2 and D % p == 0 and u[0] % p == p - 1)
        if u[0] % 2 == 0 or (D % 2 == 0 and u[0] % 4 == 3):
            C *= 2
        assert (h, C) == (h0, C0), (n, h, h0, C, C0)
        _A, Y = power(u, h, D, M)
        assert Y % s == 0
        B = Y // s
        compatible = gcd(B, F) == 1
        assert compatible == row["compatible"], n
        actual = [q for q in external if B % q == 0]
        assert (actual[0] if actual else None) == row["external_witness"], n
        forced = [q for q in external if h % ((q - leg(D, q)) // 2) == 0]
        refined = [q for q in external if h % cap(D, C, q) == 0]
        assert set(forced) <= set(refined) <= set(actual)
        for q in external:
            Mq = (q - leg(D, q)) // 2
            if Mq % 2 == 0 and leg(C, q) == -1 and h % (2 ** val(Mq, 2)):
                assert q not in actual
        if n in (4, 5, 7):
            assert not actual
            assert compatible
        elif compatible:
            assert forced, n
        result.append(
            {
                "n": n,
                "h": str(h),
                "C": C,
                "compatible": compatible,
                "period": k,
                "first_forced": forced[0] if forced else None,
                "first_refined": refined[0] if refined else None,
                "first_actual": actual[0] if actual else None,
                "forced_count": len(forced),
                "refined_count": len(refined),
                "actual_count": len(actual),
                "forced_product": str(prod(forced)),
            }
        )
    return result, steps


################################################################
def local_sharpness() -> int:
    """Check all observed local ranks against the predicted divisor sets."""
    profiles = 0
    for q in primes(43):
        if q == 2:
            continue
        for D in range(1, q):
            M = (q - leg(D, q)) // 2
            group = [
                (x, y)
                for x in range(q)
                for y in range(q)
                if (x * x - D * y * y - 1) % q == 0
            ]
            squares = {mul(u, u, D, q) for u in group}
            assert len(group) == 2 * M
            assert len(squares) == M
            observed: dict[bool, set[int]] = {True: set(), False: set()}
            for u in group:
                v = (1, 0)
                for r in range(1, M + 1):
                    v = mul(v, u, D, q)
                    if v[1] == 0:
                        observed[u in squares].add(r)
                        break
                else:
                    raise AssertionError("rank")
            ds = {r for r in range(1, M + 1) if M % r == 0}
            expected = (
                {True: ds, False: ds}
                if M % 2
                else {
                    True: {r for r in ds if (M // 2) % r == 0},
                    False: {r for r in ds if val(r, 2) == val(M, 2)},
                }
            )
            assert observed == expected, (q, D)
            profiles += 1
    return profiles


# --- Entry point --- #


################################################################
def main() -> None:
    """Write a conductor audit and report its arithmetic work."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--through", type=int, default=55)
    args = ap.parse_args()
    rows = json.loads(args.input.read_text())["rows"]
    assert [r["n"] for r in rows] == list(range(4, 56))
    result, steps = audit(rows, args.through)
    output = {"rows": result, "cf_steps": steps, "local_profiles": local_sharpness()}
    args.output.write_text(json.dumps(output, sort_keys=True, indent=2) + "\n")
    print(
        "CF steps",
        steps,
        "indices",
        len(result),
        "torus profiles",
        output["local_profiles"],
    )
    print(
        "compatible nonsolutions",
        sum(bool(r["compatible"]) and r["n"] not in (4, 5, 7) for r in result),
    )


if __name__ == "__main__":
    main()
