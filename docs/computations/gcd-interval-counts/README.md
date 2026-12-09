# J8.14 — finite interval count comparison

Run from the repository root (Python 3.13 or newer):

```sh
python3 scripts/generalized/gcd_interval_counts.py
```

This produces [summary.json](summary.json). The tested source's Git
blob is f152785d26bec60efc6e6801cae2092bbb94f542; the report is from
a local run on Python 3.13.5, dated 2026-12-09. The two methods are
included in the single driver and do not share the valuation criterion
for the direct counts.

Domain: every n=2..24 and k=2,3,4,5,8. Let t be the integer floor
root of n!, and P the product of p to the ceiling of v_p(n!)/k.
The intervals (A,B] are (0,257], (max(0,t-257),t], (t,t+257],
(max(0,P-129),P+128], (t,t+1], and (0,P] when P<=5000.
All observed gcds and every predicted feasible gcd stratum are compared.
For method A, use trial primality and Legendre valuations, enumerate
local admissible choices, and sum signed squarefree divisors. Method B
uses the standard-library factorial, direct integer powers and gcd, and
a histogram over all bases. For independent product probability checks,
enumerate every local residue mod p^ceil(a_p/k) directly using gcd.

Results: 115 factorial-degree pairs, 623 intervals (including 48
complete periods), 135815 enumerated bases, 659624 stratum-interval
comparisons, 230 exact model moment checks. All counts agreed; exact
mass sums, per-stratum errors and aggregate error budgets passed.
The hash records (n,k,interval-index,d,count,mass) in loop order,
pipe separated, the first three fields decimal and the final three
lowercase hexadecimal, newline terminated. SHA-256:
c3f397b8ee836c6ef9f3206b35cadb3feb217b7d3b4d1c5f9c901834cc0f0fcc.

Scope: these are exact checks of (1), (2), and the product mass formula,
not evidence certifying abc, asymptotic limits, or the optimality of
the sufficient interval-width criterion. The rest of the project's
test suite, pinned Lean build and integrated checker were not rerun
in this environment.
