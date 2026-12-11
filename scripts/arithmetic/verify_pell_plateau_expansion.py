"""Independently verify expanded Pell plateau evidence without Pell units.

This verifier does not import the producer. It enumerates by the middle
coefficient, sieves the associated polynomial values into prime factors using
Cipolla roots, and constructs every admissible divisor pair. Real narrow class
numbers are counted by direct two-step Gauss orbits. Factorials are decomposed
by direct division; Chebyshev values use their binomial identity.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Callable, Iterable
from copy import deepcopy
from math import comb, gcd, isqrt
from pathlib import Path
from typing import Any

EXPECTED_BASE = "8aad62000781e96b00bcda2db56108b18659f599"
EXPECTED_PAIRS = [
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
]


def require(condition: bool, message: str) -> None:
    """Reject invalid evidence even under Python optimization."""
    if not condition:
        raise ValueError(message)


def require_fields(record: dict[str, Any], fields: str) -> None:
    """Reject absent or extra keys in the fixed manifest schema."""
    require(set(record) == set(fields.split()), "incorrect record fields")


def primes_to(limit: int) -> list[int]:
    """List all primes through the explicit factorization sieve bound."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def cipolla(value: int, p: int) -> tuple[int, ...]:
    """Solve a square-root congruence by exponentiation in F_p(sqrt(w))."""
    value %= p
    if value == 0:
        return (0,)
    if pow(value, (p - 1) // 2, p) != 1:
        return ()
    t = 0
    while True:
        w = (t * t - value) % p
        if pow(w, (p - 1) // 2, p) == p - 1:
            break
        t += 1

    def multiply(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
        """Multiply elements in the quadratic finite-field extension."""
        a, b = left
        c, d = right
        return (a * c + b * d * w) % p, (a * d + b * c) % p

    power, accumulator, exponent = (t, 1), (1, 0), (p + 1) // 2
    while exponent:
        if exponent & 1:
            accumulator = multiply(accumulator, power)
        power = multiply(power, power)
        exponent //= 2
    root, imaginary = accumulator
    if imaginary != 0 or root * root % p != value:
        raise ArithmeticError("Cipolla root check failed")
    return tuple(sorted({root, (-root) % p}))


def reduced_imaginary(delta: int) -> list[tuple[int, int, int]]:
    """Construct the full reduced form set from a middle-coefficient sieve.

    Every value Q=(b^2-delta)/4 is at most |delta|/3, so after removing
    all primes <= floor(sqrt(|delta|/3)), its remaining factor is prime.
    Divisor pairs Q=a*c then give every reduced form with that b.
    """
    limit = isqrt((-delta) // 3)
    parity = delta % 2
    middles = range(parity, limit + 1, 2)
    values = [(b * b - delta) // 4 for b in middles]
    factors: list[list[tuple[int, int]]] = [[] for _ in values]
    for i, value in enumerate(values):
        exponent = 0
        while value % 2 == 0:
            value //= 2
            exponent += 1
        if exponent:
            factors[i].append((2, exponent))
        values[i] = value
    for p in primes_to(limit):
        if p == 2:
            continue
        for root in cipolla(delta, p):
            start = (root - parity) * pow(2, -1, p) % p
            for index in range(start, len(values), p):
                value, exponent = values[index], 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                if exponent:
                    factors[index].append((p, exponent))
                    values[index] = value
    result = []
    for index, b in enumerate(middles):
        if values[index] > 1:
            factors[index].append((values[index], 1))
        q = (b * b - delta) // 4
        divisors = [1]
        for prime, exponent in factors[index]:
            divisors = [a * prime**e for a in divisors for e in range(exponent + 1)]
        for a in divisors:
            if a < b or a * a > q:
                continue
            c = q // a
            if gcd(a, b, c) != 1:
                continue
            result.append((a, b, c))
            if b > 0 and b < a and a < c:
                result.append((a, -b, c))
    return sorted(result)


def real_forms(d: int, f: int) -> dict[tuple[int, int], tuple[int, int]]:
    """Enumerate all real reduced states using factored M-b^2 values.

    Here 0 < M-b^2 <= M. Removing all primes through floor(sqrt(M))
    leaves either 1 or a prime, making the divisor enumeration exhaustive.
    """
    m, limit = d * f * f, isqrt(d * f * f)
    values = [m - b * b for b in range(limit + 1)]
    factors: list[list[tuple[int, int]]] = [[] for _ in values]
    for index, value in enumerate(values):
        exponent = 0
        while value % 2 == 0:
            value //= 2
            exponent += 1
        if exponent:
            factors[index].append((2, exponent))
        values[index] = value
    for p in primes_to(limit):
        if p == 2:
            continue
        for root in cipolla(m, p):
            for index in range(root, len(values), p):
                value, exponent = values[index], 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                if exponent:
                    factors[index].append((p, exponent))
                    values[index] = value
    states: dict[tuple[int, int], tuple[int, int]] = {}
    for b in range(limit + 1):
        if values[b] > 1:
            factors[b].append((values[b], 1))
        divisors = [1]
        for prime, exponent in factors[b]:
            divisors = [a * prime**e for a in divisors for e in range(exponent + 1)]
        for a in divisors:
            if (a + b) ** 2 <= m:
                continue
            if a > b and (a - b) ** 2 >= m:
                continue
            c_abs = (m - b * b) // a
            if gcd(a, 2 * b, c_abs) != 1:
                continue
            quotient = (b + limit) // a
            next_b = a * quotient - b
            states[a, b] = (m - next_b * next_b) // a, next_b
    require(set(states) == set(states.values()), "invalid real successor permutation")
    return states


def exact_hash(rows: Iterable[tuple[int, ...]]) -> str:
    """Serialize a complete sorted tuple set in the specified canonical format."""
    digest = hashlib.sha256()
    for row in sorted(rows):
        digest.update((",".join(str(item) for item in row) + "\n").encode("ascii"))
    return digest.hexdigest()


def verify_mirror(key: str, record: dict[str, Any]) -> int:
    """Enumerate every reduced positive definite form independently."""
    require_fields(
        record,
        "radicand discriminant class_number reduced_forms_sha256 boundary_form_count",
    )
    delta = int(record["discriminant"])
    require(
        key == str(delta) and delta < 0 and delta % 4 in (0, 1),
        "invalid mirror discriminant",
    )
    q = int(record["radicand"])
    require(q < 0 and delta == (q if q % 4 == 1 else 4 * q), "invalid mirror radicand")
    forms = reduced_imaginary(delta)
    require(len(forms) == record["class_number"], "incorrect mirror class number")
    require(
        exact_hash(forms) == record["reduced_forms_sha256"],
        "incorrect complete imaginary form hash",
    )
    boundary = sum(b == 0 or abs(b) == a or a == c for a, b, c in forms)
    require(boundary == record["boundary_form_count"], "incorrect boundary count")
    return len(forms)


def proper_cycles(states: dict[tuple[int, int], tuple[int, int]]) -> int:
    """Count the proper classes by direct two-step orbits."""
    unseen, count = set(states), 0
    for start in sorted(states):
        if start not in unseen:
            continue
        current = start
        while current in unseen:
            unseen.remove(current)
            current = states[states[current]]
        require(current == start, "proper orbit collision")
        count += 1
    return count


def verify_real(key: str, record: dict[str, Any]) -> tuple[int, int]:
    """Independently verify the full real state set and compact cycle cover."""
    require_fields(
        record,
        "D relative_conductor absolute_conductor discriminant reduced_state_count "
        "states_sha256 ordinary_cycles narrow_class_number",
    )
    d, f = record["D"], record["relative_conductor"]
    require(key == f"{d}:{f}" and d > 1 and f > 0, "invalid real key")
    require(record["discriminant"] == 4 * d * f * f, "wrong real discriminant")
    require(
        record["absolute_conductor"] == f * (2 if d % 4 == 1 else 1),
        "wrong absolute conductor",
    )
    states = real_forms(d, f)
    rows = [(a, b, na, nb) for (a, b), (na, nb) in states.items()]
    require(len(states) == record["reduced_state_count"], "wrong real state count")
    require(exact_hash(rows) == record["states_sha256"], "wrong real state hash")
    covered: set[tuple[int, int]] = set()
    starts = []
    for a, b, length in record["ordinary_cycles"]:
        start, current = (a, b), (a, b)
        starts.append(start)
        cycle = []
        for _ in range(length):
            require(
                current in states and current not in covered,
                "invalid or overlapping ordinary cycle",
            )
            covered.add(current)
            cycle.append(current)
            current = states[current]
        require(current == start and min(cycle) == start, "noncanonical cycle")
    require(
        starts == sorted(starts) and covered == set(states),
        "incomplete ordinary cycle cover",
    )
    h = proper_cycles(states)
    require(h == record["narrow_class_number"], "wrong narrow class number")
    return h, len(states)


def factor_factorial(n: int) -> tuple[int, int, int]:
    """Decompose a full factorial by direct division, without Legendre sums."""
    value = 1
    for number in range(2, n + 1):
        value *= number
    remaining, d, s = value, 1, 1
    for divisor in range(2, n + 1):
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        d *= divisor ** (exponent % 2)
        s *= divisor ** (exponent // 2)
    require(remaining == 1 and d * s * s == value, "factorial extraction failed")
    return value, d, s


def vp(value: int, prime: int) -> int:
    """Find a prime valuation by repeated exact division."""
    require(value > 0, "nonpositive valuation input")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def chebyshev(k: int, c: int) -> int:
    """Evaluate the even part of (c+sqrt(c^2-1))^k."""
    return sum(
        comb(k, 2 * j) * c ** (k - 2 * j) * (c * c - 1) ** j for j in range(k // 2 + 1)
    )


def verify_height(n: int, d: int, record: dict[str, Any]) -> int:
    """Check both exact endpoints of the integer Pell cap."""
    c = isqrt(d + 1)
    if c * c < d + 1:
        c += 1
    value, _, _ = factor_factorial(n)
    bound = 0
    while chebyshev(bound + 1, c) ** 2 <= value + 1:
        bound += 1
    lower, upper = chebyshev(bound, c), chebyshev(bound + 1, c)
    require(record["c"] == c and record["K"] == bound, "wrong height cap")
    require(
        int(record["T_K"]) == lower and int(record["T_K_plus_1"]) == upper,
        "wrong Chebyshev endpoints",
    )
    require(lower * lower <= value + 1 < upper * upper, "incorrect finite bracket")
    return bound


def mirror_key(d: int) -> tuple[str, int]:
    """Compute the maximal imaginary discriminant from a squarefree kernel."""
    radicand = -3 * d if d % 3 else -(d // 3)
    delta = radicand if radicand % 4 == 1 else 4 * radicand
    return str(delta), radicand


def verify_factorial(record: dict[str, Any], mirrors: dict[str, Any]) -> None:
    """Check the mirror-field criterion and its finite exclusion inequality."""
    require_fields(
        record,
        "n D factorial s u v c K T_K T_K_plus_1 mirror_key mirror_class_number "
        "residue_admissible mirror_class_condition three_adic_loss "
        "certified_order_divisor mirror_excludes",
    )
    n = record["n"]
    value, d, s = factor_factorial(n)
    require(
        record["D"] == d
        and int(record["s"]) == s
        and int(record["factorial"]) == value,
        "wrong factorial metadata",
    )
    u, v = vp(s, 2), vp(s, 3)
    require((record["u"], record["v"]) == (u, v), "wrong factorial depths")
    cap = verify_height(n, d, record)
    key, q = mirror_key(d)
    require(
        record["mirror_key"] == key and mirrors[key]["radicand"] == q,
        "wrong associated imaginary field",
    )
    h = mirrors[key]["class_number"]
    require(record["mirror_class_number"] == h, "wrong mirror class reference")
    allowed = d % 9 != 6
    loss = None if not allowed else ((1 if d % 3 else 0) + (1 if d % 8 == 5 else 0))
    condition = allowed and h % 3 != 0
    divisor = 3 ** max(v - loss, 0) if loss is not None and h % 3 != 0 else None
    require(record["residue_admissible"] == allowed, "wrong residue eligibility")
    require(record["three_adic_loss"] == loss, "wrong 3-adic order loss")
    require(record["mirror_class_condition"] == condition, "wrong mirror criterion")
    encoded = None if divisor is None else str(divisor)
    require(record["certified_order_divisor"] == encoded, "wrong mirror divisor")
    require(
        record["mirror_excludes"] == (divisor is not None and divisor > cap),
        "wrong mirror finite exclusion",
    )


def genus(d: int) -> int:
    """Compute the prescribed narrow genus divisor by distinct prime factors."""
    primes = []
    remaining, candidate = d, 2
    while candidate * candidate <= remaining:
        if remaining % candidate == 0:
            primes.append(candidate)
            while remaining % candidate == 0:
                remaining //= candidate
        candidate += 1
    if remaining > 1:
        primes.append(remaining)
    odd = len([p for p in primes if p != 2])
    delta = 4 * d
    exponent = odd - 1 if delta % 16 == 4 else odd + (delta % 32 == 0)
    divisor: int = 2**exponent
    return divisor


def verify_ramified(record: dict[str, Any], orders: dict[str, Any]) -> None:
    """Check the exact odd ramified order and the one-order sufficient tests."""
    require_fields(
        record,
        "n D prime w c K T_K T_K_plus_1 order_keys class_numbers "
        "genus_lower_bound genus_upper_test class_prime_to_p_test "
        "first_class_equality certified_order_divisor excludes",
    )
    n, p = record["n"], record["prime"]
    _, d, s = factor_factorial(n)
    require(d % p == 0 and p >= 5 and record["D"] == d, "wrong ramified pair")
    require(all(p % q for q in range(2, isqrt(p) + 1)), "nonprime p")
    cap, w = verify_height(n, d, record), vp(s, p)
    require(w == record["w"] and w > 0, "wrong ramified target depth")
    keys = [f"{d}:1", f"{d}:{p}"]
    require(keys == record["order_keys"], "wrong ramified orders")
    h0, hp = [orders[key]["narrow_class_number"] for key in keys]
    require(record["class_numbers"] == [h0, hp], "wrong ramified class references")
    require(hp in (h0, p * h0), "invalid ramified class ratio")
    g = genus(d)
    require(record["genus_lower_bound"] == g and h0 % g == 0, "wrong genus")
    require(record["genus_upper_test"] == (hp < p * g), "wrong genus inequality")
    require(record["class_prime_to_p_test"] == (hp % p != 0), "wrong p-part test")
    equality = h0 == hp
    divisor = p**w if equality else None
    require(record["first_class_equality"] == equality, "wrong initial equality")
    require(
        record["certified_order_divisor"]
        == (None if divisor is None else str(divisor)),
        "wrong ramified order",
    )
    require(
        record["excludes"] == (divisor is not None and divisor > cap),
        "wrong ramified finite exclusion",
    )


def verify_control(
    record: dict[str, Any], mirrors: dict[str, Any], orders: dict[str, Any]
) -> None:
    """Verify the order-conductor and ramification counterexample controls."""
    require_fields(
        record,
        "D mirror_key mirror_class_number residue_admissible order_keys "
        "class_numbers r3 b3",
    )
    d = record["D"]
    key, q = mirror_key(d)
    require(
        record["mirror_key"] == key and mirrors[key]["radicand"] == q,
        "wrong control field",
    )
    require(
        record["mirror_class_number"] == mirrors[key]["class_number"],
        "wrong control class number",
    )
    require(record["residue_admissible"] == (d % 9 != 6), "wrong control eligibility")
    keys = [f"{d}:{3**j}" for j in range(5)]
    values = [orders[key]["narrow_class_number"] for key in keys]
    require(
        record["order_keys"] == keys and record["class_numbers"] == values,
        "wrong control tower",
    )
    chi = 0 if d % 3 == 0 else (1 if d % 3 == 1 else -1)
    numerator = (3 - chi) * values[0]
    require(numerator % values[1] == 0, "nonintegral control rank")
    rank = numerator // values[1]
    plateaus = [j for j in range(1, len(values) - 1) if values[j + 1] == values[j]]
    require(bool(plateaus), "no control plateau")
    depth = min(plateaus)
    require(
        record["r3"] == rank and record["b3"] == depth, "wrong control rank or depth"
    )
    for j in range(1, len(values) - 1):
        require(
            values[j + 1] == (3 if j < depth else 1) * values[j],
            "unexpected control growth",
        )


def verify_manifest(payload: dict[str, Any]) -> dict[str, Any]:
    """Verify exact experiment scope and independently regenerate every set."""
    require_fields(
        payload,
        "schema base_commit mirror_fields real_orders factorial_indices "
        "ramified_cases mirror_controls",
    )
    require(payload["schema"] == "a6-pell-expansion-v1", "unknown schema")
    require(payload["base_commit"] == EXPECTED_BASE, "wrong experiment base")
    indices = payload["factorial_indices"]
    require(
        [row["n"] for row in indices] == list(range(4, 51)),
        "incomplete or reordered factorial scope",
    )
    pairs = payload["ramified_cases"]
    require(
        [(r["n"], r["prime"]) for r in pairs] == EXPECTED_PAIRS,
        "incomplete ramified scope",
    )
    controls = payload["mirror_controls"]
    require([row["D"] for row in controls] == [5, 21, 42], "wrong control scope")
    mirror_keys = {mirror_key(factor_factorial(n)[1])[0] for n in range(4, 51)}
    mirror_keys.update(mirror_key(d)[0] for d in (5, 21, 42))
    require(set(payload["mirror_fields"]) == mirror_keys, "incomplete mirror fields")
    order_keys: set[str] = set()
    for n, p in EXPECTED_PAIRS:
        d = factor_factorial(n)[1]
        order_keys.update((f"{d}:1", f"{d}:{p}"))
    order_keys.update(f"{d}:{3**j}" for d in (5, 21, 42) for j in range(5))
    require(set(payload["real_orders"]) == order_keys, "incomplete real orders")
    imaginary_total = sum(
        verify_mirror(key, row) for key, row in payload["mirror_fields"].items()
    )
    real_total = sum(
        verify_real(key, row)[1] for key, row in payload["real_orders"].items()
    )
    for record in indices:
        verify_factorial(record, payload["mirror_fields"])
    for record in pairs:
        verify_ramified(record, payload["real_orders"])
    for record in controls:
        verify_control(record, payload["mirror_fields"], payload["real_orders"])
    return {
        "status": "verified",
        "factorial_indices": len(indices),
        "mirror_fields": len(mirror_keys),
        "positive_definite_forms": imaginary_total,
        "real_orders": len(order_keys),
        "real_reduced_states": real_total,
        "mirror_exclusions": [r["n"] for r in indices if r["mirror_excludes"]],
        "ramified_exclusions": [[r["n"], r["prime"]] for r in pairs if r["excludes"]],
        "method": (
            "middle-coefficient factor sieve; Cipolla roots; direct two-step orbits"
        ),
    }


def corruption_checks(payload: dict[str, Any]) -> list[str]:
    """Check small targeted mutations without repeating every large enumeration."""
    rejected = []

    def rejects(name: str, operation: Callable[[], object]) -> None:
        """Require one invalid record to raise an explicit validation error."""
        try:
            operation()
        except ValueError, KeyError:
            rejected.append(name)
        else:
            raise ValueError(f"accepted corrupted evidence: {name}")

    imaginary = deepcopy(payload["mirror_fields"]["-8"])
    imaginary["class_number"] += 1
    rejects("wrong_imaginary_class_number", lambda: verify_mirror("-8", imaginary))
    imaginary = deepcopy(payload["mirror_fields"]["-8"])
    imaginary["reduced_forms_sha256"] = "0" * 64
    rejects("wrong_imaginary_form_hash", lambda: verify_mirror("-8", imaginary))
    real = deepcopy(payload["real_orders"]["5:1"])
    real["absolute_conductor"] += 1
    rejects("wrong_absolute_conductor", lambda: verify_real("5:1", real))
    real = deepcopy(payload["real_orders"]["5:1"])
    real["ordinary_cycles"].pop()
    rejects("omitted_real_cycle", lambda: verify_real("5:1", real))
    factorial_row = deepcopy(
        next(r for r in payload["factorial_indices"] if r["n"] == 12)
    )
    factorial_row["residue_admissible"] = True
    rejects(
        "ramified_residue_exception_ignored",
        lambda: verify_factorial(factorial_row, payload["mirror_fields"]),
    )
    factorial_row = deepcopy(
        next(r for r in payload["factorial_indices"] if r["n"] == 50)
    )
    factorial_row["K"] += 1
    rejects(
        "wrong_height_cap",
        lambda: verify_factorial(factorial_row, payload["mirror_fields"]),
    )
    return rejected


def main() -> None:
    """Read the fixed manifest and independently reproduce its complete evidence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "manifest",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parents[2]
        / "docs/data/A6-plateau-expansion.json",
    )
    parser.add_argument("--check-corruptions", action="store_true")
    args = parser.parse_args()
    payload = json.loads(args.manifest.read_text(encoding="utf-8"))
    report = verify_manifest(payload)
    if args.check_corruptions:
        report["rejected_corruptions"] = corruption_checks(payload)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
