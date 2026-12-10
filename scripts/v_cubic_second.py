"""Second character descent for the d = 1 class of the signed cubic equation."""

from functools import cache
from math import factorial, prod


@cache
def _factor(n: int) -> tuple[int, ...]:
    """List prime factors of one multiplier with repetitions."""
    for divisor in range(2, n):
        if divisor * divisor > n:
            break
        if n % divisor == 0:
            return (divisor, *_factor(n // divisor))
    return (n,)


@cache
def _exponents(p: int, e: int) -> tuple[list[int], list[int]]:
    """Group possible exponents i of a by the parity of v_p(z)."""
    if p == 3:
        # v_3(Q) = e-i is odd and 3i-e = 2v_3(A)-1 >= 1.
        return [i for i in range((e - 1) % 2, e, 2) if 3 * i > e], []
    choices: tuple[list[int], list[int]] = [], []
    for i in range(e % 2, e + 1, 2):
        if 3 * i >= e:
            choices[0].append(i)
        elif p % 3 == 1:
            choices[((e - 3 * i) // 2) % 2].append(i)
    return choices


@cache
def _nonsquare(p: int, q: int) -> bool:
    """Test q modulo an odd prime p via Euler's criterion."""
    return pow(q, p // 2, p) == p - 1


def _classes(powers: dict[int, int]) -> list[set[int]]:
    columns = [p for p, e in powers.items() if _exponents(p, e)[1]]
    pivots: dict[int, int] = {}
    for p, e in powers.items():
        if not ((p % 12 == 11 and e % 3) or (p % 12 == 1 and e == 1)):
            continue
        vector = sum(1 << j for j, q in enumerate(columns) if _nonsquare(p, q))
        while vector:
            i = vector.bit_length() - 1
            if i not in pivots:
                pivots[i] = vector
                break
            vector ^= pivots[i]
    kernels = [0]
    for i in range(len(columns)):
        if i in pivots:
            kernels = [s | ((s & pivots[i]).bit_count() % 2 << i) for s in kernels]
        else:
            kernels += [s | (1 << i) for s in kernels]
    return [{q for i, q in enumerate(columns) if s & (1 << i)} for s in kernels]


def check(n: int, minima: dict[int, int] | None = None) -> set[int]:
    """Return all linear factors a surviving the second descent and a³ <= 4n!."""
    if n < 3:
        return set()
    powers: dict[int, int] = {}
    for j in range(2, n + 1):
        for p in _factor(j):
            powers[p] = powers.get(p, 0) + 1
    result: set[int] = set()
    for support in _classes(powers):
        minimum = 1
        ratios = []
        for p, e in powers.items():
            choices = _exponents(p, e)[int(p in support)]
            if not choices:
                break
            minimum *= p ** choices[0]
            if len(choices) > 1:
                ratios.append((p, choices))
        else:
            if minima is not None:
                minima[prod(support)] = minimum
            limit = 4 * factorial(n) // minimum**3
            if not limit:
                continue
            factors = [1]
            for p, choices in reversed(ratios):
                new: list[int] = []
                for i in choices[1:]:
                    step = p ** (i - choices[0])
                    if step**3 > limit:
                        break
                    new.extend(f * step for f in factors if (f * step) ** 3 <= limit)
                factors.extend(new)
            result.update(minimum * f for f in factors)
    return result


if __name__ == "__main__":
    print({n: len(xs) for n in range(6, 2001) if (xs := check(n))})
