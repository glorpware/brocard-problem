"""Finite parts of edition X's fourth-, sixth- and even-power results.

1. Primes q < 10^6 that are +-1 mod 8 and squares modulo every prime l = 1 mod 4 with
   l < 1300 and 10 l <= 9 q.
2. 5 <= n <= 400 and degrees 4 and 6: gap to the nearest power against 11n^2/9 and
   944n/7.
3. 2 <= n <= 5000: the least gap divided by n^4, for degrees 4 and 6, with two root
   algorithms.
4. n < 400: every even power of degree >= 4 within 11n^2/9 of n!, listed degree by
   degree and again from the squares in the window.
5. 400 <= n <= 100000: primes q with 2q <= n < 3q and q^4 | n! + q^2, searched
   forwards and again backwards from n = 3q-1 (the edition's C++ search, ported).

Writes even_checks.csv. Usage: python even_checks.py
"""

import csv
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from math import isqrt
from pathlib import Path

SCAN_LIMIT = 100_000
GAP_THROUGH = 5000


def primes_below(limit: int) -> list[int]:
    """Return the primes below the limit."""
    composite = bytearray(limit)
    found = []
    for n in range(2, limit):
        if not composite[n]:
            found.append(n)
            composite[n * n :: n] = b"\1" * len(range(n * n, limit, n))
    return found


