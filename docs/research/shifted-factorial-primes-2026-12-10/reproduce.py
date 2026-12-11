#!/usr/bin/env python3
"""Reproduce the finite arithmetic in the Brocard prime research note.

Python 3.10+; the arithmetic uses only the standard library.
Optional --plot requires matplotlib and numpy.

Run:
    python reproduce.py --output-dir results
    python reproduce.py --output-dir results --plot

These computations provide necessary support bounds and replay individual
certificates. They do not prove an infinite exclusion or mathematical novelty.
The depth-frontier plot illustrates a deduction CONDITIONAL ON abc.
"""

# --- Imports --- #
import argparse
import csv
import json
import math
from pathlib import Path
from typing import TypedDict

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Types --- #


################################################################
class Frontier(TypedDict):
    """Numerical thresholds and their conditional interpretation."""

    weight_two: float
    weight_three: float
    full_weight: float
    beta_threshold_when_alpha_one: float
    alpha_threshold_when_beta_one: float
    equal_depth_threshold: float
    logical_status: str


################################################################
class LocalExamples(TypedDict):
    """Finite prime-power checks and witnesses for n = 9."""

    n_range: list[int]
    power: int
    successful_prime_power_checks: int
    n9_examples: list[dict[str, int]]
    n9_external_witness: dict[str, int]


# --- Helpers --- #


################################################################
def primes_through(limit: int) -> list[int]:
    """Sieve the primes up to the inclusive limit."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


################################################################
def factorial_valuation(n: int, p: int) -> int:
    """Compute the prime valuation of n! with Legendre's formula."""
    e, q = 0, n
    while q:
        q //= p
        e += q
    return e


################################################################
def digit_valuation(n: int, p: int) -> int:
    """Compute the factorial valuation from the base-p digit sum."""
    total, q = 0, n
    while q:
        q, digit = divmod(q, p)
        total += digit
    assert (n - total) % (p - 1) == 0
    return (n - total) // (p - 1)


################################################################
def support_capacity(n: int, primes: list[int]) -> dict[str, int]:
    """If N=a(a+1), each factor is >=isqrt(N); bound its prime count.

    Any subset of k blocks is bounded by the product of the k largest blocks.
    Exact comparisons, not floating point logarithms, establish the count.
    """
    F = math.factorial(n)
    N = F // 4
    threshold = math.isqrt(N)
    blocks = []
    for p in primes:
        if p > n:
            break
        exponent = factorial_valuation(n, p)
        assert exponent == digit_valuation(n, p)
        if p == 2:
            exponent -= 2
        assert exponent > 0
        blocks.append((p**exponent, p, exponent))
    assert math.prod(v for v, _, _ in blocks) == N
    blocks.sort(reverse=True)
    product, count, previous = 1, 0, 1
    while product < threshold:
        previous = product
        product *= blocks[count][0]
        count += 1
    assert previous < threshold <= product
    prefix_product = 1
    for v, p, _ in sorted(blocks, key=lambda t: t[1]):
        prefix_product *= v
        if prefix_product >= threshold:
            prefix_cutoff = p
            break
    return {
        "n": n,
        "number_of_available_primes": len(blocks),
        "minimum_blocks_per_neighbor_by_size": count,
        "first_prime_prefix_reaching_size": prefix_cutoff,
        "largest_prime_among_largest_blocks_used": max(p for _, p, _ in blocks[:count]),
        "factorial_bits": F.bit_length(),
    }


################################################################
def factorial_mod(n: int, p: int) -> int:
    """Multiply the factorial residues directly modulo p."""
    result = 1
    for j in range(2, n + 1):
        result = result * j % p
    return result


################################################################
def wilson_factorial_mod(n: int, p: int) -> int:
    """Recover the factorial residue from its complementary Wilson tail."""
    k = p - n
    t = math.prod(range(1, k)) % p
    return ((-1 if k % 2 else 1) * pow(t, -1, p)) % p


