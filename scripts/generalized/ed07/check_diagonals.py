"""Test every surviving candidate from the three factorial/prime diagonals."""
from csv import DictReader, DictWriter
from math import factorial
from pathlib import Path
from prime_atlas import integer_root, primes

HERE=Path(__file__).resolve().parent

def run():
    with (HERE/'wilson_small.csv').open() as file:
        residues=[(int(r['prime']),int(r['wilson_residue'])) for r in DictReader(file)]
    assert residues==[(2,1),(3,1),(5,0),(11,1),(13,0),(107,1),(563,0),(4931,1)]
    # The published table includes no w=+1 above 10^6 and the complete
    # Wilson search includes no additional w=0 in the stated range.
    points={(2,2),(2,3),(3,3)}
    for p,w in residues:
        if w==0:
            points.add((p,p))
        else:
            points.update([(p,p+1),(p,2*p-2)])
    out=[]
    hits=[]
    for p,n in sorted(points):
        f=factorial(n)
        t=f+p
        a=t
        v=0
        while a%p==0:
            a//=p
            v+=1
        for k in range(2,v+1):
            if v%k:
                continue
            # k divides v_p(t) for any kth power. Test the candidate exponent.
            m=integer_root(t,k)
            exact=m**k==t
            if exact:
                hits.append((n,p,m,k))
            # A small non-power residue is an optional second certificate.
            witness=None
            if not exact:
                for ell in primes(250000):
                    if ell>n and t%ell not in {pow(z,k,ell) for z in range(ell)}:
                        witness=ell
                        break
            out.append(dict(p=p,n=n,valuation=v,k=k,is_power=int(exact),
                            base=m if exact else '',witness_prime=witness or ''))
    assert sorted(hits)==[(2,2,2,2),(3,2,2,3),(3,3,3,2),(4,3,3,3),(5,5,5,3)]
    with (HERE/'diagonal_candidates.csv').open('w',newline='') as file:
        w=DictWriter(file,fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(hits)

if __name__=='__main__':
    run()
