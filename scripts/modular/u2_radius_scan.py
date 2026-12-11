"""Independent bounded-prime scans for signed central constants (not full factoring)."""

# --- Imports --- #
import json
from math import isqrt, prod

from sympy import primerange

# --- Configuration --- #
R = 256
P = 1_000_000

# --- Independent scans --- #

# -- Direct prime-square divisibility -- #
ps = list(primerange(3, P + 1))
L = 1
rows = []
all_c = []
for r in range(1, R + 1):
    L *= 2 * r - 1
    eps = (-1) ** r
    all_c.append((r, L * L - eps * 4**r))
s = bytearray(b"\x01") * (P + 1)
s[:2] = b"\x00\x00"
for q in range(2, isqrt(P) + 1):
    if s[q]:
        s[q * q :: q] = b"\x00" * ((P - q * q) // q + 1)
prime_a = [q for q in range(3, P + 1, 2) if s[q]]
if prime_a != ps:
    raise RuntimeError("prime lists disagree")
for r, C in all_c:
    for p in prime_a:
        if p <= 2 * r + 1 or (p % 4 == 1) != (r % 2 == 1):
            continue
        if C % (p * p) == 0:
            rows.append((r, p))

# -- Recurrence modulo each prime square -- #
other = []
for p in ps:
    m = p * p
    inv4 = pow(4, -1, m)
    z = 1
    for r in range(1, min(R, (p - 3) // 2) + 1):
        z = z * (2 * r - 1) ** 2 * inv4 % m
        if (p % 4 == 1) == (r % 2 == 1) and z == (m - 1 if r % 2 else 1):
            other.append((r, p))
if rows != sorted(other):
    raise RuntimeError("methods disagree")

# --- Results --- #
result = []
for r, p in rows:
    h = (p - 1) // 2
    a = h - r
    b = h + r
    m = p**3
    f = 1
    for j in range(1, b + 1):
        f = f * j % m
        if j == a:
            fa = (f + 1) % m
    fb = (f + 1) % m
    Q = prod((p * p - (2 * j - 1) ** 2) % m for j in range(1, r + 1)) % m
    if Q * (fa - 1) % m != pow(4, r, m) * (fb - 1) % m:
        raise RuntimeError("central transfer")
    result.append(
        {
            "r": r,
            "p": p,
            "a": a,
            "b": b,
            "Fa_mod_p3": fa,
            "Fb_mod_p3": fb,
            "transfer_mod_p3": (Q - pow(4, r, m)) % m == 0,
        }
    )
print(
    json.dumps(
        {"max_radius": R, "max_prime": P, "prime_count": len(ps), "rows": result},
        indent=2,
    )
)
