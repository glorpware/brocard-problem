"""Exact local CRT correlation for U2.11 lower witnesses, not a prime-pair theorem."""

# --- Imports --- #
import json
import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from math import prod

from sympy import factorint, isprime

# --- Types --- #
CharacterForm = tuple[int, set[int]]


# --- Helpers --- #


################################################################
def factors(x: int) -> dict[int, int]:
    """Cross-check SymPy's factorization against GNU factor and primality tests."""
    n = abs(x)
    fs = {int(q): int(e) for q, e in factorint(n).items()}
    alt = list(
        map(
            int,
            subprocess.check_output(["factor", str(n)], text=True)
            .split(":")[1]
            .split(),
        )
    )
    if (
        sorted(q for q, e in fs.items() for _ in range(e)) != alt
        or prod(q**e for q, e in fs.items()) != n
    ):
        raise ValueError("factor methods")
    if not all(q < 2**64 and isprime(q) for q in fs):
        raise ValueError("outside deterministic prime range")
    return fs


################################################################
def chi(x: int, q: int) -> int:
    """Return the quadratic character modulo the odd prime q."""
    x %= q
    if not x:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


################################################################
def form(x: int) -> CharacterForm:
    """Extract the reciprocity sign and odd-exponent prime support."""
    sf = {q for q, e in factors(x).items() if e % 2}
    return ((-1 if x < 0 else 1) * (-1) ** sum(q % 4 == 3 for q in sf), sf)


################################################################
def local(q: int, d: int, u: int, v: int) -> F:
    """Evaluate the primewise character moment at shift d."""
    if d % q == 0:
        return F(1 if u == v else 0)
    if not u and not v:
        return F(1)
    if u and v:
        return F(-1, q - 2)
    return F(-chi(-d if u else d, q), q - 2)


################################################################
def check_local(q: int, d: int) -> None:
    """Compare the moment formula with enumeration for small primes."""
    if q > 1000:
        return
    vals = [(chi(x, q), chi(x + d, q)) for x in range(q) if x % q and (x + d) % q]
    for u, v in product(range(2), repeat=2):
        direct = F(sum(a**u * b**v for a, b in vals), len(vals))
        if direct != local(q, d, u, v):
            raise ValueError((q, d, u, v))


################################################################
def pair(
    r: int, s: int, forms: dict[int, tuple[CharacterForm, CharacterForm]]
) -> F | None:
    """Compute the exact joint witness probability for two same-parity radii."""
    if (r - s) % 2:
        return None
    a, b = forms[r]
    c, d = forms[s]
    qs = a[1] | b[1] | c[1] | d[1]
    shift = 2 * (s - r)
    for q in qs:
        check_local(q, shift)
    ans = F(0)
    for bits in product(range(2), repeat=4):
        sign = (-1) ** sum(bits) * prod(
            f[0] ** e for f, e in zip((a, b, c, d), bits, strict=True)
        )
        term = F(sign)
        for q in qs:
            u = (bits[0] * (q in a[1]) + bits[1] * (q in b[1])) % 2
            v = (bits[2] * (q in c[1]) + bits[3] * (q in d[1])) % 2
            term *= local(q, shift, u, v)
        ans += term
    ans /= 16
    if not 0 <= ans <= 1:
        raise ValueError("not probability")
    # Direct CRT residue enumeration where the product is tractable.
    m = prod(qs)
    if m <= 100000:
        count = total = 0
        for x in range(m):
            if any(x % q == 0 or (x + shift) % q == 0 for q in qs):
                continue
            total += 1
            signs = [
                f[0] * prod(chi(x + (shift if k >= 2 else 0), q) for q in f[1])
                for k, f in enumerate((a, b, c, d))
            ]
            count += signs == [-1] * 4
        if F(count, total) != ans:
            raise ValueError("CRT disagreement")
    if r >= 3 and s - r <= r and abs(ans - F(1, 16)) > F(15, 16 * (r - 1)):
        raise ValueError("bound")
    return ans


# --- Entry point --- #


################################################################
def main(R: int) -> dict[str, object]:
    """Tabulate correlations for all same-parity pairs through radius R."""
    L = 1
    forms = {}
    rows = []
    for r in range(1, R + 1):
        L *= 2 * r - 1
        if r >= 2:
            forms[r] = (form(L * (L - 2**r)), form(L * (L + 2**r)))
    for r in forms:
        for s in range(r + 2, R + 1, 2):
            q = pair(r, s, forms)
            assert q is not None
            rows.append([r, s, str(q), float(q)])
    return {"radius_max": R, "pair_count": len(rows), "rows": rows}


if __name__ == "__main__":
    print(json.dumps(main(int(sys.argv[1]) if len(sys.argv) > 1 else 16), indent=2))
