"""Exact gcd spectrum of all integer solutions m²−t²=n!, m,t positive."""
from collections import Counter
from csv import DictReader, DictWriter
import argparse
from math import factorial, gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - p*p)//p + 1)
    return [n for n in range(limit+1) if flags[n]]


def valuations(n, primes):
    result = {}
    for p in primes:
        if p > n:
            break
        j, e = n, 0
        while j >= p:
            j //= p
            e += j
        result[p] = e - 2 if p == 2 else e
    return result


def multiplicity(g, exponents):
    """Return the number of unordered pairs whose two half-factors have gcd g."""
    h = g
    distinct = 0
    for p,e in exponents.items():
        v = 0
        while h % p == 0:
            h //= p
            v += 1
        if 2*v > e:
            return 0
        distinct += 2*v < e
    return (1 << (distinct-1)) if h == 1 else 0


def actual(g, exponents):
    """Two primitive odd halves double the gcd of their sum and difference."""
    def correction(h):
        return 2 if exponents[2] == 2*((h & -h).bit_length()-1) else 1
    count = multiplicity(g, exponents) if correction(g) == 1 else 0
    if g % 2 == 0 and correction(g//2) == 2:
        count += multiplicity(g//2, exponents)
    return count


def predicted_counts(n, primes, k):
    full = 1 << (k-1)
    out = [full] * (n+1)
    for p in primes[:k]:
        if 2*p > n:
            out[p] = 0
        elif 3*p > n:
            out[p] = out[2*p] = full//2
    return out[1:]


def brute(n):
    H = factorial(n)//4
    counts = Counter()
    for a in range(1, isqrt(H)+1):
        b, rem = divmod(H,a)
        if rem == 0 and a < b:
            counts[gcd(a+b,b-a)] += 1
    return counts


def main(write=False):
    primes = sieve(10000)
    failures = []
    for n in range(4,401):
        e = valuations(n,primes)
        observed = [actual(g,e) for g in range(1,n+1)]
        if n <= 15:
            counts = brute(n)
            assert observed == [counts[g] for g in range(1,n+1)]
        if observed != predicted_counts(n,primes,len(e)):
            failures.append(n)
    missing_half = [n for n in range(12,100) if 2*next(p for p in primes if 3*p>n)>n]
    assert missing_half == [21]
    assert failures == list(range(4,12))
    print('Exceptions to the spectrum for 4 ≤ n ≤ 400:', failures)
    n = 100
    e = valuations(n,primes)
    counts = predicted_counts(n,primes,len(e))
    assert counts == [actual(g,e) for g in range(1,101)]
    rows = [{'gcd':g,'number_of_solutions':counts[g-1]} for g in range(1,n+1)]
    path = HERE/'n100.csv'
    if write:
        with path.open('w',newline='') as file:
            w = DictWriter(file,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
    with path.open(newline='') as file:
        assert list(DictReader(file)) == [{k:str(v) for k,v in row.items()} for row in rows]
    print('n=100 gcd counts:',dict(sorted(Counter(counts).items())),'small-gcd pairs:',sum(counts))
    return failures


if __name__ == '__main__':
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument('--write', action='store_true')
    main(options.parse_args().write)
