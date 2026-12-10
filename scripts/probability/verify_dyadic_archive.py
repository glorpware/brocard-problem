"""Independent exact replay of the archived dyadic exponent boxes.

Run: python3 verify_dyadic_archive.py ARCHIVE OUTPUT_DIRECTORY
Uses rational Gram-Schmidt directly rather than fraction-free elimination.
"""

# --- Imports --- #
import gzip
import hashlib
import json
import sys
from collections.abc import Sequence
from fractions import Fraction as F
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from typing import TypedDict

# --- Types --- #


################################################################
class BoxCertificate(TypedDict):
    """Finite lattice enumeration and the digest of the basis used."""

    interval: list[int]
    depth: int
    dimension: int
    nodes: int
    ball_leaves: int
    solutions: list[str]
    basis_sha256: str


# --- Helpers --- #


################################################################
def primes(n: int) -> list[int]:
    """List all primes through the inclusive bound."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def val(n: int, p: int) -> int:
    """Compute the factorial valuation by successive division by p."""
    r = 0
    while n:
        n //= p
        r += n
    return r


################################################################
def log5(p: int, e: int) -> int:
    """Lift the base-five logarithm of the sign-normalized residue modulo 2**e."""
    target = p if p % 4 == 1 else -p
    r = 0
    for j in range(e - 2):
        q = 1 << (j + 3)
        if pow(5, r, q) != target % q:
            r += 1 << j
        assert pow(5, r, q) == target % q
    return r


################################################################
def enc(x: object) -> bytes:
    """Encode compact JSON in the byte format used by the archive digest."""
    return json.dumps(x, separators=(",", ":")).encode()


################################################################
def dot(a: Sequence[int | F], b: Sequence[F]) -> F:
    """Return the exact inner product of two coordinate vectors."""
    return sum((x * y for x, y in zip(a, b, strict=True)), F(0))


################################################################
def check(a: int, b: int, B: list[list[int]]) -> BoxCertificate:
    """Verify a stored basis and enumerate the shifted ball using rational norms."""
    ps = primes(b)[1:]
    caps = [val(b, p) for p in ps]
    scales = [(max(caps) + v - 1) // v for v in caps]
    e = val(a, 2) - 2
    order = 1 << (e - 2)
    logs = [log5(p, e) for p in ps]
    d = len(ps)
    assert len(B) == d
    assert all(len(row) == d for row in B)
    assert gcd(order, *logs) == 1
    for row in B:
        assert all(x % s == 0 for x, s in zip(row, scales, strict=True))
        assert (
            sum(
                x // s * logarithm
                for x, s, logarithm in zip(row, scales, logs, strict=True)
            )
            % order
            == 0
        )
    center = [F(s * v, 2) for s, v in zip(scales, caps, strict=True)]
    orth: list[list[F]] = []
    norms: list[F] = []
    mu = []
    for row in B:
        co = [dot(row, w) / norm for w, norm in zip(orth, norms, strict=True)]
        w = [
            F(x) - sum(c * v[i] for c, v in zip(co, orth, strict=True))
            for i, x in enumerate(row)
        ]
        norm = dot(w, w)
        assert norm > 0
        orth.append(w)
        norms.append(norm)
        mu.append(co)
    assert prod(norms) == (order * prod(scales)) ** 2
    target = [dot(center, w) / norm for w, norm in zip(orth, norms, strict=True)]
    assert sum(t * t * norm for t, norm in zip(target, norms, strict=True)) == dot(
        center, center
    )
    coeffs = [0] * d
    nodes = leaves = 0
    solutions = set()

    ################################################################
    def visit(i: int, R: F) -> None:
        """Enumerate the next coefficient within the remaining squared radius."""
        nonlocal nodes, leaves
        if i < 0:
            leaves += 1
            zs = [
                sum(k * row[j] for k, row in zip(coeffs, B, strict=True)) // scales[j]
                for j in range(d)
            ]
            if all(0 <= z <= v for z, v in zip(zs, caps, strict=True)):
                v = prod(p**z for p, z in zip(ps, zs, strict=True))
                assert v % (1 << e) in (1, (1 << e) - 1)
                assert v not in solutions
                solutions.add(v)
            return
        h = target[i] - sum(coeffs[j] * mu[j][i] for j in range(i + 1, d) if coeffs[j])
        r = R / norms[i] * h.denominator**2
        s = isqrt(r.numerator // r.denominator)
        for k in range(
            -((s - h.numerator) // h.denominator),
            (h.numerator + s) // h.denominator + 1,
        ):
            nodes += 1
            assert nodes <= 1000000
            coeffs[i] = k
            visit(i - 1, R - norms[i] * (k - h) ** 2)

    visit(d - 1, dot(center, center))
    assert 1 in solutions
    return {
        "interval": [a, b],
        "depth": e,
        "dimension": d,
        "nodes": nodes,
        "ball_leaves": leaves,
        "solutions": [str(v) for v in sorted(solutions)],
        "basis_sha256": hashlib.sha256(enc(B)).hexdigest(),
    }


# --- Entry point --- #

# -- Archive and output paths -- #
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if len(sys.argv) != 3:
    raise SystemExit("usage: verify_dyadic_archive.py ARCHIVE OUTPUT_DIRECTORY")
archive = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

# -- Verify each archived basis -- #
data = gzip.decompress(archive.read_bytes())
rows = []
relaxed: dict[int, set[int]] = {}
unitary: dict[int, set[int]] = {}
bases: object = json.loads(data)
if not isinstance(bases, dict):
    raise ValueError("expected an interval-to-basis map")
for key, B in bases.items():
    if (
        not isinstance(key, str)
        or not isinstance(B, list)
        or not all(
            isinstance(vector, list) and all(type(value) is int for value in vector)
            for vector in B
        )
    ):
        raise ValueError("expected an interval key and an integer basis")
    a, b = map(int, key.split(":"))
    row = check(a, b, B)
    rows.append(row)
    print(key, row["nodes"], row["solutions"], flush=True)
    for n in range(a, b + 1):
        N = factorial(n) // 4
        q = 1 << (val(n, 2) - 2)
        ds = {
            int(s)
            for s in row["solutions"]
            if N % int(s) == 0 and int(s) % q in (1, q - 1)
        }
        us = {s for s in ds if gcd(s, N // s) == 1}
        if n in relaxed:
            assert relaxed[n] == ds
            assert unitary[n] == us
        relaxed[n] = ds
        unitary[n] = us
assert set(unitary) == set(range(8, 261))

# -- Certificate and summary -- #
cert = {"schema": "i4-dyadic-divisor-box-v1", "rows": rows}
raw = enc(cert) + b"\n"
(out / "replayed.json").write_bytes(raw)
summary = {
    "archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
    "uncompressed_sha256": hashlib.sha256(data).hexdigest(),
    "certificate_sha256": hashlib.sha256(raw).hexdigest(),
    "nodes": sum(r["nodes"] for r in rows),
    "leaves": sum(r["ball_leaves"] for r in rows),
    "relaxed_exceptions_from_16": {
        str(n): sorted(s - {1}) for n, s in relaxed.items() if n >= 16 and s != {1}
    },
    "nontrivial_unitary": {
        str(n): sorted(s - {1}) for n, s in unitary.items() if s != {1}
    },
}
print(json.dumps(summary, indent=2))
(out / "summary.json").write_bytes(enc(summary) + b"\n")
assert (
    summary["certificate_sha256"]
    == "48fbb69d1cf35d3053c96133d39fe8bf0b44244c16d52d70aa2651b6b399e7d6"
)
