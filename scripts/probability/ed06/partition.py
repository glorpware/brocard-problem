"""Exact central counts for ordered unitary-divisor splits and diagnostics for their limit."""
from csv import DictWriter
from math import erf, factorial, gcd, isqrt, log, log1p, prod, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
DENOMINATORS = (4, 16, 64, 256)


def primes_through(bound):
    sieve = bytearray([1])*(bound+1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if sieve[p]]


def valuation(n, p):
    exponent = 0
    while n:
        n //= p
        exponent += n
    return exponent


def subset_products(blocks):
    values = [1]
    for group in blocks:
        values.extend([previous*group for previous in values])
    return sorted(values)


def count_leq(left, right, bound):
    """Count all ordered pairs with product at most bound by two monotone scans."""
    j, count = len(right)-1, 0
    for lo in left:
        while j>=0 and lo*right[j]>bound:
            j -= 1
        if j<0:
            break
        count += j+1
    return count


def central_split(left, right, product):
    bound = isqrt(product)
    j, best = len(right)-1, 0
    for lo in left:
        while j>=0 and lo*right[j]>bound:
            j -= 1
        if j<0:
            break
        best = max(best, lo*right[j])
    return best, product//best


def write_csv(name, rows):
    with (HERE/name).open("w", newline="") as stream:
        table = DictWriter(stream, fieldnames=list(rows[0]))
        table.writeheader()
        table.writerows(rows)


def index_rows(n, primes):
    factors = [(p,valuation(n,p)-2*(p==2)) for p in primes if p<=n]
    blocks = [p**e for p,e in factors]
    product = prod(blocks)
    assert product == factorial(n)//4
    left, right = subset_products(blocks[::2]), subset_products(blocks[1::2])
    total = len(left)*len(right)
    u, v = central_split(left, right, product)
    gap = v-u
    assert u<v and gcd(u,v)==1 and gcd(gap, factorial(n))==1
    brown = (isqrt(4*product+1)**2 == 4*product+1)
    assert (gap == 1) == brown == (gap<=n)
    weights = [e*log(p)/n for p,e in factors]
    var = sum(w*w for w in weights)
    excess = -2*sum(w**4 for w in weights)/var**2
    next_weights = [(valuation(n+1,p)-2*(p==2))*log(p)/(n+1) for p,_ in factors]
    next_var = sum(w*w for w in next_weights)
    if n+1 in primes:
        next_var += (log(n+1)/(n+1))**2
    corr = sum(a*b for a,b in zip(weights,next_weights))/sqrt(var*next_var)
    summaries = []
    for q in DENOMINATORS:
        # Smaller u fails when u²(q+1)^n < H q^n. Use an exact strict integer bound.
        cutoff = isqrt((product*q**n-1)//((q+1)**n))
        count = total-2*count_leq(left,right,cutoff)
        if n<=28:
            complete = (l*r for l in left for r in right)
            assert count==sum(max(z,product//z)*q**n <= min(z,product//z)*(q+1)**n
                              for z in complete)
        h = log1p(1/q)
        summaries.append(dict(n=n,denominator=q,ordered_hits=count,ordered_total=total,
                              probability=f'{count/total:.12g}',
                              gaussian_same_variance=f'{erf(h/sqrt(2*var)):.12g}',
                              band_density=f'{count/(2*total*h):.12g}'))
    return (dict(n=n,prime_blocks=len(blocks),ordered_splits=total,lower_factor=u,upper_factor=v,
                 minimum_gap=gap,brown=int(brown),scaled_variance=f'{var:.12g}',
                 scaled_excess_kurtosis=f'{excess:.12g}',next_correlation=f'{corr:.12g}',
                 unfolded_minimum=f'{total*log1p(gap/u)/n:.12g}'), summaries)


def limiting_moments(bound):
    prime_list = primes_through(bound)
    coefficients = [log(p)/(p-1) for p in prime_list]
    second = sum(a*a for a in coefficients)
    fourth = sum(a**4 for a in coefficients)
    # Integral of log² x/x² from bound to infinity, dominating the integer tail.
    tail2 = (log(bound)**2+2*log(bound)+2)/bound/(1-1/bound)**2
    tail4 = tail2*(log(bound)/(bound-1))**2
    low = -2*(fourth+tail4)/second**2
    high = -2*fourth/(second+tail2)**2
    return dict(prime_cutoff=bound,variance_lower=second,variance_upper=second+tail2,
                excess_kurtosis_lower=low,excess_kurtosis_upper=high)


def main():
    primes = primes_through(151)
    exact, moments = [], []
    for n in [*range(4,101),110,120,130,140,150]:
        row, bands = index_rows(n, primes)
        exact.extend(bands)
        moments.append(row)
    write_csv("exact_bands.csv", exact)
    write_csv("split_statistics.csv", moments)
    write_csv("limiting_moments.csv", [limiting_moments(k) for k in (1000,10000,100000,1000000)])
    print(f"{len(moments)} indices, {len(exact)} exact band probabilities")

if __name__=='__main__':
    main()
