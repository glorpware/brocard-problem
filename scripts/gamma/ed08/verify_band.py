"""Recheck the signed strip |shift| <= n; all arithmetic tests use integers."""
import argparse
import csv
from io import StringIO
from math import factorial, isqrt
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
LIMIT = 100000


def primes_through(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = bytes(2)
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            count = 1 + (n - i * i) // i
            sieve[i * i :: i] = bytes(count)
    return [i for i in range(2, n + 1) if sieve[i]]


def fixed_root(z, k):
    """Integer Newton iteration, stopping at the floor of the positive root."""
    if z < 2:
        return z
    x = 1 << ((z.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + z // (x ** (k - 1))) // k
        if y >= x:
            assert x ** k <= z < (x + 1) ** k
            return x
        x = y


def direct_small():
    records = []
    for n in range(100):
        f = factorial(n)
        # For n >= 0 the lower end of this interval is nonnegative.
        for k in range(3, (f + n).bit_length()):
            low = max(2, fixed_root(max(0, f - n - 1), k) + 1)
            high = fixed_root(f + n, k)
            for m in range(low, high + 1):
                records.append((n, m ** k - f, m, k))
                if k % 2 == 0:
                    records.append((n, m ** k - f, -m, k))
    assert records == [(3, 2, 2, 3), (4, 3, 3, 3), (5, 5, 5, 3)]
    print("Three full-strip solutions through n=99:", records)


def quartic_mass():
    limit = 27182
    factors = [1] * (limit + 1)
    for r in primes_through(limit):
        if r % 4 != 1:
            continue
        power = r
        while power <= limit:
            for j in range(power, limit + 1, power):
                factors[j] *= r
            power *= r
    f = mass_square = 1
    failures = []
    quadratic_failures = []
    for n in range(1, limit + 1):
        f *= n
        mass_square *= factors[n] ** 2
        if f < 4 * n**2 * mass_square:
            quadratic_failures.append(n)
        if f < 4 * n * mass_square:
            failures.append(n)
    assert failures == [1, 2, 3, 5]
    assert quadratic_failures == [1, 2, 3, 4, 5, 6]
    print("Exact finite failures for 4n and 4n² times T1²:", failures, quadratic_failures)



def quadratic_checks():
    small_hits = []
    for n in range(100):
        f = factorial(n)
        assert n**2 - f < 8  # No negative k-th powers of magnitude >= 2^3.
        for k in range(3, (f + n**2).bit_length()):
            low = max(2, fixed_root(max(0, f - n**2 - 1), k) + 1)
            high = fixed_root(f + n**2, k)
            for base in range(low, high + 1):
                shift = base**k - f
                if abs(shift) >= 2:
                    largest = max(q for q in primes_through(abs(shift)) if shift % q == 0)
                    assert 3 * largest > n
                    small_hits.append((n, shift, base, k))
    assert len(small_hits) == 9 and max(r[0] for r in small_hits) == 6
    primes = primes_through(1023 // 3)
    for n in range(100, 1024):
        for q in primes:
            if 3 * q > n:
                break
            x, valuation = n, 0
            while x:
                x //= q
                valuation += x
            assert q**valuation > n**2
    print("Quadratic band at n<100:", len(small_hits), "positive-base hits, all satisfy 3P>n.")
    print("For 100..1023 each prime q<=n/3 obeys q^v_q(n!)>n².")


def prime_filter():
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "prime_band"
        subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / "prime_band.cpp"),
                        "-o", str(exe)], check=True)
        result = subprocess.check_output([str(exe), str(LIMIT)])
        independent = Path(work) / "reverse_band"
        subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / "reverse_band.cpp"),
                        "-o", str(independent)], check=True)
        replay = subprocess.check_output([str(independent), str(LIMIT)], text=True)
    assert result == (HERE / "prime_band.csv").read_bytes()
    assert sorted(csv.reader(StringIO(replay))) == sorted(csv.reader(StringIO(result.decode())))
    with (HERE / "prime_band.csv").open(newline="") as f:
        return [(int(r["index"]), int(r["shift"])) for r in csv.DictReader(f)]


def reverse_replay(bound):
    """Independent backward method for the shorter range, from the other endpoint."""
    records = set()
    for q in primes_through(bound):
        if q == 2:
            continue
        mod = q * q
        # Pair r with q-r. For odd q, prod(q+j) = (q-1)! mod q².
        halfpairs = 1
        for r in range(1, (q + 1) // 2):
            halfpairs = halfpairs * (r * (q - r)) % mod
        reduced = halfpairs * halfpairs % mod
        for n in range(2 * q - 1, q - 1, -1):
            if 8 <= n <= bound:
                if reduced == 1:
                    records.add((n, -q))
                if reduced == mod - 1:
                    records.add((n, q))
            if n > q:
                reduced = reduced * pow(n, -1, mod) % mod
    return records


def check_candidates(candidates):
    proof_rows = []
    trial_primes = primes_through(2000)
    for n, shift in candidates:
        q = abs(shift)
        value = factorial(n) + shift
        assert value > 0 and value % q**3 == 0
        exponent = 0
        quotient = value
        while quotient % q == 0:
            quotient //= q
            exponent += 1
        for k in range(3, exponent + 1):
            if exponent % k:
                continue
            # Exclude every degree by a small-prime certificate if possible.
            for r in trial_primes:
                if value % r not in {pow(a, k, r) for a in range(r)}:
                    proof_rows.append((n, shift, exponent, k, r))
                    break
            else:
                m = fixed_root(value, k)
                assert m ** k != value
                proof_rows.append((n, shift, exponent, k, 0))
    return proof_rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="write certificate row CSV")
    parser.add_argument("--reverse-through", type=int, default=1200)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    direct_small()
    quadratic_checks()
    quartic_mass()
    candidates = prime_filter()
    rows = check_candidates(candidates)
    if args.write:
        with (HERE / "prime_obstructions.csv").open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["index", "shift", "valuation", "exponent", "witness_prime"])
            w.writerows(rows)
    else:
        with (HERE / "prime_obstructions.csv").open(newline="") as f:
            assert rows == [tuple(map(int, r.values())) for r in csv.DictReader(f)]
    assert 8 <= args.reverse_through <= LIMIT
    assert reverse_replay(args.reverse_through) == {
        (n, shift) for n, shift in candidates if n <= args.reverse_through
    }
    print(len(candidates), "candidate pairs, forward and backward through 100000;", len(rows), "degree checks.",
          "Independent backward replay through", args.reverse_through)


if __name__ == "__main__":
    main()
