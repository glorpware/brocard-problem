"""Generate and verify complete certificates for selected even radii, no prime cap."""
from math import prod
import subprocess, json, sys

def factor(n):
    row = subprocess.check_output(['factor', str(n)], text=True, timeout=3).split(':')[1].split()
    fs = list(map(int,row))
    if prod(fs)!=n: raise ValueError('bad factorization')
    return fs

def prove(p,cert):
    if p==2 or p in cert: return
    fs=factor(p-1)
    for q in set(fs): prove(q,cert)
    for g in range(2,10000):
        if pow(g,p-1,p)==1 and all(pow(g,(p-1)//q,p)!=1 for q in set(fs)):
            cert[p]=[g,fs];return
    raise ValueError('no order witness')

def check(data):
    proven={2}
    for p,(g,fs) in sorted((int(k),v) for k,v in data['pratt'].items()):
        if not (p>2 and set(fs)<=proven and prod(fs)==p-1 and pow(g,p-1,p)==1 and all(pow(g,(p-1)//q,p)!=1 for q in set(fs))): raise ValueError('primality')
        proven.add(p)
    for k,fs in data['radii'].items():
        r=int(k); L=prod(range(1,2*r,2)); C=L*L-4**r
        if not (r%2==0 and set(fs)<=proven and prod(fs)==C and len(fs)==len(set(fs))): raise ValueError('central squarefree certificate')
    print('verified radii',list(data['radii']),'prime certificates',len(proven)-1,file=sys.stderr)
if __name__=='__main__':
    if len(sys.argv)>1:
        check(json.load(open(sys.argv[1])));sys.exit()
    cert={}; radii={}
    for r in (28,30,32,34,38):
        L=prod(range(1,2*r,2)); local={}
        try:
            fs=sorted(factor(L-2**r)+factor(L+2**r))
            for p in set(fs): prove(p,local)
            if len(fs)!=len(set(fs)): raise ValueError('repeated factor')
            radii[r]=fs;cert.update(local)
            print('proved',r,file=sys.stderr)
        except (ValueError,subprocess.TimeoutExpired) as e:
            print('not certified',r,str(e),file=sys.stderr)
    data={'radii':radii,'pratt':cert};check(data);print(json.dumps(data,sort_keys=True,separators=(',',':')))
