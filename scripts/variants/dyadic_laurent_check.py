"""Replay the finite checks in docs/research/2026-12-12-dyadic.md.

Run python3 scripts/variants/dyadic_laurent_check.py from the repository root.
This verifies two shift families and the length-48 tail certificate. It skips
the original prefix sieve and makes no search for new solutions.
"""

# --- Imports --- #
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path

import h3_laurent_certificates as laurent
from h3_laurent_certificates import require

# --- Configuration --- #
DATA = Path(__file__).resolve().parents[2] / "docs" / "data"

# -- Finite controls -- #
# At 232 the least minimizing u in Theorem 2 is 3, giving first equality at q=12.
LENGTHS = (*range(4, 129, 4), 232)
TAIL_TERMS = 16
LIFT_BITS = 5

# -- Section 7 -- #
LENGTH = 48
CUTOFF = 820_474
MODULUS = 128
COUNTS = (5, 17, 15, 17)


# --- Independent polynomial calculations --- #


################################################################
def parameters(k: int) -> tuple[int, int, int]:
    """Return r, h and d as in Theorem 1, including its base r=2."""
    require(k > 0 and k % 4 == 0, "expected a positive multiple of four")
    r = laurent.v2(k)
    h = k >> r
    return r, h, k // 2 - 3 * h + h.bit_count()


################################################################
def horner_shift(p: list[Q], a: int) -> list[Q]:
    """Expand p(a+X) in ascending order by repeated multiplication by a+X."""
    result = [p[-1]]
    for coefficient in reversed(p[:-1]):
        result.append(result[-1])
        for j in range(len(result) - 2, 0, -1):
            result[j] = a * result[j] + result[j - 1]
        result[0] = a * result[0] + coefficient
    return result


################################################################
def newton_series(shifts: tuple[int, ...], degree: int) -> list[Q]:
    """Compute s_j from 2S'/S = sum_i b_i/(1+b_i u) via Newton sums."""
    require(degree >= 0, "negative degree")
    series = [Q(1)]
    powers = []
    for j in range(1, degree + 1):
        powers.append((-1) ** (j - 1) * sum(b**j for b in shifts))
        total = sum((p * series[j - i] for i, p in enumerate(powers, 1)), Q(0))
        series.append(total / (2 * j))
    return series


