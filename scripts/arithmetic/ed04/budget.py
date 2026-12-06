"""Integer upper bounds on the number of square cofactors, without Pell expansions."""
from collections import Counter
from csv import DictWriter
from math import gcd, isqrt, lcm, prod
from pathlib import Path


def factor_table(stop):
    small=list(range(stop+1))
    for p in range(2,isqrt(stop)+1):
        if small[p]==p:
            for j in range(p*p,stop+1,p):
                if small[j]==j:small[j]=p
    return small


def totient(m):
    return sum(gcd(j,m)==1 for j in range(1,m+1))


def run(limit,filename):
    small=factor_table(limit)
    exp=Counter()
    F=D=E=1
    counts=Counter()
    with filename.open('w',newline='') as f:
        table=DictWriter(f,fieldnames=['n','index_upper_bound','totient_budget','cofactor_count_upper_bound'])
        table.writeheader()
        for n in range(2,limit+1):
            F*=n
            m=n
            while m>1:
                p=small[m]
                old=exp[p]
                if old%2: D//=p
                if old%2==0 or p==3:E//=p**old
                while m%p==0:
                    m//=p
                    exp[p]+=1
                if exp[p]%2:D*=p
                if exp[p]%2==0 or p==3:E*=p**exp[p]
            if n<4:continue
            k=1
            while D**(k+1)<=F:k+=1
            H=lcm(*range(1,k+1))
            cap=min(F//D,E*H*H)
            budget=0
            while D**(budget+1)<=cap:budget+=1
            spent=0
            slots=1
            for cost in sorted(totient(j) for j in range(2,k+1)):
                spent+=cost
                if spent>budget:break
                slots+=1
            table.writerow(dict(n=n,index_upper_bound=k,totient_budget=budget,cofactor_count_upper_bound=slots))
            counts[slots]+=1
            if n<=100 or n%250==0:
                vals={p:sum(n//p**j for j in range(1,n.bit_length()+1)) for p in exp}
                assert D==prod(p for p,e in vals.items() if e%2)
                assert E==prod(p**e for p,e in vals.items() if p==3 or e%2==0)
                assert D**budget<=cap<D**(budget+1)
    print('Count upper bounds:',sorted(counts.items()))


if __name__=='__main__':
    run(5000,Path(__file__).with_name('budget.csv'))
