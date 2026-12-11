"""Finite diagnostics for the moving-coordinate projective count (not a proof)."""

# --- Imports --- #
import hashlib
import json
from collections.abc import Callable
from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
# (content, [(coefficient of x, coefficient of t, multiplicity), ...])
FORMS = [
    (1, [(1, -1, 1), (1, 1, 1)]),
    (6, [(2, -1, 2), (3, 1, 1)]),
    (-10, [(2, 3, 1), (3, 2, 2), (5, -1, 1)]),
    (1, [(1, 0, 3), (2, 1, 1)]),
]
PRIMES = (2, 3, 5, 7, 11)


# --- Helpers --- #


################################################################
def valuation(z: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    assert z
    k = 0
    while z % p == 0:
        k += 1
        z //= p
    return k


################################################################
def valuation_alt(z: int, p: int) -> int:
    """Measure valuation by testing increasing prime powers."""
    assert z
    z = abs(z)
    q, k = p, 0
    while q <= z and z % q == 0:
        q *= p
        k += 1
    return k


################################################################
def evaluate(c: int, fs: list[tuple[int, int, int]], x: int, t: int) -> int:
    """Evaluate a split binary form from its content and linear factors."""
    # Multiplicities are nonnegative, so each power is integral.
    value: int = c * prod((a * x + b * t) ** m for a, b, m in fs)
    return value


################################################################
# Use the supplied valuation throughout one deterministic pair stream.
def run(v: Callable[[int, int], int]) -> dict[str, object]:
    """Compute the determinant and ratio diagnostics with one valuation method."""
    forms: list[dict[str, object]] = []
    equal_direction: list[list[int | str]] = []
    digest = hashlib.sha256()
    for c, fs in FORMS:
        d = sum(m for _, _, m in fs)
        pts = [
            (x, t, evaluate(c, fs, x, t))
            for x in range(-12, 13)
            for t in range(1, 13)
            if evaluate(c, fs, x, t)
        ]
        rows = []
        for p in PRIMES:
            # Split primitive integer factors are already normalized at every p.
            A = v(c, p)
            B = max(v(a * f - b * e, p) for (a, b, _), (e, f, _) in combinations(fs, 2))
            Cp = A + d * B
            label_rows = []
            primitive_checks = pair_checks = grouped_checks = 0
            for x, t, z in pts:
                g = gcd(x, t)
                h = v(g, p)
                u, w = x // g, t // g
                levels = [v(a * u + b * w, p) for a, b, _ in fs]
                r = max(range(len(fs)), key=levels.__getitem__)
                m = fs[r][2]
                e = v(z, p)
                assert all(levels[j] <= B for j in range(len(fs)) if j != r)
                assert m * levels[r] >= e - d * h - Cp
                label_rows.append((x, t, e, h, r))
                primitive_checks += 1
            for (x, t, e, h, r), (y, u, f, k, s) in combinations(label_rows, 2):
                det = x * u - y * t
                if not det or r != s:
                    continue
                m = fs[r][2]
                # Exact same-label bound; negative lower bounds are permitted.
                loss = Cp + (d - 1) * (h + k)
                depth = v(det, p)
                assert m * (depth + loss) >= min(e, f)
                digest.update(f"{c},{fs},{p},{x},{t},{y},{u},{depth}\n".encode())
                pair_checks += 1
            # Distinct projective directions, common e, groups at this prime.
            by_direction: dict[Fraction, tuple[int, int, int, int, int]] = {}
            for row in label_rows:
                by_direction.setdefault(Fraction(row[0], row[1]), row)
            unique = list(by_direction.values())
            for cutoff in range(6):
                selected = [z for z in unique if z[2] >= cutoff]
                for r in [-1, *range(len(fs))]:
                    group = [z for z in selected if r < 0 or z[4] == r]
                    K = len(group)
                    if not K:
                        continue
                    observed = sum(
                        v(x * u - y * t, p)
                        for (x, t, _, _, _), (y, u, _, _, _) in combinations(group, 2)
                    )
                    gain = (Fraction(1, fs[r][2]) - Fraction(1, d)) if r >= 0 else 0
                    hsum = sum(z[3] for z in group)
                    lower = (
                        cutoff * (Fraction(K * K, d) - K + gain * K * K)
                        - Cp * K * (K - 1)
                        - 2 * (d - 1) * (K - 1) * hsum
                    )
                    assert 2 * observed >= lower
                    grouped_checks += 1
            rows.append(
                {
                    "p": p,
                    "B": B,
                    "point_checks": primitive_checks,
                    "pair_checks": pair_checks,
                    "group_checks": grouped_checks,
                }
            )
        forms.append({"degree": d, "content": c, "factors": fs, "rows": rows})
    # Exact control: repetitions at a one-step square ratio really occur.
    for n, m, t in [(8, 202, 22), (9, 606, 66)]:
        assert m * m - t * t == factorial(n)
        equal_direction.append([n, m, t, str(Fraction(m, t))])
    assert Fraction(202, 22) == Fraction(606, 66)
    # Finite check only, not a proof of Erdos-Selfridge.
    pairs = repeats = 0
    for n in range(2, 61):
        R = 1
        for j in range(n + 1, 61):
            R *= j
            square = isqrt(R) ** 2 == R
            assert not square or (j == n + 1 and isqrt(j) ** 2 == j)
            pairs += 1
            repeats += int(square)
    report: dict[str, object] = {"forms": forms, "equal_direction": equal_direction}
    report["ratio_controls"] = {
        "range": [2, 60],
        "pairs": pairs,
        "square_ratios": repeats,
    }
    report["pair_stream_sha256"] = digest.hexdigest()
    return report


# --- Entry point --- #
if __name__ == "__main__":
    first, second = run(valuation), run(valuation_alt)
    assert first == second
    print(
        json.dumps(
            {
                "scope": (
                    "split-form finite diagnostics only; not independent "
                    "mathematical review"
                ),
                "valuation_implementations_agree": True,
                **first,
            },
            indent=2,
            sort_keys=True,
        )
    )
