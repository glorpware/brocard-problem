"""Independent measure checks and general odd-prime / dyadic certificates."""

# --- Imports --- #
import json
import subprocess
import sys
from math import gcd, lcm, prod
from pathlib import Path

from padic_scan import factors, require, val

# --- Helpers --- #


################################################################
def kronecker(d: int, a: int) -> int:
    """Evaluate the Kronecker symbol by quadratic reciprocity."""
    if a == 0:
        return int(d == 1)
    z = 1
    while a % 2 == 0:
        if d % 2 == 0:
            return 0
        if d % 8 in (3, 5):
            z = -z
        a //= 2
    b = d % a
    while b:
        while b % 2 == 0:
            if a % 8 in (3, 5):
                z = -z
            b //= 2
        if b % 4 == a % 4 == 3:
            z = -z
        a, b = b, a % b
    return z if a == 1 else 0


################################################################
def parameters(delta: int, p: int, t: int) -> list[int]:
    """Balance the conductor factors for the measure calculation."""
    q = factors(delta)
    F = lcm(delta, p ** (t + (p == 2)))
    power = p ** val(F, p)
    rest = [x for x in q if abs(x) % p != 0]
    local = prod(x for x in q if abs(x) % p == 0)
    best = None
    # Include complete p-power in A, balance split by the larger factor.
    for mask in range(1 << len(rest)):
        da = local * prod(rest[i] for i in range(len(rest)) if mask >> i & 1)
        A = abs(da // local) * power
        B = F // A
        candidate = (max(A, B), A, B, da, delta // da)
        if best is None or candidate < best:
            best = candidate
    assert best is not None  # The empty subset is always a candidate.
    _, A, B, da, db = best
    c = 2
    while gcd(c, F) != 1 or kronecker(delta, c) != -1:
        c += 1
    return [p, t, A, B, da, db, c]


################################################################
def measure(delta: int, p: int, t: int, exe: str) -> int:
    """Evaluate the measure with the supplied executable."""
    inp = " ".join(map(str, parameters(delta, p, t))) + "\n"
    return int(subprocess.check_output([exe], input=inp, text=True))


################################################################
def replay(exe: str, source: str) -> dict[str, int]:
    """Check every archived triadic residue against the measure."""
    with Path(source).open() as handle:
        rows = json.load(handle)
    checks = 0
    for row in rows:
        for t, r in row["residues"]:
            got = measure(row["delta"], 3, t, exe)
            require(got == r, f"measure mismatch {row['n']}: {t} {got} {r}")
            checks += 1
        print(row["n"], row["residues"], file=sys.stderr, flush=True)
    return {"rows": len(rows), "measure_checks": checks}


if __name__ == "__main__":
    print(json.dumps(replay(sys.argv[1], sys.argv[2]), indent=2))
