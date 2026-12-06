"""Extract all nondegenerate even-power targets in the negative square classes."""
import argparse,csv
from pathlib import Path
from math import factorial
HERE=Path(__file__).resolve().parent

def root(t,d):
    lo=1;hi=1<<((t.bit_length()+d-1)//d)
    while lo<hi:
        r=(lo+hi+1)//2
        if r**d<=t:lo=r
        else:hi=r-1
    return lo

def main(write=False):
    result=[['d','t','shift','n','abs_m','k']]
    with (HERE/'representations.csv').open(newline='') as fp:
        for row in csv.DictReader(fp):
            d,n,x,t=map(int,(row[k] for k in ('d','n','x','t')))
            if d>0:continue
            for e in range(1,x.bit_length()):
                m=root(x,e)
                if m**e==x:
                    p=d*t*t; k=2*e
                    assert m>=2 and m**k==factorial(n)+p
                    result.append(list(map(str,(d,t,p,n,m,k))))
    file=HERE/'negative_even.csv'
    if write:
        with file.open('w',newline='') as fp: csv.writer(fp).writerows(result)
    with file.open(newline='') as fp:assert list(csv.reader(fp))==result
    print(len(result)-1,'absolute-base even-power solutions;',sum(int(r[-1])>2 for r in result[1:]),'above degree two.')
if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--write',action='store_true')
    main(args.parse_args().write)
