"""Check all square exclusions and all recursively certified primes using standard Python."""
import csv
import json
from collections import defaultdict
from math import gcd, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = 10**15
COUNT = 10000


def verify_primes():
    data = json.loads((ROOT/'primes.json').read_text())
    certified = set()
    for p in sorted(map(int, data)):
        g, factors = data[str(p)]
        if p == 2:
            assert [g, factors] == [1, []]
            certified.add(2)
            continue
        assert p > 2 and 1 < g < p
        assert len({q for q, _ in factors}) == len(factors)
        assert all(q in certified and isinstance(e, int) and e >= 1 for q, e in factors)
        assert prod(q**e for q, e in factors) == p-1
        assert pow(g, p-1, p) == 1
        assert all(gcd(pow(g, (p-1)//q, p)-1, p) == 1 for q, _ in factors)
        certified.add(p)
    return certified


def verify():
    certified = verify_primes()
    witnesses = defaultdict(dict)
    indices = set()
    with (ROOT/'frontier.csv').open(newline='') as fp:
        for row in csv.DictReader(fp):
            n = BASE + int(row['n_offset'])
            p = BASE + int(row['p_offset'])
            residue = int(row['residue'])
            assert n not in indices and BASE < n <= BASE + COUNT
            assert p in certified and p > n and 0 < residue < p
            witnesses[p][p-1-n] = residue
            indices.add(n)
    assert indices == set(range(BASE+1, BASE+COUNT+1))
    for p, targets in witnesses.items():
        # k=p-1-n. Wilson gives n!*k! = (-1)^(k+1) modulo p.
        complement = 1
        for k in range(max(targets)+1):
            if k:
                complement = complement * k % p
            if k not in targets:
                continue
            a = targets[k]
            sign = 1 if k % 2 else p-1
            assert (a-1)*complement % p == sign
            assert pow(a, (p-1)//2, p) == p-1
    print(f'{len(indices)} consecutive exclusions, {len(witnesses)} witness primes, '
          f'{len(certified)} primality certificates verified.')
    return len(indices), len(witnesses)


if __name__ == '__main__':
    verify()
