"""Per-index probability models and exact inverse lookup for Brocard's problem."""
import argparse
from decimal import Decimal as D, ROUND_CEILING, ROUND_FLOOR, localcontext
from math import factorial, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent/'dilation'))
from dilation import arcs_small, measure, primes_through


def evidence(n):
    if n in (4,5,7):
        return 'Known solution.'
    if n<=10**9:
        return 'Excluded by the journal search through 10^9.'
    if n<=10**15:
        return 'Excluded according to the reported software search through 10^15.'
    if n<=10**15+10000:
        return 'Excluded by the modular certificate bundled with this edition.'
    return 'Beyond the certified interval in this edition. No observed status assigned here.'


def log_bounds(n, full):
    """Conservative log10 probability interval for n>2500 (whole exponents)."""
    with localcontext() as ctx:
        ctx.prec=max(65,len(str(n))+35)
        x=D(n)
        lx=x.ln()
        log_two=D(2).ln()
        integral=x*lx-x+1
        base_lower=-(integral+lx)/2-log_two*D('1.5')
        base_upper=-integral/2-log_two/2
        if full:
            base_lower+=(1+x/lx)*log_two
            base_upper+=(1+D('1.25506')*x/lx)*log_two
        # Whole-exponent padding also avoids presenting numerical rounding as precision.
        low=(base_lower/D(10).ln()).to_integral_value(rounding=ROUND_FLOOR)-1
        high=(base_upper/D(10).ln()).to_integral_value(rounding=ROUND_CEILING)+1
        return int(low),int(high)


def marginal(n, full):
    f=factorial(n)
    primes=primes_through(n)
    q=4*prod(primes) if full else 1
    if n<=8:
        return measure(arcs_small(n,q))/q
    rho=2**(len(primes)+1) if full else 1
    return D(rho)/((D(f+1)+D(q)/2).sqrt()+(D(f+1)-D(q)/2).sqrt())


def lookup_root(m):
    target=m*m-1
    n,f=1,1
    while f<target:
        n+=1
        f*=n
    return n if target==f else None


def main():
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument('--index',type=int,help='positive factorial index')
    group.add_argument('--root',type=int,help='nonnegative integer root, tested exactly')
    args=p.parse_args()
    if args.root is not None:
        m=args.root
        if m<0:
            p.error('Use the absolute value of the square root.')
        n=lookup_root(m)
        print('No positive factorial index has this root.' if n is None else f'Exact solution: n={n}, m={m}.')
        return
    n=args.index
    if n<1:
        p.error('Use a positive factorial index.')
    print(evidence(n))
    if n<4:
        print('The two dilation models are defined from n=4.')
        return
    for full,name in [(False,'Square spacing'),(True,'Factorial-prime congruences')]:
        if n<=2500:
            val=marginal(n,full)
            print(f'{name}: model marginal {val:.15E}.')
        else:
            low,high=log_bounds(n,full)
            print(f'{name}: model log10 marginal between {low} and {high}.')


if __name__=='__main__':
    main()
