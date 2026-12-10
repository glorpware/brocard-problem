"""V4.5-6. Test the second square class when 3Q is square, by column dependencies."""

import runpy
from functools import cache
from math import factorial, prod
from pathlib import Path


@cache
def negative(q: int, p: int) -> bool:
    """Return whether q is a nonsquare modulo the odd prime p."""
    return pow(q, (p - 1) // 2, p) == p - 1


def characters(es: dict[int, int]) -> set[int]:
    """All square classes of the primitive norm root allowed by mandatory rows."""
    cols = [q for q, e in es.items() if q % 3 == 1 and e >= 2]
    tests = [
        p for p, e in es.items() if (p % 12 == 11 and e % 3) or (p % 12 == 1 and e == 1)
    ]
    basis: dict[int, tuple[int, int]] = {}
    vectors = [0]
    for j, q in enumerate(cols):
        mask = sum(1 << i for i, p in enumerate(tests) if negative(q, p))
        v = 1 << j
        while mask:
            i = mask.bit_length() - 1
            if i not in basis:
                basis[i] = mask, v
                break
            pivot, change = basis[i]
            mask ^= pivot
            v ^= change
        else:
            vectors.extend([w ^ v for w in vectors])
    return {prod(p for i, p in enumerate(cols) if (v >> i) & 1) for v in vectors}


def powers(p: int, e: int, odd: bool) -> list[int]:
    """Allowed valuations of a by primitive allocation at fixed parity of v_p(z)."""
    choices = set()
    for t in range(e // 3 + 1):
        r = e - 3 * t
        if p == 3:
            if r >= 2 and not odd:
                choices.add(t + r - 1)
            continue
        if not odd:
            choices.add(t + r)
        if p % 3 == 1 and r % 2 == 0 and bool(r % 4) == odd:
            choices.add(t)
    return sorted(choices)


def check(n: int, minima: dict[int, int] | None = None) -> set[int]:
    """Return all linear factors surviving the lifted sieve and size test."""
    es = {}
    sieve = bytearray(n + 1)
    for p in range(2, n + 1):
        if sieve[p]:
            continue
        for i in range(p * p, n + 1, p):
            sieve[i] = 1
        q = n
        e = 0
        while q >= p:
            q //= p
            e += q
        es[p] = e
    found: set[int] = set()
    cap = 4 * factorial(n)
    for d in characters(es):
        base = 1
        steps = []
        for p, e in es.items():
            choices = powers(p, e, d % p == 0)
            if not choices:
                break
            base *= p ** choices[0]
            if len(choices) > 1:
                steps.append([p ** (i - choices[0]) for i in choices])
        else:
            if minima is not None:
                minima[d] = base
            bound = cap // base**3
            if bound:
                mult = [1]
                for factors in steps:
                    mult = [
                        m * k for m in mult for k in factors if (m * k) ** 3 <= bound
                    ]
                found.update(m * base for m in mult)
    return found


if __name__ == "__main__":
    compare = runpy.run_path(str(Path(__file__).with_name("v_cubic_second.py")))[
        "check"
    ]
    count = 0
    for index in range(6, 2001):
        first: dict[int, int] = {}
        second: dict[int, int] = {}
        candidates = check(index, first)
        if candidates != compare(index, second) or candidates or first != second:
            raise ValueError(f"nonempty set or disagreement at {index}")
        count += len(first)
        if not first or min(first.values()) ** 3 < 300 * factorial(index):
            raise ValueError(f"missing support or smaller ratio at {index}")
    print(f"No d=1 candidates for 6..2000 by either method, {count} viable supports")
