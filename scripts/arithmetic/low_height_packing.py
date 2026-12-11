#!/usr/bin/env python3
"""Exact dual CRT and integer packing checks; no floating-point comparisons."""

# --- Imports --- #
import json
from collections import defaultdict
from hashlib import sha256
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
LAST = 48
CAPS = ("unit", "polynomial4", "binary1", "binary2", "binary4", "dense")


# --- Arithmetic checks --- #
################################################################
def require(ok: object, tag: object) -> None:
    """Reject a failed check with its case identifier."""
    if not ok:
        raise ArithmeticError(tag)


################################################################
def prime_blocks(n: int) -> list[tuple[int, int]]:
    """Build prime powers from factorial valuations."""
    out = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        a = 0
        z = n
        while z:
            z //= p
            a += z
        out.append((p, p ** (a - 2 * (p == 2))))
    return out


################################################################
def factor_reference(n: int) -> list[tuple[int, int]]:
    """Accumulate the blocks by factoring each integer."""
    counts: defaultdict[int, int] = defaultdict(int)
    for i in range(2, n + 1):
        d, x = 2, i
        while d * d <= x:
            while x % d == 0:
                counts[d] += 1
                x //= d
            d += 1
        if x > 1:
            counts[x] += 1
    counts[2] -= 2
    return sorted((p, p**e) for p, e in counts.items() if e > 0)


################################################################
def roots_merge(blocks: list[tuple[int, int]]) -> list[int]:
    """Merge roots one block at a time."""
    roots, m = [0], 1
    for _, q in blocks:
        inv = pow(m, -1, q)
        roots = [r + m * (((s - r) * inv) % q) for r in roots for s in (0, q - 1)]
        m *= q
    return sorted(roots)


################################################################
def inverse_euclid(a: int, q: int) -> int:
    """Compute a modular inverse by Euclidean division."""
    x0, x1, b = 1, 0, q
    while b:
        k, r = divmod(a, b)
        a, b, x0, x1 = b, r, x1, x0 - k * x1
    require(a == 1, "coprime blocks")
    return x0 % q


