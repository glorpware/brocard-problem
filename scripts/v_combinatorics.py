"""Two exact searches for squares one away from balanced multinomials (V3.6)."""

from math import comb, factorial, isqrt

type Hit = tuple[int, int, int, int]
type Result = tuple[int, list[Hit]]


def direct(limit: int) -> Result:
    """Evaluate the factorial quotient for every pair and use integer square roots."""
    hits: list[Hit] = []
    count = 0
    for q in range(2, limit + 1):
        for r in range(1, limit // q + 1):
            count += 1
            b = factorial(q * r) // factorial(r) ** q
            for sign in (-1, 1):
                root = isqrt(b + sign)
                if root * root == b + sign:
                    hits.append((q, r, sign, root))
    return count, hits


def recurrence(limit: int) -> Result:
    """Multiply binomials, filter residues, then lift square roots by Newton steps."""
    hits: list[Hit] = []
    count = 0
    moduli = (64, 63, 65, 187)
    residues = {d: {x * x % d for x in range(d)} for d in moduli}
    for r in range(1, limit // 2 + 1):
        b = 1
        q = 2
        while q * r <= limit:
            count += 1
            b *= comb(q * r, r)
            for sign in (-1, 1):
                n = b + sign
                if any(n % d not in residues[d] for d in moduli):
                    continue
                x = 1 << ((n.bit_length() + 1) // 2)
                while (y := (x + n // x) // 2) < x:
                    x = y
                if x**2 == n:
                    hits.append((q, r, sign, x))
            q += 1
    return count, sorted(hits)


if __name__ == "__main__":
    for method in (direct, recurrence):
        print(method.__name__, method(2048))
