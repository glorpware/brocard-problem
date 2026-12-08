# D — Diophantine approximation

D1: the fundamental Pell solution is a continued-fraction convergent of √D_n, which the
experiment A6.5 uses. D4 (linear forms in logarithms) and D5 (subspace theorem) run into
the same obstacle: the number of primes involved grows with n.

## D2 Several solutions at once

### D2.1 Identity linking two solutions (heuristic, not refereed)

If n and n + h are both solutions, and P_h(n) = (n+1)(n+2)⋯(n+h), then
m_{n+h}² − P_h(n)·m_n² = 1 − P_h(n). So m_{n+h}/m_n is a very good rational approximation
to √P_h(n). With three or more solutions, simultaneous approximation applies. This is
close to the method of the power-saving bound C5.1. For $h=2$ and $h=4$,
the norm identity also gives a 2-adic proof classifying all such pairs.
[Proof of C5.6](C-analytic.md#c56)

## D3 Padé approximants

### D3.1 Q02 (conjecture)

Specializing the Padé-approximant argument of C5.1 to x² − 1 should give a better
exponent than 33/34. Whether Section 8 of that paper lists improving the exponent as open
was not checked here.

### D2.2 Divisibility between two solutions (heuristic)

If u² = n! + 1 and v² = (n+h)! + 1 and B = (n+1)⋯(n+h), then B·u² − v² = B − 1, so
gcd(u, v)² divides B − 1, and u, v are coprime when h ≤ 2.

### D3.2 A positive Wronskian (heuristic)

With f_J(z) = ∏_{j≤J}(1 − jz)^(−1/2), the Wronskian of 1, f_A, f_B (A < B) is positive on
0 ≤ z < 1/B, so a constant-coefficient combination has at most two zeros there.

### D3.3 The sign does not extend (refuted)

For 1, z, f_3, z·f_3 the Wronskian is 3(f'')² − 2f'f''', which divided by f² equals 12 at
z = 0 and −157456/27 at z = 1/4 (a short exact calculation, not recorded as a computation). A Padé argument
with polynomial coefficients cannot use a global fixed sign; nonvanishing near z = 1/n
is still open.
