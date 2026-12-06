"""Independent Euler-criterion / transposed-column checks on the terminal ranks."""
import csv
from math import isqrt
from pathlib import Path
from random import Random


def main():
    with Path(__file__).with_name('terminal_rank.csv').open(newline='') as f:
        records={int(r['n']):[int(r[k]) for k in ('columns','rows','rank')] for r in csv.DictReader(f)}
    checks=set(range(12,301))|set(Random(412).sample(range(301,16001),40))
    checks.update(n for n in records if n>16000)
    checks.add(16000)
    primes=[p for p in range(2,max(checks)+1) if all(p%i for i in range(2,isqrt(p)+1))]
    for n in sorted(checks):
        columns=[q for q in primes if n<3*q and 2*q<=n]
        rows=[p for p in primes if n<2*p and p<=n and p%4==1]
        pivots={}
        for q in columns:
            bits=sum(1<<j for j,p in enumerate(rows) if pow(q,(p-1)//2,p)==p-1)
            while bits:
                key=bits&-bits
                if key not in pivots:
                    pivots[key]=bits
                    break
                bits ^= pivots[key]
        assert [len(columns),len(rows),len(pivots)]==records[n],n
    print('Compared Euler-criterion column ranks at',len(checks),'indices, including every additional snapshot.')


if __name__=='__main__':main()