################################################################
def legendre_symbol(a: int, p: int) -> int:
    """Compute the quadratic character modulo the odd prime p."""
    t = pow(a % p, (p - 1) // 2, p)
    return -1 if t == p - 1 else t


################################################################
def witness_replay(n: int, primes: list[int], window: int = 1000) -> dict[str, object]:
    """Compare factorial residues and find witnesses in the prime window."""
    rows = []
    for p in primes:
        if not n < p <= n + window:
            continue
        direct = factorial_mod(n, p)
        complementary = wilson_factorial_mod(n, p)
        assert direct == complementary
        residue = (direct + 1) % p
        symbol = legendre_symbol(residue, p)
        rows.append(
            {"prime": p, "offset": p - n, "residue": residue, "legendre_symbol": symbol}
        )
        if symbol == -1:
            return {
                "n": n,
                "first_prime": rows[0]["prime"],
                "first_witness": p,
                "offset": p - n,
                "earlier_positive_tests": sum(
                    r["legendre_symbol"] == 1 for r in rows[:-1]
                ),
                "tests": rows,
            }
    raise RuntimeError("No witness in the requested finite window")


################################################################
def hensel_root_odd(A: int, p: int, exponent: int) -> int:
    """Lift a square root through successive powers of an odd prime."""
    assert p % 2
    assert A % p == 1
    root, modulus = 1, p
    for _ in range(1, exponent):
        assert (A - root * root) % modulus == 0
        correction = ((A - root * root) // modulus * pow(2 * root, -1, p)) % p
        root += correction * modulus
        modulus *= p
        assert (root * root - A) % modulus == 0
    return root


################################################################
def hensel_root_two(A: int, exponent: int) -> int:
    """Find a compatible root modulo a power of two."""
    assert exponent >= 3
    assert A % 8 == 1
    roots, modulus = [1, 3, 5, 7], 8
    for _ in range(3, exponent):
        roots = [
            s
            for r in roots
            for s in (r, r + modulus)
            if (s * s - A) % (2 * modulus) == 0
        ]
        modulus *= 2
        assert len(roots) == 4
    return min(roots)


################################################################
def local_examples(primes: list[int]) -> LocalExamples:
    """Check the finite local-solubility examples against the prime list."""
    count = 0
    examples = []
    for n in range(4, 41):
        A = math.factorial(n) + 1
        for p in primes:
            if p > n:
                break
            root = hensel_root_two(A, 8) if p == 2 else hensel_root_odd(A, p, 8)
            modulus = p**8
            assert (root * root - A) % modulus == 0
            count += 1
            if n == 9:
                examples.append({"prime": p, "modulus": modulus, "root": root})
    assert legendre_symbol(math.factorial(9) + 1, 11) == -1
    return {
        "n_range": [4, 40],
        "power": 8,
        "successful_prime_power_checks": count,
        "n9_examples": examples,
        "n9_external_witness": {"prime": 11, "residue": 2},
    }


################################################################
def ring_multiply(
    u: tuple[int, int], v: tuple[int, int], D: int, modulus: int
) -> tuple[int, int]:
    """Multiply quadratic-ring coordinates modulo the given integer."""
    x, y = u
    z, w = v
    return ((x * z + D * y * w) % modulus, (x * w + y * z) % modulus)


################################################################
def scalar_order(x: int, y: int, D: int, modulus: int) -> int:
    """Find the first positive power whose second coordinate vanishes."""
    assert x * x - D * y * y == 1
    current = (1, 0)
    for k in range(1, modulus * modulus + 1):
        current = ring_multiply(current, (x, y), D, modulus)
        if current[1] == 0:
            return k
    raise RuntimeError("Order bound exceeded")


################################################################
def arithmetic_examples() -> dict[str, object]:
    """Evaluate the finite arithmetic examples accompanying the report."""
    assert math.factorial(7) // 4 == 2**2 * 3**2 * 5 * 7 == 35 * 36
    assert 49**2 - 1 == 2**5 * 3 * 5**2
    assert 5 * (math.factorial(8) // 4) == 224 * 225
    q = 2834329
    assert all(q % p for p in primes_through(math.isqrt(q)))
    assert math.factorial(12) + 1 == 13**2 * q
    r2 = scalar_order(8, 3, 7, 16)
    r3 = scalar_order(8, 3, 7, 9)
    assert (r2, r3) == (2, 3)
    T0, T1 = 1, 3
    values = [T0, T1]
    for _ in range(4):
        T0, T1 = T1, 6 * T1 - T0
        values.append(T1)
    assert values[4] ** 2 <= math.factorial(10) + 1 < values[5] ** 2
    assert math.lcm(r2, r3) > 4
    return {
        "n7_factorization": "7!/4 = 2^2 * 3^2 * 5 * 7 = 35 * 36",
        "n12_factorization": {"13": 2, "2834329": 1},
        "n8_relaxed_pair": [224, 225],
        "n10_pell_certificate": {
            "D": 7,
            "unit": [8, 3],
            "height_index_bound": 4,
            "orders_mod16_mod9": [r2, r3],
            "joint_order": math.lcm(r2, r3),
        },
    }


################################################################
def depth_frontier() -> Frontier:
    """Compute the conditional two-prime depth thresholds."""
    w2, w3 = math.log(2), math.log(3) / 2
    return {
        "weight_two": w2,
        "weight_three": w3,
        "full_weight": w2 + w3,
        "beta_threshold_when_alpha_one": (1 - w2) / w3,
        "alpha_threshold_when_beta_one": (1 - w3) / w2,
        "equal_depth_threshold": 1 / (w2 + w3),
        "logical_status": (
            "Under abc; strict inequality excludes only for sufficiently large n."
        ),
    }


################################################################
def draw_frontier(destination: Path) -> None:
    """Plot the two-prime depth bound at the requested destination."""
    import matplotlib
    import numpy as np

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    alpha = np.linspace(0, 1.06, 500)
    beta = (1 - alpha * math.log(2)) / (math.log(3) / 2)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, ax = plt.subplots(figsize=(8.2, 5.5), layout="constrained")
    ax.set_facecolor("#f7fafc")
    ax.fill_between(alpha, np.minimum(np.maximum(beta, 0), 1.06), 1.06, color="#f5d8ca")
    ax.plot(
        alpha, beta, color="#9b4329", lw=2.2, label=r"$\alpha\log 2+\beta\log 3/2=1$"
    )
    ax.scatter([1], [1], s=70, color="#102a43", zorder=5)
    ax.annotate(
        "Full factorial depths (1, 1)",
        (1, 1),
        xytext=(0.32, 0.99),
        arrowprops={"arrowstyle": "-", "color": "#102a43"},
        color="#102a43",
    )
    ax.text(
        0.22,
        0.34,
        "This argument gives no exclusion",
        color="#334e68",
        ha="center",
        fontsize=10,
    )
    ax.text(
        0.89,
        0.86,
        "Eventually excluded\nassuming abc",
        color="#81351f",
        ha="center",
        fontsize=11,
    )
    d = depth_frontier()
    ax.scatter(
        [1, d["alpha_threshold_when_beta_one"]],
        [d["beta_threshold_when_alpha_one"], 1],
        color="#9b4329",
        s=30,
        zorder=5,
    )
    ax.annotate(
        "0.55862",
        (1, d["beta_threshold_when_alpha_one"]),
        xytext=(-8, -19),
        textcoords="offset points",
        ha="right",
        fontsize=9,
        color="#81351f",
    )
    ax.annotate(
        "0.65021",
        (d["alpha_threshold_when_beta_one"], 1),
        xytext=(-12, -19),
        textcoords="offset points",
        ha="right",
        fontsize=9,
        color="#81351f",
    )
    ax.set(
        xlim=(0, 1.06),
        ylim=(0, 1.06),
        xlabel=r"$\alpha$: fraction of the factorial exponent at 2",
        ylabel=r"$\beta$: fraction of the factorial exponent at 3",
    )
    ax.set_title(
        "Two prime exponents can force a larger prime",
        loc="left",
        weight="bold",
        pad=15,
    )
    ax.text(
        0,
        1.09,
        "Consecutive n-smooth integers; asymptotic implication only",
        transform=ax.transAxes,
        fontsize=10,
        color="#486581",
    )
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1])
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1])
    ax.grid(alpha=0.18)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    fig.savefig(destination, dpi=190, facecolor="white")
    plt.close(fig)


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the reproduce calculations and report their results."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    primes = primes_through(464000)
    capacities = [
        support_capacity(n, primes) for n in [4, 5, 7, 10, 100, 1000, 10000, 100000]
    ]
    replays = [witness_replay(n, primes) for n in [99888, 462915]]
    local = local_examples(primes)
    report = {
        "scope": "Finite exact arithmetic; no global exclusion and no novelty claim.",
        "support_capacity": capacities,
        "modular_witness_replays": replays,
        "local_squares": local,
        "arithmetic_examples": arithmetic_examples(),
        "conditional_depth_frontier": depth_frontier(),
    }
    (args.output_dir / "calculations.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    with (args.output_dir / "support_capacity.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(capacities[0]))
        writer.writeheader()
        writer.writerows(capacities)
    if args.plot:
        draw_frontier(args.output_dir / "two_prime_depth_frontier.png")
    print(
        json.dumps(
            {
                "support_capacity": capacities,
                "witnesses": [
                    {k: v for k, v in r.items() if k != "tests"} for r in replays
                ],
                "local_square_checks": local["successful_prime_power_checks"],
                "conditional_frontier": report["conditional_depth_frontier"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
