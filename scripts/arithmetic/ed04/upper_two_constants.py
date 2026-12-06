"""Exact initial sum, analytic error margins and small cases for UPPER-TWO.md."""
from fractions import Fraction as F
from math import isqrt

from eighth_constants import log_bounds

T = 1000
Q = 12 * 2**14
logV = 100000
U = 10**10
b = F(T, T-1)
a = F(2072, 1000)
assert Q >= 100000 and Q < 444**2
assert log_bounds(Q)[1] < 13 and F(6, 100)*444*13**3 < logV
assert log_bounds(U)[0] > 20 and log_bounds(5000)[1] < 9
assert log_bounds(T-1)[0] > F(69, 10)
assert F(316, 10)**2 < T

primes = [p for p in range(5, T+1)
          if p % 12 in (1, 11) and all(p % d for d in range(2, isqrt(p)+1))]
initial = sum(log_bounds(p)[1]/(p-1) for p in primes)
assert len(primes) == 78 and initial < F(2179, 1000)
lifted = sum(1 for j in range(Q) if j % 12 in (1, 11))
assert lifted == 32768
tail_constant = F(lifted, 160)
assert max(2*a*b/F(316, 10), 2*b/(840*20),
           tail_constant*b/logV**2) < F(132, 1000)
assert 4*a*b**2/F(316, 10) < F(264, 1000)
assert 2*b**2*F(9, 840) < F(22, 1000)
assert tail_constant*b**2/logV < F(3, 1000)
upper_offset = F(2179, 1000)-F(69, 20)+F(2*132+264+22+3, 1000)
assert upper_offset < -F(7, 10)
assert log_bounds(12)[1] < 3

factorial_value = 1
roots = []
square_shifts = []
for n in range(1, T):
    factorial_value *= n
    m = isqrt(factorial_value+1)
    if m*m != factorial_value+1:
        continue
    roots.append((n, m))
    for c in (2, 4):
        w = isqrt(m+c)
        if w*w == m+c:
            square_shifts.append((n, m, c, w))
assert roots == [(4, 5), (5, 11), (7, 71)]
assert square_shifts == [(4, 5, 4, 3)]
print('Verified the two-class offset < -0.7 and the small-case list:', square_shifts)

# One larger starting point for all five real quadratic fields.
from functools import cache
from math import gcd

T2 = 100000
b2 = F(T2, T2-1)
assert 316**2 < T2
assert log_bounds(T2-1)[0] > F(1151, 100)
assert max(10*a*b2/316, 10*b2/(840*20), F(50000,160)*b2/logV**2) < F(66,1000)
assert 20*a*b2**2/316 < F(132,1000)
assert 10*b2**2*F(9,840) < F(108,1000)
assert F(50000,160)*b2**2/logV < F(4,1000)
assert F(6,100)*448*13**3 < logV and 200000 < 448**2 and log_bounds(200000)[1] < 13

SCALE = 10**8
def ceil(x):
    return -(-x.numerator//x.denominator)

@cache
def log_ticks(n):
    lo, hi = log_bounds(n)
    return lo.numerator*SCALE//lo.denominator, ceil(hi*SCALE)

prime_list = [p for p in range(3, T2+1, 2)
              if all(p % j for j in range(3, isqrt(p)+1, 2))]
# Every summand is rounded upwards in ticks. At a jump use a lower
# bound for log p; between jumps the comparison only improves.
initial_ceilings = {2:4543, 3:4465, 6:4627, 7:4742, 11:4757}
for d, D in [(2,8), (3,12), (6,24), (7,28), (11,44)]:
    QD = D
    while QD < 100000:
        QD *= 2
    assert QD < 200000
    classes = {p % D for p in prime_list if pow(d,(p-1)//2,p) == 1 and D % p}
    assert len(classes) == sum(gcd(r,D)==1 for r in range(D))//2 <= 10
    assert len(classes)*(QD//D) <= 50000
    total = 0
    checked_start = False
    for p in prime_list:
        if p >= T and not checked_start:
            assert 2*total < log_ticks(T)[0]-2*(SCALE*3//5)
            checked_start = True
        belongs = p % D in classes
        assert belongs == (D % p != 0 and pow(d,(p-1)//2,p) == 1)
        if not belongs:
            continue
        lower, upper = log_ticks(p)
        total += (upper+p-2)//(p-1)
        if p >= T:
            assert 2*total < lower-2*(SCALE*3//5)
    initial_upper = F(initial_ceilings[d], 1000)
    assert F(total,SCALE) < initial_upper
    total_error = F(2*66+132+108+4,1000)
    assert initial_upper - F(1151,200) + total_error < -F(3,5)
    print(f'd={d}, D={D}: S(100000)<{initial_upper}, offset < -0.6 for x>=1000.')

certs = {9:11, 11:7, 13:17, 14:19}
for c,p in certs.items():
    assert all(p % j for j in range(2,isqrt(p)+1))
    assert all(pow(c+sign,(p-1)//2,p)==p-1 for sign in (-1,1))
assert {d+sign for d in (2,3,6,7,11) for sign in (-1,1)} | set(certs) == set(range(1,15))
exceptions = [(n,m,c,isqrt(m+c)) for n,m in roots for c in range(1,15)
              if isqrt(m+c)**2 == m+c]
assert exceptions == [(4,5,4,3),(4,5,11,4),(5,11,5,4),(5,11,14,5),(7,71,10,9)]
print('All exceptions for shifts 1..14:', exceptions)
