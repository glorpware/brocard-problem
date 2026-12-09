"""Certify small-prime depth lattices for split four- and five-prime candidates."""

import argparse
from math import isqrt


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def primes(limit: int) -> list[int]:
    """List primes at least five by the sieve of Eratosthenes."""
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(5, limit + 1, 2) if sieve[p]]


def log_powers(
    prime: int, generator: int, modulus: int
) -> list[tuple[int, int, int, int]]:
    """Build generator powers for base-p digit removal below the fixed modulus."""
    g, place, unit = generator, generator - 1, 1
    table = []
    while place < modulus:
        inverse = pow(g, -1, modulus)
        table.append((place, unit, inverse, inverse * inverse % modulus))
        place *= prime
        unit *= prime
        g = pow(g, prime, modulus)
    return table


def discrete_log(
    q: int,
    prime: int,
    generator: int,
    modulus: int,
    table: list[tuple[int, int, int, int]],
) -> int:
    """Find t with generator^t = q² modulo p^j and check it by modular powering."""
    value, t = q * q, 0
    for place, unit, inverse, inverse_square in table:
        if value == 1:
            break
        digit = ((value - 1) // place) % prime
        t += digit * unit
        if digit:
            value = value * (inverse if digit == 1 else inverse_square) % modulus
    require(value == 1, "check failed: value == 1")
    require(
        pow(generator, t, modulus) == q * q % modulus,
        "check failed: pow(generator, t, modulus) == q * q % modulus",
    )
    return t


def shortest_squared_norm(t: int, order: int) -> int:
    """Compute the 2D lattice minimum by Gauss reduction with integer rounding."""
    x, y = order, 0
    z, w = -t, 1
    while True:
        first = x * x + y * y
        second = z * z + w * w
        if first > second:
            x, y, z, w = z, w, x, y
            first = second
        multiple = (2 * (x * z + y * w) + first) // (2 * first)
        if multiple == 0:
            require(
                abs(x * w - y * z) == order, "check failed: abs(x * w - y * z) == order"
            )
            require((x + t * y) % order == 0, "check failed: (x + t * y) % order == 0")
            require((z + t * w) % order == 0, "check failed: (z + t * w) % order == 0")
            require(
                2 * abs(x * z + y * w) <= first,
                "check failed: 2 * abs(x * z + y * w) <= first",
            )
            return first
        z -= multiple * x
        w -= multiple * y


def check_exponent_box(t: int, order: int, cap: int) -> None:
    """Independently exclude the exponent box using continued fractions of t/order."""
    a, b = t, order
    prev_num, num = 0, 1
    prev_den, den = 1, 0
    while b:
        quotient, rem = divmod(a, b)
        a, b = b, rem
        prev_num, num = num, quotient * num + prev_num
        prev_den, den = den, quotient * den + prev_den
        if den > cap:
            break
        require(
            abs(num * order - den * t) > cap,
            "check failed: abs(num * order - den * t) > cap",
        )


def certify(prime: int, precision: int, limit: int, cap: int) -> tuple[int, int, int]:
    """Certify one initial bound and lattice for every possible moving prime."""
    modulus = prime**precision
    generator = 4 if prime == 3 else 9
    order = modulus // (generator - 1)
    candidates = primes(limit)
    table = log_powers(prime, generator, modulus)
    smallest = (order**2, 0)
    for q in candidates:
        t = discrete_log(q, prime, generator, modulus, table)
        norm = shortest_squared_norm(t, order)
        require(norm > 2 * cap**2, "check failed: norm > 2 * cap**2")
        check_exponent_box(t, order, cap)
        smallest = min(smallest, (norm, q))
    print(
        f"p={prime}, depth={precision}: {len(candidates)} primes, "
        f"least squared norm {smallest[0]} at {smallest[1]}"
    )
    return len(candidates), smallest[0], smallest[1]


def main() -> None:
    """Verify the four-prime lemma or the two orientations for five primes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--five-prime", action="store_true")
    args = parser.parse_args()
    if args.five_prime:
        require(
            certify(3, 112, 6_000_000, 10**22)
            == (
                412847,
                165041155334547261491815488654846960225852259017,
                5080267,
            ),
            "check failed: the counts and least norm differ from the recorded ones",
        )
        require(
            certify(2, 190, 13_000_000, 10**22)
            == (
                849250,
                81796700878473276309675339760979079540294344265652,
                12276359,
            ),
            "check failed: the counts and least norm differ from the recorded ones",
        )
    else:
        require(
            certify(3, 97, 4_000_000, 10**19)
            == (
                283144,
                7031480541544319530434007597211141409850,
                549737,
            ),
            "check failed: the counts and least norm differ from the recorded ones",
        )
    print(
        "Both the Gauss and continued-fraction certificates exclude the exponent box."
    )


if __name__ == "__main__":
    main()
