"""Number field API used by the E7 field controls."""

from sympy import Poly

def round_two(polynomial: Poly) -> tuple[object, int]:
    """Return a maximal order and its discriminant."""
    ...
