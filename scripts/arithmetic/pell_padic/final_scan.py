"""Replay the triadic census, add independent dyadic and quintic checks."""

# --- Imports --- #
import json
import subprocess
import sys
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
from typing import TypedDict

from measure_scan import kronecker, measure, parameters
from padic_scan import (
    disc,
    interpolation,
    prime_factors,
    require,
    val,
)

# --- Types --- #

type Pair = tuple[int, int]


################################################################
class NarrowClasses(TypedDict):
    """Class count and reduced-form cycles for one discriminant."""

    disc: int
    hplus: int
    cycles: list[list[Pair]]


# --- Helpers --- #


################################################################
def vp_factorial(n: int, p: int) -> int:
    """Compute the valuation of n! at p."""
    e = 0
    while n:
        n //= p
        e += n
    return e


################################################################
def verify_factorial(n: int, D: int, K: int, c: int, lo: int, hi: int) -> None:
    """Check the factorial decomposition and both height endpoints."""
    F = factorial(n)
    x = F
    d = 1
    for p in range(2, n + 1):
        if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            continue
        while x % (p * p) == 0:
            x //= p * p
        if x % p == 0:
            x //= p
            d *= p
    require(x == 1 and d == D, "factorial split mismatch")
    require(c == isqrt(D) + 1 and 0 <= K <= F.bit_length(), "invalid height parameters")
    from math import comb

    ################################################################
    def T(j: int) -> int:
        """Evaluate the Chebyshev polynomial at c by binomial expansion."""
        return sum(
            comb(j, 2 * i) * c ** (j - 2 * i) * (c * c - 1) ** i
            for i in range(j // 2 + 1)
        )

    require(
        T(K) == lo and T(K + 1) == hi and lo * lo <= F + 1 < hi * hi, "height mismatch"
    )


################################################################
def alt_direct(delta: int, p: int, t: int, exe: str) -> int:
    """Recompute the direct measure using another auxiliary integer."""
    args = parameters(delta, p, t)
    F = args[2] * args[3]
    c = args[-1] + 1
    while gcd(c, F) != 1 or kronecker(delta, c) != -1:
        c += 1
    args[-1] = c
    return int(
        subprocess.check_output(
            [exe, "direct"], input=" ".join(map(str, args)) + "\n", text=True
        )
    )


################################################################
def narrow(delta: int) -> NarrowClasses:
    """Enumerate reduced forms twice and count proper cycles."""
    root = isqrt(delta)
    states: dict[Pair, Pair] = {}

    ################################################################
    def add(a: int, b: int) -> None:
        """Record the successor of a primitive reduced form."""
        r = delta - b * b
        if (
            r % (4 * a)
            or gcd(a, b, r // (4 * a)) != 1
            or (2 * a + b) ** 2 <= delta
            or (2 * a > b and (2 * a - b) ** 2 >= delta)
        ):
            return
        k = (b + root) // (2 * a)
        nb = 2 * a * k - b
        na = (delta - nb * nb) // (4 * a)
        states[a, b] = na, nb

    for a in range(1, root + 1):
        for b in range(root + 1):
            add(a, b)
    original = states.copy()
    states.clear()
    for b in range(root + 1):
        r = delta - b * b
        if r % 4 == 0:
            for a in range(1, isqrt(r // 4) + 1):
                if (r // 4) % a == 0:
                    add(a, b)
                    add(r // (4 * a), b)
    require(
        original == states and set(states) == set(states.values()),
        "reduced state mismatch",
    )

    ################################################################
    def orbits(step: int) -> list[list[Pair]]:
        """Partition reduced forms into cycles of the requested step."""
        unseen = set(states)
        result = []
        while unseen:
            x = min(unseen)
            cur = x
            cycle = []
            while cur in unseen:
                unseen.remove(cur)
                cycle.append(cur)
                cur = states[cur]
                if step == 2:
                    cur = states[cur]
            require(cur == x, "not cycle")
            result.append(cycle)
        return result

    cycles = orbits(1)
    two = orbits(2)
    h = sum(1 if len(c) % 2 else 2 for c in cycles)
    require(h == len(two), "class counts disagree")
    return {"disc": delta, "hplus": h, "cycles": cycles}


################################################################
class CensusRow(TypedDict):
    """Fields checked against the factorial and the triadic measure."""

    n: int
    D: int
    delta: int
    v: int
    K: int
    c: int
    T_K: str
    T_K1: str
    residues: list[list[int]]
    ell: int | None
    loss: int | None
    B: int | None
    excluded: bool


################################################################
def validate_census(rows: list[CensusRow]) -> None:
    """Reconstruct every input to the triadic exclusion from the archived residues."""
    # Fix: an empty residue list could bypass every measure check while a forged
    # divisor still excluded the index. Check the complete census before replay.
    require([row["n"] for row in rows] == list(range(4, 56)), "incomplete census")
    for row in rows:
        verify_factorial(
            row["n"], row["D"], row["K"], row["c"], int(row["T_K"]), int(row["T_K1"])
        )
        require(row["delta"] == disc(row["D"]), "census discriminant mismatch")
        depth = vp_factorial(row["n"], 3) // 2
        require(row["v"] == depth, "census valuation mismatch")
        chain = row["residues"]
        require(1 <= len(chain) <= 4, "missing or excessive precision levels")
        previous = 0
        for expected, (level, residue) in enumerate(chain, start=1):
            require(
                level == expected and 0 <= residue < 3**level,
                "invalid precision level or residue",
            )
            require(
                previous == 0 and residue % (3 ** (level - 1)) == previous,
                "residue chain continued past a nonzero value or disagrees",
            )
            previous = residue
        require(previous != 0 or len(chain) == 4, "truncated precision chain")
        ell = val(previous, 3) if previous else None
        local_loss = int(row["D"] % 3 != 0) + int(row["D"] % 8 == 5)
        loss = None if ell is None else ell + local_loss
        divisor = None if loss is None else 3 ** max(0, depth - loss)
        require(
            (row["ell"], row["loss"], row["B"]) == (ell, loss, divisor),
            "census divisor mismatch",
        )
        require(
            row["excluded"] is (divisor is not None and divisor > row["K"]),
            "census exclusion mismatch",
        )


# --- Entry point --- #


################################################################
def main(moments: str, measure_exe: str, source: str) -> dict[str, object]:
    """Cross-check the archived census and combine prime exclusions."""
    rows: list[CensusRow] = json.loads(Path(source).read_bytes())
    validate_census(rows)
    checks = 0
    for r in rows:
        for t, x in r["residues"]:
            require(measure(r["delta"], 3, t, measure_exe) == x, "triadic mismatch")
            checks += 1
    dyadic = []
    for r in rows[:14]:  # n=4..17
        n, D, delta, K = r["n"], r["D"], r["delta"], r["K"]
        u = vp_factorial(n, 2) // 2
        g = len(prime_factors(delta)) - 2
        for t in range(1, 11):
            x = measure(delta, 2, t, measure_exe)
            if x:
                break
        require(x != 0 and x == alt_direct(delta, 2, t, measure_exe), "dyadic mismatch")
        ell = val(x, 2)
        B = 2 ** max(0, u + g - ell)
        dyadic.append(
            {"n": n, "u": u, "g": g, "t": t, "residue": x, "ell": ell, "B": B, "K": K}
        )
    quintic = []
    for n in (15, 16):
        r = rows[n - 4]
        delta, D, K = r["delta"], r["D"], r["K"]
        w = vp_factorial(n, 5) // 2
        x = measure(delta, 5, 1, measure_exe)
        require(
            x != 0
            and x
            == interpolation(delta, 5, 1, 2, moments, "crt")
            == interpolation(delta, 5, 1, 4, moments, "crt"),
            "quintic mismatch",
        )
        B = 5 ** max(0, w - val(x, 5) - int(D % 5 != 0))
        quintic.append({"n": n, "w": w, "t": 1, "residue": x, "B": B, "K": K})
    classes = [narrow(d) for d in (5, 20, 77, 308)]
    require([a["hplus"] for a in classes] == [1, 1, 2, 2], "small class numbers")
    # hplus(5)=1. At D77, index e=(2-chi_77(2))*hplus(77)/hplus(308)=3.
    e6 = 3 * classes[0]["hplus"] // classes[1]["hplus"]
    e = 3 * classes[2]["hplus"] // classes[3]["hplus"]
    require(e6 == e == 3, "order index")
    assert rows[2]["ell"] is not None
    assert rows[7]["ell"] is not None
    overshoots = {
        6: rows[2]["v"] + val(classes[0]["hplus"], 3) - val(e6, 3) - 1 - rows[2]["ell"],
        11: rows[7]["v"] + val(classes[2]["hplus"], 3) - val(e, 3) - 1 - rows[7]["ell"],
    }
    require(all(v < 0 for v in overshoots.values()), "overshoot failure")
    results = []
    for r in rows:
        n, K = r["n"], r["K"]
        B = lcm(r["B"] or 1, *(x["B"] for x in dyadic + quintic if x["n"] == n))
        results.append(
            {
                "n": n,
                "K": K,
                "combined": B,
                "overshoot": overshoots.get(n),
                "excluded": B > K or n in overshoots,
            }
        )
    require(
        [r["n"] for r in results if not r["excluded"]] == [4, 5, 7],
        "unexpected survivors",
    )
    return {
        "triadic_rows": len(rows),
        "triadic_measure_checks": checks,
        "dyadic": dyadic,
        "quintic": quintic,
        "narrow": classes,
        "results": results,
    }


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1], sys.argv[2], sys.argv[3]), indent=2))
