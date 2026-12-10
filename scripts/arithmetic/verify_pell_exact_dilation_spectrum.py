#!/usr/bin/env python3
"""Independent exact scalar-return audit; standard library only.

No rank/depth lifting formula is used. Local first-return exponents are
certified by modular powering and minimality tests on their prime divisors.
The fundamental positive Pell unit is evaluated modulo a sufficient common
modulus through continued fractions, so its potentially huge coordinates
need not be constructed.
"""

import argparse
import hashlib
import json
from math import factorial, gcd, isqrt, lcm, prod


def factor(value):
    ans = {}
    trial = 2
    while trial * trial <= value:
        while value % trial == 0:
            ans[trial] = ans.get(trial, 0) + 1
            value //= trial
        trial += 1
    if value > 1:
        ans[value] = ans.get(value, 0) + 1
    return ans


def factorial_profile(n):
    """Trial-divide the separate factors, rather than using Legendre."""
    ans = {}
    for value in range(2, n + 1):
        for p, exponent in factor(value).items():
            ans[p] = ans.get(p, 0) + exponent
    return ans


def multiply(left, right, d, modulus):
    x, y = left
    u, v = right
    return ((x * u + d * y * v) % modulus,
            (x * v + y * u) % modulus)


def power(pair, exponent, d, modulus):
    result = (1 % modulus, 0)
    while exponent:
        if exponent & 1:
            result = multiply(result, pair, d, modulus)
        pair = multiply(pair, pair, d, modulus)
        exponent >>= 1
    return result


def fundamental_mod(d, modulus, expand=False):
    """CF convergent at the end of one period, squared if its norm is -1."""
    a0 = isqrt(d)
    assert a0 * a0 != d
    complete_numerator, complete_denominator, a = 0, 1, a0
    h2, h1, k2, k1 = 0, 1, 1, 0
    if expand:
        exact_h2, exact_h1, exact_k2, exact_k1 = 0, 1, 1, 0
    period = 0
    digest = hashlib.sha256()
    while True:
        h = (a * h1 + h2) % modulus
        k = (a * k1 + k2) % modulus
        h2, h1, k2, k1 = h1, h, k1, k
        if expand:
            exact_h = a * exact_h1 + exact_h2
            exact_k = a * exact_k1 + exact_k2
            exact_h2, exact_h1 = exact_h1, exact_h
            exact_k2, exact_k1 = exact_k1, exact_k
        digest.update((str(a) + ',').encode())
        complete_numerator = complete_denominator * a - complete_numerator
        numerator = d - complete_numerator * complete_numerator
        assert numerator % complete_denominator == 0
        complete_denominator = numerator // complete_denominator
        a = (a0 + complete_numerator) // complete_denominator
        period += 1
        if a == 2 * a0:
            assert complete_denominator == 1
            assert complete_numerator == a0
            break
    pair = (h1, k1)
    norm = -1 if period % 2 else 1
    assert (h1 * h1 - d * k1 * k1 - norm) % modulus == 0
    if period % 2:
        pair = multiply(pair, pair, d, modulus)
    exact = None
    if expand:
        assert exact_h1**2 - d * exact_k1**2 == norm
        if period % 2:
            exact = [exact_h1**2 + d * exact_k1**2,
                     2 * exact_h1 * exact_k1]
        else:
            exact = [exact_h1, exact_k1]
        assert exact[0]**2 - d * exact[1]**2 == 1
        assert (exact[0] % modulus, exact[1] % modulus) == pair
    return pair, period, digest.hexdigest(), exact


