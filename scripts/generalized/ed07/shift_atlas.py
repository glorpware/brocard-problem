"""Exhaust |A|<=200, n>=0, k>=2, |m|>=2 whenever A is not a signed integer kth power."""
import csv
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
RADIUS = 200


def valuations(value):
    """Positive valuation pairs of a nonzero positive integer."""
    answer = {}
    q = 2
    while q * q <= value:
        while value % q == 0:
            answer[q] = answer.get(q, 0) + 1
            value //= q
        q += 1 if q == 2 else 2
    if value > 1:
        answer[value] = 1
    return answer


def factorial_valuation(n, prime):
    total = 0
    while n:
        n //= prime
        total += n
    return total


def threshold(prime, exponent):
    low, high = 0, prime * exponent
    while high - low > 1:
        mid = (high + low)//2
        if factorial_valuation(mid, prime) < exponent:
            low = mid
        else:
            high = mid
    return high


def simultaneous_cap(a):
    if a in (0, 1):
        return -1
    factors = valuations(abs(a))
    stops = [threshold(p, v+1) for p, v in factors.items()]
    if a < 0:
        stops.append(threshold(2, factors.get(2, 0)+2))
    return max(stops)-1


def signed_power(a, k, factors):
    return a == 0 or ((a > 0 or k % 2) and all(v % k == 0 for v in factors.values()))


def iroot(x, k):
    """floor x^(1/k), x>=0; every decision uses integer arithmetic."""
    if k == 2:
        return isqrt(x)
    if x < 2:
        return x
    bits = x.bit_length()
    if k >= bits:
        return 1
    high = 1 << ((bits + k-1)//k)
    if k <= 12:
        # Monotone integer Newton iteration from an upper bound.
        y = high
        while True:
            z = ((k-1)*y + x//(y**(k-1)))//k
            if z >= y:
                return y
            y = z
    low = 1 << ((bits-1)//k)
    while high - low > 1:
        mid = (high+low)//2
        if mid**k <= x:
            low = mid
        else:
            high = mid
    return low


def collect(radius):
    caps = {a:simultaneous_cap(a) for a in range(-radius,radius+1)}
    factors = {a:valuations(abs(a)) for a in caps if a}
    rows = []
    f = 1
    for n in range(max(caps.values())+1):
        if n > 1:
            f *= n
        # A nondegenerate power of magnitude <=upper has exponent < bit_length(upper).
        upper = f + radius
        for k in range(2,upper.bit_length()):
            # Include all positive targets. Include negative targets only at odd k.
            intervals = [(1,max(2,f-radius),upper)]
            if k % 2 and f < radius:
                intervals.append((-1,2,radius-f))
            for sign,lower,hi in intervals:
                r = iroot(hi,k)
                while r >= 2:
                    target = r**k
                    if target < lower:
                        break
                    a = sign*target-f
                    if n <= caps[a] and not signed_power(a,k,factors.get(a,{})):
                        rows.append((a,n,k,sign*r))
                        if k % 2 == 0:
                            rows.append((a,n,k,-r))
                    r -= 1
    return caps,sorted(rows)


def main():
    caps,rows = collect(RADIUS)
    for name,data,header in [('solutions.csv',rows,['shift','index','exponent','base']),
                             ('caps.csv',sorted(caps.items()),['shift','inclusive_n_ceiling'])]:
        with (HERE/name).open('w',newline='') as f:
            writer=csv.writer(f)
            writer.writerow(header)
            writer.writerows(data)
    distinct = sorted(set((a,n,k) for a,n,k,_ in rows))
    higher = [z for z in distinct if z[2]>=3]
    print(f'{len(rows)} signed solutions, {len(distinct)} distinct (A,n,k), {len(higher)} with k>=3.')
    print('largest cap, n, exponent:',max(caps.values()),max(n for _,n,_ in distinct),max(k for _,_,k in distinct))
    print('higher hits for n>=7:',[(a,n,k) for a,n,k in higher if n>=7])


if __name__=='__main__':
    main()
