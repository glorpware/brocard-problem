"""Independent reduced-form controls for unramified conductor profiles."""

# --- Imports --- #
import json
from functools import lru_cache
from math import gcd, isqrt, lcm
from pathlib import Path

from audit import cf, leg, power, primes, strip, val

# --- Types --- #

type Pair = tuple[int, int]

# --- Helpers --- #


################################################################
@lru_cache(None)
def class_count(D: int, f: int) -> Pair:
    """Count narrow classes and reduced states for conductor f."""
    M = D * f * f
    root = isqrt(M)
    succ = {}
    for a in range(1, 2 * root + 1):
        for b in range(max(1, abs(root - a)), root + 1):
            t = M - b * b
            if t % a or gcd(a, 2 * b, t // a) != 1:
                continue
            if (a + b) ** 2 <= M or (a > b and (a - b) ** 2 >= M):
                continue
            c = a * ((b + root) // a) - b
            assert (M - c * c) % a == 0
            succ[a, b] = ((M - c * c) // a, c)
    assert succ
    assert set(succ) == set(succ.values())
    unseen, H = set(succ), 0
    while unseen:
        start = z = next(iter(unseen))
        while z in unseen:
            unseen.remove(z)
            z = succ[succ[z]]
        assert z == start
        H += 1
    return H, len(succ)


################################################################
def controls() -> dict[str, object]:
    """Cross-check conductor towers and products of distinct primes."""
    orders = set()
    checks = []
    candidates = [(6, 2, 5), (6, 2, 7), (30, 2, 7), (7, 1, 3), (7, 2, 3), (5, 1, 11)]
    for D in range(2, 100):
        if D % 5 == 0 or any(D % (p * p) == 0 for p in primes(isqrt(D))):
            continue
        u, _ = cf(D, 5**4, 10000)
        r = strip(u, D, 5, (5 - leg(D, 5)) // 2)
        z = power(u, r, D, 5**4)[1]
        if z % 25 == 0 and z % 125 != 0:
            candidates.append((D, 1, 5))
            break
    else:
        raise AssertionError("no depth-two test")
    for D, f, q in candidates:
        mod = f * q**5
        u, _ = cf(D, mod, 10000)
        h = 1 if f == 1 else strip(u, D, f, 6)
        a, y = power(u, h, D, mod)
        assert y % f == 0
        beta = (a, y // f)
        F = D * f * f
        r = strip(beta, F, q, (q - leg(D, q)) // 2)
        z = power(beta, r, F, q**5)[1]
        assert z % q == 0
        assert z != 0
        b = val(z, q)
        H0, _ = class_count(D, f)
        orders.add((D, f))
        vals = []
        for j in range(1, 4):
            t = strip(beta, F, q**j, ((q - leg(D, q)) // 2) * q ** (j - 1))
            assert t == r * q ** max(j - b, 0)
            H, _ = class_count(D, f * q**j)
            orders.add((D, f * q**j))
            assert H * r == H0 * (q - leg(D, q)) * q ** min(j - 1, b - 1)
            vals.append(H)
        checks.append({"D": D, "f": f, "q": q, "r": r, "b": b, "H0": H0, "H": vals})
    mixed = []
    for D, f, q, ell in [(6, 2, 5, 7), (7, 1, 3, 5), (5, 1, 3, 7)]:
        mod = f * q * ell
        u, _ = cf(D, mod, 10000)
        h = 1 if f == 1 else strip(u, D, f, 6)
        a, y = power(u, h, D, mod)
        beta = (a, y // f)
        F = D * f * f
        rq = strip(beta, F, q, (q - leg(D, q)) // 2)
        rl = strip(beta, F, ell, (ell - leg(D, ell)) // 2)
        H0, _ = class_count(D, f)
        H, _ = class_count(D, f * q * ell)
        orders.update(((D, f), (D, f * q * ell)))
        assert H * lcm(rq, rl) == H0 * (q - leg(D, q)) * (ell - leg(D, ell))
        mixed.append(
            {"D": D, "f": f, "q": q, "l": ell, "rq": rq, "rl": rl, "H0": H0, "H": H}
        )
    return {
        "towers": checks,
        "mixed": mixed,
        "orders": len(orders),
        "reduced_states": sum(class_count(D, f)[1] for D, f in orders),
    }


if __name__ == "__main__":
    import sys

    data = controls()
    Path(sys.argv[1]).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    print(json.dumps(data, sort_keys=True))
