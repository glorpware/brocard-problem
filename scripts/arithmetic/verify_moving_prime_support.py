#!/usr/bin/env python3
"""Independent exact audit of the single-binary-depth prime-power census.

This file is deliberately standalone. It shares no helper code with a producer.
Primality uses trial division; factorial depths use an exact factorial integer;
the exponent loop runs downwards; smoothness uses repeated gcd saturation.

Coverage relies on the separately proved elementary inequality
  r < 2 C(n), C(n)=2+sum_{odd prime p<=n}(p-1),
for n-smooth neighbours X=q^r+/-1 with n>=4. No user height cap occurs.
"""

# --- Imports --- #
import hashlib
import json
from math import factorial, gcd, isqrt

# --- Entry point --- #


################################################################
# For each index both signs share the same residue and primorial.
def main() -> None:
    """Audit binary-depth witnesses using descending powers and gcd saturation."""
    records = []
    signed_cases = 0
    residue_passes = 0
    exponent_bounds = {}
    for n in range(4, 24):
        # Trial division by all integers is independent of any prime sieve.
        primes = []
        for candidate in range(2, n + 1):
            if all(
                candidate % divisor != 0 for divisor in range(2, isqrt(candidate) + 1)
            ):
                primes.append(candidate)
        primorial = 1
        for p in primes:
            primorial *= p

        # Compute v_2(n!/4) directly, not from Legendre's floor sum.
        remaining = factorial(n) // 4
        depth = 0
        while remaining % 2 == 0:
            remaining //= 2
            depth += 1
        modulus = 2**depth
        c_n = 2 + sum(p - 1 for p in primes if p != 2)
        exponent_bounds[n] = 2 * c_n

        # All prime-power Y must be odd, because the prescribed depth is >=1.
        for exponent in range(2 * c_n - 1, 0, -1):
            for q in reversed(primes[1:]):
                residue = pow(q, exponent, modulus)
                for sign in (1, -1):
                    signed_cases += 1
                    if (residue + sign) % modulus != 0:
                        continue
                    residue_passes += 1
                    y = pow(q, exponent)
                    x = y + sign
                    # Removing gcd(remaining,primorial) repeatedly removes
                    # exactly the prime factors <=n, with arbitrary exponents.
                    remaining = x
                    divisor = gcd(remaining, primorial)
                    while divisor > 1:
                        remaining //= divisor
                        divisor = gcd(remaining, primorial)
                    if remaining == 1:
                        records.append((n, x, y, q, exponent))

    records.sort()
    assert len(records) == len(set(records))
    csv_bytes = "".join(",".join(str(v) for v in row) + "\n" for row in records).encode(
        "ascii"
    )
    output = {
        "claim_scope": (
            "Complete finite census n=4..23 under the proved exponent "
            "bound; no arbitrary height cutoff."
        ),
        "schema": ["n", "X", "Y", "prime_base_q", "exponent_r"],
        "method": (
            "trial primality; direct exact factorial depth; descending "
            "exponent order; modular depth filter; gcd saturation "
            "smoothness"
        ),
        "signed_cases": signed_cases,
        "binary_residue_passes": residue_passes,
        "strict_exponent_bounds": exponent_bounds,
        "record_count": len(records),
        "records": records,
        "records_csv_sha256": hashlib.sha256(csv_bytes).hexdigest(),
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
