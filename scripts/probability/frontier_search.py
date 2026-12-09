"""Find primes that rule out n! + 1 being a square for n just beyond 10^15.

Standard library only:

    python frontier_search.py OUTPUT_FOLDER

It writes into OUTPUT_FOLDER, which it creates when missing: frontier.csv (one witness
prime per index), primes.json (Pratt certificates) and primes.csv (the same
certificates as a table). The independent verifier scripts/modular/frontier_cover.py
checks the same interval from the witness-prime list.
"""

# --- Imports --- #
import argparse
import csv
import json
from math import gcd, prod
from pathlib import Path

# --- Configuration --- #
BASE = 10**15
COUNT = 10_000
# Miller-Rabin with these bases is deterministic below 3.3 * 10^24.
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


# --- Primes and factors --- #


################################################################
def is_prime(n: int) -> bool:
    """Return whether n is prime."""
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    odd, twos = n - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in BASES:
        value = pow(base, odd, n)
        if value in (1, n - 1):
            continue
        for _ in range(twos - 1):
            value = value * value % n
            if value == n - 1:
                break
        else:
            return False
    return True


################################################################
def next_prime(n: int) -> int:
    """Return the least prime above n."""
    n += 1
    while not is_prime(n):
        n += 1
    return n


################################################################
def find_factor(n: int) -> int:
    """Return a proper factor of the composite n (Pollard's rho)."""
    if n % 2 == 0:
        return 2
    shift = 1
    while True:
        slow = fast = 2
        factor = 1
        while factor == 1:
            slow = (slow * slow + shift) % n
            fast = (fast * fast + shift) % n
            fast = (fast * fast + shift) % n
            factor = gcd(slow - fast, n)
        if factor != n:
            return factor
        shift += 1


################################################################
def factorize(n: int) -> dict[int, int]:
    """Return the prime factorization of n."""
    found: dict[int, int] = {}
    pending = [n]
    while pending:
        value = pending.pop()
        if value == 1:
            continue
        if is_prime(value):
            found[value] = found.get(value, 0) + 1
            continue
        factor = find_factor(value)
        pending += [factor, value // factor]
    return found


# --- Search --- #


################################################################
def factorial_residue(n: int, p: int) -> int:
    """Return n! mod p for a prime p > n, by Wilson's theorem."""
    complement = 1
    for factor in range(n + 1, p):
        complement = complement * factor % p
    return -pow(complement, -1, p) % p


################################################################
def find_witnesses(base: int, count: int) -> dict[int, tuple[int, int]]:
    """Return n -> (p, (n! + 1) mod p) with that residue a nonsquare modulo p."""
    first, last = base + 1, base + count
    found: dict[int, tuple[int, int]] = {}
    p = first
    while first not in found:
        p = next_prime(p)
        residue = (factorial_residue(first, p) + 1) % p
        if pow(residue, (p - 1) // 2, p) == p - 1:
            found[first] = (p, residue)
    p = last
    while len(found) < count:
        p = next_prime(p)
        value = factorial_residue(first, p)
        for n in range(first, last + 1):
            residue = (value + 1) % p
            if n not in found and pow(residue, (p - 1) // 2, p) == p - 1:
                found[n] = (p, residue)
            value = value * (n + 1) % p
    return found


################################################################
def certificates(primes: set[int]) -> dict[int, tuple[int, list[tuple[int, int]]]]:
    """Return a Pratt certificate (generator, factors of p-1) for each prime used."""
    proofs: dict[int, tuple[int, list[tuple[int, int]]]] = {2: (1, [])}

    def certify(p: int) -> None:
        if p in proofs:
            return
        factors = sorted(factorize(p - 1).items())
        # An explicit test, because an assert statement vanishes under python -O.
        if prod(q**e for q, e in factors) != p - 1:
            raise ValueError(f"the factors found do not multiply to {p - 1}")
        for q, _ in factors:
            certify(q)
        g = 2
        while pow(g, p - 1, p) != 1 or any(
            pow(g, (p - 1) // q, p) == 1 for q, _ in factors
        ):
            g += 1
        proofs[p] = (g, factors)

    for p in sorted(primes):
        certify(p)
    return dict(sorted(proofs.items()))


# --- Entry point --- #


################################################################
def main() -> int:
    """Search the interval and write the certificates to the folder given."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output", type=Path, help="folder for frontier.csv, primes.json and primes.csv"
    )
    output: Path = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    found = find_witnesses(BASE, COUNT)
    primes = {p for p, _ in found.values()}
    with (output / "frontier.csv").open("w", newline="") as handle:
        out = csv.writer(handle)
        out.writerow(["n_offset", "p_offset", "residue"])
        for n, (p, residue) in sorted(found.items()):
            out.writerow([n - BASE, p - BASE, residue])
    proofs = certificates(primes)
    data = {str(p): [g, factors] for p, (g, factors) in proofs.items()}
    (output / "primes.json").write_text(
        json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8"
    )
    with (output / "primes.csv").open("w", newline="") as handle:
        out = csv.writer(handle)
        out.writerow(["prime", "generator", "factors_of_p_minus_1"])
        for p, (g, factors) in proofs.items():
            out.writerow([p, g, " ".join(f"{q}^{e}" for q, e in factors)])
    print(
        f"{len(found)} indices covered, {len(primes)} witness primes,"
        f" {len(proofs)} certificate nodes"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
