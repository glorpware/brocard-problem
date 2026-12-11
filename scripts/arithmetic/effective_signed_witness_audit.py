"""Exact finite controls for the signed-witness exceptional-family audit.

Only the standard library is used. The two kernel methods factor different ways:
SPF on p+2 with the coprime prime factor p, versus trial division of p(p+2).
The Pell methods are continued-fraction/recurrence versus exhaustive square tests.
The computations test proofs; they do not prove the universal theorems.

Row hashes use ASCII decimal fields, comma-separated, with one actual LF byte
(0x0a) after every row, including the last. There is no header. No literal
backslash-n byte pair is used as a row separator.
"""

# --- Imports --- #
import json
from argparse import ArgumentParser
from bisect import bisect_right
from collections.abc import Iterable
from fractions import Fraction
from hashlib import sha256
from math import factorial, isqrt
from pathlib import Path


# --- Arithmetic checks --- #
################################################################
def spf_sieve(n: int) -> list[int]:
    """Tabulate smallest prime factors."""
    a = list(range(n + 1))
    for p in range(2, isqrt(n) + 1):
        if a[p] == p:
            for k in range(p * p, n + 1, p):
                if a[k] == k:
                    a[k] = p
    return a


################################################################
def spf_factors(n: int, spf: list[int]) -> dict[int, int]:
    """Count prime multiplicities using the sieve."""
    out: dict[int, int] = {}
    while n > 1:
        p = spf[n]
        out[p] = out.get(p, 0) + 1
        n //= p
    return out


################################################################
def trial_factors(n: int) -> dict[int, int]:
    """Count prime multiplicities by trial division."""
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


################################################################
def kernel_from_factors(factors: dict[int, int]) -> int:
    """Keep the primes of odd multiplicity."""
    k = 1
    for p, e in factors.items():
        if e % 2:
            k *= p
    return k


################################################################
def signed_trial_kernel(n: int) -> int:
    """Compute the signed squarefree kernel."""
    return (-1 if n < 0 else 1) * kernel_from_factors(trial_factors(abs(n)))


################################################################
def fundamental_discriminant(d: int) -> int:
    """Return the discriminant of the quadratic field."""
    return d if d % 4 == 1 else 4 * d


################################################################
def square(n: int) -> bool:
    """Check for a nonnegative perfect square."""
    return n >= 0 and isqrt(n) ** 2 == n


################################################################
def special(c: int) -> bool:
    """Test whether c has a neighboring square."""
    return c >= 2 and (square(c - 1) or square(c + 1))


################################################################
def pell_cf(d: int) -> tuple[int, int]:
    """Find the first Pell solution by continued fractions."""
    a0 = isqrt(d)
    assert a0 * a0 != d
    m, den, a = 0, 1, a0
    p0, p1, q0, q1 = 1, a, 0, 1
    while p1 * p1 - d * q1 * q1 != 1:
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
    return p1, q1


################################################################
def pell_recurrence(d: int, cap: int) -> list[tuple[int, int]]:
    """Enumerate bounded solutions by unit multiplication."""
    a, b = pell_cf(d)
    x, y = 1, 0
    out: list[tuple[int, int]] = []
    while True:
        x, y = a * x + d * b * y, b * x + a * y
        if x > cap:
            return out
        out.append((x, y))


