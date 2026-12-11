#!/usr/bin/env python3
"""Exact positive-only Brown sieve; two modes use distinct arithmetic and elimination.
No external dependencies. Scan n=4..N and odd primes n<q<=Q.
"""
import argparse
import hashlib
import json
from math import factorial, isqrt


def primes_to(q):
    a = bytearray(b'\x01') * (q+1)
    a[:2] = b'\x00\x00'
    for i in range(2, isqrt(q)+1):
        if a[i]:
            a[i*i:q+1:i] = b'\x00' * ((q-i*i)//i+1)
    return [i for i in range(2,q+1) if a[i]]


def kernel_a(n, primes):
    out = []
    for p in primes:
        if p > n:
            break
        t, e = n, 0
        while t:
            t //= p
            e ^= t & 1
        if e:
            out.append(p)
    return out


def kernel_b(n, primes):
    f = factorial(n)
    out = []
    for p in primes:
        if p > n:
            break
        e = 0
        while f % p == 0:
            f //= p
            e ^= 1
        if e:
            out.append(p)
    assert f == 1
    return out


def chi(a, p):
    x = pow(a % p, (p-1)//2, p)
    return -1 if x == p-1 else x


def jacobi(a, p):
    a %= p
    s = 1
    while a:
        while not a & 1:
            a //= 2
            if p % 8 in (3, 5):
                s = -s
        a, p = p, a
        if a % 4 == p % 4 == 3:
            s = -s
        a %= p
    return s if p == 1 else 0


def sqrt_mod(a, p):
    # Tonelli-Shanks; caller checks a nonzero quadratic residue.
    if p % 4 == 3:
        return pow(a, (p+1)//4, p)
    s, t = 0, p-1
    while t % 2 == 0:
        s, t = s+1, t//2
    z = 2
    while chi(z, p) != -1:
        z += 1
    c, x, b, m = pow(z, t, p), pow(a, (t+1)//2, p), pow(a, t, p), s
    while b != 1:
        i, v = 0, b
        while v != 1:
            v = v*v % p
            i += 1
        assert i < m
        h = pow(c, 1 << (m-i-1), p)
        x, b, c, m = x*h % p, b*h*h % p, h*h % p, i
    return x


def symbol_a(f, q):
    # Called only if f+1 is a nonzero square and -f is a square.
    t = sqrt_mod((f+1) % q, q)
    assert t*t % q == (f+1) % q
    z = chi(2*(t+1), q)
    assert z in (-1, 1) and z == chi(2*(1-t), q)
    return z


def symbol_b(f, q):
    # No square root: power in F_q[Y]/(Y^2-(f+1)).
    c = (f+1) % q
    def mul(x, y):
        a, b = x
        d, e = y
        return ((a*d+b*e*c) % q, (a*e+b*d) % q)
    a, b = (1, 0), (2, 2)
    e = (q-1)//2
    while e:
        if e & 1:
            a = mul(a, b)
        b = mul(b, b)
        e //= 2
    assert a[1] == 0 and a[0] in (1, q-1)
    return 1 if a[0] == 1 else -1


def insert(row, rhs, mask, basis, high):
    # Two pivot orders. mask records the actual source-prime subset.
    while row:
        k = row.bit_length()-1 if high else (row & -row).bit_length()-1
        if k not in basis:
            basis[k] = (row, rhs, mask)
            return 0
        r, b, m = basis[k]
        row ^= r
        rhs ^= b
        mask ^= m
    return mask if rhs else 0


def scan(N, Q, mode):
    ps = primes_to(Q)
    rows = []
    F = 6
    for n in range(4, N+1):
        F *= n
        ds = (kernel_a if mode == 'a' else kernel_b)(n, ps)
        test = chi if mode == 'a' else jacobi
        label = symbol_a if mode == 'a' else symbol_b
        basis, hist = {}, []
        first_negative = first_conflict = 0
        certificate = []
        for q in ps:
            if q <= n:
                continue
            if mode == 'a':
                f = F % q
            else:
                # Wilson: n! = -1 / ((n+1)...(q-1)) mod q.
                g = 1
                for k in range(n+1, q):
                    g = g*k % q
                f = -pow(g, -1, q) % q
            value = test(f+1, q)
            if value == -1 and not first_negative:
                first_negative = q
            if not first_conflict and value == 1 and test(-f, q) == 1:
                v = sum((test(p, q) == -1) << j for j,p in enumerate(ds))
                b = int(label(f, q) == -1)
                idx = len(hist)
                hist.append((q, v, b))
                mask = insert(v, b, 1 << idx, basis, mode == 'a')
                if mask:
                    first_conflict = q
                    selected = [z for j,z in enumerate(hist) if mask >> j & 1]
                    v0, b0 = 0, 0
                    for p, r, a in selected:
                        v0 ^= r
                        b0 ^= a
                    assert v0 == 0 and b0 == 1 and len(selected) <= len(ds)+1
                    certificate = [z[0] for z in selected]
            if first_negative and first_conflict:
                break
        m = isqrt(F+1)
        square = m*m == F+1
        if square:
            assert first_negative == first_conflict == 0
        rows.append(dict(n=n, omega=len(ds), negative=first_negative, conflict=first_conflict,
                         square=square, rank=len(basis), eligible=len(hist), certificate=certificate))
    # The first inconsistent prefix and rank are pivot-independent. Certificates need not coincide.
    semantic = [{k:v for k,v in x.items() if k != 'certificate'} for x in rows]
    sha = hashlib.sha256(json.dumps(semantic, sort_keys=True, separators=(',',':')).encode()).hexdigest()
    return dict(N=N,Q=Q,mode=mode,semantic_sha256=sha,rows=rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--N', type=int, default=1000)
    ap.add_argument('--Q', type=int, default=10000)
    ap.add_argument('--mode', choices=['a','b'], default='a')
    args = ap.parse_args()
    if not 4 <= args.N < args.Q:
        ap.error('require 4 <= N < Q')
    print(json.dumps(scan(args.N,args.Q,args.mode), sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
