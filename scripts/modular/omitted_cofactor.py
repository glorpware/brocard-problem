"""Compare three exact omitted-cofactor filters for doubled factorial solutions.

Write N=n!/4=A W² with all odd-exponent blocks in A. If N=t²(t²-1),
the omitted cofactor z=W/t is a unitary divisor of W with A z⁴ < W².
For G the largest odd-exponent block (or 1), it satisfies z² = W² mod G.
When A G² >= W² the least residue determines z². Outside this range the
filter returns 'uncovered'. A second filter folds the two roots modulo m,
using m=2^(e-1) for a block 2^e with e>=3 and the full block otherwise.
It selects the block maximizing m and uses uniqueness when m>=2H, where
H is the largest integer with A H^4 < W^2. The third filter uses the
shortest ascending-prime prefix G with W² < A G² + G. All arithmetic
uses integers. These filters never test the quartic equation.
"""

import argparse
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, field
from math import gcd, isqrt

type Blocks = list[tuple[int, int]]
type Result = tuple[str, int | None]


def sieve(limit: int) -> list[int]:
    """Return all primes through limit."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def legendre_products(n: int, primes: list[int]) -> tuple[int, int, Blocks]:
    """Rebuild the even half-product and odd blocks from floor valuations."""
    w = a = 1
    blocks = []
    for p in primes:
        if p > n:
            break
        e = -2 if p == 2 else 0
        quotient = n
        while quotient >= p:
            quotient //= p
            e += quotient
        if e % 2:
            block = p**e
            a *= block
            blocks.append((p, block))
        else:
            w *= p ** (e // 2)
    return w, a, blocks


def least_residue_filter(w: int, a: int, g: int) -> Result:
    """Use the least square residue when the largest block covers the interval."""
    square = w * w
    if square <= a:
        return "capacity", None
    if a * g * g < square:
        return "uncovered", None
    # Capacity and coverage together imply g > 1. Also gcd(w,g)=1.
    residue = pow(w, 2, g)
    return test_residue(w, a, residue)


def test_residue(w: int, a: int, residue: int) -> Result:
    """Test whether a recovered square can be a positive omitted unitary divisor."""
    square = w * w
    z = isqrt(residue)
    if z == 0 or z * z != residue:
        return "nonsquare", None
    if a * residue * residue >= square:
        return "size", None
    if w % z or gcd(z, w // z) != 1:
        return "nonunitary", None
    return "candidate", z


def unit_roots(w: int, g: int) -> set[int]:
    """All roots of x² = w² mod the prime power g > 1, for gcd(w,g)=1."""
    roots = {w % g, (-w) % g}
    if g % 8 == 0:
        roots.update({(w + g // 2) % g, (-w + g // 2) % g})
    return roots


def root_class_filter(w: int, a: int, g: int, *, folded: bool) -> Result:
    """Independently enumerate the prime-power roots under each coverage rule."""
    # Largest possible integer z⁴, with a z⁴ strictly below w².
    limit = (w * w - 1) // a
    if limit == 0:
        return "capacity", None
    if folded:
        effective = g // 2 if g % 8 == 0 else g
        if (effective // 2 + 1) ** 4 <= limit:
            return "uncovered", None
    elif limit >= g * g:
        return "uncovered", None
    bound = isqrt(isqrt(limit))
    # Now 1 <= z <= bound < g, so take one representative per class.
    witnesses = [
        z
        for z in unit_roots(w, g)
        if 1 <= z <= bound and w % z == 0 and gcd(w // z, z) == 1
    ]
    if len(witnesses) > 1:
        raise AssertionError(("multiple witnesses", w, a, g, witnesses))
    return ("candidate", witnesses[0]) if witnesses else ("excluded", None)


def folded_residue_filter(w: int, a: int, m: int) -> Result:
    """Test the only possible representative among the two folded roots."""
    bound = isqrt(isqrt((w * w - 1) // a))
    if bound == 0:
        return "capacity", None
    if m < 2 * bound:
        return "uncovered", None
    z = min(w % m, (-w) % m)
    if not 1 <= z <= bound:
        return "outside_interval", None
    if w % z or gcd(w // z, z) != 1:
        return "nonunitary", None
    return "candidate", z


def trial_factors(n: int) -> Iterator[tuple[int, int]]:
    """Factor an integer by trial division, yielding (prime, exponent)."""
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            yield p, e
        p = 3 if p == 2 else p + 2
    if n > 1:
        yield n, 1


def incremental_products(
    through: int,
) -> Iterator[tuple[int, int, int, Blocks, dict[int, int]]]:
    """Update the products by trial-factoring only the new factorial factor."""
    # Start at 4!/4 = 6. Remove each changed block before adding its replacement.
    exponents = {2: 1, 3: 1}
    odd_blocks = {2: 2, 3: 3}
    w, a = 1, 6
    for n in range(4, through + 1):
        if n > 4:
            for p, increment in trial_factors(n):
                old = exponents.get(p, 0)
                if old % 2:
                    a //= odd_blocks.pop(p)
                else:
                    w //= p ** (old // 2)
                new = old + increment
                exponents[p] = new
                if new % 2:
                    odd_blocks[p] = p**new
                    a *= odd_blocks[p]
                else:
                    w *= p ** (new // 2)
        yield n, w, a, sorted(odd_blocks.items()), exponents


def brute_witnesses(exponents: dict[int, int], w: int, a: int, g: int) -> list[int]:
    """Enumerate all unitary divisors for a small-range cross-check."""
    blocks = [p ** (e // 2) for p, e in exponents.items() if e % 2 == 0]
    if len(blocks) > 20:
        raise ValueError("brute check capped at 20 even-exponent blocks")
    products = [1]
    for block in blocks:
        products += [z * block for z in products]
    return [z for z in products if a * z**4 < w * w and (w * w - z * z) % g == 0]


def prefix_filter(w: int, a: int, blocks: Blocks) -> tuple[int, int, int, Result]:
    """Grow G until the sharpened bound guarantees z² < G."""
    e = w * w
    g = 1
    if e <= a:
        return g, 0, 0, ("capacity", None)
    for length, (p, block) in enumerate(blocks, 1):
        g *= block
        if e < a * g * g + g:
            return g, length, p, test_residue(w, a, e % g)
    return g, len(blocks), 0, ("uncovered", None)


def prefix_crt(w: int, a: int, blocks: Blocks) -> tuple[int, Result]:
    """Select the same prefix by a scalar bound, then reconstruct by per-block CRT."""
    e = w**2
    if e <= a:
        return 1, ("capacity", None)
    r = isqrt(e // a)
    # Largest r with A r²+r <= E is floor(sqrt(E/A)) or one less.
    if a * r**2 + r > e:
        r -= 1
    g = 1
    for size, (_, block) in enumerate(blocks, 1):
        g *= block
        if g > r:
            used = size
            break
    else:
        return g, ("uncovered", None)
    residue, product = 0, 1
    for _, block in blocks[:used]:
        step = (pow(w, 2, block) - residue) * pow(product, -1, block) % block
        residue += product * step
        product *= block
    root = isqrt(residue)
    bound = isqrt(isqrt((e - 1) // a))
    if (
        1 <= root <= bound
        and root**2 == residue
        and w % root == 0
        and gcd(root, w // root) == 1
    ):
        return product, ("candidate", root)
    return product, ("excluded", None)


@dataclass
class Tally:
    """Accumulate coverage and witnesses for one necessary filter."""

    counts: Counter[str] = field(default_factory=Counter)
    candidates: list[tuple[int, int]] = field(default_factory=list)
    proper: int = 0
    last_uncovered: int | None = None

    def record(self, n: int, result: Result, modulus: int, a: int) -> None:
        """Count a proper divisor only among capacity-passing covered indices."""
        status, z = result
        self.counts[status] += 1
        if z is not None:
            self.candidates.append((n, z))
        if status == "uncovered":
            self.last_uncovered = n
        elif status != "capacity" and modulus < a:
            self.proper += 1

    def show(self, name: str) -> None:
        """Print counts with all uncovered indices retained."""
        c = self.counts
        total = c.total()
        passing = total - c["capacity"]
        excluded = {
            k: v
            for k, v in sorted(c.items())
            if k not in {"capacity", "uncovered", "candidate"}
        }
        print(name)
        uncovered = c["uncovered"]
        print(f"  total={total} capacity_pass={passing} covered={passing - uncovered}")
        print(f"proper={self.proper} uncovered={uncovered} last={self.last_uncovered}")
        print(f"  exclusions={excluded} covered_candidates_(n,z)={self.candidates}")
        print(f"  retained_including_uncovered={c['uncovered'] + len(self.candidates)}")


def compare(through: int, brute_through: int) -> None:
    """Cross-check products and all three predicates at each index."""
    names = ("least square residue", "folded residue", "ascending-prime prefix")
    tallies = [Tally() for _ in names]
    max_length = max_prime = 0
    prefix_uncovered: list[int] = []
    factorial_quarter = 6
    primes = sieve(through)
    excluded = {"nonsquare", "size", "nonunitary", "outside_interval"}
    for n, w, a, blocks, exponents in incremental_products(through):
        if n > 4:
            factorial_quarter *= n
        lab_w, lab_a, lab_blocks = legendre_products(n, primes)
        if w**2 * a != factorial_quarter or (w, a, blocks) != (
            lab_w,
            lab_a,
            lab_blocks,
        ):
            raise AssertionError(("factor products", n))
        g = max((b for _, b in lab_blocks), default=1)
        m = max((b // 2 if p == 2 and b >= 8 else b for p, b in lab_blocks), default=1)
        folded_block = max(
            (b for _, b in blocks), key=lambda b: b // 2 if b % 8 == 0 else b, default=1
        )
        by_square = least_residue_filter(lab_w, lab_a, g)
        by_fold = folded_residue_filter(lab_w, lab_a, m)
        prefix, length, prime, by_prefix = prefix_filter(lab_w, lab_a, lab_blocks)
        crt_modulus, crt_result = prefix_crt(w, a, blocks)
        if crt_modulus != prefix:
            raise AssertionError(("prefix mismatch", n))
        if by_prefix[0] not in {"capacity", "uncovered"}:
            max_length = max(max_length, length)
            max_prime = max(max_prime, prime)
        if by_prefix[0] == "uncovered":
            prefix_uncovered.append(n)

        checks = (
            (by_square, root_class_filter(w, a, g, folded=False), g),
            (by_fold, root_class_filter(w, a, folded_block, folded=True), folded_block),
            (by_prefix, crt_result, prefix),
        )
        for tally, (result, other, modulus) in zip(tallies, checks, strict=True):
            status, z = result
            if other != ("excluded" if status in excluded else status, z):
                raise AssertionError(("filter mismatch", n, modulus, result, other))
            if n <= brute_through and status != "uncovered":
                witnesses = brute_witnesses(exponents, w, a, modulus)
                if witnesses != ([] if z is None else [z]):
                    raise AssertionError(("subset enumeration", n, result, witnesses))
            if n == 7 and result != ("candidate", 1):
                raise AssertionError("known n=7 witness lost")
            tally.record(n, result, modulus, a)
    for name, tally in zip(names, tallies, strict=True):
        tally.show(name)
    print(f"uncovered_prefix_indices={prefix_uncovered}")
    print(f"covered_prefix_max_blocks={max_length} max_cutoff_prime={max_prime}")
    print(f"subset_check_covered_and_capacity_through={min(through, brute_through)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=4000)
    parser.add_argument("--brute-through", type=int, default=128)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be at least 4")
    compare(args.through, args.brute_through)
