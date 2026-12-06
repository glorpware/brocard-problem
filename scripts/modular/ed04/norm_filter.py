"""Prime counts for the necessary norm condition on the companion p+2."""
import csv
from pathlib import Path
from math import isqrt
from wilson_tail import primes_up_to, candidates

def obstructed_values(limit):
    # Mark v_q(a) odd by toggling all multiples of successive powers of q
    # on a separate local bitmap, then union by exact valuation marking.
    bad = bytearray(limit + 1)
    for q in primes_up_to(limit):
        if q % 8 not in (3, 5):
            continue
        power = q
        while power <= limit:
            # v_q(a) equals the odd exponent of 'power' iff q does not
            # divide the cofactor. Mark each such a exactly at this q.
            for cofactor in range(1, limit // power + 1):
                if cofactor % q:
                    bad[power * cofactor] = 1
            power *= q*q
    return bad

def verify_small(values, limit):
    # Direct norm characterization by factoring small odd integers independently.
    for x in range(1, limit + 1, 2):
        d, t, good = 3, x, True
        while d*d <= t:
            odd = False
            while t%d==0:
                t //= d
                odd = not odd
            if odd and d%8 in (3, 5):
                good = False
            d += 2
        if t%8 in (3, 5):
            good = False
        assert bool(values[x]) == (not good)

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    limit = 1000000
    bad = obstructed_values(limit + 2)
    verify_small(bad, 10000)
    primes = primes_up_to(limit)
    summary = []
    for stop in [1000, 10000, 100000, 1000000]:
        allowed = [p for p in primes if p <= stop and p%8 in (5,7)]
        summary.append([stop, len(allowed), sum(not bad[p+2] for p in allowed)])
    with (root/"norm_filter.csv").open("w") as f:
        writer = csv.writer(f)
        writer.writerow(("prime_bound", "p_class_5_or_7", "p_plus_2_is_norm"))
        writer.writerows(summary)
    rows = [row for row in candidates(1001, 20000) if not bad[row[1]+2]]
    print(summary, "Wilson and norm pairs", len(rows), "nonempty indices", len({n for n,*_ in rows}))
