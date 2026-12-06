"""Build a dyadic inert-prime cover for all nontrivial signed squarefree radicands |d|≤600."""
import argparse
import csv
from math import isqrt
from pathlib import Path


def primes_to(n):
    sieve = bytearray([1]) * (n+1)
    sieve[:2] = bytes(2)
    for i in range(2, isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i] = bytes((n-i*i)//i+1)
    return [i for i, flag in enumerate(sieve) if flag]


def prime_test(n, primes):
    for p in primes:
        if p*p > n:
            return True
        if n % p == 0:
            return False
    return True


def main(path):
    target = 16_000_000_000
    primes = primes_to(isqrt(target) + 1)
    candidates = {sign*c for c in range(1,601)
                  if all(c % (p*p) for p in primes if p*p <= c)
                  for sign in (-1,1)} - {1}
    a = 1001
    with open(path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['n_min','n_max','prime','newly_covered_fields'])
        while a <= target:
            b = min(3*a//2,target)
            p = a if a%2 else a-1
            left = set(candidates)
            while left and 2*p > b:
                if prime_test(p,primes):
                    hit = {d for d in left if pow(d,(p-1)//2,p) == p-1}
                    if hit:
                        writer.writerow([a,b,p,len(hit)])
                        left -= hit
                p -= 2
            assert not left, (a,b,left)
            a = b + 1
    print(len(candidates), 'nontrivial signed squarefree radicands per window')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('output',type=Path)
    main(ap.parse_args().output)
