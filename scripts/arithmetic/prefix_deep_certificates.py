"""Exact R3 multiplier, rank-one and mass-weighted certificates; stdlib only.

Run from the repository root with python3 -I. Inconclusive is not a solution.
The two arithmetic paths are deliberately separate. No mask enumeration is
needed by a certificate; the small completeness/CRT controls enumerate only
for validation. See branches/R-binary-interval-depth.md.
"""

# --- Imports --- #
import argparse
import itertools
import json
from collections.abc import Callable, Sequence
from fractions import Fraction
from math import factorial, isqrt, prod
from pathlib import Path
from time import perf_counter
from typing import NotRequired, TypedDict

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/data/r3-deep-certificates.json"


# --- Types --- #


################################################################
class Certificate(TypedDict):
    """Shared prefix header with fields specific to each certificate method."""

    first: int
    last: int
    prime: int
    anchor: NotRequired[int]
    multiplier: NotRequired[int]
    kernel: NotRequired[list[int]]
    rows: NotRequired[list[list[int]]]
    bits: NotRequired[int]
    basis: NotRequired[list[list[int]]]
    old_vector: NotRequired[list[int]]


# --- Helpers --- #


################################################################
def require(ok: object, message: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not ok:
        raise ValueError(message)


################################################################
def blocks(first: int, cutoff: int) -> list[int]:
    """Compute the selected prime-power blocks of the initial factorial / 4."""
    require(
        type(first) is int
        and type(cutoff) is int
        and first >= 4
        and 2 <= cutoff <= first,
        "invalid first index or cutoff",
    )
    sieve = bytearray(b"\x01") * (cutoff + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(cutoff) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * ((cutoff - p * p) // p + 1)
    qs = []
    for p in range(2, cutoff + 1):
        if sieve[p]:
            e = -2 if p == 2 else 0
            n = first
            while n:
                n //= p
                e += n
            qs.append(p**e)
    require(len(qs) >= 2, "need two or more blocks")
    return qs


################################################################
def header(data: Certificate) -> tuple[int, int, int]:
    """Validate the certificate endpoints and prime cutoff."""
    s, t, y = data["first"], data["last"], data["prime"]
    require(
        all(type(v) is int for v in (s, t, y)) and 4 <= s <= t and 2 <= y <= s,
        "invalid endpoints or cutoff",
    )
    return s, t, y


################################################################
def parameters(data: Certificate) -> tuple[list[int], int, int]:
    """Compute the prefix blocks, modulus and height."""
    s, t, y = header(data)
    qs = blocks(s, y)
    M = prod(qs)
    H = (isqrt(factorial(t) + 1) - 1) // 2
    return qs, M, H


################################################################
def idempotents(qs: list[int], M: int, anchor: int) -> list[int]:
    """Compute the CRT idempotents outside the anchor block."""
    require(type(anchor) is int and 0 <= anchor < len(qs), "invalid anchor")
    return [(M // q) * pow(M // q, -1, q) for i, q in enumerate(qs) if i != anchor]


################################################################
def multiplier(data: Certificate) -> int:
    """Integer CRT-residue proof; return maximal height for this multiplier."""
    s, t, y = header(data)
    qs = blocks(s, y)
    M = prod(qs)
    c = data["multiplier"]
    require(type(c) is int and c != 0, "zero or malformed multiplier")
    es = idempotents(qs, M, data["anchor"])
    residues = [c * e % M for e in es]
    hmax = min(
        (min(residues) - 1) // abs(c) - int(c > 0),
        (M - sum(residues) - 1) // abs(c) - int(c < 0),
    )
    require(
        hmax >= 0 and hmax + 1 < M and factorial(t) < 4 * (hmax + 1) * (hmax + 2),
        "multiplier inconclusive",
    )
    return hmax


################################################################
def reference_blocks(s: int, y: int) -> list[int]:
    """Independent trial-primality and factorial-factor counting."""
    qs = []
    for p in range(2, y + 1):
        if any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            continue
        e = -2 if p == 2 else 0
        for m in range(p, s + 1, p):
            while m % p == 0:
                e += 1
                m //= p
        qs.append(p**e)
    return qs


################################################################
def inverse(a: int, m: int) -> int:
    """Extended Euclidean inverse, independent of pow(...,-1,...)."""
    r, z, u, v = a % m, m, 1, 0
    while z:
        q = r // z
        r, z, u, v = z, r - q * z, v, u - q * v
    require(r == 1, "nonunit")
    return u % m


################################################################
def multiplier_reference(data: Certificate) -> int:
    """Rational fractions, independent valuations/inverse and height check."""
    s, t, y = header(data)
    qs = reference_blocks(s, y)
    anchor, c = data["anchor"], data["multiplier"]
    require(
        type(anchor) is int and 0 <= anchor < len(qs) and len(qs) >= 2, "invalid anchor"
    )
    require(type(c) is int and c != 0, "zero or malformed multiplier")
    M = prod(qs)
    f = factorial(t) // 4
    h = isqrt(f)
    if h * (h + 1) > f:
        h -= 1
    require(h * (h + 1) <= f < (h + 1) * (h + 2), "bad height")
    fractions = [
        Fraction((c * inverse(M // q, q)) % q, q)
        for i, q in enumerate(qs)
        if i != anchor
    ]
    mn, gap = min(fractions), 1 - sum(fractions)
    require(
        mn * M > abs(c) * (h + int(c > 0))
        and gap * M > abs(c) * (h + int(c < 0))
        and h + 1 < M,
        "reference multiplier inconclusive",
    )
    # Both fractions times M are integers; compute the exact same height limit.
    a, b = mn * M, gap * M
    require(a.denominator == b.denominator == 1, "bad residue denominator")
    return min(
        (a.numerator - 1) // abs(c) - int(c > 0),
        (b.numerator - 1) // abs(c) - int(c < 0),
    )


################################################################
def rank_mod(rows: list[list[int]], p: int = 101) -> int:
    """A rank lower bound over Q via the fixed prime 101."""
    A = [[v % p for v in row] for row in rows]
    k = 0
    for j in range(len(A[0])):
        ix = next((i for i in range(k, len(A)) if A[i][j]), None)
        if ix is None:
            continue
        A[ix], A[k] = A[k], A[ix]
        v = pow(A[k][j], -1, p)
        A[k] = [x * v % p for x in A[k]]
        for i in range(k + 1, len(A)):
            f = A[i][j]
            A[i] = [(x - f * y) % p for x, y in zip(A[i], A[k], strict=True)]
        k += 1
        if k == len(A):
            break
    return k


################################################################
def form_ok(row: Sequence[int], M: int, H: int, es: list[int]) -> bool:
    """Check that the signed support lies strictly between -M and M."""
    c = -row[-1]
    a = [M * h - c * e for h, e in zip(row[:-1], es, strict=True)]
    lo = sum(min(0, v) for v in a) + min(-c * H, c * (H + 1))
    hi = sum(max(0, v) for v in a) + max(-c * H, c * (H + 1))
    return lo > -M and hi < M


################################################################
def ray(data: Certificate) -> int | None:
    """Check the kernel and reconstruct its binary point if one exists."""
    qs, M, H = parameters(data)
    es = idempotents(qs, M, data["anchor"])
    require(H + 1 < M, "prefix below height")
    rows, w = data["rows"], data["kernel"]
    k = len(qs)
    require(
        len(rows) == k - 1
        and len(w) == k
        and any(w)
        and all(len(r) == k and all(type(v) is int for v in r) for r in rows)
        and all(type(v) is int for v in w),
        "invalid matrix/kernel",
    )
    require(all(form_ok(r, M, H, es) for r in rows), "invalid support row")
    require(
        rank_mod(rows) == k - 1
        and all(sum(a * b for a, b in zip(r, w, strict=True)) == 0 for r in rows),
        "bad rank or kernel",
    )
    i = next((i for i, v in enumerate(w[:-1]) if v), None)
    if i is None:
        return None  # all bits zero, forbidden
    v = w[i]
    if any(b not in (0, v) for b in w[:-1]) or w[-1] % v:
        return None  # no integer binary point on this ray
    x = sum((b // v) * e for b, e in zip(w[:-1], es, strict=True)) - (w[-1] // v) * M
    require(x < -H or x > H + 1 or x == 0, "admissible ray point survives")
    return x


################################################################
def complete_forms(
    M: int, H: int, qs: list[int], es: list[int]
) -> tuple[int, set[tuple[int, ...]]]:
    """Small validation-only complete signed-form enumeration (two paths)."""
    cap = (M - 1) // (H + 1)
    require(cap <= 10000 and len(es) <= 10, "validation search too large")
    out, ref = set(), set()
    for c in range(1, cap + 1):
        fs = [divmod(c * e, M) for e in es]

        ################################################################
        def visit(
            i: int,
            lo: int,
            hi: int,
            hs: list[int],
            c: int = c,
            fs: list[tuple[int, int]] = fs,
        ) -> None:
            """Extend the signed form while both height constraints allow it."""
            if lo + c * H >= M or hi + c * (H + 1) >= M:
                return
            if i == len(es):
                out.add((*hs, -c))
                return
            h, f = fs[i]
            visit(i + 1, lo + f, hi, [*hs, h])
            if f:
                visit(i + 1, lo, hi + M - f, [*hs, h + 1])

        visit(0, 0, 0, [])
        for choice in itertools.product((0, 1), repeat=len(es)):
            row = (*tuple(h + b for (h, _), b in zip(fs, choice, strict=True)), -c)
            if form_ok(row, M, H, es):
                ref.add(row)
    require(out == ref, "complete form sets disagree")
    return cap, out


################################################################
def weighted(data: Certificate) -> dict[str, int | str | float]:
    """Weighted Gram determinant verifier, plus direct rational GS replay."""
    qs, M, H = parameters(data)
    bits, B = data["bits"], data["basis"]
    require(type(bits) is int and bits > 0, "invalid scale")
    T = 1 << bits
    require(T * (H + 1) <= M < 2 * T * (H + 1), "not maximum admissible scale")
    es = idempotents(qs, M, 0)
    d = len(es)
    require(
        len(B) == d + 1
        and all(len(r) == d + 1 and all(type(x) is int for x in r) for r in B),
        "bad matrix",
    )
    ws = [(2 * T * e + M) // (2 * M) for e in es]
    require(
        all(
            (r[-1] - sum(a * b for a, b in zip(r[:-1], ws, strict=True))) % T == 0
            for r in B
        ),
        "bad membership",
    )
    ell = [q.bit_length() for q in qs]
    W, L = sum(ell), 1 + d // 2
    D = [L * L * x for x in ell[1:]] + [W]
    budget = 2 * W * L * L
    G = [
        [sum(a * b * w for a, b, w in zip(r, s, D, strict=True)) for s in B] for r in B
    ]
    prev, low = 1, None
    for i in range(d + 1):
        p = G[i][i]
        require(p > budget * prev, "weighted short-vector bound inconclusive")
        f = Fraction(p, prev)
        low = f if low is None else min(low, f)
        for j in range(i + 1, d + 1):
            for k in range(j, d + 1):
                q, remainder = divmod(p * G[j][k] - G[i][j] * G[i][k], prev)
                require(remainder == 0, "nonintegral Gram step")
                G[j][k] = q
        prev = p
    require(prev == T * T * prod(D), "wrong weighted covolume")
    orth: list[list[Fraction]] = []
    norms: list[Fraction] = []
    for r in B:
        v = list(map(Fraction, r))
        for u, n in zip(orth, norms, strict=True):
            a = sum(x * y * w for x, y, w in zip(r, u, D, strict=True)) / n
            v = [x - a * y for x, y in zip(v, u, strict=True)]
        n = sum((x * x * w for x, w in zip(v, D, strict=True)), Fraction(0))
        require(n > budget, "reference GS inconclusive")
        orth.append(v)
        norms.append(n)
    require(min(norms) == low and prod(norms) == T * T * prod(D), "GS disagreement")
    old = data["old_vector"]
    require(
        len(old) == d + 1
        and all(type(v) is int for v in old)
        and any(old)
        and (old[-1] - sum(a * b for a, b in zip(old[:-1], ws, strict=True))) % T == 0
        and sum(v * v for v in old) <= d + L * L,
        "bad old short vector",
    )
    # Independent exhaustive integer-coordinate oracle at this small dimension.
    # The residual z is constrained by its residue mod T and the remaining budget.
    nodes = leaves = 0

    ################################################################
    def visit(i: int, remaining: int, residue: int, nonzero: bool) -> None:
        """Check residual coordinates inside the remaining norm budget."""
        nonlocal nodes, leaves
        nodes += 1
        if i == d:
            leaves += 1
            zmax = isqrt(remaining // W)
            # integer k with -zmax <= residue+k*T <= zmax
            lo = -((zmax + residue) // T)
            hi = (zmax - residue) // T
            require(
                lo > hi or (not nonzero and lo == hi and residue + lo * T == 0),
                "weighted oracle found a nonzero short vector",
            )
            return
        cap = isqrt(remaining // D[i])
        for u in range(-cap, cap + 1):
            visit(
                i + 1,
                remaining - D[i] * u * u,
                (residue + u * ws[i]) % T,
                nonzero or u != 0,
            )

    require(d <= 8 and budget <= 10000, "weighted oracle limit")
    visit(0, budget, 0, False)
    return {
        "budget": budget,
        "lower": str(low),
        "old_norm": sum(v * v for v in old),
        "old_budget": d + L * L,
        "oracle_nodes": nodes,
        "oracle_leaves": leaves,
    }


################################################################
def rejected(fn: Callable[[Certificate], object], data: Certificate) -> None:
    """Confirm rejection of a damaged or surviving input."""
    try:
        fn(data)
    except ValueError:
        return
    raise ValueError("damaged or surviving input was accepted")


################################################################
def run(data: dict[str, Certificate]) -> dict[str, object]:
    """Replay the multiplier, ray and weighted certificates and controls."""
    result: dict[str, object] = {}
    for name in ("small_multiplier", "large_multiplier"):
        a = data[name]
        st = perf_counter()
        h = multiplier(a)
        t1 = perf_counter() - st
        st = perf_counter()
        href = multiplier_reference(a)
        t2 = perf_counter() - st
        require(h == href, "multiplier height disagreement")
        require(
            factorial(a["last"]) < 4 * (h + 1) * (h + 2) <= factorial(a["last"] + 1),
            "not maximal endpoint of this multiplier",
        )
        for fn in (multiplier, multiplier_reference):
            rejected(fn, a | {"last": a["last"] + 1})
            rejected(fn, a | {"multiplier": 0})
            rejected(fn, a | {"anchor": len(blocks(a["first"], a["prime"]))})
        result[name] = {
            "first": a["first"],
            "last": a["last"],
            "height_bits": h.bit_length(),
            "multiplier_bits": abs(a["multiplier"]).bit_length(),
            "seconds_primary": t1,
            "seconds_reference": t2,
        }
    a = data["ray"]
    st = perf_counter()
    x = ray(a)
    ray_seconds = perf_counter() - st
    qs, M, H = parameters(a)
    es = idempotents(qs, M, a["anchor"])
    cap, forms = complete_forms(M, H, qs, es)
    require(
        all(sum(u * v for u, v in zip(r, a["kernel"], strict=True)) == 0 for r in forms)
        and all(tuple(r) in forms for r in a["rows"]),
        "rank upper bound failed",
    )
    # Independent direct split CRT oracle: factor pairs, not rounded forms.
    roots = []
    for bits in itertools.product((0, 1), repeat=len(qs)):
        u = prod(q for q, b in zip(qs, bits, strict=True) if b)
        v = M // u
        z = M if v == 1 else u * ((-pow(u, -1, v)) % v)
        if z:
            roots.append(z)
    require(
        x is not None and min(roots) == x - 1 and x - 1 > H, "CRT minimum disagreement"
    )
    rejected(ray, a | {"kernel": [1] + [0] * (len(qs) - 1)})
    rejected(ray, a | {"last": a["last"] + 1})
    result["ray"] = {
        "forms": len(forms),
        "multipliers_scanned": cap,
        "rank": len(qs) - 1,
        "reconstructed_x": x,
        "least_root": min(roots),
        "seconds": ray_seconds,
    }
    st = perf_counter()
    weighted_result = weighted(data["weighted"])
    result["weighted"] = weighted_result
    weighted_result["seconds_with_oracle"] = perf_counter() - st
    a = data["weighted"]
    size = len(a["basis"])
    rejected(weighted, a | {"basis": [[0] * size for _ in range(size)]})
    damaged = [r[:] for r in a["basis"]]
    damaged[0][-1] += 1
    rejected(weighted, a | {"basis": damaged})
    # At the fixed prefix M(50,17), every anchor and multiplier sign is
    # checked for a possible first positive-residue peeling step at 66.
    a = data["small_multiplier"] | {"last": 66}
    qs, M, H = parameters(a)
    es = [(M // q) * pow(M // q, -1, q) for q in qs]
    cap = (M - 1) // H
    steps = 0
    for c0 in range(1, cap + 1):
        for c in (c0, -c0):
            rs = [c * e % M for e in es]
            for j in range(len(qs)):
                rr = rs[:j] + rs[j + 1 :]
                upper = c0 * (H + int(c > 0))
                lower = c0 * (H + int(c < 0))
                if sum(rr) + lower < M and max(rr) > upper:
                    steps += 1
    # Same complete search via independent fractions and trial-factor valuations.
    refqs = reference_blocks(a["first"], a["prime"])
    require(refqs == qs, "independent block disagreement")
    inverses = [inverse(M // q, q) for q in refqs]
    refsteps = 0
    for c0 in range(1, cap + 1):
        for c in (c0, -c0):
            fs = [Fraction(c * r % q, q) for r, q in zip(inverses, refqs, strict=True)]
            for j in range(len(qs)):
                fractions = fs[:j] + fs[j + 1 :]
                if sum(fractions) < 1 - Fraction(c0 * (H + int(c < 0)), M) and max(
                    fractions
                ) > Fraction(c0 * (H + int(c > 0)), M):
                    refsteps += 1
    require(steps == refsteps == 0, "unexpected positive peeling step")
    result["positive_peeling_limit"] = {
        "last": 66,
        "anchors": len(qs),
        "signed_multipliers": 2 * cap,
        "steps": steps,
    }
    # Known solutions: no valid single multiplier under any anchor/sign.
    for n in (4, 5, 7):
        a = {"first": n, "last": n, "prime": n}
        qs, M, H = parameters(a)
        for anchor in range(len(qs)):
            for c in range(1, (M - 1) // H + 1):
                for sign in (-1, 1):
                    for fn in (multiplier, multiplier_reference):
                        rejected(fn, a | {"anchor": anchor, "multiplier": sign * c})
    result["known_solution_controls"] = [4, 5, 7]
    return result


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the exact checks for the supplied certificate collection."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?", default=DEFAULT)
    args = parser.parse_args()
    print(
        json.dumps(
            run(json.loads(args.certificate.read_text())), indent=2, sort_keys=True
        )
    )


if __name__ == "__main__":
    main()
