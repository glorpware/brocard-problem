"""Check all translated factorial divisibility chains at 1 <= n <= 30."""
from math import factorial


def divisors_of_factorial_times_index(n):
    """Factor n * n! and expand its divisors."""
    value = n * factorial(n)
    divisors = [1]
    for prime in range(2, n + 1):
        if value % prime:
            continue
        previous = divisors[:]
        exponent_power = 1
        while value % prime == 0:
            exponent_power *= prime
            divisors.extend(d * exponent_power for d in previous)
            value //= prime
    assert value == 1
    return divisors


def verify():
    total = 0
    for n in range(1, 31):
        f = factorial(n)
        shifts = set()
        for first in divisors_of_factorial_times_index(n):
            second = first + n * f
            third = second + (n + 1) ** 2 * f
            if third % second == 0:
                assert second % first == 0
                shifts.add(first - f)
                a, b = second // first, third // second
                assert max(a, b) % min(a, b) != 0
        expected = {0}
        if n >= 2 and f % (n + 2) == 0:
            expected.add(-(n + 1) * f // (n + 2))
        assert shifts == expected, (n, shifts, expected)
        total += len(shifts)
    return total


if __name__ == '__main__':
    print(f'Checked every shift for 1 <= n <= 30. Found {verify()} divisibility chains.')
