"""Check local Pell depths against narrow class numbers counted by reduced forms."""

import sys
from itertools import pairwise
from math import gcd, isqrt
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pell_local_ranks import seed_depth


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def narrow_class_number(discriminant: int) -> int:
    """Count even-step orbits of reduced primitive quadratic irrationals."""
    root = isqrt(discriminant)
    states: dict[tuple[int, int], tuple[int, int]] = {}
    for a in range(1, root + 1):
        for b in range(abs(root - 2 * a), root + 1):
            remainder = discriminant - b * b
            if remainder % (4 * a) or gcd(a, b, remainder // (4 * a)) != 1:
                continue
            # Reduced means (b+sqrt(D))/(2a)>1 and -1<(b-sqrt(D))/(2a)<0.
            if (2 * a + b) ** 2 <= discriminant:
                continue
            if 2 * a > b and (2 * a - b) ** 2 >= discriminant:
                continue
            digit = (b + root) // (2 * a)
            next_b = 2 * a * digit - b
            next_a = (discriminant - next_b * next_b) // (4 * a)
            states[a, b] = next_a, next_b
    if set(states) != set(states.values()):
        raise ArithmeticError("continued-fraction successor is not a permutation")
    unseen = set(states)
    classes = 0
    while unseen:
        state = next(iter(unseen))
        while state in unseen:
            unseen.remove(state)
            state = states[states[state]]
        classes += 1
    return classes


def first_pell_unit(d: int) -> tuple[int, int]:
    """Find the least positive norm-one unit for these small test radicands."""
    y = 1
    while True:
        x = isqrt(1 + d * y * y)
        if x * x == 1 + d * y * y:
            return x, y
        y += 1


def main() -> None:
    """Compare predicted and observed growth at three consecutive tower steps."""
    comparisons = 0
    for d in (2, 3, 6, 7, 10, 13, 21, 30, 35, 70, 77):
        x, y = first_pell_unit(d)
        for prime in (2, 3):
            _, depth = seed_depth(x, y, prime)
            values = [
                narrow_class_number(4 * d * prime ** (2 * j)) for j in range(1, 5)
            ]
            for j, (current, following) in enumerate(pairwise(values), start=1):
                require(
                    following == (prime if j < depth else 1) * current,
                    "check failed: following == (prime if j < depth else 1) * current",
                )
                comparisons += 1
            if d in (6, 7, 70):
                print(f"D={d}, p={prime}, depth={depth}, h+(levels 1..4)={values}")
    print(f"{comparisons} tower transitions checked by direct class counts")


if __name__ == "__main__":
    main()
