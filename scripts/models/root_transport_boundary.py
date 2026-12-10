"""Independently enumerate the boundary moduli for the four-step path law.

This check does not use the meet-in-the-middle search or root_transport.py.
It factors 83!/4 and 84!/4 directly, enumerates every CRT assignment in Gray
order without retaining the roots, and compares the least positive residues
with the target windows for N=135,136,137,138.  It also verifies the N=138
witness by direct factorial divisibility.  All comparisons use integers.
"""

# --- Imports --- #
import argparse
import json
from math import factorial, prod
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

WITNESS = int(
    "882419515308450591981957206434122189974382596610607397751270894620961926575"
    "2502587838332831614894079999999999999999999"
)


# --- Helpers --- #


################################################################
def direct_blocks(modulus: int, bound: int) -> list[int]:
    """Extract full prime-power blocks by trial dividing the actual integer."""
    remaining = modulus
    blocks = []
    for divisor in range(2, bound + 1):
        block = 1
        while remaining % divisor == 0:
            block *= divisor
            remaining //= divisor
        if block > 1:
            blocks.append(block)
    assert remaining == 1
    assert prod(blocks) == modulus
    return blocks


################################################################
def inverse(a: int, modulus: int) -> int:
    """Compute an inverse by extended Euclid rather than modular exponentiation."""
    old_r, r = a, modulus
    old_s, s = 1, 0
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
    assert old_r == 1
    return old_s % modulus


################################################################
def minimum_by_gray(n: int) -> tuple[int, int]:
    """Enumerate all 2^omega roots exactly, using one modular update per root."""
    modulus = factorial(n) // 4
    blocks = direct_blocks(modulus, n)
    if len(blocks) > 23:
        raise ValueError("more than 2**23 roots; no partial enumeration allowed")
    weights = []
    for block in blocks:
        complement = modulus // block
        weights.append((-complement * inverse(complement, block)) % modulus)
    root, least = 0, modulus
    for index in range(1, 1 << len(blocks)):
        bit = index & -index
        weight = weights[bit.bit_length() - 1]
        gray = index ^ (index >> 1)
        root = (root + weight if gray & bit else root - weight) % modulus
        if 0 < root < least:
            least = root
    assert least * (least + 1) % modulus == 0
    return least, 1 << len(blocks)


################################################################
def verify_witness() -> dict[str, object]:
    """Check canonical size, target size, anchor minimality and first death."""
    product = WITNESS * (WITNESS + 1)
    target = factorial(138) // 4
    modulus = factorial(80) // 4
    assert 0 < WITNESS < modulus
    assert (factorial(79) // 4) ** 2 < target <= modulus**2
    assert product <= target
    assert product % modulus == 0
    quotient = product // modulus
    remainders = []
    for k in range(81, 86):
        q, remainder = divmod(quotient, k)
        remainders.append([k, remainder])
        assert (product % (factorial(k) // 4) == 0) == (k <= 84)
        if remainder == 0:
            quotient = q
    assert remainders == [[81, 0], [82, 0], [83, 0], [84, 0], [85, 34]]
    return {
        "target": 138,
        "anchor": 80,
        "x": str(WITNESS),
        "first_death": 85,
        "death_delay": 5,
        "successive_quotient_remainders": remainders,
    }


################################################################
def scan_boundary() -> dict[str, object]:
    """Verify the two minima and all four target-window comparisons."""
    minima = {n: minimum_by_gray(n) for n in (83, 84)}
    targets = []
    for n, h in ((135, 79), (136, 79), (137, 80), (138, 80)):
        target = factorial(n) // 4
        assert (factorial(h - 1) // 4) ** 2 < target <= (factorial(h) // 4) ** 2
        root, count = minima[h + 4]
        survives = root * (root + 1) <= target
        assert survives == (n == 138)
        targets.append(
            {
                "target": n,
                "anchor": h,
                "modulus_index": h + 4,
                "complete_residue_count": count,
                "least_positive_root": str(root),
                "survives_four_steps": survives,
            }
        )
    return {
        "schema": "brocard-root-transport-boundary-v1",
        "method": "direct factorial factorization, extended Euclid, full Gray scan",
        "residue_assignments_checked": sum(count for _, count in minima.values()),
        "targets": targets,
        "witness": verify_witness(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the complete boundary check and optionally save deterministic JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = scan_boundary()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
