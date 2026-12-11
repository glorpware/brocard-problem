"""Exact finite replay for arithmetic-review.md; no external dependencies."""

# --- Imports --- #
import json
from itertools import product
from math import factorial, gcd, isqrt

# --- Helpers --- #


################################################################
# Both gcd tests use the same signed pairs so collisions count only once.
def replay() -> dict[str, object]:
    """Check signed assignment identities for small moduli and factorial roots."""
    abstract_pairs = 0
    for modulus in range(1, 257):
        roots = [x for x in range(modulus) if x * (x + 1) % modulus == 0]
        for x, y in product(roots, repeat=2):
            agreement = gcd(modulus, x - y)
            disagreement = gcd(modulus, x + y + 1)
            assert agreement * disagreement == modulus
            assert gcd(agreement, disagreement) == 1
            abstract_pairs += 1

    value = 1
    brown = []
    for index in range(1, 1001):
        value *= index
        root = isqrt(value + 1)
        if root * root == value + 1:
            brown.append((index, root, (root - 1) // 2))

    factorial_checks = []
    for anchor in range(4, 8):
        modulus = factorial(anchor) // 4
        rows = [
            (index, sign, (sign * root - 1) // 2)
            for index, root, _ in brown
            if index >= anchor
            for sign in (1, -1)
        ]
        pair_count = 0
        collisions = []
        for position, (index, sign, x) in enumerate(rows):
            for other_index, other_sign, y in rows[position + 1 :]:
                agreement = gcd(modulus, x - y)
                disagreement = gcd(modulus, x + y + 1)
                assert agreement * disagreement == modulus
                assert gcd(agreement, disagreement) == 1

                # The original square-root formulation has an obligatory 2.
                mx, my = 2 * x + 1, 2 * y + 1
                assert gcd(2 * modulus, mx - my) == 2 * agreement
                assert gcd(2 * modulus, mx + my) == 2 * disagreement

                if index == other_index:
                    assert sign == -other_sign
                    assert agreement == 1
                    assert disagreement == modulus
                    assert x + y + 1 == 0
                else:
                    assert agreement <= abs(x - y)
                    assert disagreement <= abs(x + y + 1)
                    r = abs(x - y) // agreement
                    t = abs(x + y + 1) // disagreement
                    delta = abs(factorial(index) - factorial(other_index))
                    delta //= factorial(anchor)
                    assert r * t == delta
                    assert gcd(r, disagreement) == 1
                    assert gcd(t, agreement) == 1
                    assert gcd(r, t) == gcd(abs(mx), abs(my))

                if agreement == modulus:
                    collisions.append(((index, sign), (other_index, other_sign)))
                pair_count += 1
        factorial_checks.append(
            {
                "N": anchor,
                "M": modulus,
                "row_pairs": pair_count,
                "assignment_collisions": collisions,
            }
        )

    return {
        "abstract_moduli": 256,
        "abstract_ordered_root_pairs": abstract_pairs,
        "Brown_search_limit": 1000,
        "Brown_indices": brown,
        "factorial_checks": factorial_checks,
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
