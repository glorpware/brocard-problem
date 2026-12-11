"""R3 balanced signed-form contraction; verification is stdlib and exact.

A certificate is a list of positive multipliers, not a basis or a mask list.
--scan runs small exhaustive independent validation, not certificate discovery
with a guaranteed polynomial bound in the bit length of the endpoints.
"""

# --- Imports --- #
import argparse
import json
from collections.abc import Callable
from itertools import product
from math import factorial, isqrt, prod
from pathlib import Path
from time import perf_counter
from typing import TypedDict

# --- Types --- #

type Edge = tuple[int, int]
type Form = tuple[int, ...]
type Partition = tuple[tuple[int, ...], ...]


################################################################
class Certificate(TypedDict):
    """Prefix and sequence of contraction multipliers."""

    first: int
    last: int
    prime: int
    multipliers: list[int]


################################################################
class ScanRow(TypedDict):
    """Closure history for a prefix at its maximal endpoint."""

    first: int
    last: int
    prime: int
    blocks: int
    cap: int
    least_root: int
    group_counts: list[int]


# --- Helpers --- #


################################################################
def require(ok: object, message: str) -> None:
    """Stop at the first failed arithmetic check."""
    if not ok:
        raise ValueError(message)


################################################################
def primes(y: int) -> list[int]:
    """List primes through the inclusive bound by trial division."""
    return [p for p in range(2, y + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def blocks(s: int, y: int) -> list[int]:
    """Compute the selected prime-power blocks of the initial factorial / 4."""
    out = []
    for p in primes(y):
        n, v = s, -2 if p == 2 else 0
        while n:
            n //= p
            v += n
        out.append(p**v)
    return out


################################################################
def reference_blocks(s: int, y: int) -> list[int]:
    """Extract the blocks directly from the normalized factorial."""
    # Factor by division of the complete factorial, not Legendre valuations.
    f = factorial(s) // 4
    out = []
    for p in primes(y):
        q = 1
        while f % p == 0:
            f //= p
            q *= p
        out.append(q)
    return out


################################################################
def height(t: int) -> int:
    """Return the largest h satisfying 4h(h+1) <= t!."""
    return (isqrt(factorial(t) + 1) - 1) // 2


################################################################
def reference_height(t: int) -> int:
    """Check the height by correcting a square-root estimate."""
    f = factorial(t) // 4
    h = isqrt(f)
    if h * (h + 1) > f:
        h -= 1
    require(h * (h + 1) <= f < (h + 1) * (h + 2), "bad height")
    return h


################################################################
def idempotents(qs: list[int], M: int) -> list[int]:
    """Construct one CRT idempotent for each prime-power block."""
    return [(M // q) * pow(M // q, -1, q) for q in qs]


################################################################
def parts0(k: int) -> Partition:
    """Start with a separate component for each block."""
    return tuple((i,) for i in range(k))


################################################################
def merge(parts: Partition, edges: list[Edge]) -> Partition:
    """Union connected components; canonical order by original index."""
    parent = list(range(len(parts)))

    ################################################################
    def root(i: int) -> int:
        """Follow parent links to the component representative."""
        while parent[i] != i:
            i = parent[i]
        return i

    for i, j in edges:
        parent[root(j)] = root(i)
    groups: dict[int, list[int]] = {}
    for i, part in enumerate(parts):
        groups.setdefault(root(i), []).extend(part)
    return tuple(sorted(tuple(sorted(g)) for g in groups.values()))


################################################################
def balanced(es: list[int], M: int, H: int, c: int) -> tuple[Form | None, list[Edge]]:
    """Return an optimal full form and a spanning star of all swap edges.

    The full coefficients have sum c*J, where sum(es)=1+J*M.
    A positive c must satisfy c*(H+1)<M.  None means no valid form.
    """
    require(type(c) is int and c > 0 and c * (H + 1) < M, "invalid multiplier")
    fs, rs = zip(*(divmod(c * e, M) for e in es), strict=False)
    count, rem = divmod(sum(rs) - c, M)
    require(rem == 0 and 0 <= count < len(es), "invalid CRT sum")
    order = sorted(range(len(es)), key=lambda i: (-rs[i], i))
    A = order[:count]
    B = [i for i in order[count:] if rs[i]]
    require(all(rs[i] > 0 for i in A), "bad ceiling count")
    slack = M - c * (H + 1) - sum(M - rs[i] for i in A)
    if slack <= 0:
        return None, []
    chosen = set(A)
    form = tuple(f + int(i in chosen) for i, f in enumerate(fs))
    if not A or not B or rs[A[-1]] - rs[B[0]] >= slack:
        return form, []
    # Every active selected vertex connects to B[0]; every active unselected
    # vertex connects to A[-1].  These stars cover the entire swap component.
    edges = [(i, B[0]) for i in A if rs[i] - rs[B[0]] < slack]
    edges += [(A[-1], j) for j in B[1:] if rs[A[-1]] - rs[j] < slack]
    return form, edges


################################################################
def reference_forms(
    es: list[int], M: int, H: int, c: int, anchor: int = 0
) -> set[Form]:
    """Independent exhaustive anchor-based signed-support enumeration.

    Only used in validation with <=11 blocks. No balanced sorting or
    positive-part invariant is used to accept a form.
    """
    require(len(es) <= 11 and c > 0 and c * (H + 1) < M, "reference limit")
    coords = [i for i in range(len(es)) if i != anchor]
    qr = [divmod(c * es[i], M) for i in coords]
    J = (sum(es) - 1) // M
    out = set()

    ################################################################
    def visit(i: int, lo: int, hi: int, hs: list[int]) -> None:
        """Extend the signed form while both height constraints allow it."""
        if lo + c * H >= M or hi + c * (H + 1) >= M:
            return
        if i == len(coords):
            v = hs[:]
            v.insert(anchor, c * J - sum(hs))
            out.add(tuple(v))
            return
        f, r = qr[i]
        visit(i + 1, lo + r, hi, [*hs, f])
        if r:
            visit(i + 1, lo, hi + M - r, [*hs, f + 1])

    visit(0, 0, 0, [])
    return out


################################################################
def reference_edges(forms: set[Form]) -> list[Edge]:
    """All actual unit-exchange differences, not just the optimal star."""
    edges = set()
    for row in forms:
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                v = list(row)
                v[i] += 1
                v[j] -= 1
                if tuple(v) in forms:
                    edges.add((i, j))
    return sorted(edges)


################################################################
def group_idems(es: list[int], parts: Partition, M: int) -> list[int]:
    """Combine CRT idempotents within each component."""
    return [sum(es[i] for i in g) % M for g in parts]


################################################################
def verify(data: Certificate, reference: bool = False) -> list[int]:
    """Replay contraction steps and return successive component counts."""
    s, t, y = (data[key] for key in ("first", "last", "prime"))
    require(
        all(type(v) is int for v in (s, t, y)) and 4 <= s <= t and 3 <= y <= s,
        "invalid endpoints or cutoff",
    )
    qs = reference_blocks(s, y) if reference else blocks(s, y)
    M = prod(qs)
    H = reference_height(t) if reference else height(t)
    require(H + 1 < M, "prefix below height")
    es = idempotents(qs, M)
    parts = parts0(len(qs))
    hist = [len(parts)]
    multipliers = data["multipliers"]
    require(
        isinstance(multipliers, list) and 0 < len(multipliers) < len(qs),
        "bad step count",
    )
    for c in multipliers:
        require(type(c) is int and c > 0 and c * (H + 1) < M, "invalid multiplier")
        ge = (
            idempotents([prod(qs[i] for i in g) for g in parts], M)
            if reference
            else group_idems(es, parts, M)
        )
        if reference:
            edges = reference_edges(reference_forms(ge, M, H, c))
        else:
            _, edges = balanced(ge, M, H, c)
        nxt = merge(parts, edges)
        require(len(nxt) < len(parts), "nonproductive step")
        parts = nxt
        hist.append(len(parts))
    require(len(parts) == 1, "certificate inconclusive")
    return hist


################################################################
def closure(
    qs: list[int], M: int, H: int, reference: bool = False
) -> tuple[Partition, list[int]]:
    """Exhaustive all-multiplier closure for the small validation scan."""
    cap = (M - 1) // (H + 1)
    require(1 <= cap <= 3000 and len(qs) <= 11, "scan cap")
    es = idempotents(qs, M)
    parts = parts0(len(qs))
    hist = [len(parts)]
    while len(parts) > 1:
        ge = (
            idempotents([prod(qs[i] for i in g) for g in parts], M)
            if reference
            else group_idems(es, parts, M)
        )
        edges = []
        for c in range(1, cap + 1):
            if reference:
                edges.extend(reference_edges(reference_forms(ge, M, H, c)))
            else:
                edges.extend(balanced(ge, M, H, c)[1])
        nxt = merge(parts, edges)
        if nxt == parts:
            break
        parts = nxt
        hist.append(len(parts))
    return parts, hist


################################################################
def least_root(qs: list[int], M: int) -> int:
    """Find the smallest positive root by summing CRT idempotents."""
    roots = [0]
    for e in idempotents(qs, M):
        roots += [(r + e) % M for r in roots]
    return min([M - r for r in roots if r] + [r - 1 for r in roots if r > 1])


################################################################
def reference_root(qs: list[int], M: int) -> int:
    """Find the smallest positive root by splitting the modulus."""
    best = M - 1
    for bits in product((0, 1), repeat=len(qs)):
        u = prod(q for q, b in zip(qs, bits, strict=True) if b)
        v = M // u
        if v == 1:
            continue
        a = u * ((-pow(u, -1, v)) % v)
        if a:
            best = min(best, a)
    return best


################################################################
def rejected(
    fn: Callable[[Certificate, bool], list[int]], *args: *tuple[Certificate, bool]
) -> None:
    """Require the verifier to reject a damaged certificate."""
    try:
        fn(*args)
    except ValueError:
        return
    raise ValueError("bad or surviving certificate accepted")


DEMOS: list[Certificate] = [
    {"first": 50, "last": 66, "prime": 17, "multipliers": [15, 15]},
    {"first": 24, "last": 36, "prime": 23, "multipliers": [30, 4, 1, 1]},
]


################################################################
def controls() -> list[dict[str, object]]:
    """Compare contraction paths on examples and known solutions."""
    out: list[dict[str, object]] = []
    for data in DEMOS:
        hist = verify(data)
        require(hist == verify(data, True), "reference certificate disagreement")
        for ref in (False, True):
            rejected(verify, data | {"last": data["last"] + 1}, ref)
            rejected(verify, data | {"multipliers": [0]}, ref)
            rejected(verify, data | {"multipliers": data["multipliers"][:-1]}, ref)
            rejected(verify, data | {"multipliers": [True]}, ref)
        qs = blocks(data["first"], data["prime"])
        M, H = prod(qs), height(data["last"])
        es = idempotents(qs, M)
        cap = (M - 1) // (H + 1)
        r = least_root(qs, M)
        require(
            r == reference_root(qs, M) and H < r <= height(data["last"] + 1),
            "root or endpoint disagreement",
        )
        # Exhaustively compare every anchor's full coefficient set and the
        # primary star's component to all valid unit-exchange differences.
        form_count = 0
        for c in range(1, cap + 1):
            fs = reference_forms(es, M, H, c)
            for anchor in range(1, len(qs)):
                require(fs == reference_forms(es, M, H, c, anchor), "anchor mismatch")
            f, edges = balanced(es, M, H, c)
            require((f is None and not fs) or f in fs, "optimal form mismatch")
            require(
                merge(parts0(len(qs)), edges)
                == merge(parts0(len(qs)), reference_edges(fs)),
                "swap mismatch",
            )
            form_count += len(fs)
        # Full one-multiplier closure census by both methods.
        successes = []
        for c in range(1, cap + 1):
            result = []
            for ref in (False, True):
                parts = parts0(len(qs))
                while len(parts) > 1:
                    ge = group_idems(es, parts, M)
                    edges = (
                        reference_edges(reference_forms(ge, M, H, c))
                        if ref
                        else balanced(ge, M, H, c)[1]
                    )
                    nxt = merge(parts, edges)
                    if nxt == parts:
                        break
                    parts = nxt
                result.append(parts)
            require(result[0] == result[1], "one-multiplier closure disagreement")
            if len(result[0]) == 1:
                successes.append(c)
        out.append(
            {
                **data,
                "group_counts": hist,
                "cap": cap,
                "least_root": r,
                "full_forms": form_count,
                "single_multiplier_successes": successes,
            }
        )
    require(
        out[0]["single_multiplier_successes"] == [15]
        and not out[1]["single_multiplier_successes"],
        "unexpected closure census",
    )
    for n in (4, 5, 7):
        qs = blocks(n, n)
        M, H = prod(qs), height(n)
        for ref in (False, True):
            parts, _ = closure(qs, M, H, ref)
            require(len(parts) > 1, "known solution excluded")
    return out


################################################################
def scan() -> dict[str, object]:
    """Compare closure methods and report the stalled prefixes."""
    rows: list[ScanRow] = []
    for s in range(8, 81):
        for y in primes(min(s, 31)):
            if y < 5:
                continue
            qs = blocks(s, y)
            require(qs == reference_blocks(s, y), "block disagreement")
            M = prod(qs)
            H = height(s)
            r = least_root(qs, M)
            require(r == reference_root(qs, M), "root disagreement")
            if r <= H:
                continue
            t, f = s, factorial(s)
            while f * (t + 1) < 4 * r * (r + 1):
                t += 1
                f *= t
            H = height(t)
            require(
                reference_height(t) == H and H < r <= reference_height(t + 1),
                "maximal endpoint disagreement",
            )
            cap = (M - 1) // (H + 1)
            if not 1 <= cap <= 3000:
                continue
            p, hist = closure(qs, M, H)
            pr, hr = closure(qs, M, H, True)
            require(p == pr and hist == hr, "complete closure disagreement")
            rows.append(
                {
                    "first": s,
                    "last": t,
                    "prime": y,
                    "blocks": len(qs),
                    "cap": cap,
                    "least_root": r,
                    "group_counts": hist,
                }
            )
    fail = [a for a in rows if a["group_counts"][-1] > 1]
    require(len(rows) == 401 and len(fail) == 11, "unexpected scan count")
    return {
        "scope": (
            "8<=s<=80, prime 5<=y<=min(s,31), exact last endpoint t>=s, 1<=cap<=3000"
        ),
        "cases": len(rows),
        "complete": len(rows) - len(fail),
        "stalled": len(fail),
        "stalled_cases": fail,
        "max_rounds": max(len(a["group_counts"]) - 1 for a in rows),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify a supplied certificate or run the contraction controls."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scan", action="store_true", help="run independent complete small scan"
    )
    parser.add_argument("--certificate", help="JSON single multiplier-list certificate")
    args = parser.parse_args()
    if args.certificate:
        with Path(args.certificate).open(encoding="utf-8") as f:
            data = json.load(f)
        print(json.dumps({"certified": data, "group_counts": verify(data)}))
        return
    start = perf_counter()
    result: dict[str, object] = {
        "demonstrations": controls(),
        "known_solution_controls": [4, 5, 7],
    }
    if args.scan:
        result["scan"] = scan()
    result["seconds"] = perf_counter() - start
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
