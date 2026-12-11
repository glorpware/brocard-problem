#!/usr/bin/env python3
"""E7 final arithmetic controls. Requires SymPy 1.14.0 for field-discriminant examples.
No class-number computation; exact polynomial checks and a single maximal-order routine.
"""

# --- Imports --- #
import json
from fractions import Fraction
from math import factorial, isqrt

import sympy as sp
from sympy.polys.numberfields import round_two


# --- Arithmetic checks --- #
################################################################
def require(ok: object, message: str) -> None:
    """Reject a failed field control."""
    if not ok:
        raise ValueError(message)


################################################################
def determinant(matrix: list[list[int]]) -> int:
    """Integer Bareiss elimination, with row pivoting."""
    m = [list(row) for row in matrix]
    sign, prev = 1, 1
    for k in range(len(m) - 1):
        if m[k][k] == 0:
            j = next((j for j in range(k + 1, len(m)) if m[j][k]), None)
            if j is None:
                return 0
            m[k], m[j] = m[j], m[k]
            sign = -sign
        pivot = m[k][k]
        for i in range(k + 1, len(m)):
            for j in range(k + 1, len(m)):
                q, r = divmod(pivot * m[i][j] - m[i][k] * m[k][j], prev)
                require(r == 0, "Bareiss exact division")
                m[i][j] = q
            m[i][k] = 0
        prev = pivot
    return sign * m[-1][-1]


################################################################
def sylvester_disc(coeff: list[int]) -> int:
    """Monic polynomial of degree four; resultant with derivative = discriminant."""
    require(len(coeff) == 5 and coeff[0] == 1, "monic quartic")
    deriv = [coeff[i] * (4 - i) for i in range(4)]
    matrix = [[0] * i + coeff + [0] * (2 - i) for i in range(3)]
    matrix += [[0] * i + deriv + [0] * (3 - i) for i in range(4)]
    return determinant(matrix)


################################################################
def polynomial_controls() -> dict[str, object]:
    """Check symbolic identities and integer discriminants."""
    x, F, W, d, r = sp.symbols("x F W d r")
    C = F + 1
    G = x**4 - 6 * C * x**2 - 8 * C**2 * x - 3 * C**2
    require(
        sp.expand(sp.discriminant(G, x) + 2**12 * 27 * C**6 * F**2) == 0,
        "symbolic quartic discriminant",
    )
    psi = 3 * x**4 + 4 * C * x**3 + 6 * (F * C / 4) * x**2 - (F * C / 4) ** 2
    P, Q, R = -C * (F + 4) / 6, C**2 * (8 - F) / 27, -(C**2) * (F + 4) ** 2 / 432
    require(
        sp.expand(psi.subs(x, x - C / 3) / 3 - (x**4 + P * x**2 + Q * x + R)) == 0,
        "depression",
    )
    require(
        sp.expand(
            W**3
            + 2 * P * W**2
            + (P**2 - 4 * R) * W
            - Q**2
            - ((W - C * (F + 4) / 9) ** 3 + C**3 * F**2 / 27)
        )
        == 0,
        "division resolvent",
    )
    C0 = d * r * r
    require(
        sp.expand(
            (r * x) ** 4
            - 6 * C0 * (r * x) ** 2
            - 8 * C0**2 * (r * x)
            - 3 * C0**2
            - r**4 * (x**4 - 6 * d * x**2 - 8 * d**2 * r * x - 3 * d**2)
        )
        == 0,
        "scaling",
    )
    rows = []
    for n in range(4, 33):
        f = factorial(n)
        c = f + 1
        coeff = [1, 0, -6 * c, -8 * c * c, -3 * c * c]
        disc = sylvester_disc(coeff)
        formula = -(2**12) * 27 * c**6 * f**2
        require(disc == formula, "quartic resultant")
        # Exact coefficient comparison of the resolvent using rational arithmetic.
        p, q, t = (
            Fraction(-c * (f + 4), 6),
            Fraction(c * c * (8 - f), 27),
            Fraction(-c * c * (f + 4) ** 2, 432),
        )
        a = Fraction(c * (f + 4), 9)
        require(
            (2 * p, p * p - 4 * t, -q * q)
            == (-3 * a, 3 * a * a, -(a**3) + Fraction(c**3 * f * f, 27)),
            "resolvent coefficient check",
        )
        rows.append({"n": n, "disc": str(disc)})
    return {"range": [4, 32], "count": len(rows), "symbolic_checks": 4, "rows": rows}


################################################################
def field_controls() -> dict[str, object]:
    """Compare cubic and quartic maximal-order discriminants."""
    x = sp.symbols("x")
    rows = []
    for n in (4, 5, 7, 8, 9):
        F = factorial(n)
        C = F + 1
        d = int(sp.prod(p for p, e in sp.factorint(C).items() if e % 2))
        r = isqrt(C // d)
        k = int(sp.prod(p ** (e % 3) for p, e in sp.factorint(F).items()))
        require(d * r * r == C, "squarefree decomposition")
        cubic = sp.Poly(x**3 - k, x)
        quartic = sp.Poly(x**4 - 6 * d * x * x - 8 * d * d * r * x - 3 * d * d, x)
        require(
            cubic.is_irreducible and quartic.is_irreducible, "irreducibility control"
        )
        _, dk = round_two(cubic)
        _, dh = round_two(quartic)
        dk, dh = int(dk), int(dh)
        expected = dk * d * d
        if n >= 8:
            require(dh == expected, "field discriminant comparison")
            cubic_index = isqrt((-27 * F * F) // dk)
            J = isqrt(int(sp.discriminant(quartic.as_expr(), x)) // dh)
            require(
                cubic_index * cubic_index * dk == -27 * F * F
                and J * J * dh == int(sp.discriminant(quartic.as_expr(), x))
                and 64 * d * d * cubic_index == J,
                "order index comparison",
            )
        rows.append(
            {
                "n": n,
                "cube_free_kernel": k,
                "d": d,
                "r": r,
                "cubic_disc": str(dk),
                "quartic_disc": str(dh),
                "ratio_to_predicted": str(Fraction(dh, expected)),
            }
        )
    # The n=9 admissible but wrong squareclass from E7.10.
    _, dh = round_two(sp.Poly(x**4 - 1014 * x * x - 11096 * x - 85683, x))
    require(int(dh) == -1190700, "false-positive quartic field discriminant")
    return {
        "method": "SymPy round_two (single maximal-order implementation)",
        "rows": rows,
        "n9_other_quartic": {
            "coefficients": [1, 0, -1014, -11096, -85683],
            "disc": str(dh),
        },
        "scope": "n=4,5,7 are dyadic boundary controls, not covered by the "
        "n>=8 theorem; "
        "n=10 attempt was stopped without a result.",
    }


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "sympy": sp.__version__,
                "polynomials": polynomial_controls(),
                "field_examples": field_controls(),
            },
            indent=2,
            sort_keys=True,
        )
    )