def first_return(pair, d, p, w):
    if w == 0:
        return 1, []
    modulus = p**w
    candidate = p**w * (p * p - 1)
    # This multiple is verified, rather than accepted on an untested bound.
    assert power(pair, candidate, d, modulus)[1] == 0
    factors = sorted(factor(p * p - 1) | {p: w})
    for prime in factors:
        while candidate % prime == 0:
            shortened = candidate // prime
            if power(pair, shortened, d, modulus)[1] != 0:
                break
            candidate = shortened
    assert power(pair, candidate, d, modulus)[1] == 0
    minimality = []
    for prime in factor(candidate):
        residue = power(pair, candidate // prime, d, modulus)[1]
        assert residue != 0
        minimality.append([prime, residue])
    return candidate, minimality


def valuation(value, p):
    assert value != 0
    result = 0
    while value % p == 0:
        value //= p
        result += 1
    return result


def adaptive_coefficient_audit(n, d, s, t_s, p, w, factorial_exponent):
    """Read exact valuations from nonzero residues, without using lifting.

    For each precision, recompute the base Pell generator modulo p^(w+e)
    through its continued fraction. Evaluate its t_s-th power, divide by s
    p-adically, and iterate the resulting unit in Z[sqrt(n!)] modulo p^e.
    Increase e whenever any tested coefficient remains zero modulo p^e.
    """
    precision = factorial_exponent + 2
    attempts = 0
    f = factorial(n)
    while True:
        attempts += 1
        modulus = p**precision
        base_modulus = p**(w+precision)
        unit, _, _, _ = fundamental_mod(d, base_modulus)
        x_return, y_return = power(unit, t_s, d, base_modulus)
        assert y_return % p**w == 0
        coefficient = ((y_return // p**w)
                       * pow(s // p**w, -1, modulus)) % modulus
        beta = (x_return % modulus, coefficient)
        assert (beta[0]**2 - f*beta[1]**2 - 1) % modulus == 0
        current = (1, 0)
        residues = []
        for _ in range(120):
            current = multiply(current, beta, f, modulus)
            residues.append(current[1])
        if coefficient and all(residues):
            break
        precision *= 2
    b = valuation(coefficient, p)
    values = [valuation(value, p) for value in residues]
    mismatches = [
        {"a": a, "actual": actual, "expected": b + valuation(a, p)}
        for a, actual in enumerate(values, 1)
        if actual != b + valuation(a, p)
    ]
    if n >= 5:
        assert not mismatches, (n, p, mismatches)
    elif p == 3:
        assert b == 0
        assert values[2] == 2
        assert [item['a'] for item in mismatches] == list(range(3, 121, 3))
        assert all(values[a-1] == valuation(a, 3)+1 for a in range(3, 121, 3))
    else:
        assert not mismatches
    return {"precision": precision, "precision_attempts": attempts,
            "base_multiplier_valuation": b,
            "coefficient_valuations_csv": ','.join(map(str, values)),
            "mismatches": mismatches,
            "direct_coefficients_checked": len(values)}


def audit(n):
    exponents = factorial_profile(n)
    d = prod(p for p, e in exponents.items() if e % 2)
    s = prod(p ** (e // 2) for p, e in exponents.items())
    assert d * s * s == factorial(n)
    # Dividing a coefficient known modulo s*F recovers it modulo F.
    # This also contains every p^(w+1) needed for the local tests.
    f = factorial(n)
    modulus = 4 * s * f
    unit, period, cf_hash, exact_unit = fundamental_mod(d, modulus, n <= 18)
    returns = {}
    certs = {}
    for p, e in exponents.items():
        t, cert = first_return(unit, d, p, e // 2)
        returns[p] = t
        certs[p] = cert
    t_s = lcm(*returns.values())
    local = []
    bad = []
    terminal_bad = []
    for p, e in exponents.items():
        w = e // 2
        m = p ** (w + 1)
        residue = power(unit, t_s, d, m)[1]
        assert residue % (p**w) == 0
        quotient_digit = residue // (p**w)
        tp, next_cert = first_return(unit, d, p, w + 1)
        t_ps = lcm(t_s, tp)
        assert t_ps % t_s == 0
        assert t_ps // t_s in (1, p)
        assert (quotient_digit == 0) == (t_ps == t_s)
        if quotient_digit == 0:
            bad.append(p)
        if w == 0 and unit[1] % p == 0:
            terminal_bad.append(p)
        local.append({"p": p, "w": w, "t_pw": returns[p],
                      "minimality_pw": certs[p], "t_p_next": tp,
                      "minimality_next": next_cert,
                      "seed_quotient_digit": quotient_digit,
                      "t_ps_over_t_s": t_ps // t_s,
                      "adaptive_valuation_audit": adaptive_coefficient_audit(
                          n, d, s, t_s, p, w, e)})
    compatible = not bad
    x_return, y_return = power(unit, t_s, d, modulus)
    assert y_return % s == 0
    full_order_unit = (x_return % f, (y_return // s) % f)
    assert (full_order_unit[0]**2 - f*full_order_unit[1]**2 - 1) % f == 0
    assert (gcd(full_order_unit[1], f) == 1) == compatible
    seed = None
    if compatible and n <= 10:
        x0, y0 = exact_unit
        x, y = 1, 0
        for _ in range(t_s):
            x, y = x*x0 + d*y*y0, x*y0 + y*x0
        assert y % s == 0
        t = y // s
        r = (x-1)//2
        assert x % 2 == 1
        assert gcd(t, factorial(n)) == 1
        assert r*(r+1) == factorial(n)//4*t*t
        seed = {"r": r, "t": t, "x": x, "y": y}
    # A direct finite control on powers of the candidate generator. It checks
    # the proposed exponent law, without using lifting to evaluate residues.
    for a in range(1, 121):
        exact = all(power(unit, t_s*a, d, p**(e//2+1))[1] != 0
                    for p, e in exponents.items())
        assert exact == (compatible and gcd(a, factorial(n)) == 1)
        coefficient = power(full_order_unit, a, f, f)[1]
        linear = a * pow(full_order_unit[0], a-1, f) * full_order_unit[1] % f
        assert coefficient == linear
        assert gcd(coefficient, f) == gcd(a*full_order_unit[1], f)
    return {"n": n, "D": d, "s": s, "modulus": modulus,
            "unit_modulus": list(unit), "unit_exact": exact_unit,
            "cf_period": period, "cf_quotient_sha256": cf_hash,
            "t_s": t_s, "compatible": compatible, "bad_primes": bad,
            "full_order_unit_mod_F": list(full_order_unit),
            "minimal_multiplier_gcd_F": gcd(full_order_unit[1], f),
            "terminal_bad_primes": terminal_bad, "local": local,
            "seed": seed, "direct_multiplier_controls": 120}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--through', type=int, default=55)
    parser.add_argument('--out', default='independent-spectrum.json')
    args = parser.parse_args()
    rows = [audit(n) for n in range(4, args.through + 1)]
    result = {"method": "CF-modular-unit and certified scalar-order stripping",
              "range": [4, args.through], "rows": rows,
              "compatible_indices": [r['n'] for r in rows if r['compatible']],
              "terminal_obstruction_indices": [r['n'] for r in rows
                                               if r['terminal_bad_primes']],
              "initial_cf_steps": sum(r['cf_period'] for r in rows),
              "total_cf_steps": sum(r['cf_period'] * (1 + sum(
                  x['adaptive_valuation_audit']['precision_attempts']
                  for x in r['local'])) for r in rows),
              "total_local_checks": sum(len(r['local']) for r in rows),
              "direct_uncapped_valuation_checks": sum(
                  x['adaptive_valuation_audit']['direct_coefficients_checked']
                  for r in rows for x in r['local']),
              "valuation_law_checks_n_at_least_5": sum(
                  x['adaptive_valuation_audit']['direct_coefficients_checked']
                  for r in rows if r['n'] >= 5 for x in r['local']),
              "valuation_mismatches": [
                  {"n": r['n'], "p": x['p'], **item}
                  for r in rows for x in r['local']
                  for item in x['adaptive_valuation_audit']['mismatches']]}
    with open(args.out, 'w') as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write('\n')
    summary = {k: v for k, v in result.items()
               if k not in ('rows', 'valuation_mismatches')}
    summary['valuation_exception_count'] = len(result['valuation_mismatches'])
    summary['first_valuation_exception'] = (
        result['valuation_mismatches'][0] if result['valuation_mismatches'] else None)
    print(json.dumps(summary, sort_keys=True))


if __name__ == '__main__':
    main()
