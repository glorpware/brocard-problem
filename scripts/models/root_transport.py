"""R3.17: exact factorial-root paths, independently checked by two methods.

For a target N, put M_n=n!/4 and let h be the least n>=4 with M_n**2>=M_N.
The candidates are 0<x<M_h with M_h|x(x+1) and x(x+1)<=M_N.  A path keeps
the same integer x and dies at the first k>h with M_k not dividing x(x+1).
Nonzero lifts cannot enter this size window.  The final surviving paths are
checked against x(x+1)=M_N; their existence is not assumed.

Method A uses Legendre valuations and global CRT idempotents, and divides the
quotient successively.  Method B lifts factorial residues one step at a time,
without prime factorization, and tests divisibility by full factorial moduli.
The complete sorted residue lists and the death index of every candidate must
agree, not just their counts or hashes.  All arithmetic is exact.

Usage: python scripts/models/root_transport.py --through 120 --output FILE.json
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Types --- #


################################################################
@dataclass(frozen=True)
class TargetResult:
    """Compact reproducible summary of every path for one target."""

    n: int
    anchor: int
    residue_count: int
    candidate_count: int
    death_delay_counts: dict[int, int]
    surviving_x: list[str]
    maximum_death_delay: int
    maximum_delay_witnesses: list[str]
    residue_sha256: str
    path_sha256: str


# --- Helpers --- #


################################################################
def factorial_moduli(through: int) -> list[int]:
    """Build M_n recursively; indices below four are unused."""
    if through < 4:
        raise ValueError("through must be at least four")
    values = [0, 0, 0, 0, 6]
    for n in range(5, through + 1):
        values.append(n * values[-1])
    return values


################################################################
def anchor(n: int, values: list[int]) -> int:
    """Find the least permitted anchor by exact integer comparisons."""
    if n < 4 or n >= len(values):
        raise ValueError("target is outside the modulus table")
    h = 4
    while values[h] * values[h] < values[n]:
        h += 1
    return h


################################################################
def legendre_blocks(h: int) -> list[int]:
    """Obtain the full prime-power blocks of h!/4 by trial primes and Legendre."""
    blocks = []
    for p in range(2, h + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        exponent = -2 if p == 2 else 0
        quotient = h
        while quotient:
            quotient //= p
            exponent += quotient
        blocks.append(p**exponent)
    return blocks


################################################################
def crt_roots(h: int) -> tuple[int, list[int]]:
    """Method A: form all CRT subsets of the residues 0 and -1 at each block."""
    if h < 4:
        raise ValueError("anchor must be at least four")
    blocks = legendre_blocks(h)
    modulus = factorial(h) // 4
    assert prod(blocks) == modulus
    roots = [0]
    for block in blocks:
        complement = modulus // block
        idempotent = complement * pow(complement, -1, block)
        roots += [(x - idempotent) % modulus for x in roots]
    roots.sort()
    assert len(roots) == 1 << len(blocks)
    return modulus, roots


################################################################
def lifted_roots(through: int) -> Iterator[tuple[int, int, list[int]]]:
    """Method B: lift every canonical residue, with no factorization or CRT blocks.

    If the next k divides M, one old digit is forced.  If gcd(k,M)=1,
    k is a new prime in this factorial progression and each of x and x+1
    gives one digit.  The remaining early steps are enumerated directly.
    """
    if through < 4:
        raise ValueError("through must be at least four")
    modulus = 6
    roots = [x for x in range(modulus) if x * (x + 1) % modulus == 0]
    yield 4, modulus, roots
    for k in range(5, through + 1):
        grown = modulus * k
        if modulus % k == 0:
            next_roots = []
            for x in roots:
                quotient, remainder = divmod(x * (x + 1), modulus)
                assert remainder == 0
                digit = -quotient * (2 * x + 1) % k
                next_roots.append(x + digit * modulus)
        elif gcd(k, modulus) == 1:
            inverse = pow(modulus, -1, k)
            next_roots = [
                x + ((-x - offset) * inverse % k) * modulus
                for x in roots
                for offset in (0, 1)
            ]
        else:
            assert k <= 8, "unexpected factorial step; refusing a partial scan"
            next_roots = [
                y
                for x in roots
                for digit in range(k)
                if (y := x + digit * modulus) * (y + 1) % grown == 0
            ]
        next_roots.sort()
        modulus, roots = grown, next_roots
        yield k, modulus, roots


################################################################
def death_by_quotient(x: int, h: int, n: int, modulus: int) -> int:
    """Method A: return the first death index, or zero for an endpoint survivor."""
    quotient, remainder = divmod(x * (x + 1), modulus)
    assert remainder == 0
    for k in range(h + 1, n + 1):
        quotient, remainder = divmod(quotient, k)
        if remainder:
            return k
    return 0


################################################################
def death_by_modulus(x: int, h: int, n: int, values: list[int]) -> int:
    """Method B: return first failure against the complete target-step modulus."""
    product = x * (x + 1)
    for k in range(h + 1, n + 1):
        if product % values[k]:
            return k
    return 0


################################################################
def residues_digest(roots: list[int]) -> str:
    """Hash ascending decimal residues, with exactly one newline per residue."""
    digest = hashlib.sha256()
    for x in roots:
        digest.update(f"{x}\n".encode("ascii"))
    return digest.hexdigest()


################################################################
def inspect_target(
    n: int,
    h: int,
    values: list[int],
    roots_a: list[int],
    roots_b: list[int],
    residue_hash: str,
) -> TargetResult:
    """Compare all candidate paths, then summarize their certified finite range."""
    assert roots_a == roots_b
    target = values[n]
    deaths: Counter[int] = Counter()
    surviving = []
    witnesses = []
    maximum = 0
    count = 0
    digest = hashlib.sha256()
    for x, y in zip(roots_a, roots_b, strict=True):
        if x == 0:
            continue
        product = x * (x + 1)
        if product > target:
            break
        count += 1
        a = death_by_quotient(x, h, n, values[h])
        b = death_by_modulus(y, h, n, values)
        assert a == b, (n, h, x, a, b)
        digest.update(f"{x}:{a}\n".encode("ascii"))
        if a:
            delay = a - h
            deaths[delay] += 1
            if delay > maximum:
                maximum = delay
                witnesses = [str(x)]
            elif delay == maximum:
                witnesses.append(str(x))
        else:
            assert product == target, (n, h, x)
            surviving.append(str(x))
    assert count == sum(deaths.values()) + len(surviving)
    return TargetResult(
        n=n,
        anchor=h,
        residue_count=len(roots_a),
        candidate_count=count,
        death_delay_counts=dict(sorted(deaths.items())),
        surviving_x=surviving,
        maximum_death_delay=maximum,
        maximum_delay_witnesses=witnesses,
        residue_sha256=residue_hash,
        path_sha256=digest.hexdigest(),
    )


# --- Computation --- #


################################################################
def scan(through: int) -> list[TargetResult]:
    """Run both exact methods, comparing all residues and every path."""
    values = factorial_moduli(through)
    targets: dict[int, list[int]] = {}
    for n in range(4, through + 1):
        targets.setdefault(anchor(n, values), []).append(n)
    max_anchor = max(targets)
    if len(legendre_blocks(max_anchor)) > 21:
        raise ValueError("over 2**21 residues at an anchor; no truncated scan allowed")
    results = []
    for h, modulus_b, roots_b in lifted_roots(max_anchor):
        if h not in targets:
            continue
        modulus_a, roots_a = crt_roots(h)
        assert modulus_a == modulus_b == values[h]
        assert roots_a == roots_b, f"complete residue lists differ at h={h}"
        residue_hash = residues_digest(roots_a)
        for n in targets[h]:
            results.append(inspect_target(n, h, values, roots_a, roots_b, residue_hash))
    return sorted(results, key=lambda row: row.n)


################################################################
def report(through: int, results: list[TargetResult]) -> dict[str, object]:
    """Build a deterministic certificate summary without timestamps or paths."""
    maximum = max(row.maximum_death_delay for row in results)
    death_counts: Counter[int] = Counter()
    for row in results:
        death_counts.update(row.death_delay_counts)
    return {
        "schema": "brocard-root-transport-v1",
        "claim": "R3.17 finite extension",
        "range_inclusive": [4, through],
        "candidate_definition": "0<x<M_h; M_h|x(x+1); x(x+1)<=M_N",
        "anchor_definition": "least h>=4 with (h!/4)^2>=N!/4",
        "death_definition": "least k in [h+1,N] with M_k not dividing x(x+1)",
        "comparison": "all sorted residues and every candidate death index agree",
        "candidate_total": sum(row.candidate_count for row in results),
        "death_delay_counts": dict(sorted(death_counts.items())),
        "maximum_death_delay": maximum,
        "maximum_delay_targets": [
            row.n for row in results if row.maximum_death_delay == maximum
        ],
        "solution_pairs": [
            [row.n, 2 * int(x) + 1] for row in results for x in row.surviving_x
        ],
        "targets": [asdict(row) for row in results],
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write optional JSON and print only the aggregate findings."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=120)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be at least four")
    result = report(args.through, scan(args.through))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "targets"}, indent=2))


if __name__ == "__main__":
    main()
