# D — Diophantine approximation

D1: the fundamental Pell solution is a continued-fraction convergent of √D_n, which the
experiment A6.5 uses. D4 (linear forms in logarithms) and D5 (subspace theorem) run into
the same obstacle: the number of primes involved grows with n.

## D2 Several solutions at once

### D2.1 Identity linking two solutions (heuristic, not refereed)

If n and n + h are both solutions, and P_h(n) = (n+1)(n+2)⋯(n+h), then
m_{n+h}² − P_h(n)·m_n² = 1 − P_h(n). So m_{n+h}/m_n is a very good rational approximation
to √P_h(n). With three or more solutions, simultaneous approximation applies. This is
close to the method of the power-saving bound C5.1.

## D3 Padé approximants

### D3.1 Q02 (conjecture)

Specializing the Padé-approximant argument of C5.1 to x² − 1 should give a better
exponent than 33/34. Response 1 reports that Section 8 of that paper lists improving the
exponent as open (not checked here).
