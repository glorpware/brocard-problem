"""Exact modular certificates for the nine joint survivors in A8.56."""

from math import factorial, gcd, isqrt, prod

SURVIVORS = (15, 26, 40, 41, 160, 282, 283, 346, 347)


def cubic_product(t: int) -> int:
    """Evaluate the signed cubic-neighbor polynomial."""
    cube = t**3
    return cube * (cube - 1)


def factorial_mask(n: int) -> int:
    """Compute the forced linear divisor of n!/4 by a sieve and Legendre."""
    prime = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            for j in range(p * p, n + 1, p):
                prime[j] = 0
    divisor = 1
    for p in range(2, n + 1, 3):
        if prime[p]:
            e = -2 if p == 2 else 0
            k = n
            while k:
                k //= p
                e += k
            if e % 3:
                divisor *= p**e
    return divisor


def inert_blocks(value: int) -> list[tuple[int, int]]:
    """Extract the same blocks by trial division of a positive integer."""
    blocks = []
    p = 2
    while p * p <= value:
        exponent = 0
        while value % p == 0:
            value //= p
            exponent += 1
        if p % 3 == 2 and exponent % 3:
            blocks.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if value % 3 == 2:
        blocks.append((value, 1))
    return blocks


def lift(value: int, divisor: int, depth: int) -> int:
    """Return the canonical root congruent to 1 mod divisor, modulo divisor**depth."""
    if depth < 1 or divisor <= 1 or value % divisor or gcd(divisor, 3) != 1:
        raise ValueError("require depth >= 1, D > 1, D dividing N and gcd(D,3) = 1")
    modulus = divisor
    root = 1
    inverse = pow(3, -1, divisor)
    for _ in range(1, depth):
        correction, remainder = divmod(value - cubic_product(root), modulus)
        assert remainder == 0
        root += modulus * ((correction * inverse) % divisor)
        modulus *= divisor
    return root


def lift_by_prime_digits(
    value: int, blocks: list[tuple[int, int]], depth: int
) -> tuple[int, int]:
    """Enumerate each local base-p digit, then combine the prime powers by CRT."""
    root, modulus = 0, 1
    for p, exponent in blocks:
        local, power = 1, p
        for _ in range(1, depth * exponent):
            next_power = p * power
            choices = []
            for digit in range(p):
                trial = local + digit * power
                residue = pow(trial, 6, next_power) - pow(trial, 3, next_power)
                if (residue - value) % next_power == 0:
                    choices.append(trial)
            assert len(choices) == 1
            local, power = choices[0], next_power
        root += modulus * (((local - root) * pow(modulus, -1, power)) % power)
        modulus *= power
    return root, modulus


def check_small_moduli() -> int:
    """Compare the lifted class against exhaustive modular enumeration."""
    cases = 0
    for divisor in (2, 4, 5, 8, 10, 11, 20, 22, 25):
        for multiple in range(1, 13):
            value = divisor * multiple
            for depth in (1, 2, 3):
                modulus = divisor**depth
                roots = [
                    x
                    for x in range(1, modulus, divisor)
                    if (cubic_product(x) - value) % modulus == 0
                ]
                assert roots == [lift(value, divisor, depth)]
                cases += 1
    return cases


def check_positive_examples() -> list[int]:
    """Verify the size condition on known solutions of each sign."""
    counts = [0, 0]
    for sign_index, sign in enumerate((-1, 1)):
        for u in range(2, 101):
            t = sign * u
            value = cubic_product(t)
            blocks = inert_blocks(value)
            divisor = prod(p**e for p, e in blocks)
            if divisor == 1:
                continue
            for depth in (1, 2, 3):
                modulus = divisor**depth
                root = lift(value, divisor, depth)
                assert root == t % modulus
                assert 7 * min(root, modulus - root) ** 6 <= 8 * value
            counts[sign_index] += 1
    return counts


def check_complete_test(limit: int) -> tuple[int, int]:
    """Compare the complete size criterion against signed integer solutions."""
    ground_truth: set[int] = set()
    u = 2
    while cubic_product(u) <= limit:
        ground_truth.update((cubic_product(u), cubic_product(-u)))
        u += 1

    cases, positives = 0, 0
    for value in range(3, limit + 1):
        divisor = prod(p**e for p, e in inert_blocks(value))
        if divisor == 1:
            continue
        modulus, depth = divisor, 1
        while modulus <= value:
            modulus *= divisor
            depth += 1
        root = lift(value, divisor, depth)
        distance = min(root, modulus - root)
        passes = 7 * distance**6 <= 8 * value
        assert passes == (value in ground_truth)
        positives += passes
        cases += 1
    return cases, positives


def check_survivor(n: int) -> tuple[int, int, int]:
    """Return the first rejecting depth and the two certificate bit lengths."""
    value = factorial(n) // 4
    divisor = factorial_mask(n)
    blocks = inert_blocks(value)
    assert divisor == prod(p**e for p, e in blocks)
    for depth in range(1, 4):
        root = lift(value, divisor, depth)
        modulus = divisor**depth
        assert (root, modulus) == lift_by_prime_digits(value, blocks, depth)
        distance = min(root, modulus - root)
        if 7 * distance**6 > 8 * value:
            return depth, divisor.bit_length(), distance.bit_length()
    raise AssertionError(f"no modular certificate at depth at most three for n={n}")


if __name__ == "__main__":
    print(f"{check_small_moduli()} exhaustive small-modulus checks")
    negative, positive = check_positive_examples()
    print(f"synthetic examples with D > 1: {negative} negative, {positive} positive")
    cases, positive_count = check_complete_test(5000)
    print(
        f"complete size test: {cases} integers with D > 1 through 5000, "
        f"{positive_count} positive"
    )
    print("n depth bits(D) bits(distance)")
    for n in SURVIVORS:
        depth, dbits, rbits = check_survivor(n)
        assert depth == (3 if n == 15 else 2)
        print(n, depth, dbits, rbits)
