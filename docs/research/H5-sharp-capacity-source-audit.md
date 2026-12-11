# Primary sources and prior-work audit

Date: 2026-12-10. Branch: `research/side-exponent-capacity-sharpness`.

## Published analytic inputs actually inspected

**Broadbent, Kadiri, Lumley, Ng and Wilk (2021),** *Sharper bounds for the
Chebyshev function theta(x)*, Mathematics of Computation 90, 2281–2315,
DOI [10.1090/mcom/3643](https://doi.org/10.1090/mcom/3643).
The [author manuscript](https://arxiv.org/pdf/2002.11068) identifies itself as
arXiv:2002.11068v2, 27 January 2021. The explicit version-suffixed PDF URL
failed in this session; the unversioned URL returned that v2 manuscript.

The root researcher read the text and rendered pages 4, 16 and 17. The inputs
are exactly:

- Corollary 2.1: theta(x) <= (1+1.93378e-8)x for every x>=0. We use the
  slightly weaker rational multiplier 1.00000002.
- Corollary 11.1, equation (3.38): theta(x)<x(1+0.024334/log^3(x)) for x>1.
- Corollary 11.2, equation (3.39), k=2 table entry: |theta(x)-x|<0.2x/log^2(x)
  for x>=3594641. Our analytic tail begins at 3600000, safely above it.

These are unconditional published estimates, including the finite verification
and zero-free-region inputs in the cited paper. They do not assume RH. The paper
explicitly repairs a proof issue in earlier Dusart work; this branch uses its
reproved theta bounds, not an unqualified reuse of the earlier numerical theorem.
The source theorems were read; their analytic proofs and historical computations
were not independently reproduced.

**Pierre Dusart (2010 manuscript),** *Estimates of some functions over primes
without R.H.*, [arXiv:1002.0442v1](https://arxiv.org/pdf/1002.0442).
Theorem 6.11 and its proof on printed pages 10–11 were read; page 10 was also
visually inspected. We use the exact Abel-summation identity for sum(log p/p),
and the constant E=-gamma-sum_p log(p)/(p(p-1)), displayed there and credited
to Rosser–Schoenfeld equation (4.21). Adding the convergent correction gives
the exact weighted-prime identity in Part I of the proof. No numerical bound
from Dusart's Theorem 5.2 is needed: the theta estimates come from the 2021 paper.

The prime number theorem, its consequence that consecutive prime ratios tend
to one, and Stirling's formula are classical inputs. The weighted-prime identity
and the inspected theta errors also directly give
sum_{p<=x} log(p)/(p-1)=log x-gamma+o(1). This supplies the constant used by
the converse without importing an unreviewed asymptotic claim from the repository.

## Published finite input and comparison

**Berndt and Galway (2000),** *On the Brocard–Ramanujan Diophantine equation
n!+1=m^2*, Ramanujan Journal 4, 41–42,
[DOI 10.1023/A:1009873805276](https://doi.org/10.1023/A:1009873805276).
The primary publisher abstract and the University of Illinois publication
record were reopened. Direct author-PDF URLs failed here. The established
repository input is P2.1; its recorded original full-paper read and
`docs/reference/papers/L005-berndt-2000/digest.md` were inspected. The latter
records page 41's result: only 4,5,7 pass the forty-prime sieve through 10^9.
The current root researcher does not claim a fresh full-PDF read or a replay of
that search. The restricted classifications explicitly depend on P2.1.
The separately reported 10^15 range P2 is not an input.

**A. M. Naciri (2025),** *On the Brocard–Ramanujan Equation with 7-Free
Integers and Prime Powers*, Integers 25, A71,
[journal PDF](https://math.colgate.edu/~integers/z71/z71.pdf).
Theorem 1(i) and its proof were read from the primary journal PDF. It supplies
the published 7-free comparison, not an input to the new exponent bound.
The inherited main claim H5.7 already gives a reviewed 10-free consequence.

## Exact scope relative to the preceding repository draft

The unregistered `docs/research/H-exponent-capacity-extension.md` already gives
the exact low-depth capacity identity, proposed .91/.455 explicit bounds,
the 28901-free consequence, and the asymptotic coefficients
exp(1/2-gamma), exp(1/2-gamma)/2. These are acknowledged as prior work.
This branch supplies a stronger uniform weighted-prime estimate for the
explicit .924/.462 deduction and a matching constructive converse with
relative balance tending to one. It does not claim to originate the layer
identity or the leading constants, and does not promote the earlier draft's
separate rank/count table without reviewing it.

The direct shortcut of replacing theta(x) by a lower bound .993x for all
x>=34000 is false: the exact producer certifies theta(40751-)<.993*40751.
This closes that proposed shortcut, not the exponent theorem. The weighted-prime
sum retains the cancellations needed by the successful route.

## Evidence boundaries

Two independently written prime-sum programs use exact integer interval
arithmetic. They verify every real cutoff in the stated finite interval by
checking left limits at primes, not only values after the positive jumps.
The infinite tail and factorial deductions are mathematical proofs, subject
to their recorded hostile reviews. The finite balanced examples test a
separate exact construction and do not establish an asymptotic theorem by
extrapolation. Lean and Lake, including the usual elan executables, were absent;
the standalone Lean source is an unbuilt draft, outside the full build/audit.
