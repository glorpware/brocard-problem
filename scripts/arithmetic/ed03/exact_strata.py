"""Rank distinct exact valuations by products of complete prime-power blocks."""
from collections import defaultdict
from csv import DictWriter
from math import isqrt, log
from pathlib import Path


def run(limit, destination):
    spf = list(range(limit+1))
    for p in range(2,isqrt(limit)+1):
        if spf[p]==p:
            for j in range(p*p,limit+1,p):
                if spf[j]==j:
                    spf[j]=p
    exp=[0]*(limit+1)
    cells=defaultdict(lambda:1)
    errors=[]
    with destination.open('w',newline='') as out:
        fields=['n','top_exponent','v2','second_exponent','v3','third_exponent','top_log_mass_over_n']
        w=DictWriter(out,fieldnames=fields)
        w.writeheader()
        for n in range(2,limit+1):
            m=n
            while m>1:
                p=spf[m]
                old=exp[p]
                if old:
                    cells[old]//=p**old
                    if cells[old]==1:
                        del cells[old]
                while m%p==0:
                    m//=p
                    exp[p]+=1
                cells[exp[p]]*=p**exp[p]
            order=sorted(cells,key=cells.get,reverse=True)[:3]
            if n>=4 and order!=[exp[2],exp[3],1]:
                errors.append(n)
            if n<=100 or n%100==0:
                # Independent Legendre valuations and complete stratum products.
                independent=defaultdict(lambda:1)
                for p in range(2,n+1):
                    if spf[p]!=p:
                        continue
                    q,e=n,0
                    while q:
                        q//=p
                        e+=q
                    independent[e]*=p**e
                assert independent==cells
            w.writerow(dict(n=n,top_exponent=order[0],v2=exp[2],
                       second_exponent=order[1] if len(order)>1 else '',v3=exp[3],
                       third_exponent=order[2] if len(order)>2 else '',
                       top_log_mass_over_n=f'{log(cells[order[0]])/n:.9f}'))
    print('Ranks differ from [v2,v3,1] at',len(errors),'indices >=4; last:',errors[-12:])


if __name__=='__main__':
    run(10000,Path(__file__).resolve().parent/'exact_strata.csv')
