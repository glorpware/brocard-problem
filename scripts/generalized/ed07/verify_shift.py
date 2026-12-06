"""Independent finite checks supporting the all-index linear bound and solution atlas."""
from csv import DictReader
from pathlib import Path

HERE = Path(__file__).resolve().parent


def quartic_check(limit):
    """Build T1(n)^2 incrementally. Each multiplication and comparison is exact."""
    prime = bytearray([1])*(limit+1)
    part = [1]*(limit+1)
    for p in range(2,limit+1):
        if not prime[p]:
            continue
        for i in range(p*p,limit+1,p):
            prime[i] = 0
        if p%4 == 1:
            power = p
            while power <= limit:
                for i in range(power,limit+1,power):
                    part[i] *= p
                power *= p
    f = t = 1
    exceptions = []
    for n in range(1,limit+1):
        f *= n
        t *= part[n]**2
        if f < 2*n*t:
            exceptions.append(n)
    assert exceptions == [1,2,5]
    print('For n=1..27182, the only failures of 2n*T1^2 <= n! are 1,2,5.')


def root_floor(x,k):
    """Bracketing by bisection, with an independent exact postcondition."""
    if x < 2:
        return x
    b=x.bit_length()
    lo=1 << ((b-1)//k)
    hi=1 << ((b+k-1)//k)
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**k <= x:
            lo=mid
        else:
            hi=mid
    assert lo**k<=x<(lo+1)**k
    return lo


def enumerate_band(limit,radius):
    rows=set()
    f=1
    for n in range(limit+1):
        h=radius(n)
        if n>=2:
            f*=n
        upper=f+h
        for k in range(3,upper.bit_length()):
            for direction in ([1,-1] if k%2 and h>f else [1]):
                # Magnitude of m^k ranges from a through b.
                a,b=(max(2,f-h),upper) if direction==1 else (2,h-f)
                lo = root_floor(a-1,k)+1
                hi = root_floor(b,k)
                for m in range(max(2,lo),hi+1):
                    value=direction*m**k
                    rows.add((value-f,n,k,direction*m))
                    if k%2==0:
                        rows.add((value-f,n,k,-m))
    return rows


def main():
    quartic_check(27182)
    assert not enumerate_band(99, lambda n:n//2)
    print('No nondegenerate higher powers with twice the absolute shift <= n for n=0..99.')
    actual = enumerate_band(399,lambda n:200)
    with (HERE/'higher_solutions.csv').open(newline='') as f:
        reported = [tuple(map(int,row.values())) for row in DictReader(f)]
    assert len(reported)==len(actual) and set(reported)==actual
    assert len(actual)==119 and len({row[:3] for row in actual})==97
    assert sorted(row for row in actual if row[1]>=7)==[(-127,7,3,17)]
    print('Independent higher-power atlas agrees, including all signs and both 0! and 1!.')
    print('Unique hit with n >= 7: 7! - 127 = 17^3.')


if __name__=='__main__':
    main()
