"""Two independent kernel and minimum-linear-factor tests for V4.1/V4.5."""

# --- Imports --- #
import argparse
from math import factorial, isqrt, prod

# --- Helpers --- #


################################################################
def primes_sieve(limit: int) -> list[int]:
    """Eratosthenes."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes(len(sieve[p * p :: p]))
    return [p for p in range(2, limit + 1) if sieve[p]]


################################################################
def primes_trial(limit: int) -> list[int]:
    """Trial division, independent of the sieve."""
    primes: list[int] = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


################################################################
def legendre(n: int, p: int) -> int:
    """Factorial valuation via floor sums."""
    e = 0
    while n:
        n //= p
        e += n
    return e


################################################################
def row_kernel(rows: list[int], columns: list[int]) -> set[int]:
    """Return all kernel vectors, by high-pivot row reduction."""
    pivots: dict[int, int] = {}
    for v in rows:
        while v:
            j = 1 << (v.bit_length() - 1)
            if j in pivots:
                v ^= pivots[j]
            else:
                pivots[j] = v
                break
    solutions = [0]
    for j in columns:
        if j in pivots:
            solutions = [v | ((v & pivots[j]).bit_count() % 2 * j) for v in solutions]
        else:
            solutions += [v | j for v in solutions]
    return set(solutions)


################################################################
def col_kernel(columns: list[tuple[int, int]]) -> set[int]:
    """Return all column dependencies, by low-pivot elimination."""
    basis: dict[int, tuple[int, int]] = {}
    solutions = [0]
    for j, v in columns:
        while v:
            k = v & -v
            if k not in basis:
                basis[k] = (v, j)
                break
            w, s = basis[k]
            v ^= w
            j ^= s
        else:
            solutions += [s ^ j for s in solutions]
    return set(solutions)


################################################################
def min_by_gcd(p: int, e: int, bit: bool, second: bool, bad: bool) -> int | None:
    """Enumerate t=v_p(gcd(x,y)) and residual primitive allocations."""
    opts = []
    for t in range(e // 3 + 1):
        r = e - 3 * t
        if p == 3:
            if r == 0 and not second and bit:
                opts.append(t)
            if r >= 2 and not bit:
                opts.append(t + r - 1)
        else:
            if not bit and (r == 0 or not bad):
                opts.append(t + r)
            if p % 3 == 1 and r > 0:
                if second:
                    if r % 2 == 0 and bool(r // 2 % 2) == bit:
                        opts.append(t)
                elif bool(r % 2) == bit:
                    opts.append(t)
    return min(opts) if opts else None


################################################################
def min_by_linear(p: int, e: int, bit: bool, second: bool, bad: bool) -> int | None:
    """Enumerate i=v_p(x+y) directly, independently of gcd choices."""
    for i in range(e + 1):
        k = e - i  # exponent in quadratic factor Q
        if p == 3:
            if 2 * i == k and not second and bit:
                return i
            if k % 2 and 2 * i > k and not bit:
                return i
        elif 2 * i >= k:
            if k % 2 == 0 and not bit and (2 * i == k or not bad):
                return i
        elif p % 3 == 1:
            r = k - 2 * i
            if second:
                if r % 2 == 0 and bool(r // 2 % 2) == bit:
                    return i
            elif bool(r % 2) == bit:
                return i
    return None


# --- Computation --- #


################################################################
def survey(first: int, last: int) -> dict[str, int | list[int]]:
    """Verify all kernel supports and lower bounds by two methods."""
    primes = primes_sieve(last)
    if primes != primes_trial(last):
        raise ArithmeticError("prime lists disagree")
    columns = [p for p in primes if p == 3 or p % 3 == 1]
    rows = [p for p in primes if p > 3]
    cb = {p: 1 << j for j, p in enumerate(columns)}
    rb = {p: 1 << j for j, p in enumerate(rows)}
    row_bits = {
        p: sum(cb[q] for q in columns if pow(q, (p - 1) // 2, p) == p - 1) for p in rows
    }
    col_bits = dict.fromkeys(columns, 0)
    for p in rows:
        squares = {j * j % p for j in range(1, p)}
        for q in columns:
            if q != p and q % p not in squares:
                col_bits[q] |= rb[p]

    ################################################################
    def kernels(cs: list[int], rs: list[int]) -> set[int]:
        cm = sum(cb[q] for q in cs)
        rm = sum(rb[p] for p in rs)
        a = row_kernel([row_bits[p] & cm for p in rs], [cb[q] for q in cs])
        b = col_kernel([(cb[q], col_bits[q] & rm) for q in cs])
        if a != b:
            raise ArithmeticError("kernel disagreement")
        return a

    es = {p: legendre(first - 1, p) for p in primes}
    f = factorial(first - 1)
    counts = dict.fromkeys(
        ("nonzero_first", "nonzero_second", "feasible_first", "feasible_second"), 0
    )
    dim1 = dim2 = 0
    minimum_bits: int | None = None
    unresolved: list[int] = []
    for n in range(first, last + 1):
        f *= n
        rest = n
        for p in primes:
            if p * p > rest:
                break
            while rest % p == 0:
                es[p] += 1
                rest //= p
        if rest > 1:
            es[rest] += 1
        direct = {p: legendre(n, p) for p in primes if p <= n}
        if any(es[p] != e for p, e in direct.items()):
            raise ArithmeticError(f"valuation mismatch at {n}")
        c1 = [
            q
            for q in columns
            if q <= n and ((q == 3 and es[q] % 3 == 0) or (q != 3 and es[q] != 2))
        ]
        r1 = [p for p in rows if p <= n and p % 3 == 2 and es[p] % 3]
        c2 = [q for q in columns if q != 3 and es[q] >= 2]
        r2 = [
            p
            for p in rows
            if p <= n and ((p % 12 == 11 and es[p] % 3) or (p % 12 == 1 and es[p] == 1))
        ]
        k1 = kernels(c1, r1)
        k2 = kernels(c2, r2)
        dim1 = max(dim1, len(k1).bit_length() - 1)
        dim2 = max(dim2, len(k2).bit_length() - 1)
        counts["nonzero_first"] += len(k1) - 1
        counts["nonzero_second"] += len(k2) - 1
        survives = False
        for second, ks in ((False, k1 - {0}), (True, k2)):
            for support in ks:
                d = prod(q for q in columns if support & cb[q])
                mins: list[int] = []
                feasible = True
                for p, e in direct.items():
                    bit = bool(support & cb.get(p, 0))
                    # If p divides the primitive linear factor, 3B is a square
                    # modulo odd p != 3. This applies only to the first system.
                    bad = (
                        not second
                        and p > 3
                        and bool((support & row_bits[p]).bit_count() % 2)
                    )
                    bad2 = not second and p > 3 and pow(d, (p - 1) // 2, p) == p - 1
                    a = min_by_gcd(p, e, bit, second, bad)
                    b = min_by_linear(p, es[p], bit, second, bad2)
                    if a != b:
                        raise ArithmeticError(
                            f"local minimum mismatch at {n}, {p}, {d}, {second}"
                        )
                    if a is None:
                        feasible = False
                        break
                    mins.append(p**a)
                if not feasible:
                    continue
                counts["feasible_second" if second else "feasible_first"] += 1
                a3 = prod(mins) ** 3
                cap = 4 * f
                bits = a3.bit_length() - cap.bit_length()
                if bits >= 0:
                    bits -= int(a3 < cap << bits)
                else:
                    bits -= int(a3 << (-bits) < cap)
                minimum_bits = bits if minimum_bits is None else min(minimum_bits, bits)
                if a3 <= 4 * f:
                    survives = True
        if survives:
            unresolved.append(n)
    return {
        **counts,
        "max_nullity_first": dim1,
        "max_nullity_second": dim2,
        "min_floor_log2_ratio": minimum_bits if minimum_bits is not None else -1,
        "unresolved": unresolved,
    }


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=2001)
    parser.add_argument("--last", type=int, default=5000)
    args = parser.parse_args()
    if not 6 <= args.first <= args.last:
        parser.error("require 6 <= first <= last")
    result = survey(args.first, args.last)
    unresolved = result.pop("unresolved")
    assert isinstance(unresolved, list)
    print(result)
    print("unresolved count:", len(unresolved))
    print("first unresolved:", unresolved[0] if unresolved else None)
    print("last unresolved:", unresolved[-1] if unresolved else None)
    print("unresolved indices:", unresolved)
