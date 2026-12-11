"""SymPy operations used by the independent U2 and U3 verification scripts."""

# --- Imports --- #
from collections.abc import Iterable, Iterator
from typing import (
    Any,  # Symbolic arithmetic dynamically returns expressions or numbers.
)

# --- Prime operations --- #

################################################################
def primerange(a: int, b: int) -> Iterator[int]:
    """Yield the primes in the half-open interval [a, b)."""
    ...

################################################################
def factorint(n: int) -> dict[int, int]:
    """Return prime factors with multiplicities for an integer input."""
    ...

################################################################
def isprime(n: int) -> bool:
    """Check primality, deterministically for the sub-2**64 inputs used here."""
    ...

# --- Symbolic expressions for the E7 polynomial checks --- #

__version__: str

def symbols(names: str) -> Any:
    """Create one symbol or a tuple according to the given names."""
    ...

def expand(expression: object) -> Any:
    """Expand an algebraic expression."""
    ...

def discriminant(expression: object, variable: object) -> Any:
    """Return a symbolic or integer polynomial discriminant."""
    ...

def prod(values: Iterable[int]) -> int:
    """Multiply integer factors."""
    ...

class Poly:
    """A polynomial in one symbolic variable."""

    is_irreducible: bool
    def __init__(self, expression: object, variable: object) -> None:
        """Parse the expression as a polynomial."""
        ...
    def as_expr(self) -> object:
        """Convert the polynomial back to an expression."""
        ...