################################################################
def series_pair(shifts: tuple[int, ...]) -> tuple[list[Q], list[Q]]:
    """Compare the square-root recurrence with logarithmic differentiation."""
    k = len(shifts)
    product = [Q(1)]
    for b in shifts:
        product = laurent.mul(product, [Q(b), Q(1)])
    # Multiplication by X^(2q) brings q tail terms into the polynomial part.
    padded = [Q(0)] * (2 * TAIL_TERMS) + product
    direct = laurent.sqrt_part(padded, Q(1))[::-1]
    newton = newton_series(shifts, k // 2 + TAIL_TERMS)
    require(direct == newton, f"series mismatch at k={k}")
    return direct, newton


# --- Dyadic coefficients and local gaps --- #


################################################################
def tail_minimum(r: int, h: int, weight: int) -> tuple[int, int]:
    """Return the weighted Delta and its first minimizer in Section 4."""
    require(r >= 2 and weight >= 0, "invalid tail parameters")
    slope = (1 + weight) * (1 << (r - 1)) - 3
    require(slope > 0 and h > 0 and h % 2 == 1, "invalid tail parameters")
    # Beyond s_2(h+1), the linear term plus one beats the value at u=1.
    return min(
        (slope * u + (h + u).bit_count() - h.bit_count(), u)
        for u in range(1, (h + 1).bit_count() + 1)
    )


################################################################
def check_tails(tail: list[Q], r: int, h: int, d: int) -> None:
    """Check divisibility and any predicted first equality in the given prefix."""
    for weight in (1,) if r == 2 else (0, 1):
        delta, u = tail_minimum(r, h, weight)
        limit = (1 if r == 2 else r) + weight
        bound = d + min(delta, limit)
        scaled = [c * Q(2) ** (weight * q - bound) for q, c in enumerate(tail, 1)]
        values = laurent.integer_poly(scaled)
        if delta < limit:
            first = next((q for q, c in enumerate(values, 1) if c % 2), None)
            # Fix: the first equality can lie beyond the computed prefix.
            # Requiring it there rejected valid tails, for example at k=2008.
            expected = u << (r - 1)
            require(
                first == (expected if expected <= len(values) else None),
                f"wrong first equality at r={r}, h={h}",
            )


################################################################
def check_series(shifts: tuple[int, ...]) -> list[Q]:
    """Check (1) for one list, including every start class, and its finite tail."""
    k = len(shifts)
    r, h, d = parameters(k)
    require(all(type(b) is int for b in shifts), "noninteger shift")
    counts = Counter(b % (1 << r) for b in shifts)
    require(len(counts) == 1 << r and set(counts.values()) == {h}, "uneven residues")
    direct, newton = series_pair(shifts)
    m = k // 2
    step = 1 << (r - 2)
    if r >= 3:
        laurent.integer_poly(direct)
    # A shift by step translates T by 1, preserving 1+T+T^2 modulo two.
    for a in range(step):
        expanded = laurent.shift(direct[m::-1], Q(a), Q(step))
        translated = horner_shift(newton[m::-1], a)
        require(
            expanded == [c * step**i for i, c in enumerate(translated)],
            f"shift mismatch at k={k}, a={a}",
        )
        scaled = laurent.integer_poly(laurent.scale(expanded, Q(2) ** -d))
        require(
            [x % 2 for x in scaled] == [1, 1, 1] + [0] * (m - 2),
            f"wrong normalized polynomial at k={k}, a={a}",
        )
    check_tails(direct[m + 1 :], r, h, d)
    return direct


################################################################
def local_root(product: int, bits: int) -> int:
    """Solve u=P/8-2u^2 by contraction and certify Y=1+4u one bit further."""
    require(product % 8 == 0 and bits >= 2, "invalid local square-root input")
    u = 0
    for _ in range(bits - 2):
        u = (product // 8 - 2 * u**2) % (1 << (bits - 2))
    y = 1 + 4 * u
    require((y * y - product - 1) % (1 << (bits + 1)) == 0, "incoherent root")
    return y


################################################################
def check_isometry(k: int, polynomial: list[int]) -> None:
    """Test (5) on both signs for all classes, lifts and pairs of lifts."""
    require(k >= 8 and k % 8 == 0, "expected a positive multiple of eight")
    r, _, d = parameters(k)
    step = 1 << (r - 1)
    lifts = 1 << LIFT_BITS
    bits = d + 1 + LIFT_BITS
    modulus = 1 << bits
    for a in range(step):
        starts = range(a - step * lifts, a + step * lifts, step)
        roots = [local_root(prod(range(b, b + k)), bits) for b in starts]
        values = [laurent.horner(polynomial, b, modulus) for b in starts]
        for sign in (-1, 1):
            gaps = [
                (x - sign * y) % modulus for x, y in zip(values, roots, strict=True)
            ]
            require(gaps[:lifts] == gaps[lifts:], "inconsistent lift representatives")
            target = range((1 << d) - sign, modulus, 1 << (d + 1))
            require(set(gaps) == set(target), f"incomplete gap image at k={k}")
            for i, j in combinations(range(lifts), 2):
                distance = laurent.v2(abs(gaps[i] - gaps[j]))
                require(distance == d + 1 + laurent.v2(j - i), "gap isometry failed")


################################################################
def check_controls() -> None:
    """Use consecutive and signed nonconsecutive representatives, allowing repeats."""
    for k in LENGTHS:
        series = check_series(tuple(range(k)))
        modulus = k & -k
        shifted = tuple(
            i % modulus + (-modulus if i % 2 else modulus) for i in range(k)
        )
        check_series(shifted)
        if k % 8 == 0:
            check_isometry(k, laurent.integer_poly(series[k // 2 :: -1]))
        if k == 56:
            midpoint, tail = laurent.integer_poly([series[28], series[32]])
            require(
                (laurent.v2(abs(midpoint)), laurent.v2(abs(tail))) == (10, 9),
                "missing counterexample at k=56",
            )


# --- Length-48 certificate --- #


################################################################
def check_congruences(data: laurent.Certificate) -> None:
    """Verify (6) at k=48 and the residue of M on the odd squares."""
    r, h, d = parameters(LENGTH)
    delta, _ = tail_minimum(r, h, 1)
    bound = min(LENGTH // 2 - 1, d + r + 1, d + delta)
    require((d, bound, data["D"]) == (17, 22, 1), "unexpected dyadic parameters")
    correction = laurent.integer_poly([data["C"]]) + data["H"][1:]
    require(data["H"][0] == 0, "nonzero H constant")
    require(all(c % (1 << bound) == 0 for c in correction), "wrong H+C modulus")
    require(
        [laurent.v2(abs(c)) for c in correction] == [26, 26, 25, 25],
        "wrong H+C valuations",
    )
    multiplier = data["M"]
    require(
        [x % MODULUS for x in multiplier] == [22, 120, 61, 94, 87],
        "wrong multiplier residues",
    )
    expanded = laurent.shift(list(map(Q, multiplier)), Q(1), Q(8))
    # One extra bit distinguishes the guaranteed modulus from a stronger one.
    require(
        [x % (2 * MODULUS) for x in expanded] == [128, 64, 64, 0, 0], "wrong M(1+8z)"
    )
    odds = range(1, 2 * MODULUS, 2)
    residues = {laurent.horner(multiplier, t * t, 2 * MODULUS) for t in odds}
    require(residues == {0, MODULUS}, "wrong odd-square image")


################################################################
def inequalities(data: laurent.Certificate) -> tuple[list[Q], ...]:
    """Return M, V, -E and E+256V in the note's order."""
    v, e = data["V"], data["E"]
    return (
        list(map(Q, data["M"])),
        v,
        laurent.scale(e, Q(-1)),
        laurent.add(e, v, 2 * MODULUS),
    )


################################################################
def check_cutoff(first: laurent.Certificate, second: laurent.Certificate) -> None:
    """Check all shifted signs and witness the failure one start earlier."""
    for start in (CUTOFF, CUTOFF - 1):
        center = (2 * start + LENGTH - 1) ** 2
        direct = [laurent.shift(p, Q(center)) for p in inequalities(first)]
        horner = [horner_shift(p, center) for p in inequalities(second)]
        require(direct == horner, "shifted certificate mismatch")
        require(tuple(map(len, direct)) == COUNTS, "incorrect coefficient counts")
        m, v, neg_e, last = direct
        if start == CUTOFF:
            require(all(min(p) > 0 for p in direct), "shifted positivity failed")
            require(neg_e[0] > MODULUS * v[0], "old denominator already sufficient")
        else:
            # E+256V+128^2 < 0 is equivalent to (V+128)^2 < M^2 F.
            require(
                m[0] > 0 and v[0] > 0 and last[0] < -(MODULUS**2), "bad predecessor"
            )


################################################################
def verify_certificate(data_dir: Path) -> str:
    """Match the retained algebra hash and independently verify the shorter tail."""
    rows = laurent.read_certificate_inputs(data_dir / "h3-laurent-input-01.json")
    inputs = [row for row in rows if row["k"] == LENGTH]
    require(len(inputs) == 1 and inputs[0]["A"] == 1_000_000, "wrong length-48 row")
    summary_path = data_dir / "h3-laurent-verification-summary.json"
    summary: object = json.loads(summary_path.read_text(encoding="utf-8"))
    if not isinstance(summary, list):
        raise ValueError("invalid verification summary")
    matches = [r for r in summary if isinstance(r, dict) and r.get("k") == LENGTH]
    require(len(matches) == 1, "missing or duplicate length-48 summary")
    q = inputs[0]["q"]
    reference = matches[0]
    require(
        all(type(reference.get(key)) is int for key in ("k", "A", "degree"))
        and reference["A"] == inputs[0]["A"]
        and reference["degree"] == len(q) - 1,
        "inconsistent summary parameters",
    )
    first = laurent.certify(LENGTH, CUTOFF, q, "A")
    second = laurent.certify(LENGTH, CUTOFF, q, "B")
    require(
        first["digest"] == second["digest"] == reference.get("algebra_sha256"),
        "algebra digest mismatch",
    )
    for data in (first, second):
        require(data["M"] == q, "rescaled multiplier")
        check_congruences(data)
    check_cutoff(first, second)
    return first["digest"]


# --- Entry point --- #


################################################################
def main() -> None:
    """Print a short report only after all finite checks succeed."""
    digest = verify_certificate(DATA)
    check_controls()
    print(
        f"k=48 A={CUTOFF} positive counts={COUNTS} predecessor fails, SHA-256={digest}"
    )
    print(f"k=4,8,...,128 and 232, two shift families, q=1..{TAIL_TERMS}")
    print(f"8|k, consecutive shifts, both signs, {LIFT_BITS} lift bits per class")
    print("k=56 v2(s_28)=10, v2(s_32)=9")


if __name__ == "__main__":
    main()
