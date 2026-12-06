"""Exact small-index and rational-constant checks for the sharp global slope."""
from collections import Counter
from fractions import Fraction as Q


def cube_root(f):
    x = 1 << ((f.bit_length() + 2) // 3)
    while True:
        y = (2 * x + f // (x * x)) // 3
        if y >= x:
            assert x**3 <= f < (x + 1)**3
            return x
        x = y


def main():
    f = 1
    equal = []
    for n in range(1, 1238):
        f *= n
        if n >= 7:
            m = cube_root(f)
            gap = min(f - m**3, (m+1)**3 - f)
            assert 7*gap >= 127*n
            if 7*gap == 127*n:
                equal.append((n, m, gap))
    assert equal == [(7, 17, 127)]

    s = Q(499, 1000)
    # Completing the square bounds |a|,|b| by sqrt(4*9/3)<4.
    counts = Counter(a*a-a*b+b*b for a in range(-3, 4) for b in range(-3, 4)
                     if 0 < a*a-a*b+b*b <= 9)
    assert counts == {1:6, 3:6, 4:6, 7:12, 9:6}
    l_upper = sum(Q(1, (3*j+1)**2) - Q(1, (3*j+2)**2) for j in range(12))
    l_upper += Q(1, 37**2)
    assert ((Q(22, 7)**2)/6) * l_upper < Q(129, 100)
    assert Q(314, 100)**2 * 4/3 > Q(362, 100)**2
    assert Q(22, 7)**2 * 4/3 < Q(363, 100)**2
    assert Q(62,59) * (1+Q(5,118)) < Q(11,10)
    upper = (Q(11,10)*s*sum(Q(c,j) for j,c in counts.items()) - Q(36,19))/62
    assert upper < Q(75,1000)
    raw = Q(363,100)*s*(1+Q(1,10**12))**2
    assert raw < Q(182,100)
    left = Q(362,100)**2 * s**2 * Q(709,1000)
    discarded = 2 * Q(75,1000) * Q(182,100)
    assert left-discarded > 2
    print('Unique minimum through n=1237:', equal[0])
    print('Verified norm-shell multiplicities, zeta bound and strict primitive-pair surplus.')


if __name__ == '__main__':
    main()
