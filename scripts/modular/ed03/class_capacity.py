"""Exact capacity for each surviving root class; independently cross-check matrix kernels."""
import argparse
import csv
from math import isqrt, prod
from random import Random

from fourth_rows import prime_sieve


def valuation(n, q):
    value = 0
    while n:
        n //= q
        value += n
    return value


def independent_kernel(columns, rows):
    # Impose equations successively on the current parametric vectors.
    basis = [1 << i for i in range(len(columns))]
    for p in rows:
        row = sum(1 << i for i,q in enumerate(columns) if pow(q,(p-1)//2,p) == p-1)
        index = next((i for i,b in enumerate(basis) if (b & row).bit_count() % 2),None)
        if index is not None:
            lead = basis.pop(index)
            basis = [b ^ lead if (b & row).bit_count() % 2 else b for b in basis]
        if not basis:
            break
    return basis


def subsets(basis):
    choices = [0]
    for vector in basis:
        choices += [v ^ vector for v in choices]
    return choices


def run(table,out):
    with open(table,newline='') as f:
        ranks = list(csv.DictReader(f))
    last = int(ranks[-1]['n'])
    smallest, primes = prime_sieve(last)
    sample = set(range(4,min(160,last)+1)) | {last}
    if last >= 161:
        sample.update(Random(20261206).sample(range(161,last+1),min(40,last-160)))
    exp = {}
    N, four_power_capacity = 1,1
    with open(out,'w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(('n','root_classes','classes_passing_size','classes_passing_remainder',
                         'classes_outside_unique_remainder','even_index_pairs','classes_passing_joint_size'))
        for record in ranks:
            n = int(record['n'])
            if n == 4:
                N, exp = 6,{2:1,3:1}
            else:
                N *= n
                k = n
                while k > 1:
                    q = smallest[k]
                    e = exp.get(q,0)
                    if e and e % 4 == 0:
                        four_power_capacity //= q**e
                    while k % q == 0:
                        k //= q
                        e += 1
                    exp[q]=e
                    if e % 4 == 0:
                        four_power_capacity *= q**e
            dim = int(record['all_nullity'])
            if dim or n in sample:
                cols = sorted(q for q,e in exp.items() if e % 4 == 2)
                rows = sorted(p for p,e in exp.items() if e % 2 and p % 4 == 1)
                basis = independent_kernel(cols,rows)
                assert len(basis) == dim and len(cols) == int(record['columns'])
                if n in sample:
                    for q in primes:
                        if q > n:
                            break
                        assert exp[q]==valuation(n,q)-(2 if q==2 else 0)
                choices = subsets(basis)
                if n <= 100:
                    direct = []
                    for v in range(1<<len(cols)):
                        c = prod(q for i,q in enumerate(cols) if v>>i&1)
                        if all(pow(c,(p-1)//2,p)==1 for p in rows):
                            direct.append(v)
                    assert set(direct)==set(choices)
            else:
                cols, choices=[],[0]
            size_pass = residue_pass = outside = joint_size_pass = 0
            for vector in choices:
                upper_fixed = prod(q**exp[q] for i,q in enumerate(cols) if vector>>i&1)
                cap = four_power_capacity * upper_fixed
                if upper_fixed*(upper_fixed-1) > N or cap*(cap-1) < N:
                    continue
                size_pass += 1
                # Combine this class with the original square-upper splitting test.
                D = prod(q for q,e in exp.items() if e % 2)
                def eligible(q,e):
                    if q == 2:
                        return D % 8 == (3 if e == 2 else 7)
                    return pow(-D,(q-1)//2,q) == 1
                if all(eligible(q,exp[q]) for i,q in enumerate(cols) if vector>>i&1):
                    eligible_cap = upper_fixed * prod(q**e for q,e in exp.items()
                                                       if e%4 == 0 and eligible(q,e))
                    if eligible_cap*(eligible_cap-1) >= N:
                        joint_size_pass += 1
                # cap = G*h^2+h.  h is a fourth power and divides
                # four_power_capacity. When G>h this fixes h as a residue.
                G = N//cap
                if cap >= G**3 + G:
                    outside += 1
                    continue
                h = cap % G
                if (h and G*h*h+h == cap and isqrt(isqrt(h))**4 == h
                        and four_power_capacity % h == 0):
                    residue_pass += 1
            m = isqrt(4*N+1)
            actual = int(m*m == 4*N+1 and isqrt((m+1)//2)**2 == (m+1)//2)
            assert residue_pass <= actual <= residue_pass+outside
            assert actual <= joint_size_pass <= size_pass
            writer.writerow((n,len(choices),size_pass,residue_pass,outside,actual,joint_size_pass))
    print(f'Checked all {last-3} size decisions; independent kernels at all nonzero nullities and {len(sample)} designated inputs.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ranks',default='fourth_rows.csv')
    parser.add_argument('--output',default='class_capacity.csv')
    args=parser.parse_args()
    run(args.ranks,args.output)