def newton_root(value: int, k: int) -> int:
    """Floor of the k-th root by Newton's iteration."""
    x = 1 << -(-value.bit_length() // k)
    while True:
        y = ((k - 1) * x + value // x ** (k - 1)) // k
        if y >= x:
            return int(x)
        x = y


def bit_root(value: int, k: int) -> int:
    """Floor of the k-th root, fixing one bit at a time."""
    root = 0
    for bit in range(-(-value.bit_length() // k), -1, -1):
        trial = root | (1 << bit)
        if trial**k <= value:
            root = trial
    return root


def nearest_gap(value: int, k: int, root: int) -> int:
    """Distance from value to the nearest k-th power, given the floor root."""
    low: int = root**k
    high: int = (root + 1) ** k
    assert low <= value < high
    return min(value - low, high - value)


def residue_survivors() -> list[int]:
    """Primes below 10^6 passing the quadratic tests, by striking residue classes."""
    primes = primes_below(10**6)
    survivors = [q for q in primes if q % 8 in (1, 7)]
    for ell in primes:
        if ell >= 1300:
            break
        if ell % 4 == 1:
            squares = {a * a % ell for a in range(1, ell)}
            survivors = [q for q in survivors if 10 * ell > 9 * q or q % ell in squares]
    return survivors


def quadratic_and_linear_bounds() -> list[tuple[int, int]]:
    """Check both bounds through 400 and return (degree, n) with 7 gap = 944 n."""
    equal = []
    factorial = 24
    for n in range(5, 401):
        factorial *= n
        for k in (4, 6):
            gap = nearest_gap(factorial, k, bit_root(factorial, k))
            if k == 4 or n >= 7:
                assert 9 * gap > 11 * n * n, (k, n, gap)
            if n >= 7:
                assert 7 * gap >= 944 * n, (k, n, gap)
                if 7 * gap == 944 * n:
                    equal.append((k, n))
    return equal


def quartic_scale_minima() -> dict[int, tuple[Fraction, list[int]]]:
    """For degrees 4 and 6 return the least gap / n^4 through GAP_THROUGH."""
    best: dict[int, tuple[Fraction, list[int]]] = {}
    factorial = 1
    for n in range(2, GAP_THROUGH + 1):
        factorial *= n
        nested = {4: isqrt(isqrt(factorial))}
        nested[6] = newton_root(isqrt(factorial), 3)
        for k in (4, 6):
            root = newton_root(factorial, k)
            assert root == nested[k]
            ratio = Fraction(nearest_gap(factorial, k, root), n**4)
            if k not in best or ratio < best[k][0]:
                best[k] = (ratio, [n])
            elif ratio == best[k][0]:
                best[k][1].append(n)
    return best


def small_even_powers() -> list[tuple[int, int, int, int]]:
    """Every (n, p, m, k) with even k >= 4, |m| = m >= 2, |p| <= 11n^2/9, n < 400."""
    found = []
    factorial = 1
    for n in range(400):
        factorial *= max(n, 1)
        window = 11 * n * n // 9
        low = max(factorial - window, 1)
        high = factorial + window
        for k in range(4, high.bit_length() + 1, 2):
            m = max(newton_root(low - 1, k) + 1 if low > 1 else 1, 2)
            while m**k <= high:
                found.append((n, m**k - factorial, m, k))
                m += 1
    return sorted(found)


def small_even_powers_by_squares() -> list[tuple[int, int, int, int]]:
    """The same list: every square r^2 in the window with r itself a power."""
    found = []
    factorial = 1
    for n in range(400):
        factorial *= max(n, 1)
        window = 11 * n * n // 9
        low = max(factorial - window, 1)
        for r in range(max(isqrt(low - 1) + 1, 4), isqrt(factorial + window) + 1):
            for a in range(2, r.bit_length()):
                root = bit_root(r, a)
                if root**a == r:
                    found.append((n, r * r - factorial, root, 2 * a))
    return sorted(found)


def forward(q: int) -> list[tuple[int, int]]:
    """Indices with n!/q^2 = -1 mod q^2, multiplying upwards."""
    modulus = q * q
    low, high = max(400, 2 * q), min(SCAN_LIMIT, 3 * q - 1)
    product = 1
    found = []
    for j in range(2, high + 1):
        product = product * (j // q if j % q == 0 else j) % modulus
        if j >= low and product == modulus - 1:
            found.append((j, q))
    return found


def backward(q: int) -> list[tuple[int, int]]:
    """The same indices, walking down from B(3q-1) = 2 ((q-1)!)^3 mod q^2."""
    modulus = q * q
    low, high = max(400, 2 * q), min(SCAN_LIMIT, 3 * q - 1)
    wilson = 1
    for j in range(2, q):
        wilson = wilson * j % modulus
    target = (-2 * pow(wilson, 3, modulus)) % modulus
    tail = 1
    found = []
    for j in range(3 * q - 1, low - 1, -1):
        if j <= high and tail == target:
            found.append((j, q))
        tail = tail * j % modulus
    return found


def search(function_name: str) -> list[tuple[int, int]]:
    """Run one direction over every prime that has an index in range."""
    function = {"forward": forward, "backward": backward}[function_name]
    primes = [
        q
        for q in primes_below(SCAN_LIMIT // 2 + 1)
        if max(400, 2 * q) <= min(SCAN_LIMIT, 3 * q - 1)
    ]
    with ProcessPoolExecutor(max_workers=6) as pool:
        results = pool.map(function, primes, chunksize=20)
        return sorted(pair for found in results for pair in found)


def lifted_valuation(n: int, q: int) -> int:
    """The exponent of q in n! + q^2, computed modulo q^8."""
    modulus = q**8
    value = 1
    for j in range(1, n + 1):
        value = value * j % modulus
    value = (value + q * q) % modulus
    exponent = 0
    while value % q == 0:
        value //= q
        exponent += 1
    return exponent


def main() -> None:
    """Run every check and write the results."""
    survivors = residue_survivors()
    assert survivors == [], survivors[:10]
    equal = quadratic_and_linear_bounds()
    assert equal == [(4, 7), (6, 7)], equal
    minima = quartic_scale_minima()
    assert minima == {4: (Fraction(1, 32), [4]), 6: (Fraction(1, 144), [6])}, minima
    small = small_even_powers()
    assert small == small_even_powers_by_squares()
    assert small == [(3, 10, 2, 4), (4, -8, 2, 4), (6, 9, 3, 6)], small
    pairs = search("forward")
    assert pairs == search("backward")
    assert pairs == [(10447, 4451), (70929, 35221)], pairs
    valuations = [lifted_valuation(n, q) for n, q in pairs]
    assert valuations == [4, 4], valuations
    rows = [
        ("check", "range", "result"),
        ("primes passing the quadratic tests", "q<10^6", "none"),
        ("7 gap = 944 n, degrees 4 and 6", "7<=n<=400", str(equal)),
        ("least D4/n^4", f"2<=n<={GAP_THROUGH}", "1/32 at n=4"),
        ("least D6/n^4", f"2<=n<={GAP_THROUGH}", "1/144 at n=6"),
        ("even powers within 11n^2/9", "n<400", str(small)),
        ("q^4 | n!+q^2 with 2q<=n<3q", f"400<=n<={SCAN_LIMIT}", str(pairs)),
        ("exponent of q in n!+q^2 at those", "both pairs", str(valuations)),
    ]
    with Path("even_checks.csv").open("w", newline="") as handle:
        csv.writer(handle, lineterminator="\n").writerows(rows)
    for row in rows[1:]:
        print(*row, sep=" | ")


if __name__ == "__main__":
    main()
