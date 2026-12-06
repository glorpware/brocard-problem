"""Second implementation of claim K3.2: no n! +- 2^1000 is a higher power, n <= 4158.

    python check_example.py

Unlike the edition's example.py it uses no 2-adic valuation to pick exponents: for
every n and sign it tries every odd prime exponent up to the bit length of the
target, and exponent 4 for positive targets. An exponent is excluded when the
residue modulo some prime r = 1 (mod d) is not a d-th power. The witnesses lie above
the last index, since otherwise n! vanishes modulo r and every larger n survives.
"""

# --- Imports --- #
import math

# --- Configuration --- #
LAST_INDEX = 4158
SHIFT_BITS = 1000
WITNESSES = 5


################################################################
def is_prime(n: int) -> bool:
    """Trial division."""
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


################################################################
def witnesses(degree: int, count: int, floor: int) -> list[int]:
    """Return the first primes r = 1 mod degree above floor."""
    found: list[int] = []
    candidate = (floor // degree + 1) * degree + 1
    while len(found) < count:
        if is_prime(candidate):
            found.append(candidate)
        candidate += degree
    return found


################################################################
def exact_root(value: int, degree: int) -> bool:
    """Whether value is a degree-th power, by bisection."""
    low, high = 0, 1 << (value.bit_length() // degree + 1)
    while low <= high:
        middle = (low + high) // 2
        power = middle**degree
        if power == value:
            return True
        if power < value:
            low = middle + 1
        else:
            high = middle - 1
    return False


################################################################
def search(last: int, shift_bits: int) -> list[tuple[int, int, int]]:
    """Return (n, sign, degree) where |n! + sign*2^shift_bits| >= 2 is a power."""
    shift = 1 << shift_bits
    largest = max(shift, math.factorial(last) + shift).bit_length()
    degrees = [d for d in range(3, largest) if is_prime(d)] + [4]
    tables = {d: witnesses(d, WITNESSES, last) for d in degrees}
    moduli = sorted({r for primes in tables.values() for r in primes})
    residues = {r: (1 % r, shift % r) for r in moduli}
    found = []
    factorial = 1
    for n in range(last + 1):
        if n:
            factorial *= n
            for r, (running, fixed) in residues.items():
                residues[r] = (running * n % r, fixed)
        for sign in (-1, 1):
            value = factorial + sign * shift
            magnitude = abs(value)
            bits = magnitude.bit_length()
            if magnitude < 2:
                continue
            for d in degrees:
                # |m| >= 2 needs 2^d <= magnitude; a negative target needs odd d.
                if d >= bits or (d == 4 and value < 0):
                    continue
                for r in tables[d]:
                    running, fixed = residues[r]
                    residue = (running + sign * fixed) % r
                    if value < 0:
                        residue = -residue % r
                    if residue and pow(residue, (r - 1) // d, r) != 1:
                        break
                else:
                    if exact_root(magnitude, d):
                        found.append((n, sign, d))
    return found


################################################################
def main() -> None:
    """Run the search for 2^1000."""
    found = search(LAST_INDEX, SHIFT_BITS)
    assert not found, found
    print(f"no higher power among n! +- 2^{SHIFT_BITS} for 0 <= n <= {LAST_INDEX}")


if __name__ == "__main__":
    main()