################################################################
def roots_idempotents(blocks: list[tuple[int, int]], m: int) -> list[int]:
    """Construct roots as sums of CRT idempotents."""
    roots = [0]
    for _, q in reversed(blocks):
        c = (m // q) * inverse_euclid(m // q, q)
        roots = roots + [(r - c) % m for r in roots]
    return sorted(roots)


################################################################
def cap(name: str, n: int, m: int, r: int) -> int:
    """Clamp a named height threshold below the modulus."""
    z = {
        "unit": 1,
        "polynomial4": n**4,
        "binary1": 2**n,
        "binary2": 2 ** (2 * n),
        "binary4": 2 ** (4 * n),
        "dense": max(1, m // 2**r),
    }[name]
    # A single canonical period suffices at this cap.
    return int(min(z, m - 1))


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare root lists and verify all packing inequalities."""
    data = {}
    stats: defaultdict[str, int] = defaultdict(int)
    digest = sha256()
    for n in range(4, LAST + 1):
        b = prime_blocks(n)
        m = factorial(n) // 4
        require(b == factor_reference(n) and prod(q for _, q in b) == m, (n, "blocks"))
        r = roots_merge(b)
        s = roots_idempotents(b, m)
        require(r == s and len(set(r)) == 2 ** len(b), (n, "roots"))
        require(all(x * (x + 1) % m == 0 for x in r), (n, "divisibility"))
        if n <= 9:
            require(r == [x for x in range(m) if x * (x + 1) % m == 0], (n, "literal"))
            stats["literal_moduli"] += 1
        stats["moduli"] += 1
        stats["canonical_roots"] += len(r)
        digest.update((str(n) + ":" + ",".join(map(str, r)) + "\n").encode())
        cs = {}
        for name in CAPS:
            qmax = cap(name, n, m, len(b))
            # Independent selections: height (method A) and quotient (method B).
            h = (isqrt(4 * qmax * m + 1) - 1) // 2
            first = [x for x in r if 0 < x <= h]
            second = [x for x in s if x > 0 and x * (x + 1) // m <= qmax]
            require(first == second, (n, name, "height"))
            exact = []
            for x in first:
                q = x * (x + 1) // m
                coprime = gcd(q, 4 * m) == 1
                independent = all(x * (x + 1) % (m * p) != 0 for p, _ in b)
                require(coprime == independent, (n, name, x, "exact"))
                stats["valuation_tests"] += 1
                if coprime:
                    exact.append(x)
            stats["cap_cases"] += 1
            cs[name] = (qmax, first, exact)
        data[n] = (m, b, cs)
    repeats = defaultdict(set)
    poly_repeats = defaultdict(set)
    for n, (_m, _b, cs) in data.items():
        for _, _, xs in cs.values():
            for x in xs:
                repeats[x].add(n)
        for x in cs["polynomial4"][1]:
            poly_repeats[x].add(n)
    for x, ns in repeats.items():
        indices = sorted(ns)
        require(
            len(indices) <= 2
            and (
                len(indices) == 1
                or (
                    indices[1] == indices[0] + 1
                    and all(indices[1] % d for d in range(2, isqrt(indices[1]) + 1))
                )
            ),
            ("exact multiplicity", x, indices),
        )
    for x, ns in poly_repeats.items():
        require(len(ns) <= 4, ("polynomial multiplicity", x, ns))
    stats["distinct_exact_roots"] = len(repeats)
    stats["repeated_exact_roots"] = sum(len(ns) > 1 for ns in repeats.values())
    stats["max_exact_multiplicity"] = max(map(len, repeats.values()), default=0)
    stats["max_poly4_multiplicity"] = max(map(len, poly_repeats.values()), default=0)
    require({6, 7} <= repeats[35], "Brown recurrence 71")
    # Exact packing across windows, treating duplicate roots only once.
    for n, (m, b, _) in data.items():
        for width in (0, 1, 2, 4):
            end = n + width
            if end > LAST:
                continue
            for name in CAPS:
                stats["window_cases"] += 1
                V = max(
                    4 * data[j][0] * data[j][2][name][0] + 1 for j in range(n, end + 1)
                )
                X = {x for j in range(n, end + 1) for x in data[j][2][name][1]}
                Y = sorted(x if x % 2 == 0 else -x - 1 for x in X)
                require(
                    len(Y) == len(X)
                    and all(y * (y + 1) % m == 0 and y % b[0][1] == 0 for y in Y),
                    ("orientation", n, end, name),
                )
                if len(Y) >= 2:
                    require((Y[-1] - Y[0]) ** 2 <= V, ("diameter", n, end, name))
                a = 1
                for k, (_, q) in enumerate(b, 1):
                    a *= q
                    if a * m <= V:
                        continue
                    stats["eligible_prefixes"] += 1
                    g = defaultdict(list)
                    for y in Y:
                        sig = tuple(y % d == 0 for _, d in b[:k])
                        g[sig].append(y)
                    require(
                        len(g) <= 2 ** (k - 1), ("prefix group count", n, end, name, k)
                    )
                    for ys in g.values():
                        t = len(ys)
                        stats["nonempty_groups"] += 1
                        stats["maximum_group_size"] = max(
                            stats["maximum_group_size"], t
                        )
                        if t < 2:
                            continue
                        stats["multiroot_groups"] += 1
                        P = t * (t - 1) // 2
                        c = (t - 1) ** 2 // 4
                        require(
                            a**t * m ** (t - 2) <= V ** (t - 1),
                            ("gram", n, end, name, k, t),
                        )
                        require(
                            a ** (2 * (P - c)) * m ** (2 * c) <= V**P,
                            ("parity bound", n, end, name, k, t),
                        )
                        if t % 2:
                            stats["odd_multiroot_groups"] += 1
                        # Direct pair-product route (different proof), bounded cost.
                        if t <= 64:
                            D = prod(
                                ys[j] - ys[i] for i in range(t) for j in range(i + 1, t)
                            )
                            z = a ** (P - c) * m**c
                            require(
                                D % z == 0 and D * D <= V**P,
                                ("vandermonde", n, end, name, k, t),
                            )
                            stats["pair_product_groups"] += 1
    examples = {}
    for n in (4, 5, 6, 7, 8, 12, 20, 30, 40, 48):
        m, b, cs = data[n]
        examples[str(n)] = {
            name: {"all": len(xs), "exact": len(es)} for name, (_, xs, es) in cs.items()
        }
    # Synthetic odd group: B=3*5*7; scaled representatives 0,3,10.
    a, m, ys = 128, 128 * 105, [0, 384, 1280]
    require(all(y * (y + 1) % m == 0 and y % a == 0 for y in ys), "synthetic odd group")
    V = (ys[-1] - ys[0]) ** 2
    D = prod(ys[j] - ys[i] for i in range(3) for j in range(i + 1, 3))
    require(
        a * m > V and D % (a**2 * m) == 0 and a**4 * m**2 <= V**3, "synthetic parity"
    )
    v0 = (4 * a) ** 2
    require(a**3 * m <= v0**2 and a**4 * m**2 > v0**3, "strict parity improvement")
    synthetic = {
        "M": m,
        "A": a,
        "roots": ys,
        "diameter_squared": V,
        "gram_only_false_positive_diameter": 4 * a,
    }
    report = {
        "n_min": 4,
        "n_max": LAST,
        "caps": list(CAPS),
        "stats": dict(stats),
        "synthetic_odd_group": synthetic,
        "root_sequence_sha256": digest.hexdigest(),
        "selected_counts": examples,
        "scope": "Caps clamped at M-1; literal roots checked only through "
        "n=9. All integer comparisons exact.",
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
