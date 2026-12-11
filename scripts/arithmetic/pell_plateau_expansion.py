"""Expand independent Pell plateau evidence using complete quadratic-form sets.

The producer enumerates real reduced forms and positive definite imaginary
forms by the leading coefficient. Modular square roots are obtained from
Tonelli--Shanks, prime-power lifting, and CRT. It never constructs a Pell unit
or computes a regulator. The independent verifier uses a middle-coefficient
polynomial factor sieve and Cipolla roots.

Output is a compact reproduction manifest: exact class counts, canonical
complete-set hashes, and ordinary-cycle representatives/lengths. It does not
replace a full computation by an unverified list of class representatives.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Callable, Iterable
from functools import lru_cache
from math import factorial, gcd, isqrt
from pathlib import Path
from typing import Any

BASE_COMMIT = "8aad62000781e96b00bcda2db56108b18659f599"
FACTORIAL_INDICES = tuple(range(4, 51))
RAMIFIED_PAIRS = (
    (15, 5),
    (16, 5),
    (18, 5),
    (24, 7),
    (25, 7),
    (26, 7),
    (30, 5),
    (31, 5),
    (32, 5),
    (34, 5),
    (34, 11),
    (35, 7),
    (35, 11),
    (38, 7),
    (38, 11),
    (39, 7),
    (39, 11),
    (39, 13),
)
MIRROR_CONTROLS = (5, 21, 42)


def require(condition: bool, message: str) -> None:
    """Reject invalid arithmetic even when Python assertions are disabled."""
    if not condition:
        raise ArithmeticError(message)


def spf_sieve(limit: int) -> list[int]:
    """List each integer's least prime factor up to the stated bound."""
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] != p:
            continue
        for multiple in range(p * p, limit + 1, p):
            if spf[multiple] == multiple:
                spf[multiple] = p
    return spf


