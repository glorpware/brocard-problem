"""SymPy operations used by the independent U2 and U3 verification scripts."""

# --- Imports --- #
from collections.abc import Iterator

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
