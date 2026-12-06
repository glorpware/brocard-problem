"""Evaluate the Fourier density of the limiting Rademacher series using only Python's standard library."""
from csv import DictWriter
from math import cos, exp, log, pi, prod, sqrt
from pathlib import Path
from partition import primes_through

HERE = Path(__file__).resolve().parent


def quadrature():
    prime_cut, head_cut = 10**6, 3000
    split, stop = 20, 400
    primes = primes_through(prime_cut)
    head = [log(p)/(p-1) for p in primes if p<=head_cut]
    rest = [log(p)/(p-1) for p in primes if p>head_cut]
    variance = sum(a*a for a in head+rest)
    rest_variance = sum(a*a for a in rest)
    rest_fourth = sum(a**4 for a in rest)
    omitted_variance = (log(prime_cut)**2+2*log(prime_cut)+2)/prime_cut/(1-1/prime_cut)**2

    def head_abs_bound(midpoint, half_width):
        # |cos(t*a)| <= |cos(mid*a)|+a*half_width on the entire cell.
        return prod(min(1.0,abs(cos(midpoint*a))+a*half_width) for a in head)

    # On [0,split], compare finitely many cos factors to a Gaussian with their variance.
    step = 0.05
    small_error = 0
    for i in range(round(split/step)):
        mid, upper = (i+0.5)*step, (i+1)*step
        small_error += step*head_abs_bound(mid,step/2)*(upper**4*rest_fourth/6
                                                        +upper**2*omitted_variance/2)
    step = 0.25
    middle_error = sum(step*head_abs_bound(split+(i+0.5)*step, step/2)
                       for i in range(round((stop-split)/step)))
    # Explicit prime-counting tail bound in the accompanying note.
    tail_error = exp(-0.05625*stop)/0.05625

    mesh = 0.01
    times = [j*mesh for j in range(round(split/mesh)+1)]
    approx = [prod(cos(t*a) for a in head)*exp(-rest_variance*t*t/2) for t in times]
    simpson = [1] + [4 if j%2 else 2 for j in range(1,len(times)-1)] + [1]
    rows=[]
    for j in range(101):
        x = j*0.05
        estimate = mesh/(3*pi)*sum(w*phi*cos(t*x) for w,phi,t in zip(simpson,approx,times))
        # Fourth moment of the approximating sign-plus-Gaussian law translated by x.
        fourth = 3*variance**2+6*variance*x*x+x**4
        error = (small_error+middle_error+tail_error+split*mesh**4*fourth/180)/pi
        gaussian = exp(-x*x/(2*variance))/sqrt(2*pi*variance)
        rows.append(dict(scaled_log_ratio=x,density=f'{estimate:.10f}',
                         analytic_error_budget=f'{error:.10f}',gaussian_same_variance=f'{gaussian:.10f}'))
    with (HERE/'limiting_density.csv').open('w',newline='') as stream:
        table=DictWriter(stream,fieldnames=list(rows[0]))
        table.writeheader()
        table.writerows(rows)
    print(f'Fourier density at zero: {rows[0]}')
    print('Contributions before division by pi:', small_error, middle_error, tail_error)


if __name__=='__main__':
    quadrature()
