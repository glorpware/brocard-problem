"""Reciprocity rank checks and two-way CRT on first-level character cores.

All decisions are exact. A uses projected equations and a two-modulus CRT;
B uses full equations, actual complement diagonals and primewise CRT.
The terminal-prefix distance is computed by Walsh transform and column XOR.
"""
from __future__ import annotations

import argparse
import csv
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from random import Random


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def primes(n):
    sieve = bytearray(b'\1') * (n + 1)
    sieve[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = b'\0' * ((n-p*p)//p+1)
    return [p for p in range(2, n+1) if sieve[p]]


def jacobi(a, p):
    a %= p
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if p % 8 in (3, 5):
                s = -s
        a, p = p, a
        if a % 4 == p % 4 == 3:
            s = -s
        a %= p
    return s if p == 1 else 0


def exp(n, p):
    a = 0
    while n:
        n //= p
        a += n
    return a


def add_factor(n, counts):
    p = 2
    while p*p <= n:
        while n % p == 0:
            counts[p] = counts.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        counts[n] = counts.get(n, 0) + 1


def eliminate(rows, active, high=True):
    piv = {}
    for r, b in rows:
        while r:
            j = r.bit_length()-1 if high else (r & -r).bit_length()-1
            if j not in piv:
                piv[j] = r, b
                break
            t, c = piv[j]
            r ^= t
            b ^= c
        else:
            if b:
                return None, []
    out = [0]
    for j in bits(active & ~sum(1 << j for j in piv)):
        out += [x | 1 << j for x in out]
    for j, (r, b) in sorted(piv.items(), reverse=not high):
        out = [x | ((b ^ ((x & r).bit_count() & 1)) << j) for x in out]
    return len(piv), sorted(out)


def rank(rows):
    piv = {}
    for r in rows:
        while r:
            j = r.bit_length()-1
            if j not in piv:
                piv[j] = r
                break
            r ^= piv[j]
    return len(piv)


def products(bs):
    out = [1]
    for b in bs:
        out += [x*b for x in out]
    return out


def crt(r, a, t, b):
    if b == 1:
        return r % a
    return (r + a*((t-r)*pow(a, -1, b) % b)) % (a*b)


def residues_a(A, B, V, s, mod):
    a = gcd(A, mod)
    b = mod//a
    return (crt(-s*B*V, a, s*pow(A, -1, b), b),
            crt(-s*pow(B, -1, a), a, s*A*V, b))


def residues_b(A, B, V, s, prefix):
    u, m = 0, 1
    for w in reversed(prefix):
        # For a fixed block in A: B*(V/U) == -s; multiply by U.
        # For one in B: A*U == s.
        t = -s*B*V if A % w == 0 else s*pow(A, -1, w)
        u += m*((t-u)*pow(m, -1, w) % w)
        m *= w
    return u, V*pow(u, -1, m) % m


def candidates(V, rs):
    out = set()
    for i, r in enumerate(rs):
        if 0 < r and r*r <= V and V % r == 0 and gcd(r, V//r) == 1:
            out.add(r if i == 0 else V//r)
    return out


def direct(A, B, V, s, mod, free):
    return {u for u in products(free) if (A*u-B*(V//u)-s) % mod == 0}


def synthetic(count=1000):
    rng = Random(20261210)
    done = larger = two = 0
    for _ in range(count):
        bs = [p**rng.randrange(1, 5) for p in (2, 3, 5, 7, 11, 13, 17)]
        part = [rng.randrange(3) for _ in bs]
        a, b, free = ([w for w, x in zip(bs, part) if x == i] for i in range(3))
        A, B, V = prod(a), prod(b), prod(free)
        prefix = []
        m = 1
        for w in a+b:
            if m*m > V:
                break
            prefix.append(w)
            m *= w
        if m*m <= V:
            continue
        for s in (1, -1):
            rs = residues_a(A, B, V, s, m)
            assert rs == residues_b(A, B, V, s, prefix)
            got = candidates(V, rs)
            assert got == direct(A, B, V, s, m, free)
            done += 1
            larger += int(V >= m)
            two += int(len(got) == 2)
    return done, larger, two


def terminal_distance(n, ps, masks_a, masks_b):
    # Deliberately use a finite exploratory primorial <= n**2, NOT the
    # unspecified smaller asymptotic cutoff of the Gallagher argument.
    k, d = 0, 1
    for p in ps:
        if 2*p > n or d*p > n*n:
            break
        k += 1
        d *= p
    if not k:
        return 0, -1, 0
    term = [i for i, p in enumerate(ps) if 2*p > n]
    h = [0] * (1 << k)
    for i in term:
        h[masks_a[i] & ((1 << k)-1)] += 1
    for j in range(k):
        step = 1 << j
        for i in range(0, len(h), 2*step):
            for t in range(i, i+step):
                x, y = h[t], h[t+step]
                h[t], h[t+step] = x+y, x-y
    wa = [(len(term)-v)//2 for v in h]
    code = [0]
    for j in range(k):
        col = sum(1 << i for i in term if masks_b[i] >> j & 1)
        code += [x ^ col for x in code]
    assert wa == [x.bit_count() for x in code]
    return k, min(wa[1:]), len(term)


def run(nmax, brute_through, output):
    all_ps = primes(nmax)[1:]
    assert all_ps == [p for p in range(3, nmax+1, 2)
                      if all(p % q for q in range(2, isqrt(p)+1))]
    ma, mb = [], []
    c_mask = sum(1 << j for j, p in enumerate(all_ps) if p % 4 == 3)
    l_mask = sum(1 << j for j, p in enumerate(all_ps) if p % 8 in (3, 5))
    for i, p in enumerate(all_ps):
        ma.append(sum(1 << j for j, q in enumerate(all_ps)
                      if i != j and pow(q, (p-1)//2, p) == p-1))
        mb.append(sum(1 << j for j, q in enumerate(all_ps) if i != j and jacobi(q, p) == -1))
        assert ma[-1] == mb[-1]
        assert (pow(2, (p-1)//2, p) == p-1) == bool(l_mask >> i & 1)
        for j in range(i):
            assert ((ma[i] >> j ^ ma[j] >> i) & 1) == ((c_mask >> i & c_mask >> j) & 1)
    h, counts, length = 1, {}, 0
    all_cores = raw_hits = unitary_hits = brute_words = 0
    successes = []
    with output.open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['n','odd_columns','three_columns','principal_rank','nullity','free',
                         'prefix_last','full_dominance','even_envelope_dominance','prefix_smaller_than_free',
                         'cores','small_residues','unitary_candidates','solutions','terminal_k','terminal_min_distance','terminal_rows'])
        for n in range(2, nmax+1):
            h *= n
            add_factor(n, counts)
            if n < 4:
                continue
            while length < len(all_ps) and all_ps[length] <= n:
                length += 1
            ps = all_ps[:length]
            e = exp(n, 2)-2
            es = [exp(n, p) for p in ps]
            assert e == counts[2]-2 and es == [counts[p] for p in ps]
            bs = [p**a for p, a in zip(ps, es)]
            H = h//4
            assert H == (1 << e)*prod(bs)
            active = (1 << length)-1
            odd = sum(1 << j for j, a in enumerate(es) if a & 1)
            C, L = c_mask & odd, l_mask & odd
            eq, force, full, principal = [], [], [], []
            free = 0
            for i, p in enumerate(ps):
                off = ma[i] & odd
                c = (c_mask >> i) & 1
                diag = (off.bit_count() ^ ((e & 1)*(l_mask >> i & 1)) ^ c) & 1
                # Independent diagonal from the actual p-free complement.
                diag_b = int(jacobi(-(H//bs[i]), p) == -1)
                r = (mb[i] & odd) | (diag_b << i)
                assert r == off | (diag << i)
                full.append((r, c))
                if odd >> i & 1:
                    eq.append((r, c))
                    principal.append(r)
                elif diag:
                    force.append((i, off, c))
                else:
                    free |= 1 << i
                    eq.append((off, c))
            if e >= 2:
                eq.append((C, 1))
                full.append((C, 1))
            if e >= 3:
                eq.append((L, 0))
                full.append((L, 0))
            pr = rank(principal)
            r3 = C.bit_count()
            assert pr >= r3//2
            cores = []
            for neg in (0, 1):
                _, words = eliminate([(r, neg*c) for r, c in eq], odd)
                a = sorted(x | sum(1 << j for j, r, c in force
                                   if ((x & r).bit_count() ^ neg*c) & 1) for x in words)
                _, b = eliminate([(r, neg*c) for r, c in full], active ^ free, False)
                assert a == b
                cores.append(a)
            assert cores[0][0] == 0
            q = len(cores[0]).bit_length()-1
            assert len(cores[0]) == 1 << q and q <= odd.bit_count()-r3//2
            if e >= 2:
                proj = [x & C for x in cores[0]]
                assert all(x.bit_count() % 2 == 0 for x in proj)
                assert all((x & y).bit_count() % 2 == 0 for x in proj for y in proj)
                assert rank(proj) <= r3//2
            free_bs = [bs[j] for j in bits(free)]
            V = prod(free_bs)
            M = H//V
            even = prod(b for a, b in zip(es, bs) if a % 2 == 0)
            fixed = [(2, 1 << e)] + [(ps[j], bs[j]) for j in bits(active ^ free)]
            prefix, mod, last = [], 1, 0
            for p, w in fixed:
                if mod*mod > V:
                    break
                prefix.append(w)
                mod *= w
                last = p
            assert M == prod(w for _, w in fixed)
            assert (mod*mod > V) == (M*M > V)
            hits = raw = sol = 0
            for neg, xs in enumerate(cores):
                s = 1-2*neg
                for x in xs:
                    A = prod(bs[j] for j in bits(x))
                    B = M//A
                    assert A*B*V == H and gcd(A, B) == gcd(A*B, V) == 1
                    if mod*mod > V:
                        ra = residues_a(A, B, V, s, mod)
                        rb = residues_b(A, B, V, s, prefix)
                        assert ra == rb
                        got = candidates(V, ra)
                        raw += sum(0 < z and z*z <= V for z in ra)
                    else:
                        got = direct(A, B, V, s, mod, free_bs)
                    if n <= brute_through:
                        assert got == direct(A, B, V, s, mod, free_bs)
                        brute_words += 1 << len(free_bs)
                    hits += len(got)
                    for u in got:
                        D, E = A*u, B*(V//u)
                        if D-E == s:
                            assert D > 1
                            successes.append((n, D+E))
                            sol += 1
            k, dist, rows = terminal_distance(n, ps, ma, mb)
            num = sum(map(len, cores))
            writer.writerow([n,odd.bit_count(),r3,pr,q,free.bit_count(),last,int(M*M>V),
                             int(even**3 < H*H),int(mod < V),num,raw,hits,sol,k,dist,rows])
            all_cores += num
            raw_hits += raw
            unitary_hits += hits
            if n % 500 == 0:
                print('through', n, 'cores', all_cores, 'unitary', unitary_hits, flush=True)
    print('solutions', successes, 'cores', all_cores, 'small residues', raw_hits,
          'unitary', unitary_hits, 'brute free assignments', brute_words)
    print('synthetic checked / V>=mod / two candidates', synthetic())
    print('SHA256', sha256(output.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=3000)
    parser.add_argument('--brute-through', type=int, default=50)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not 4 <= args.through or not 3 <= args.brute_through <= args.through:
        parser.error('require 4<=through and 3<=brute-through<=through')
    run(args.through, args.brute_through, args.output)
