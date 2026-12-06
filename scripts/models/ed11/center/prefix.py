"""How many consecutive prime blocks can share one factor of a tightly balanced split?"""
from bisect import bisect_left, bisect_right
from io import StringIO
from pathlib import Path
import csv
from math import factorial, isqrt, sqrt
import sys

from bands import interval_pairs, prime_blocks, products


def every_pattern(blocks, ps, low, high):
    half = len(blocks)//2
    left, right = products(blocks[:half]), products(blocks[half:])
    hits = []
    for a in left:
        start = bisect_left(right, (low+a-1)//a)
        stop = bisect_right(right, high//a)
        hits.extend(a*b for b in right[start:stop])
    masks = [0]*len(hits)
    for j, prime in enumerate(ps):
        for i, u in enumerate(hits):
            if u % prime == 0:
                masks[i] |= 1 << j
        seen = len(set(masks))
        if seen < 1 << (j+1):
            return ps[j-1] if j else 0, prime, seen, 1 << (j+1)
    raise AssertionError("expected a missing pattern")


def calculate():
    dest = StringIO(newline='')
    writer = csv.writer(dest, lineterminator='\n')
    writer.writerow(['n','M','largest_forced_prime','first_infeasible_prime','max_prefix_count_with_side_label','first_obstruction_from_size_alone','last_prime_over_sqrt_n','every_pattern_through_prime','first_missing_pattern_prime','distinct_patterns_at_failure','total_patterns_at_failure'])
    for n in (50,75,100,125,150):
        H = factorial(n)//4
        blocks=prime_blocks(n)
        ps=[p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
        M=n*n
        low=isqrt((H*M-1)//(M+1))+1
        high=isqrt(H*(M+1)//M)
        if not interval_pairs(products(blocks[::2]),products(blocks[1::2]),low,high):
            writer.writerow([n,M,'','','','','',*every_pattern(blocks,ps,low,high)])
            continue
        forced,previous,count_at_last=1,0,0
        first_size=0
        for q,block in zip(ps,blocks):
            forced*=block
            if forced>high:
                first_size=q
                break
        forced=1
        for i,(q,block) in enumerate(zip(ps,blocks)):
            forced*=block
            remainder=blocks[i+1:]
            left,right=products(remainder[::2]),products(remainder[1::2])
            total=interval_pairs(left,right,(low+forced-1)//forced,high//forced)
            if total==0:
                universal=every_pattern(blocks,ps,low,high)
                assert universal[0] <= previous
                writer.writerow([n,M,previous,q,count_at_last,first_size,f'{previous/sqrt(n):.6f}',*universal])
                break
            previous=q
            count_at_last=total
    return dest.getvalue()


if __name__=='__main__':
    data=calculate()
    target=Path(__file__).with_name('prefix.csv')
    if '--write' in sys.argv:
        target.write_text(data)
    else:
        assert target.read_text()==data
        print('Sharp finite prime-prefix counts checked in the specified rational bands.')
