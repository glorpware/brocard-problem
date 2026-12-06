"""First negative quadratic character of n!+1 among primes n<q<=n+H."""
import argparse
import csv
import json
from math import factorial, isqrt
from pathlib import Path


def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes(1 + (bound - p * p) // p)
    return (p for p, present in enumerate(sieve) if present)


def first_witnesses(limit, horizon):
    first = [0] * (limit + 1)
    for q in primes(limit + horizon):
        # For j=q-n, f=(j-1)! mod q and the symbol tested is (f*(f+(-1)^j) | q).
        f = 1
        for j in range(1, min(horizon, q - 4) + 1):
            n = q - j
            if j > 1 and n <= limit and first[n] == 0:
                z = f * (f + (1 if j % 2 == 0 else -1)) % q
                if pow(z, (q - 1) // 2, q) == q - 1:
                    first[n] = j
            f = f * j % q
    return first


def run(limit, horizon, directory):
    hits = first_witnesses(limit, horizon)
    for n in range(4, min(100, limit) + 1):
        value = factorial(n) + 1
        # Independent baseline enumerates actual square residues, including zero.
        expected = next((q - n for q in primes(n + horizon) if q > n
                         and value % q not in {u*u % q for u in range(q)}), 0)
        assert expected == hits[n]
    # Every reported q is independently checked on a deterministic sample
    # via direct modular multiplication, avoiding materialization of n!.
    for n in range(113, limit + 1, 997):
        if hits[n]:
            q = n + hits[n]
            f = 1
            for j in range(2, n + 1):
                f = (f * j) % q
            assert pow(f + 1, (q - 1) // 2, q) == q - 1
    windows = sorted({h for h in (4, 8, 16, 32, 64, 128, 256, horizon) if h <= horizon})
    counts = {h: sum(0 < v <= h for v in hits[4:]) for h in windows}
    survivors = [n for n in range(4, limit + 1) if hits[n] == 0]
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / 'first_witness.csv').open('w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['n', 'prime_witness', 'offset'])
        for n in range(4, limit + 1):
            offset = hits[n]
            out.writerow([n, n + offset if offset else '', offset if offset else ''])
    summary = {'n_range': [4, limit], 'horizon': horizon, 'excluded_by_window': counts,
               'survivor_count': len(survivors), 'first_25_survivors': survivors[:25]}
    (directory / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(summary)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--limit', type=int, default=100000)
    cli.add_argument('--horizon', type=int, default=256)
    cli.add_argument('--output', type=Path, default=Path('.'))
    opts = cli.parse_args()
    if opts.limit < 4 or opts.horizon < 1:
        cli.error('limit must be at least 4 and horizon positive')
    run(opts.limit, opts.horizon, opts.output)
