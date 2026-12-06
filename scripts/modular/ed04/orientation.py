"""Compare square-root orientations and weighted distances for the second matrix."""
import argparse
import csv
from math import isqrt, log, prod
from pathlib import Path


def candidates(columns, rows):
    """Parametrize the kernel by eliminating one nonzero basis coordinate per row."""
    basis = [1 << j for j in range(len(columns))]
    for p in rows:
        bits = sum(1<<j for j,q in enumerate(columns) if pow(q,(p-1)//2,p)==p-1)
        pivot = next((i for i,v in enumerate(basis) if (bits&v).bit_count()%2), None)
        if pivot is not None:
            v=basis.pop(pivot)
            basis=[b^v if (b&bits).bit_count()%2 else b for b in basis]
    choices=[0]
    for v in basis:
        choices += [v^b for b in choices]
    return choices


def update_powers(exponents, n, blocks):
    for q in range(2, isqrt(n)+1):
        if n%q: continue
        e=exponents.get(q,0)
        if e: blocks[e%4]//=q**e
        while n%q==0:
            e+=1
            n//=q
        exponents[q]=e
        blocks[e%4]*=q**e
    if n>1:
        e=exponents.get(n,0)
        if e: blocks[e%4]//=n**e
        exponents[n]=e+1
        blocks[(e+1)%4]*=n**(e+1)


def combine(c,forced_multiple,odd_three,base_modulus):
    if c==1:
        return 1%base_modulus, base_modulus
    rem,mod=0,forced_multiple
    for p,part in odd_three:
        s=pow(c,(p-1)//2,p)
        assert s in (1,p-1)
        sign=1 if s==1 else -1
        k=((sign-rem) * pow(mod,-1,part))%part
        rem+=k*mod
        mod*=part
    assert rem<mod and mod==base_modulus*forced_multiple
    return rem,mod


def run(prior,out):
    with prior.open(newline='') as f:
        ranks=list(csv.DictReader(f))
    N=6
    exp={2:1,3:1}
    blocks=[1,6,1,1]
    with out.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('n','nullity','min_missing_weight_over_logN','outside_union_weight_over_logN',
                    'min_strictly_exceeds_union','class_count','orientation_pass','orientation_and_size',
                    'orientation_and_split_size','actual_doubles'))
        for rec in ranks:
            n=int(rec['n'])
            if n>4:
                N*=n
                update_powers(exp,n,blocks)
            dim=int(rec['all_nullity'])
            columns=sorted(q for q,e in exp.items() if e%4==2) if dim else []
            rows=sorted(p for p,e in exp.items() if e%2 and p%4==1) if dim else []
            vectors=candidates(columns,rows) if dim else [0]
            assert len(vectors)==2**dim
            odds=[(p,p**e) for p,e in exp.items() if p%4==3 and e%2]
            modulus=prod(part for _,part in odds)
            near=1<<((N.bit_length()-1)//4)
            lo,hi=max(2,near),2*near
            best,union=1,0
            ok=ok_size=ok_joint=0
            for v in vectors:
                used=[q for j,q in enumerate(columns) if v>>j&1]
                c=prod(used)
                consumed=prod(q**exp[q] for q in used)
                best=max(best,consumed)
                union|=v
                rem,mod=combine(c,isqrt(consumed),odds,modulus)
                first=lo+(rem-lo)%mod
                if first>hi: continue
                ok+=1
                cap=consumed*blocks[0]
                if consumed*(consumed-1)>N or cap*(cap-1)<N: continue
                ok_size+=1
                D=prod(q for q,e in exp.items() if e%2)
                def eligible(q,e):
                    return D%8==(3 if e==2 else 7) if q==2 else pow(-D,(q-1)//2,q)==1
                if all(eligible(q,exp[q]) for q in used):
                    cap=consumed*prod(q**e for q,e in exp.items() if e%4==0 and eligible(q,e))
                    if cap*(cap-1)>=N: ok_joint+=1
            union_size=prod(q**exp[q] for j,q in enumerate(columns) if union>>j&1)
            assert union_size>=best and blocks[2]%union_size==0 and blocks[2]%best==0
            t=isqrt(isqrt(N))+1
            actual=int(t*t*(t*t-1)==N)
            assert not actual or ok_joint
            w.writerow((n,dim,f'{log(blocks[2]//best)/log(N):.9f}',
                        f'{log(blocks[2]//union_size)/log(N):.9f}',int(union_size>best),
                        len(vectors),ok,ok_size,ok_joint,actual))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('prior',type=Path,help='edition III fundamental/fourth_rows.csv')
    ap.add_argument('output',type=Path)
    a=ap.parse_args()
    run(a.prior,a.output)
