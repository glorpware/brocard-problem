"""Generate and verify complete certificates for selected even radii, no prime cap."""

# --- Imports --- #
import json
import subprocess
import sys
from math import prod
from pathlib import Path
from typing import TypeGuard

# --- Configuration --- #
REQUIRED_RADII = (28, 30, 32, 34, 38)


# --- Helpers --- #


################################################################
def _unique_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Reject duplicate certificate fields before the JSON decoder discards them."""
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


################################################################
def _factor_list(value: object) -> TypeGuard[list[int]]:
    """Identify a list of integer factors in an external certificate."""
    return isinstance(value, list) and all(type(p) is int for p in value)


################################################################
def factor(n: int) -> list[int]:
    """Factor n with GNU factor and check that the factors multiply back."""
    row = (
        subprocess.check_output(["factor", str(n)], text=True, timeout=3)
        .split(":")[1]
        .split()
    )
    fs = list(map(int, row))
    if prod(fs) != n:
        raise ValueError("bad factorization")
    return fs


################################################################
def prove(p: int, cert: dict[int, tuple[int, list[int]]]) -> None:
    """Recursively construct Pratt certificates for p and its dependencies."""
    if p == 2 or p in cert:
        return
    fs = factor(p - 1)
    for q in set(fs):
        prove(q, cert)
    for g in range(2, 10000):
        if pow(g, p - 1, p) == 1 and all(pow(g, (p - 1) // q, p) != 1 for q in set(fs)):
            cert[p] = (g, fs)
            return
    raise ValueError("no order witness")


################################################################
def check(data: object) -> None:
    """Verify primality witnesses and squarefree central factorizations."""
    if not isinstance(data, dict):
        raise ValueError("expected a certificate object")
    pratt = data.get("pratt")
    radii = data.get("radii")
    if not isinstance(pratt, dict) or not isinstance(radii, dict):
        raise ValueError("expected Pratt and radius maps")
    # Fix: iterating only supplied rows let an empty or partial proof report success.
    if {str(k) for k in radii} != {str(r) for r in REQUIRED_RADII} or len(radii) != len(
        REQUIRED_RADII
    ):
        raise ValueError("certificate must cover exactly the five required radii")
    proven = {2}
    parents: dict[int, list[int]] = {}
    for key in pratt:
        if not isinstance(key, (int, str)) or str(int(key)) != str(key):
            raise ValueError("noncanonical prime key")
    for p, witness in sorted((int(k), v) for k, v in pratt.items()):
        if p in proven:
            raise ValueError("duplicate or redundant prime witness")
        if not isinstance(witness, (list, tuple)) or len(witness) != 2:
            raise ValueError("invalid Pratt witness")
        g, fs = witness
        if type(g) is not int or not _factor_list(fs):
            raise ValueError("invalid Pratt witness")
        if not (
            p > 2
            and set(fs) <= proven
            and prod(fs) == p - 1
            and pow(g, p - 1, p) == 1
            and all(pow(g, (p - 1) // q, p) != 1 for q in set(fs))
        ):
            raise ValueError("primality")
        proven.add(p)
        parents[p] = fs
    pending: list[int] = []
    for k, fs in radii.items():
        if not _factor_list(fs):
            raise ValueError("invalid radius factor list")
        r = int(k)
        L = prod(range(1, 2 * r, 2))
        C = L * L - 4**r
        if not (
            r % 2 == 0
            and set(fs) <= proven
            and prod(fs) == C
            and len(fs) == len(set(fs))
        ):
            raise ValueError("central squarefree certificate")
        pending.extend(fs)
    required = {2}
    while pending:
        prime = pending.pop()
        if prime not in required:
            required.add(prime)
            pending.extend(parents[prime])
    if required != proven:
        raise ValueError("Pratt witnesses do not match prime dependencies of the radii")
    print(
        "verified radii",
        list(radii),
        "prime certificates",
        len(proven) - 1,
        file=sys.stderr,
    )


# --- Entry point --- #
if __name__ == "__main__":
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open() as stream:
            check(json.load(stream, object_pairs_hook=_unique_fields))
        sys.exit()
    cert: dict[int, tuple[int, list[int]]] = {}
    radii = {}
    for r in REQUIRED_RADII:
        L = prod(range(1, 2 * r, 2))
        local: dict[int, tuple[int, list[int]]] = {}
        try:
            fs = sorted(factor(L - 2**r) + factor(L + 2**r))
            for p in set(fs):
                prove(p, local)
            if len(fs) != len(set(fs)):
                raise ValueError("repeated factor")
            radii[r] = fs
            cert.update(local)
            print("proved", r, file=sys.stderr)
        except (ValueError, subprocess.TimeoutExpired) as e:
            print("not certified", r, str(e), file=sys.stderr)
    data = {"radii": radii, "pratt": cert}
    check(data)
    print(json.dumps(data, sort_keys=True, separators=(",", ":")))
