"""Finite diagnostics for the variable-modulus packing draft.

All tests use exact integers or fractions; none substitutes for the proof.
Run with python3 -I scripts/analysis/check_variable_modulus.py.
"""

# --- Imports --- #
from fractions import Fraction as Q
from itertools import combinations, pairwise, product
from math import factorial, gcd, isqrt, prod

# --- Helpers --- #


################################################################
def require(condition: bool) -> None:
    """Raise on failed diagnostics even with assertions disabled."""
    if not condition:
        raise ValueError("finite diagnostic failed")


################################################################
def blocks(n: int) -> dict[int, int]:
    """Factor n! divided by four into its full prime powers."""
    value = factorial(n) // 4
    out = {}
    for p in range(2, n + 1):
        q = 1
        while value % p == 0:
            value //= p
            q *= p
        if q > 1:
            out[p] = q
    require(value == 1)
    return out


################################################################
def crt_roots(qs: dict[int, int]) -> list[int]:
    """Construct all roots of x(x + 1) by independent block assignments."""
    modulus = prod(qs.values())
    return sorted(
        sum(
            r * (modulus // q) * pow(modulus // q, -1, q)
            for q, r in zip(qs.values(), residues, strict=False)
        )
        % modulus
        for residues in product(*[(0, q - 1) for q in qs.values()])
    )


################################################################
def arithmetic() -> tuple[int, int]:
    """Check block agreements across pairs of factorial moduli."""
    bs = {n: blocks(n) for n in range(4, 13)}
    rs = {n: crt_roots(bs[n]) for n in bs}
    pairs = 0
    for i, j in combinations(bs, 2):
        ti = factorial(i) // 4
        require(all(bs[j][p] % q == 0 for p, q in bs[i].items()))
        for x, y in product(rs[i], rs[j]):
            same = prod(q for p, q in bs[i].items() if (x % p == 0) == (y % p == 0))
            require(same == gcd(ti, x - y))
            pairs += 1
    signed = 0
    known = {}
    for n in range(4, 101):
        m = isqrt(factorial(n) + 1)
        if m * m == factorial(n) + 1:
            a = (m - 1) // 2
            known[n] = (a, -a - 1)
    require(sorted(known) == [4, 5, 7])
    for i, j in combinations(known, 2):
        ti, tj = factorial(i) // 4, factorial(j) // 4
        for x, y in product(known[i], known[j]):
            require(x != y and (x - y) ** 2 <= 16 * tj)
            require(gcd(ti, x - y) ** 2 <= 16 * tj)
            signed += 1
    return pairs, signed


################################################################
def kernel(d: Q, w: Q, h: Q) -> Q:
    """Weight the overlap of windows by the signed distance factor."""
    d = abs(d)
    return (w - d) * max(Q(0), h - d)


################################################################
def sweep(xs: tuple[Q, ...], w: Q, h: Q) -> Q:
    # Directly integrate the weighted pair-distance expression on each
    # interval of window starts where the active point set is constant.
    """Integrate pair contributions between changes in window membership."""
    edges = sorted({z for x in xs for z in (x - h, x)})
    total = Q(0)
    for lo, hi in pairwise(edges):
        mid = (lo + hi) / 2
        active = sorted(x for x in xs if mid <= x <= mid + h)
        k = len(active)
        dist = 2 * sum((2 * i - k + 1) * x for i, x in enumerate(active))
        total += (hi - lo) * (w * k * k - dist)
    return total


################################################################
def energies() -> tuple[int, int]:
    """Compare direct, swept and periodic energies on finite grids."""
    checked = 0
    neg = 0
    for w in (Q(1), Q(2), Q(5, 2)):
        h = 3 * w / 2
        area = h * h * (w - h / 3)
        grid = tuple(Q(i, 2) for i in range(12))
        for k in range(1, 5):
            for xs in combinations(grid, k):
                span = xs[-1] - xs[0]
                direct = sum(kernel(x - y, w, h) for x in xs for y in xs)
                require(direct == sweep(xs, w, h))
                # Allow equality in the period margin: kernel vanishes at h.
                period = span + h
                periodic = sum(
                    kernel(x - y + shift * period, w, h)
                    for x in xs
                    for y in xs
                    for shift in (-1, 0, 1)
                )
                require(periodic == direct)
                require(period * direct >= area * k * k)
                distance = sum(abs(x - y) for x in xs for y in xs)
                telescoped = 2 * sum(
                    i * (k - i) * (xs[i] - xs[i - 1]) for i in range(1, k)
                )
                require(distance == telescoped <= 2 * (k * k // 4) * span)
                neg += int(any(kernel(x - y, w, h) < 0 for x in xs for y in xs))
                checked += 1
    require(neg > 0)
    # Missing period margin gives a spurious wrap contribution.
    require(kernel(Q(5), Q(2), Q(3)) == 0)
    require(kernel(Q(5) - 6, Q(2), Q(3)) == 2)
    # Width above 3W makes the zero-frequency integral negative.
    require(Q(4) ** 2 * (1 - Q(4) / 3) < 0)
    return checked, neg


################################################################
def primitive(t: Q, w: Q, h: Q) -> Q:
    """Evaluate the odd first primitive of the window kernel."""
    x = min(abs(t), h)
    value = w * h * x - (w + h) * x * x / 2 + x**3 / 3
    return value if t >= 0 else -value


################################################################
def second_primitive(t: Q, w: Q, h: Q) -> Q:
    """Evaluate the even second primitive of the window kernel."""
    x = min(abs(t), h)
    return (
        w * h * x * x / 2
        - (w + h) * x**3 / 6
        + x**4 / 12
        + (abs(t) - x) * primitive(x, w, h)
    )


################################################################
def continuous() -> int:
    # Exact signed energies of atoms minus a piecewise constant density.
    """Check signed energies for atoms and piecewise constant densities."""
    checked = 0
    intervals = [(Q(-1), Q(1)), (Q(0), Q(5, 2)), (Q(2), Q(4))]
    for w in (Q(1), Q(2), Q(5, 2)):
        h = 3 * w / 2
        for xs in combinations(tuple(Q(i, 2) for i in range(7)), 3):
            weights = (Q(1, 2), Q(1), Q(3, 2))
            atom = sum(
                a * b * kernel(x - y, w, h)
                for x, a in zip(xs, weights, strict=False)
                for y, b in zip(xs, weights, strict=False)
            )
            for coeff in product((-1, 0, 1), repeat=3):
                mixed = sum(
                    a * z * (primitive(x - lo, w, h) - primitive(x - hi, w, h))
                    for x, a in zip(xs, weights, strict=False)
                    for (lo, hi), z in zip(intervals, coeff, strict=False)
                )
                bulk = sum(
                    z
                    * v
                    * (
                        second_primitive(b - c, w, h)
                        - second_primitive(a - c, w, h)
                        - second_primitive(b - d, w, h)
                        + second_primitive(a - d, w, h)
                    )
                    for (a, b), z in zip(intervals, coeff, strict=False)
                    for (c, d), v in zip(intervals, coeff, strict=False)
                )
                require(atom - 2 * mixed + bulk >= 0)
                checked += 1
    return checked


if __name__ == "__main__":
    pairs, signed = arithmetic()
    count, negative = energies()
    print(f"CRT assignment pairs: {pairs}; actual signed pairs: {signed}")
    print(
        f"exact rational kernel configurations: {count}; "
        f"negative-lobe configurations: {negative}"
    )
    print(f"exact atom-minus-density energies: {continuous()}")
    print("period-margin and excessive-width failure controls: passed")
