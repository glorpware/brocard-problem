"""Check the fixed-base divisibility and the residual for polynomial shifts on finite windows."""
from math import factorial, gcd, isqrt


def factors(x):
    result = {}
    for q in range(2, isqrt(x) + 1):
        while x % q == 0:
            result[q] = result.get(q, 0) + 1
            x //= q
    if x > 1:
        result[x] = 1
    return result


def fact_valuation(n, q):
    value = 0
    while n:
        n //= q
        value += n
    return value


def main():
    count = 0
    for b in range(2, 101):
        support = factors(b)
        t = min((q - 1) * a for q, a in support.items())
        ell = next(x for x in range(2, b + 3) if list(factors(x)) == [x] and b % x)
        # Using 3 in place of e gives an all-integer sufficient condition for the start.
        for n in range(3, 361):
            f = factorial(n)
            mass = 1
            for q in support:
                mass *= q ** fact_valuation(n, q)
            z = 1
            while z*b <= f:
                z *= b
            delta = min(f-z, z*b-f)
            if len(support) == 1:
                assert delta >= mass
            if n >= ell and n**t >= 3**t * b:
                assert delta >= mass
                for near in (z,z*b):
                    if 2 * abs(near-f) <= f:
                        assert (near-f) % mass == 0 and gcd((near-f)//mass,b)==1
            count += 1
    for n in (100, 1000, 1700):
        f = factorial(n)
        for d in (1,2):
            for p in (-n**d, -n**d+1, -1, 7, n**d-1, n**d):
                qmax = n//(d+1)
                y = f + p
                w = y//gcd(y,abs(p))
                assert all(w % q for q in range(2,qmax+1))
    print(f'{count} base/index pairs checked, plus positive and negative polynomial displacements.')


if __name__ == '__main__':
    main()
