"""Exact equal-cube and equal-fourth-power searches and gcd certificates."""
import argparse
import csv
from math import factorial, gcd, isqrt, prod
from pathlib import Path


def primes_to(n):
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p:n+1:p] = bytes((n-p*p)//p + 1)
    return [p for p in range(2, n+1) if flags[p]]


def valuations(n, primes):
    factors = {}
    for p in primes:
        if p > n:
            break
        j, v = n, 0
        while j:
            j //= p
            v += j
        factors[p] = v
    return factors


def divisors(factors, bound):
    out = [1]
    for p, exponent in factors.items():
        extended = list(out)
        power = 1
        for _ in range(exponent):
            power *= p
            extended.extend(power*d for d in out if d <= bound//power)
        out = extended
    return out


def root_floor(x, k):
    if k == 2:
        return isqrt(x)
    lo, hi = 0, 1 << ((x.bit_length()+k-1)//k)
    while lo < hi:
        mid = (lo+hi+1)//2
        if mid**k <= x:
            lo = mid
        else:
            hi = mid-1
    return lo


def cube_representations(f, factors):
    for d in divisors(factors, root_floor(4*f, 3)):
        # d=m-a, s=m+a; choose s>=0 to avoid the involution (m,a)->(-a,-m).
        rem = 4*(f//d)-d*d
        if rem < 0 or rem % 3:
            continue
        square = rem//3
        s = isqrt(square)
        if s*s == square and (d+s) % 2 == 0:
            yield (s+d)//2, (s-d)//2


def quartic_representations(f, factors):
    for u in divisors(factors, isqrt(f)):
        v = f//u
        if (v-u) % 2:
            continue
        ms, aa = (v+u)//2, (v-u)//2
        m, a = isqrt(ms), isqrt(aa)
        if m*m == ms and a*a == aa:
            yield m, a


def gcd_certificate(n, k, factors):
    f = factorial(n)
    if k == 4:
        t = prod(p**e for p, e in factors.items() if p % 4 == 1)
        numerator, denominator, power = f, 4*t*t, 4
    else:
        m = prod(p**e for p, e in factors.items() if p % k != 1)
        numerator = m**k
        denominator = 2**(k-1)*k**k*f
        power = k*(k-1)
    # ceil((numerator/denominator)^(1/power)), by exact integer arithmetic.
    lower = root_floor((numerator-1)//denominator, power) + 1
    assert (lower-1)**power * denominator < numerator <= lower**power * denominator
    return lower


def records():
    primes = primes_to(1000)
    hits = []
    for n in range(2, 31):
        f = factorial(n)
        factors = valuations(n, primes)
        for k, search in [(3,cube_representations),(4,quartic_representations)]:
            solutions = sorted(search(f, factors))
            for m, a in solutions:
                assert f+a**k == m**k
                assert gcd(m, a) >= gcd_certificate(n, k, factors)
                hits.append((n,k,m,a,gcd(m,a)))
            if n <= 8:
                # Independent exhaustive direct enumeration of nonnegative m;
                # at fixed n a cube difference >= m^2 when 0 <= a < m.
                direct = []
                for m in range(1, isqrt(f)+2):
                    for a in range(-m if k==3 else 0, m):
                        if m**k-a**k==f:
                            direct.append((m,a))
                assert solutions == direct
    assert (10,4,48,36,12) in hits
    certs = []
    for n in [6,10,20,25,30,50,100,300,1000]:
        factors = valuations(n, primes)
        for k in (3,4,5,7):
            certs.append((n,k,gcd_certificate(n,k,factors)))
    return hits, certs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the two CSV files')
    args = parser.parse_args()
    hits, certs = records()
    for name, header, rows in [
            ('equal_power_hits.csv',['n','k','m','a','gcd'],hits),
            ('gcd_lower_bounds.csv',['n','k','gcd_lower_bound'],certs)]:
        path = Path(__file__).with_name(name)
        if args.write:
            with path.open('w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(header)
                writer.writerows(rows)
        else:
            with path.open(newline='') as f:
                reader = csv.reader(f)
                assert next(reader) == header
                assert [tuple(map(int,row)) for row in reader] == rows
    print(f'Verified {len(hits)} canonical hits through 30 and {len(certs)} gcd lower bounds.')


if __name__ == '__main__':
    main()
