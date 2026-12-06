"""Exact low-index verification for the fourth- and sixth-power windows."""
from math import factorial, isqrt


def cube_root(value):
    lo, hi = 0, 1 << ((value.bit_length()+2)//3)
    while lo+1 < hi:
        m=(lo+hi)//2
        if m**3 <= value:
            lo=m
        else:
            hi=m
    assert lo**3 <= value < (lo+1)**3
    return lo


def main():
    windows = {9: [], 11: []}
    ties=[]
    for n in range(401):
        F=factorial(n)
        for k in (4,6):
            lo=isqrt(isqrt(F)) if k==4 else cube_root(isqrt(F))
            assert lo**k<=F<(lo+1)**k
            gap=min(F-lo**k,(lo+1)**k-F)
            if k==6 and n>=7:
                assert 9*gap>11*n**2 and 7*gap>=944*n
                if 7*gap==944*n:
                    ties.append((n,lo,gap))
            if n<7:
                for m in range(2,lo+3):
                    for numerator in windows:
                        if 9*abs(m**k-F)<=numerator*n*n:
                            windows[numerator].append((n,m**k-F,m,k))
                assert 9*((lo+3)**k-F)>11*n*n
    assert ties==[(7,4,944)]
    assert windows[9]==[(4,-8,2,4),(6,9,3,6)]
    assert windows[11]==[(3,10,2,4),(4,-8,2,4),(6,9,3,6)]
    assert all(2**n>11*n**2//9+1 for n in range(400,405))
    print('Sixth-power minimum and roots (absolute base):',ties)
    print('Signed exceptions for degrees divisible by 4 or 6:',windows)


if __name__=='__main__':
    main()
