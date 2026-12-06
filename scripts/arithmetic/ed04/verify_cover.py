"""Independent verifier: Proth bases certify primality, powers are compared separately."""
import csv
from collections import Counter
from itertools import groupby
from math import factorial, gcd, isqrt
from pathlib import Path
import sys

def check(path):
    degrees=(3,5,7,11,13)
    eligible={(q,c) for q in degrees for c in range(1,31) if c!=2
              and all(c%p**q for p in (2,3,5,7,11,13,17,19,23,29))}
    fac=1
    roots=[]
    survivors=[]
    for n in range(5001):
        if n>0: fac*=n
        m=isqrt(fac+1)
        if m*m==fac+1:
            roots.append((n,m))
            for side in [-1,1]:
                for q,c in eligible:
                    for u in range(2,m+1):
                        if c*u**q==m+side:
                            survivors.append((n,m,side,c,u,q))
                        if c*u**q>=m+side:break
    assert roots==[(4,5),(5,11),(7,71)]
    assert survivors==[(7,71,1,9,2,3)]
    a_next=5001
    windows=0
    proof_kinds=Counter()
    with path.open(newline='') as f:
        for (a,b),rows in groupby(csv.DictReader(f),key=lambda r:(int(r['n_min']),int(r['n_max']))):
            assert a==a_next and a<=b
            left=eligible.copy()
            for row in rows:
                p,w=int(row['prime']),int(row['proth_base'])
                assert p<=a and b<2*p and p%2==1
                if w==0:
                    assert all(p%j!=0 for j in range(2,isqrt(p)+1))
                    proof_kinds['trial_division']+=1
                else:
                    low=(p-1)&(1-p)
                    odd=(p-1)//low
                    assert low*odd==p-1 and odd<low
                    assert pow(w,(p-1)//2,p)==p-1
                    proof_kinds['Proth']+=1
                removed=set()
                for q in degrees:
                    e,r=divmod(p-1,q)
                    if r:continue
                    lhs=pow(2,e,p)
                    removed.update((q,c) for d,c in left if d==q and gcd(c,p)==1 and pow(c,e,p)!=lhs)
                assert len(removed)==int(row['new_targets']) and removed
                left-=removed
            assert not left
            windows+=1
            a_next=b+1
    assert a_next==2**256+1
    print(f'Checked {len(eligible)*windows} target-window pairs, {windows} windows, {dict(proof_kinds)}')
    print('Small solutions (n,m,offset,c,u,q):',survivors)

if __name__=='__main__':
    check(Path(sys.argv[1] if len(sys.argv)>1 else 'cover.csv'))