def tonelli(n: int, p: int) -> int | None:
    """Return one square root modulo a prime by Tonelli--Shanks."""
    n %= p
    if p == 2:
        return n
    if n == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    c, x, t, m = pow(z, q, p), pow(n, (q + 1) // 2, p), pow(n, q, p), s
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        x, t, c, m = x * b % p, t * b * b % p, b * b % p, i
    return x


def root_engine(number: int, limit: int) -> Callable[[int], list[int]]:
    """Solve all square-root congruences with modulus at most ``limit``."""
    spf = spf_sieve(limit)

    @lru_cache(None)
    def roots_prime_power(p: int, e: int) -> tuple[int, ...]:
        """Lift unit roots, then restore the removed even prime valuation."""
        modulus = p**e
        unit, valuation = number, 0
        while valuation < e and unit % p == 0:
            unit //= p
            valuation += 1
        if valuation == e:
            step = p ** ((e + 1) // 2)
            return tuple(range(0, modulus, step))
        if valuation % 2:
            return ()
        scale = p ** (valuation // 2)
        k = e - valuation
        unit_modulus = p**k
        if p == 2:
            roots, current_modulus = [1], 2
            for _ in range(1, k):
                candidates = roots + [r + current_modulus for r in roots]
                current_modulus *= 2
                roots = [r for r in candidates if (r * r - unit) % current_modulus == 0]
        else:
            r = tonelli(unit, p)
            if r is None:
                return ()
            current_modulus = p
            for _ in range(1, k):
                digit = ((unit - r * r) // current_modulus) * pow(2 * r, -1, p) % p
                r += digit * current_modulus
                current_modulus *= p
            roots = sorted({r, (-r) % unit_modulus})
        return tuple(
            sorted(scale * (r + j * unit_modulus) for r in roots for j in range(scale))
        )

    def roots_modulus(modulus: int) -> list[int]:
        """Combine every prime-power root by the Chinese remainder theorem."""
        n = modulus
        pieces: list[tuple[int, tuple[int, ...]]] = []
        while n > 1:
            p, e = spf[n], 0
            while n % p == 0:
                n //= p
                e += 1
            prime_roots = roots_prime_power(p, e)
            if not prime_roots:
                return []
            pieces.append((p**e, prime_roots))
        total, roots = 1, [0]
        for factor, partial in pieces:
            inverse = pow(total, -1, factor)
            roots = [
                r + total * ((s - r) * inverse % factor) for r in roots for s in partial
            ]
            total *= factor
        return roots

    return roots_modulus


def real_successors(d: int, f: int) -> dict[tuple[int, int], tuple[int, int]]:
    """Enumerate all reduced states by leading coefficient and their successors.

    For fixed a the interval |sqrt(M)-a| < b < sqrt(M) has width at most
    a. Its only possible representative of each modular root is therefore
    the largest b in that residue class at most floor(sqrt(M)).
    """
    m = d * f * f
    root = isqrt(m)
    roots_modulus = root_engine(m, 2 * root + 1)
    states: dict[tuple[int, int], tuple[int, int]] = {}
    for a in range(1, 2 * root + 2):
        for residue in roots_modulus(a):
            b = residue + a * ((root - residue) // a)
            if b < 0 or (a + b) ** 2 <= m:
                continue
            if a > b and (a - b) ** 2 >= m:
                continue
            q = (m - b * b) // a
            if gcd(a, 2 * b, q) != 1:
                continue
            digit = (b + root) // a
            next_b = a * digit - b
            next_a = (m - next_b * next_b) // a
            states[a, b] = next_a, next_b
    if set(states) != set(states.values()):
        raise ArithmeticError("not a permutation")
    return states


def class_cycles(
    states: dict[tuple[int, int], tuple[int, int]],
) -> list[tuple[tuple[int, int], int]]:
    """Partition the complete state permutation into ordinary Gauss cycles."""
    unseen, cycles = set(states), []
    for start in sorted(states):
        if start not in unseen:
            continue
        state, length = start, 0
        while state in unseen:
            unseen.remove(state)
            state = states[state]
            length += 1
        if state != start:
            raise ArithmeticError("cycle collision")
        cycles.append((start, length))
    return cycles


def imaginary_forms(delta: int) -> list[tuple[int, int, int]]:
    """Enumerate every primitive positive definite reduced form by a.

    Reduction gives |b| <= a <= c and 3a^2 <= |delta|. Ties are retained
    only with b >= 0, so each proper class contributes exactly one form.
    """
    limit = isqrt((-delta) // 3)
    roots_modulus = root_engine(delta, 4 * limit)
    result = []
    for a in range(1, limit + 1):
        modulus = 4 * a
        for residue in roots_modulus(modulus):
            b = residue if residue <= a else residue - modulus
            if not -a <= b <= a:
                continue
            c = (b * b - delta) // modulus
            if a > c or gcd(a, b, c) != 1:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            result.append((a, b, c))
    return sorted(result)


def canonical_hash(rows: Iterable[tuple[int, ...]]) -> str:
    """Hash a sorted complete integer tuple set in a fixed textual format."""
    digest = hashlib.sha256()
    for row in sorted(rows):
        digest.update((",".join(map(str, row)) + "\n").encode("ascii"))
    return digest.hexdigest()


def squarefree_factorial(n: int) -> tuple[int, int]:
    """Use Legendre valuations to obtain the exact squarefree decomposition."""
    d, s = 1, 1
    for p in range(2, n + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        quotient, exponent = n, 0
        while quotient:
            quotient //= p
            exponent += quotient
        d *= p ** (exponent % 2)
        s *= p ** (exponent // 2)
    require(d * s * s == factorial(n), "factorial decomposition")
    return d, s


def valuation(number: int, prime: int) -> int:
    """Return a positive integer's prime valuation."""
    require(number > 0 and prime > 1, "invalid valuation")
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


def height(n: int, d: int) -> dict[str, Any]:
    """Return the exact integer Chebyshev bracket for the Pell height cap."""
    c = isqrt(d + 1)
    c += c * c < d + 1
    k, lower, upper = 0, 1, c
    while upper * upper <= factorial(n) + 1:
        k, lower, upper = k + 1, upper, 2 * c * upper - lower
    require(lower * lower <= factorial(n) + 1 < upper * upper, "height bracket")
    return {"c": c, "K": k, "T_K": str(lower), "T_K_plus_1": str(upper)}


def mirror_parameters(d: int) -> tuple[int, int]:
    """Identify the maximal imaginary field Q(sqrt(-3D))."""
    q = -(d // 3) if d % 3 == 0 else -3 * d
    delta = q if q % 4 == 1 else 4 * q
    return q, delta


def mirror_loss(d: int) -> int | None:
    """Return the proved 3-rational lower-order loss, or excluded residue."""
    if d % 9 == 6:
        return None
    ramified_loss = 0 if d % 3 == 0 else 1
    return ramified_loss + (d % 8 == 5)


def genus_lower_bound(d: int) -> int:
    """Return the narrow genus divisor 2^lambda for discriminant 4D."""
    delta, remaining, odd_primes = 4 * d, d, 0
    for p in range(2, isqrt(d) + 1):
        if remaining % p:
            continue
        if p > 2:
            odd_primes += 1
        while remaining % p == 0:
            remaining //= p
    if remaining > 2:
        odd_primes += 1
    if delta % 16 == 4:
        exponent = odd_primes - 1
    elif delta % 32 == 0:
        exponent = odd_primes + 1
    else:
        exponent = odd_primes
    divisor: int = 2**exponent
    return divisor


def make_real_order(d: int, f: int) -> dict[str, Any]:
    """Record a full real reduced-state enumeration compactly and exactly."""
    states = real_successors(d, f)
    cycles = class_cycles(states)
    rows = [(a, b, na, nb) for (a, b), (na, nb) in states.items()]
    return {
        "D": d,
        "relative_conductor": f,
        "absolute_conductor": f * (2 if d % 4 == 1 else 1),
        "discriminant": 4 * d * f * f,
        "reduced_state_count": len(states),
        "states_sha256": canonical_hash(rows),
        "ordinary_cycles": [[a, b, length] for ((a, b), length) in cycles],
        "narrow_class_number": sum(1 if length % 2 else 2 for _, length in cycles),
    }


def make_manifest() -> dict[str, Any]:
    """Generate the fixed finite experiment with complete-set arithmetic."""
    mirrors: dict[str, dict[str, Any]] = {}
    orders: dict[str, dict[str, Any]] = {}

    def add_mirror(d: int) -> str:
        """Cache the complete positive definite form set for this field."""
        q, delta = mirror_parameters(d)
        key = str(delta)
        if key not in mirrors:
            forms = imaginary_forms(delta)
            mirrors[key] = {
                "radicand": q,
                "discriminant": delta,
                "class_number": len(forms),
                "reduced_forms_sha256": canonical_hash(forms),
                "boundary_form_count": sum(
                    b == 0 or abs(b) == a or a == c for a, b, c in forms
                ),
            }
        return key

    def add_order(d: int, f: int) -> str:
        """Cache a complete real reduced-form orbit enumeration."""
        key = f"{d}:{f}"
        if key not in orders:
            orders[key] = make_real_order(d, f)
        return key

    indices = []
    for n in FACTORIAL_INDICES:
        d, s = squarefree_factorial(n)
        key = add_mirror(d)
        mirror_h = mirrors[key]["class_number"]
        loss = mirror_loss(d)
        v = valuation(s, 3)
        admissible = loss is not None and mirror_h % 3 != 0
        bound = (
            3 ** max(v - loss, 0) if loss is not None and mirror_h % 3 != 0 else None
        )
        bracket = height(n, d)
        indices.append(
            {
                "n": n,
                "D": d,
                "factorial": str(factorial(n)),
                "s": str(s),
                "u": valuation(s, 2),
                "v": v,
                **bracket,
                "mirror_key": key,
                "mirror_class_number": mirror_h,
                "residue_admissible": loss is not None,
                "mirror_class_condition": admissible,
                "three_adic_loss": loss,
                "certified_order_divisor": None if bound is None else str(bound),
                "mirror_excludes": bound is not None and bound > bracket["K"],
            }
        )

    ramified = []
    for n, prime in RAMIFIED_PAIRS:
        d, s = squarefree_factorial(n)
        key0, key1 = add_order(d, 1), add_order(d, prime)
        h0 = orders[key0]["narrow_class_number"]
        hp = orders[key1]["narrow_class_number"]
        require(prime >= 5 and d % prime == 0, "odd ramified prime")
        require(hp in (h0, prime * h0), "ramified initial class ratio")
        w, bracket = valuation(s, prime), height(n, d)
        genus = genus_lower_bound(d)
        require(h0 % genus == 0, "genus lower bound")
        equal = hp == h0
        order = prime**w if equal else None
        ramified.append(
            {
                "n": n,
                "D": d,
                "prime": prime,
                "w": w,
                **bracket,
                "order_keys": [key0, key1],
                "class_numbers": [h0, hp],
                "genus_lower_bound": genus,
                "genus_upper_test": hp < prime * genus,
                "class_prime_to_p_test": hp % prime != 0,
                "first_class_equality": equal,
                "certified_order_divisor": None if order is None else str(order),
                "excludes": order is not None and order > bracket["K"],
            }
        )

    controls = []
    for d in MIRROR_CONTROLS:
        key = add_mirror(d)
        tower_keys = [add_order(d, 3**j) for j in range(5)]
        values = [orders[key]["narrow_class_number"] for key in tower_keys]
        chi = 0 if d % 3 == 0 else (1 if d % 3 == 1 else -1)
        rank = (3 - chi) * values[0] // values[1]
        plateaus = [j for j in range(1, len(values) - 1) if values[j + 1] == values[j]]
        require(bool(plateaus), "control plateau not reached")
        controls.append(
            {
                "D": d,
                "mirror_key": key,
                "mirror_class_number": mirrors[key]["class_number"],
                "residue_admissible": d % 9 != 6,
                "order_keys": tower_keys,
                "class_numbers": values,
                "r3": rank,
                "b3": min(plateaus),
            }
        )
    return {
        "schema": "a6-pell-expansion-v1",
        "base_commit": BASE_COMMIT,
        "mirror_fields": mirrors,
        "real_orders": orders,
        "factorial_indices": indices,
        "ramified_cases": ramified,
        "mirror_controls": controls,
    }


def main() -> None:
    """Write the deterministic compact manifest and summarize its conclusions."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    manifest = make_manifest()
    encoded = (
        json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n"
    ).encode("utf-8")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(encoded)
    print(
        json.dumps(
            {
                "mirror_fields": len(manifest["mirror_fields"]),
                "positive_definite_forms": sum(
                    row["class_number"] for row in manifest["mirror_fields"].values()
                ),
                "real_orders": len(manifest["real_orders"]),
                "real_reduced_states": sum(
                    row["reduced_state_count"]
                    for row in manifest["real_orders"].values()
                ),
                "mirror_exclusions": [
                    row["n"]
                    for row in manifest["factorial_indices"]
                    if row["mirror_excludes"]
                ],
                "ramified_exclusions": [
                    [row["n"], row["prime"]]
                    for row in manifest["ramified_cases"]
                    if row["excludes"]
                ],
                "bytes": len(encoded),
                "sha256": hashlib.sha256(encoded).hexdigest(),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
