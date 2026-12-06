"""Rational verification of the numerical inequalities in EIGHTH.md."""
from fractions import Fraction as F
from math import isqrt


def log_unit_bounds(x):
    """Lower and upper bounds on log x for 1 <= x <= 2."""
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    total = sum(2 * y**(2*j+1) / (2*j+1) for j in range(12))
    tail = 2*y**25 / (25*(1-y*y))
    return total, total + tail


def log_bounds(value):
    shift = value.bit_length() - 1
    lower, upper = log_unit_bounds(F(value, 2**shift))
    log2_lo, log2_hi = log_unit_bounds(F(2))
    return shift*log2_lo + lower, shift*log2_hi + upper


T = 1000
U = 10**10
logV = 100000
Q = 2**17
b = F(T, T-1)
root_floor = F(316, 10)
assert root_floor**2 < T
assert log_bounds(2)[1] < F(7, 10)
assert log_bounds(999)[0] > F(69, 10)
assert log_bounds(U)[0] > 20
assert log_bounds(5000)[1] < 9
assert Q < 363**2 and log_bounds(Q)[1] < 12
assert F(6, 100)*363*12**3 < logV
c = F(Q//8, 160)
assert c == F(512, 5)

primes = [p for p in range(9, T+1, 8)
          if all(p % d for d in range(2, isqrt(p)+1))]
initial = sum(F(7*p.bit_length(), 10*(p-1)) for p in primes)
assert len(primes) == 37 and initial < F(1005, 1000)
first_endpoint = b * F(2072, 1000) / root_floor
middle_endpoint = b / (840*20)
last_endpoint = b*c / logV**2
assert max(first_endpoint, middle_endpoint, last_endpoint) < F(66, 1000)
first_integral = 2*b**2*F(2072, 1000) / root_floor
middle_integral = b**2 * 9/840
last_integral = b**2*c / logV
assert first_integral < F(132, 1000)
assert middle_integral < F(11, 1000)
assert last_integral < F(2, 1000)
e_bound = initial - F(69, 40) + 2*first_endpoint + first_integral + middle_integral + last_integral
assert e_bound < -F(2, 5)
print('Verified all rational endpoint and integral bounds; uniform offset < -0.4.')

# Modulus four gives a second proof for w^4 - 1 = n!.
primes4 = [p for p in range(5, T+1, 4)
           if all(p % d for d in range(2, isqrt(p)+1))]
initial4 = sum(log_bounds(p)[1]/(p-1) for p in primes4)
c4 = F(Q//4, 160)
assert initial4 < F(2494, 1000)
assert first_endpoint >= b*c4/logV**2
assert b**2*c4/logV < F(3, 1000)
assert (F(2494, 1000) - F(69, 20) + 2*F(66, 1000)
        + F(132, 1000) + F(11, 1000) + F(3, 1000)) < -F(67, 100)
print('Verified modulus-four uniform offset < -0.67 and its finite starting sum.')
