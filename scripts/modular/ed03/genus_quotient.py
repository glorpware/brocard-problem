"""Enumerate discriminant decompositions of the second kind in small factorial fields."""
import argparse
import csv
from itertools import combinations
from math import prod

from fourth_rows import prime_sieve
from class_capacity import valuation


def symbol(a,p):
    return pow(a,(p-1)//2,p) == 1


def scan(through,out):
    _, primes = prime_sieve(through)
    with open(out,'w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(('n','D','ramified_primes','split_primes','class_group_4_rank',
                    'quotient_rank_after_split_primes','largest_least_witness'))
        for n in range(4,through+1):
            ram=[p for p in primes if p<=n and valuation(n,p)%2]
            D=prod(ram)
            if D%4!=3 or valuation(n,2)<4:
                continue
            split=[p for p in primes if 2<p<=n and p not in ram and symbol(-D,p)]
            before=after=0
            largest=0
            for k in range(len(ram)+1):
                for sel in combinations(ram,k):
                    d=prod(sel)
                    if d%4!=1:
                        continue
                    if not all(symbol(-(D//d),p) if p in sel else symbol(d,p) for p in ram):
                        continue
                    before+=1
                    least=next((p for p in split if not symbol(d,p)),None)
                    if least is None:
                        after+=1
                    else:
                        largest=max(largest,least)
            assert before.bit_count()==after.bit_count()==1
            w.writerow((n,D,len(ram),len(split),before.bit_length()-1,after.bit_length()-1,
                        largest or ''))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,default=100)
    parser.add_argument('--output',default='genus_quotient.csv')
    args=parser.parse_args()
    scan(args.through,args.output)
