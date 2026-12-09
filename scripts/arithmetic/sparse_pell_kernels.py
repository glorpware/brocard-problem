"""Check the restricted squarefree kernels arising from at most five support primes."""

import argparse
import sys
from itertools import combinations
from math import comb, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pell_local_ranks import seed_depth
from smooth_pell_depths import pell_unit

from brocard_tools.numbers import primes_up_to


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def main() -> None:
    """Compare local lifting with direct powers of verified integral units."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=239, choices=(239, 401))
    ceiling: int = parser.parse_args().through
    index_cap = (ceiling + 1) // 2
    primes = primes_up_to(ceiling)[2:]
    count = largest = greatest_first_depth = 0
    direct_modulus = 1 << 30
    for size in range(4):
        for factors in combinations(primes, size):
            odd_part = prod(factors)
            for small in (1, 2, 3, 6):
                d = small * odd_part
                if d == 1:
                    continue
                x, y = pell_unit(d)
                require(x * x - d * y * y == 1, "check failed: x * x - d * y * y == 1")
                _, depth = seed_depth(x, y, 2)
                greatest_first_depth = max(greatest_first_depth, depth)
                # n>=64 needs at least 2^31 in y_k, so testing 2^30 suffices.
                # A purported k for 64<=n<=ceiling is at most index_cap.
                require(
                    (1 << max(0, 30 - depth)) > index_cap,
                    "check failed: (1 << max(0, 30 - depth)) > index_cap",
                )
                prev, cur = 0, y % direct_modulus
                two_x = 2 * x % direct_modulus
                for _ in range(index_cap):
                    # An inline test: this line runs about sixty million times.
                    if cur == 0:
                        raise ValueError(f"a Pell coefficient vanishes mod 2^30, D={d}")
                    prev, cur = cur, (two_x * cur - prev) % direct_modulus
                count += 1
                largest = max(largest, d)
    require(
        count == 4 * sum(comb(len(primes), size) for size in range(4)) - 1,
        "check failed: unexpected number of kernels",
    )
    require(
        largest == 6 * prod(primes[-3:]),
        "check failed: largest == 6 * prod(primes[-3:])",
    )
    if ceiling == 239:
        require(
            (count, largest, greatest_first_depth) == (83_503, 76_513_938, 18),
            "check failed: totals differ from (83503, 76513938, 18)",
        )
    print(f"{count} squarefree kernels through prime {ceiling}, maximum D={largest}")
    print(f"Maximum first vanishing depth at 2: {greatest_first_depth}")
    print(f"Directly tested all Pell indices through {index_cap} for each kernel")


if __name__ == "__main__":
    main()
