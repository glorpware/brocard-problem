"""A9: exact Fourier certificates and two local factorial-squareclass scans."""

# --- Imports --- #
import hashlib
import itertools
import json
from collections import Counter
from typing import TypedDict

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

ODDS = (1, 1, 1, 3, 3, 7, 7, 1)
CHARS = tuple(itertools.product(range(2), range(2), range(2)))[1:]
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 31)


# --- Helpers --- #


################################################################
def sign(char: tuple[int, int, int], e: int, u: int) -> int:
    """Evaluate the binary squareclass character on valuation and odd part."""
    a, b, c = char
    exponent = a * e + b * (u % 4 == 3) + c * (u in (3, 5))
    return -1 if exponent % 2 else 1


################################################################
def binary_step(char: tuple[int, int, int], v: list[int]) -> list[int]:
    """Apply one binary digit transition to the character sums."""
    return [
        sum(sign(char, a % 2, ODDS[2 * a + r]) * v[(2 * a + r) % 4] for r in (0, 1))
        for a in range(4)
    ]


################################################################
def matrix_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    """Multiply two integer matrices by row-column contraction."""
    return [
        [
            sum(x * y for x, y in zip(row, col, strict=True))
            for col in zip(*b, strict=True)
        ]
        for row in a
    ]


# --- Types --- #


################################################################
class CharacterRow(TypedDict):
    """Character and iterated vectors at the three certificate depths."""

    character: tuple[int, int, int]
    v4: list[int]
    v7: list[int]
    v28: list[int]


################################################################
def fourier_certificate() -> dict[str, object]:
    """Compare vector iteration against integer matrix multiplication."""
    record: list[CharacterRow] = []
    for char in CHARS:
        m = [[0] * 4 for _ in range(4)]
        for a, r in itertools.product(range(4), range(2)):
            # Independent odd-prefix construction and character evaluation.
            u = 1
            for i in range(1, 2 * a + r + 1, 2):
                u = u * i % 8
            chi4 = 1 if u in (1, 5) else -1
            chi8 = 1 if u in (1, 7) else -1
            m[a][(2 * a + r) % 4] += (
                (-1) ** (char[0] * a) * chi4 ** char[1] * chi8 ** char[2]
            )
        power = [[int(a == b) for b in range(4)] for a in range(4)]
        v = [1] * 4
        vectors = []
        for t in range(29):
            assert v == [sum(row) for row in power]
            assert all(x * x <= 4 * (1 << t) for x in v)
            vectors.append(v)
            v = binary_step(char, v)
            power = matrix_mul(power, m)
        assert vectors[28] == [4096 * x for x in vectors[4]]
        record.append(
            {"character": char, "v4": vectors[4], "v7": vectors[7], "v28": vectors[28]}
        )
    error8 = sum(sign(row["character"], 0, 5) * row["v7"][0] for row in record)
    assert error8 == 32
    return {"characters": record, "eight_times_D5_error_at_2^7": error8}


################################################################
def direct(p: int, limit: int) -> bytearray:
    """Strip the prime from each successive factor and multiply its unit."""
    out = bytearray(limit)
    parity, unit = 0, 1
    mod = 8 if p == 2 else p
    squares = {x * x % p for x in range(1, p)}
    for n in range(1, limit):
        t = n
        while t % p == 0:
            t //= p
            parity ^= 1
        unit = unit * t % mod
        out[n] = (
            4 * parity + (unit - 1) // 2
            if p == 2
            else 2 * parity + int(unit not in squares)
        )
    return out


################################################################
def digits(p: int, limit: int) -> bytearray:
    """Use the base-p quotient recurrence; no stripping of individual factors."""
    out = bytearray(limit)
    residues = [0] * p
    if p != 2:
        f = 1
        for r in range(1, p):
            f = f * r % p
            residues[r] = int(pow(f, (p - 1) // 2, p) != 1)
    for n in range(1, limit):
        m, r = divmod(n, p)
        if p == 2:
            e, u = divmod(out[m], 4)
            u = ((2 * u + 1) * ODDS[n % 8]) % 8
            out[n] = 4 * (e ^ (m % 2)) + (u - 1) // 2
        else:
            e, c = divmod(out[m], 2)
            out[n] = 2 * (e ^ (m % 2)) + (c ^ (((p - 1) // 2) * m % 2) ^ residues[r])
    return out


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the local squareclasses calculations and report their results."""
    limit = 1 << 20
    local_counts: list[dict[str, object]] = []
    result = {
        "range": [0, limit - 1],
        "binary_certificate": fourier_certificate(),
        "local_counts": local_counts,
    }
    for p in PRIMES:
        a, b = direct(p, limit), digits(p, limit)
        assert a == b, p
        counts = Counter(a)
        local_counts.append(
            {
                "p": p,
                "counts": [counts[i] for i in range(8 if p == 2 else 4)],
                "sha256": hashlib.sha256(a).hexdigest(),
            }
        )
        if p == 2:
            # Each aligned block up to length 2^14 in the prefix.
            for t in range(15):
                h = 1 << t
                for start in range(0, limit, h):
                    block = Counter(a[start : start + h])
                    for code in range(8):
                        # |count - h/8| <= 7/4 sqrt(h)
                        assert (8 * block[code] - h) ** 2 <= 196 * h
            assert a[:128].count(2) == 20
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
