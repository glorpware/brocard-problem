"""W1.9. Compare two exact lists of short triples of equal factorial residues.

Run from the repo root with python3 -I scripts/side/factorial_successor_windows.py.
The first method eliminates the start using integer polynomial certificates
and checks possible starts with ordinary factorials. The second ignores the
certificates and scans the complete nonzero part of every factorial row.
See branches/W-eight-successors.md for the reduction and its limits.
"""

# --- Imports --- #
from math import factorial, isqrt, prod
from typing import NamedTuple

# --- Configuration --- #
SPAN = 8
BOUND = 54_767
# For successive gaps (g,h), store D,U,V in UP + VQ = D, constant term first.
# Obtained by clearing denominators after polynomial Euclidean division over Q.
# The verifier checks the identities independently at g+h distinct integers.
CERTIFICATES: dict[tuple[int, int], tuple[int, tuple[int, ...], tuple[int, ...]]] = {
    (2, 2): (2, (-9, -2), (1, 2)),
    (2, 3): (11, (424, 178, 19), (-7, -19)),
    (3, 2): (101, (-109, -19), (34, 52, 19)),
    (2, 4): (398, (7219, 4227, 829, 54), (-19, -54)),
    (3, 3): (1041, (-1672, -561, -48), (79, 129, 48)),
    (4, 2): (398, (359, 54), (-271, -559, -305, -54)),
    (2, 5): (28661, (676044, 490807, 133636, 16075, 719), (-257, -719)),
    (3, 4): (1259641, (-3425241, -1622162, -258727, -13801), (21914, 37911, 13801)),
    (4, 3): (730273, (696998, 204459, 15145), (-73209, -151766, -83299, -15145)),
    (5, 2): (31951, (-5497, -719), (16734, 33517, 23936, 6935, 719)),
    (2, 6): (153752, (5193502, 4406727, 1492041, 250698, 20860, 687), (-250, -687)),
    (3, 5): (
        15968593,
        (-71873637, -42587460, -9528846, -948869, -35372),
        (55862, 99941, 35372),
    ),
    (4, 4): (32752, (55225, 23093, 3225, 150), (-737, -1493, -825, -150)),
    (5, 3): (
        172145119,
        (-41910859, -10757797, -695164),
        (15401604, 31388415, 22549737, 6586813, 695164),
    ),
    (6, 2): (153752, (5933, 687), (-74765, -178878, -147075, -56208, -10055, -687)),
}


# --- Types --- #


################################################################
class Triple(NamedTuple):
    """Three indices with the indicated nonzero factorial residue modulo p."""

    p: int
    i: int
    j: int
    k: int
    residue: int


# --- Block products and certificates --- #


################################################################
def divisors(number: int) -> set[int]:
    """Return all distinct prime divisors by trial division."""
    if number < 1:
        raise ValueError("the certificate constant must be positive")
    primes = set()
    factor = 2
    while factor * factor <= number:
        if number % factor == 0:
            primes.add(factor)
            while number % factor == 0:
                number //= factor
        factor += 1
    if number > 1:
        primes.add(number)
    return primes


################################################################
def evaluate(coefficients: tuple[int, ...], x: int) -> int:
    """Evaluate an ascending list of integer coefficients."""
    return sum(c * x**i for i, c in enumerate(coefficients))


################################################################
def block(start: int, length: int) -> int:
    """Evaluate the next factorial block minus one."""
    return prod(range(start + 1, start + length + 1)) - 1


################################################################
def certified_primes(g: int, h: int) -> set[int]:
    """Verify one degree bound and identity, then factor the constant."""
    d, u, v = CERTIFICATES[g, h]
    if len(u) > h or len(v) > g:
        raise ArithmeticError(f"excessive degree for gaps {(g, h)}")
    for x in range(g + h):
        if evaluate(u, x) * block(x, g) + evaluate(v, x) * block(x + g, h) != d:
            raise ArithmeticError(f"bad certificate for gaps {(g, h)} at {x}")
    return divisors(d)


################################################################
def from_blocks() -> list[Triple]:
    """Use the verified prime bound and inspect both blocks at all possible starts."""
    hits = []
    # A unit first gap forces i=0. A unit second gap would force j=0.
    for k in range(2, SPAN + 1):
        for p in divisors(factorial(k) - 1):
            if p > BOUND:
                raise ArithmeticError("first gap one exceeds the prime bound")
            if p > k:
                hits.append(Triple(p, 0, 1, k, 1))
    for span in range(4, SPAN + 1):
        for g in range(2, span - 1):
            h = span - g
            for p in certified_primes(g, h):
                if p > BOUND:
                    raise ArithmeticError(f"prime {p} exceeds the bound for {(g, h)}")
                for i in range(p - span):
                    if block(i, g) % p == 0 and block(i + g, h) % p == 0:
                        hits.append(Triple(p, i, i + g, i + span, factorial(i) % p))
    return sorted(hits)


# --- Independent scan --- #


################################################################
def from_rows(limit: int) -> list[Triple]:
    """Sieve primes through limit and link all equal residues back to their starts."""
    composite = bytearray(limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if not composite[p]:
            for multiple in range(p * p, limit + 1, p):
                composite[multiple] = 1

    hits = []
    for p in range(2, limit + 1):
        if composite[p]:
            continue
        # A sentinel outside every window avoids indexing a missing predecessor.
        last = [-SPAN - 1] * p
        previous = [-SPAN - 1] * p
        last[1] = 0
        residue = 1
        for k in range(1, p):
            residue = residue * k % p
            j = last[residue]
            last[residue] = k
            previous[k] = j
            while j >= k - SPAN:
                i = previous[j]
                while i >= k - SPAN:
                    hits.append(Triple(p, i, j, k, residue))
                    i = previous[i]
                j = previous[j]
    return sorted(hits)


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the common list and isolate triples of factorial successors."""
    triples = from_blocks()
    direct = from_rows(BOUND)
    if triples != direct:
        raise ArithmeticError(f"lists differ: {triples!r} versus {direct!r}")
    successors = [t for t in triples if t.residue + 1 == t.p]
    if successors != [Triple(23, 14, 18, 22, 22)]:
        raise ArithmeticError(f"unexpected successor triples: {successors!r}")
    if Triple(BOUND, 25406, 25409, 25413, 34844) not in triples:
        raise ArithmeticError("missing the sharp prime witness")
    print(f"Primes through {BOUND}, span at most {SPAN}, {len(triples)} triples")
    print("p i j k residue")
    for triple in triples:
        print(*triple)
    print("Successor triples:", successors)


if __name__ == "__main__":
    main()
