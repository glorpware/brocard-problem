"""Integer certificates for closeness to squares of fixed even-length products."""
from fractions import Fraction
from math import comb, isqrt, lcm, prod


def multiply(u, v):
    out = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            out[i+j] += x*y
    return out


def choose_positive_threshold(polys):
    """Find least T certified by nonnegative coefficients at T+t, t>=0."""
    def check(T):
        for p in polys:
            coeffs = [sum(p[i]*comb(i,j)*T**(i-j) for i in range(j, len(p)))
                      for j in range(len(p))]
            if coeffs[0] <= 0 or min(coeffs)<0:
                return False
        return True
    high = 1
    while not check(high):
        high *= 2
    low = 0
    while high-low > 1:
        mid = (high+low)//2
        if check(mid):
            high=mid
        else:
            low=mid
    assert check(high)
    return high


def certificate(k):
    p = [1]
    for i in range(k):
        p = multiply(p,[i,1])
    p[0] += 1
    d = k//2
    q = [Fraction(0)]*d + [Fraction(1)]
    for j in reversed(range(d)):
        q[j] = (p[d+j] - multiply(q,q)[d+j])/2
    D = lcm(*(v.denominator for v in q))
    A = [int(D*v) for v in q]
    E = [D*D*c-b for c,b in zip(p,multiply(A,A))]
    while E and E[-1] == 0:
        E.pop()
    if not E:
        raise ValueError('the polynomial is a square')
    signed = [(1 if E[-1]>0 else -1)*v for v in E]
    cmp = [2*v for v in A]
    cmp[0] -= 1
    for j,v in enumerate(signed):
        cmp[j] -= v
    T = choose_positive_threshold([signed,cmp])
    # 0 < |E(a)| < 2A(a)-1 for every a>=T, so D*y cannot be integral.
    # For a<T independently compute P_k(a) as a product before testing its square root.
    return D,T


def square_masks(k):
    """Precompute modular square tests, including zero as a square."""
    masks = []
    p = 8*k+1
    while len(masks)<32:
        if all(p%d for d in range(2,isqrt(p)+1)):
            squares={x*x%p for x in range(p)}
            allow=[(prod(range(x,x+k))+1)%p in squares for x in range(p)]
            raw=bytes(sum(allow[(8*j+i)%p]<<i for i in range(8)) for j in range(p))
            masks.append(raw)
        p+=2
    return masks


def check_case(k):
    D,T = certificate(k)
    hits = []
    raw_masks=square_masks(k)
    survivors=0
    for start in range(0,T,2**20):
        size=min(2**20, T-start)
        active=(1<<size)-1
        if start==0:
            active ^= 1  # start must be positive
        byte_count=(size+7)//8
        for raw in raw_masks:
            p=len(raw)
            index=(start//8)%p
            stream=raw*(2+byte_count//p)
            active &= int.from_bytes(stream[index:index+byte_count], 'little')
            if not active:
                break
        while active:
            bit=active & -active
            a=start+bit.bit_length()-1
            active-=bit
            survivors+=1
            n=prod(range(a,a+k))+1
            y=isqrt(n)
            if y*y==n:
                hits.append((a,y))
    if T<100000:
        direct=[]
        for a in range(1,T):
            n=prod(range(a,a+k))+1
            y=isqrt(n)
            if y*y==n:
                direct.append((a,y))
        assert direct==hits
    return k,D,T,survivors,hits


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--max-length',type=int,default=32)
    p.add_argument('--scan-limit',type=int,default=400000000)
    args=p.parse_args()
    for k in range(6,args.max_length+1,2):
        D,T=certificate(k)
        print(check_case(k) if T<=args.scan_limit else (k,D,T,'upper threshold only'))