################################################################
def pell_brute(d: int, cap: int) -> list[tuple[int, int]]:
    """Enumerate bounded solutions by square tests."""
    out = []
    for c in range(2, cap + 1):
        z = c * c - 1
        if z % d == 0:
            y = isqrt(z // d)
            if d * y * y == z:
                out.append((c, y))
    return out


################################################################
def legendre(a: int, p: int) -> int:
    """Evaluate the Legendre symbol by modular powering."""
    v = pow(a % p, (p - 1) // 2, p)
    return -1 if v == p - 1 else v


################################################################
def valuation(n: int, p: int) -> tuple[int, int]:
    """Return the valuation and remaining unit."""
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e, n


################################################################
def factorial_valuation(n: int, p: int) -> int:
    """Sum the prime multiplicities in a factorial."""
    e = 0
    while n:
        n //= p
        e += n
    return e


################################################################
def record_hash(rows: Iterable[Iterable[object]]) -> str:
    """Hash comma-separated decimal rows with final newlines."""
    return sha256(
        "".join(",".join(map(str, row)) + "\n" for row in rows).encode("ascii")
    ).hexdigest()


################################################################
def square_removal_kernel(n: int) -> int:
    """Remove square divisors directly, without a factorization or prime list."""
    sign = -1 if n < 0 else 1
    n = abs(n)
    divisor = 2
    while divisor * divisor <= n:
        square_divisor = divisor * divisor
        while n % square_divisor == 0:
            n //= square_divisor
        divisor += 1
    return sign * n


################################################################
def conductor_budget_scan(radius: int) -> dict[str, object]:
    """Check every sign and include the positive special offsets as controls."""
    spf = spf_sieve(radius + 1)
    rows_a, rows_b = [], []
    even_count = nonspecial_count = 0
    max_weight_ratio = Fraction(0)
    max_weight_over_discriminant = Fraction(0)
    max_weight_row = None
    for magnitude in range(2, radius + 1):
        for c in [-magnitude, magnitude]:
            a, b = c - 1, c + 1
            # Method A: ordinary trial factorizations and exponent parity.
            fa, fb = trial_factors(abs(a)), trial_factors(abs(b))
            product_factors = dict(fa)
            for q, e in fb.items():
                product_factors[q] = product_factors.get(q, 0) + e
            da = (-1 if a < 0 else 1) * kernel_from_factors(fa)
            db = (-1 if b < 0 else 1) * kernel_from_factors(fb)
            Da, Db = fundamental_discriminant(da), fundamental_discriminant(db)
            D = fundamental_discriminant(kernel_from_factors(product_factors))
            R = S = 1
            for q, e in product_factors.items():
                if q != 2:
                    R *= q
                    if e % 2:
                        S *= q
            W, f = abs(Da * Db), 8 * R
            row_a = (c, Da, Db, D, W, R, S, f)

            # Method B: remove squares from the full integers independently.
            # For R only, a smallest-prime-factor sieve supplies the support.
            ea, eb = square_removal_kernel(a), square_removal_kernel(b)
            Ea, Eb = fundamental_discriminant(ea), fundamental_discriminant(eb)
            product_kernel = square_removal_kernel(a * b)
            E = fundamental_discriminant(product_kernel)
            RR = 1
            support = set(spf_factors(abs(a), spf)) | set(spf_factors(abs(b), spf))
            for q in support:
                if q != 2:
                    RR *= q
            SS = product_kernel
            if SS % 2 == 0:
                SS //= 2
            WW, ff = abs(Ea * Eb), 8 * RR
            row_b = (c, Ea, Eb, E, WW, RR, SS, ff)
            assert row_a == row_b
            assert D <= W <= 64 * S <= 8 * f
            assert 8 * f == 64 * R
            assert W % D == 0
            if c % 2 == 0:
                even_count += 1
                assert W == D
            if not special(c):
                nonspecial_count += 1
            ratio = Fraction(W, 64 * S)
            if ratio > max_weight_ratio:
                max_weight_ratio = ratio
                max_weight_row = row_a
            max_weight_over_discriminant = max(
                max_weight_over_discriminant, Fraction(W, D)
            )
            rows_a.append(row_a)
            rows_b.append(row_b)
    assert rows_a == rows_b
    return {
        "magnitude_min": 2,
        "magnitude_max": radius,
        "signed_offsets": len(rows_a),
        "nonspecial_signed_offsets": nonspecial_count,
        "includes_positive_specials": True,
        "A": "trial factorization of each radicand; combine exponents for the product",
        "B": "direct square-divisor removal on both radicands and their "
        "full product; SPF support for R",
        "row_columns": ["c", "D_a", "D_b", "D", "W", "R", "S", "f"],
        "A_sha256": record_hash(rows_a),
        "B_sha256": record_hash(rows_b),
        "D_le_W_le_64S_le_8f": True,
        "even_offsets": even_count,
        "W_equals_D_at_every_even_offset": True,
        "max_W_over_64S": str(max_weight_ratio),
        "first_max_weight_row": max_weight_row,
        "max_W_over_D": str(max_weight_over_discriminant),
    }


################################################################
def universal_nonspecial_grid(
    brute_coordinates: dict[int, list[int]], cap: int, d_limit: int
) -> dict[str, object]:
    """Finite audit of the separately proved universal-maximum formula."""
    positive_nonspecial = {
        d: [x for x in xs if not special(x)] for d, xs in brute_coordinates.items()
    }
    rows = []
    for X in range(2, cap + 1):
        K3 = bisect_right(brute_coordinates[3], X)
        K15 = bisect_right(brute_coordinates[15], X)
        d3_count, d15_count = K3 + K3 // 2, 2 * K15
        predicted = max(d3_count, d15_count)
        actual = max(
            bisect_right(xs, X) + bisect_right(positive_nonspecial[d], X)
            for d, xs in brute_coordinates.items()
        )
        assert actual == predicted
        rows.append((X, actual, d3_count, d15_count))
    return {
        "X_min": 2,
        "X_max": cap,
        "squarefree_d_upper_bound": d_limit,
        "largest_tested_d": max(brute_coordinates),
        "squarefree_d_count": len(brute_coordinates),
        "formula": "max(K_3 + floor(K_3/2), 2*K_15)",
        "all_finite_comparisons_agree": True,
        "row_columns": ["X", "observed_max", "d3_count", "d15_count"],
        "row_sha256": record_hash(rows),
        "scope": "Exact exhaustive finite grid; the universal theorem is "
        "established separately by proof.",
    }


################################################################
def rational_epsilon_budgets() -> dict[str, object]:
    """Check small rational margins without evaluating any analytic constant."""
    epsilon = Fraction(1, 8)
    kappa = epsilon * epsilon / 80
    theta = epsilon * epsilon / 640
    delta = epsilon * kappa / 4
    r = (epsilon.denominator + epsilon.numerator - 1) // epsilon.numerator
    sigma = 1 - Fraction(1, r + 1)
    margin = kappa - 4 * theta - delta / epsilon
    B = 9 / theta
    assert 0 < epsilon < Fraction(1, 3)
    assert (kappa, theta, delta) == (
        Fraction(1, 5120),
        Fraction(1, 40960),
        Fraction(1, 163840),
    )
    assert theta == kappa / 8
    assert delta / epsilon == kappa / 4
    assert margin == Fraction(1, 20480)
    assert margin > 0
    assert sigma == Fraction(8, 9)
    assert sigma >= Fraction(2, 3)
    assert 27 < 32  # 2^(-2/3) < 2/3 after cubing and clearing denominators.
    assert 17**2 > 6**3
    assert Fraction(49, 25) < 2
    assert 128 < 144  # 64^(1/4+epsilon) < sqrt(128) < 12 for epsilon<1/3.
    assert Fraction(12, 13) > Fraction(9, 10)
    assert B == 368640
    assert B * B == 135895449600
    return {
        "epsilon": str(epsilon),
        "kappa": str(kappa),
        "theta": str(theta),
        "delta": str(delta),
        "r": r,
        "sigma": str(sigma),
        "4theta": str(4 * theta),
        "delta_over_epsilon": str(delta / epsilon),
        "remaining_positive_exponent": str(margin),
        "Y0_outer_exponent_4_over_kappa": str(4 / kappa),
        "Y0_base_factor_10_over_theta": str(10 / theta),
        "divisor_bound_inner_exponent_1_over_delta": str(1 / delta),
        "small_euler_factor_checks": {
            "dyadic_cubed_comparison": [27, 32],
            "prime17_power_comparison": [17**2, 6**3],
            "large_prime_factor_upper": "49/25 < 2",
            "six_small_prime_product_bound": 25**6,
        },
        "universal_prefactor_square_comparison": [128, 144],
        "weak_exception_B_9_over_theta": int(B),
        "strict_weak_exception_D_lower": int(B * B),
        "minimal_possible_integer_exception_offset": int(B / 2) + 1,
        "strict_2_log_phi_lower_used": "12/13 > 9/10",
        "not_evaluated": [
            "analytic A_epsilon",
            "B_delta",
            "Y0",
            "Q_epsilon",
            "final witness constant",
        ],
        "scope": "Rational budgets only; the exception restrictions assume "
        "the stated L-value inequalities.",
    }


################################################################
def scan_false_witnesses(radius: int) -> tuple[int, list[tuple[int, ...]]]:
    """Enumerate failures of the proposed witness conditions."""
    out: list[tuple[int, ...]] = []
    checked = 0
    for magnitude in range(2, radius + 1):
        for c in [-magnitude, magnitude]:
            if special(c):
                continue
            checked += 1
            a, b = c - 1, c + 1
            da, db = signed_trial_kernel(a), signed_trial_kernel(b)
            Da, Db = fundamental_discriminant(da), fundamental_discriminant(db)
            for q in sorted(trial_factors(abs(a * b))):
                if q == 2 or Da % q == 0 or Db % q == 0:
                    continue
                ca, cb = legendre(da, q), legendre(db, q)
                ra, rb = legendre(a, q), legendre(b, q)
                if ca == cb == -1 and (ra, rb) != (-1, -1):
                    R = 1
                    for ell in trial_factors(abs(a * b)):
                        if ell != 2:
                            R *= ell
                    assert (8 * R) % q == 0
                    out.append((c, q, a, b, da, db, Da, Db, ra, rb, 8 * R))
    return checked, out


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare the arithmetic checks and emit their evidence."""
    parser = ArgumentParser()
    parser.add_argument("--prime-limit", type=int, default=100000)
    parser.add_argument("--d-limit", type=int, default=100)
    parser.add_argument("--c-limit", type=int, default=10000)
    parser.add_argument("--false-witness-radius", type=int, default=250)
    parser.add_argument("--conductor-radius", type=int, default=10000)
    args = parser.parse_args()
    if args.prime_limit < 7 or args.d_limit < 15 or args.c_limit < 2:
        parser.error("require prime-limit>=7, d-limit>=15, and c-limit>=2")
    if args.false_witness_radius < 19 or args.conductor_radius < 2:
        parser.error("require false-witness-radius>=19 and conductor-radius>=2")
    spf = spf_sieve(max(args.prime_limit + 2, args.d_limit))
    ps_a = [p for p in range(3, args.prime_limit + 1, 2) if spf[p] == p]
    ps_b = [p for p in range(3, args.prime_limit + 1, 2) if trial_factors(p) == {p: 1}]
    assert ps_a == ps_b
    rows_a, rows_b = [], []
    seen_a, seen_b = {}, {}
    fundamental_rows = []
    squarefree_companions = 0
    local_rows = []
    raw = squarefactor = 0
    for p in ps_a:
        b_a = kernel_from_factors(spf_factors(p + 2, spf))
        d_a = p * b_a
        D_a = 4 * d_a
        d_b = kernel_from_factors(trial_factors(p * (p + 2)))
        D_b = fundamental_discriminant(d_b)
        assert (d_a, D_a) == (d_b, D_b)
        assert d_a % 4 == 3
        assert D_a not in seen_a
        assert D_b not in seen_b
        seen_a[D_a] = p
        seen_b[D_b] = p
        rows_a.append((p, d_a, D_a))
        rows_b.append((p, d_b, D_b))
        t_a = isqrt(p * (p + 2) // d_a)
        assert t_a * t_a * d_a == p * (p + 2)
        cf = pell_cf(d_a)
        # Independent exhaustive y oracle up to a known solution; no recurrence.
        first = next(
            (isqrt(1 + d_b * y * y), y)
            for y in range(1, t_a + 1)
            if square(1 + d_b * y * y)
        )
        assert cf == first == (p + 1, t_a)
        fundamental_rows.append((p, cf[0], cf[1]))
        companion_squarefree = all(e == 1 for e in trial_factors(p + 2).values())
        assert companion_squarefree == (t_a == 1) == square(D_a // 4 + 1)
        if companion_squarefree:
            squarefree_companions += 1
            assert D_a == 4 * p * (p + 2)
            assert isqrt(D_a // 4 + 1) - 1 == p
            assert not special(cf[0])
        if p % 8 not in (5, 7) or companion_squarefree:
            continue
        x = isqrt(d_a)
        N = d_a - x * x
        e, A = valuation(N, 2)
        assert e in (0, 1)
        assert 0 < N < p
        fs = trial_factors(A)
        assert sum(m for q, m in fs.items() if legendre(-p, q) == -1) % 2 == 1
        q = min(q for q in fs if legendre(-p, q) == -1)
        r, u = valuation(p + 2, q)
        assert r % 2 or legendre(-u, q) == -1
        assert factorial_valuation(p + 2, q) > r
        if p > 7:
            assert factorial_valuation(p, q) > r
        if r == 0:
            raw += 1
        else:
            squarefactor += 1
        # Direct lifting of polynomial roots, independent of its unit-factor proof.
        roots, modulus = [0], 1
        for _ in range(r + 1):
            old, modulus = modulus, modulus * q
            roots = [
                w + j * old
                for w in roots
                for j in range(q)
                if ((w + j * old) ** 2 + p) * ((w + j * old) ** 2 + p + 2) % modulus
                == 0
            ]
        assert roots == []
        local_rows.append((p, q, r, modulus))
    assert rows_a == rows_b
    if args.prime_limit >= 7:
        for n in [7, 8]:
            assert not any(
                ((w * w + 7) * (w * w + 9) - factorial(n)) % 49 == 0 for w in range(49)
            )
    ds_a = [
        d
        for d in range(2, args.d_limit + 1)
        if kernel_from_factors(spf_factors(d, spf)) == d
    ]
    ds_b = [d for d in range(2, args.d_limit + 1) if signed_trial_kernel(d) == d]
    assert ds_a == ds_b
    pell_rows_a: list[tuple[int, int, int]] = []
    pell_rows_b: list[tuple[int, int, int]] = []
    count_rows = []
    brute_coordinates = {}
    d3 = pell_recurrence(3, args.c_limit)
    types = {"d2": 0, "odd_special": 0, "no_positive_special": 0}
    for d in ds_a:
        ra = pell_recurrence(d, args.c_limit)
        rb = pell_brute(d, args.c_limit)
        assert ra == rb
        brute_coordinates[d] = [x for x, _ in rb]
        pell_rows_a.extend((d, x, y) for x, y in ra)
        pell_rows_b.extend((d, x, y) for x, y in rb)
        a, _ = pell_cf(d)
        K = len(ra)
        actual = K + sum(not special(c) for c, _ in rb)
        if d == 2:
            expected = K
            types["d2"] += 1
        elif special(a):
            expected = K + K // 2
            types["odd_special"] += 1
        else:
            expected = 2 * K
            types["no_positive_special"] += 1
        assert actual == expected
        assert len(d3) >= K
        # Check classification at each exponent, not merely the total.
        for k, (c, _) in enumerate(rb, 1):
            predicted = d == 2 or (k % 2 == 1 and special(a))
            assert special(c) == predicted
        count_rows.append((d, a, K, actual))
    checked, controls = scan_false_witnesses(args.false_witness_radius)
    first_control = controls[0]
    first_positive = next(row for row in controls if row[0] > 0)
    assert first_control[:2] == (-8, 3)
    assert first_positive[:2] == (19, 3)
    assert pell_recurrence(3, 2000) == [
        (2, 1),
        (7, 4),
        (26, 15),
        (97, 56),
        (362, 209),
        (1351, 780),
    ]
    conductor_report = conductor_budget_scan(args.conductor_radius)
    universal_report = universal_nonspecial_grid(
        brute_coordinates, args.c_limit, args.d_limit
    )
    budget_report = rational_epsilon_budgets()
    report = {
        "row_hash_encoding": "ASCII decimal fields separated by commas; "
        "actual LF byte 0x0a after every row including the last; no header",
        "conductor_budget": conductor_report,
        "universal_nonspecial_maximum": universal_report,
        "epsilon_one_eighth_budgets": budget_report,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "ranges": vars(args),
        "prime_methods": {
            "odd_prime_count": len(ps_a),
            "list_agreement": True,
            "A": "SPF sieve; factor p+2 with SPF and multiply its kernel by p",
            "B": "trial division primality; trial division of the full p(p+2)",
            "row_columns": ["p", "squarefree_kernel", "fundamental_discriminant"],
            "A_sha256": record_hash(rows_a),
            "B_sha256": record_hash(rows_b),
            "injectivity_both": True,
        },
        "fundamental_prime_units": {
            "methods": [
                "continued fractions",
                "exhaustive smaller positive y with integer square test",
            ],
            "agreement": True,
            "row_sha256": record_hash(fundamental_rows),
            "squarefree_companion_count": squarefree_companions,
            "delta_over_four_plus_one_square_iff_companion_squarefree": True,
        },
        "local_companion_audit": {
            "eligible_prime_count": len(local_rows),
            "raw_witnesses": raw,
            "squarefactor_witnesses": squarefactor,
            "row_sha256": record_hash(local_rows),
            "root_lifting_all_excluded": True,
            "max_modulus": max(row[3] for row in local_rows),
            "stronger_n_at_least_p_margin_and_p7_control": True,
        },
        "pell_methods": {
            "squarefree_d_count": len(ds_a),
            "positive_pair_count": len(pell_rows_a),
            "A": "continued-fraction fundamental units and exact integer "
            "unit recurrence",
            "B": "every integer c in range; test c*c-1=d*y*y with isqrt",
            "row_columns": ["d", "c", "y"],
            "A_sha256": record_hash(pell_rows_a),
            "B_sha256": record_hash(pell_rows_b),
            "exact_nonspecial_count_agreement": True,
            "count_sha256": record_hash(count_rows),
            "fundamental_special_types": types,
            "d3_sharp_all_signed_control": {
                "positive_pairs": d3,
                "signed_count": 2 * len(d3),
                "nonspecial_signed_count": len(d3) + len(d3) // 2,
            },
        },
        "false_primitive_witness_controls": {
            "nonspecial_offsets_examined": checked,
            "row_columns": [
                "c",
                "q",
                "a",
                "b",
                "sf_a",
                "sf_b",
                "D_a",
                "D_b",
                "raw_a",
                "raw_b",
                "enlarged_f",
            ],
            "minimal_absolute_radius": first_control,
            "minimal_positive_c": first_positive,
            "control_count": len(controls),
            "row_sha256": record_hash(controls),
        },
        "scope": "Finite proof-audit controls. No analytic effectivity, "
        "exception existence, Brown-root census, or Lean build is certified.",
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
