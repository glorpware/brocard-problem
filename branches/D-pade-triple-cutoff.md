# Explicit Padé obstruction to three factorial squares

This branch settles the finite Padé implication needed by the old
D3.20 candidate and strengthens its cutoff from exponent 96B to 64B.
All deductions here are unconditional. Two independent AI referees
reviewed the written proof; no human or Lean verification is claimed.

### D3.20 The earlier exponent-96 cutoff (derived)

Plain statement: If 0<beta1<beta2 are even integers, B=beta2-1,
and n>=(16B)^(96B), the indices n,n-beta1,n-beta2 cannot all solve
j!+1=m^2. This is now the weaker consequence of D3.27.

Proof idea: Since B>=3 and 16B>1, the old endpoint is at least
(16B)^(64B). Apply the reviewed stronger theorem. This avoids using
the unreviewed asymptotic portions of D3.17 as a dependency.

[Proof](../docs/research/D3-explicit-triple-cutoff.md)
· [Independent reviews](../docs/research/D3-triple-cutoff-reviews.md).

### D3.26 Finite Padé approximation inequality (derived)

Plain statement: For the functions f_J(z)=prod_(j<=J)(1-jz)^(-1/r),
a degree-weighted integer-box collision supplies one integral Padé
vector with prescribed Taylor order and height H. With the exact
parameters and nonzero-active-vector hypothesis in Section 2 of the
proof, at one of h prescribed reciprocal points the necessary inequality is

\[
 1\le2H r^{2K}n^{d+KB}\bigl(tE+x(2T/n)^m\bigr),
 \qquad K=\left\lfloor\frac{\delta-1+\binom t2(B-1)}h\right\rfloor+t-1.
\]

Proof idea: Subtract the imposed origin multiplicity from the degree
of a nonzero normalized Wronskian. At one reciprocal, its multiplicity
restores column rank by row K. The Hasse derivatives have common
denominator r^(2K)n^(d+K(B-1)); Cauchy's n^K factor gives d+KB.
A full-rank row supplies the nonzero integer. Inactive components
and s=1 are handled explicitly. This is a reviewed finite part of
the earlier D3.17 argument, not a promotion of that entire claim.

[Complete assumptions and proof](../docs/research/D3-explicit-triple-cutoff.md#2-a-finite-approximation-lemma)
· [Reviews](../docs/research/D3-triple-cutoff-reviews.md).

### D3.27 Explicit exponent-64 triple cutoff (derived)

Plain statement: For positive even integers beta1<beta2 and B=beta2-1,
n>=(16B)^(64B) excludes simultaneous Brocard indices n,n-beta1,n-beta2.
Consequently, if W>=4 is an integer and
Y>=(16(W-1))^(64(W-1)), the interval [Y,Y+W] contains at most four
Brocard indices.

Proof idea: The factorial identities supply exact simultaneous
approximants with E<=n^(B+1)/x. Choose d=floor(343n/1000) and
delta=ceil(d/(5B)). Retaining all rank and denominator costs gives

\[
 1\le 3n^{-31n/20000}+n^{-3n/5000}<1,
\]

a contradiction throughout the stated range. This improves the
repository's unreviewed exponent-96 cutoff; qualitative fixed-window
exclusion was already known to Berend–Osgood (1992). It does not
exclude an isolated solution, prove finiteness, or improve a global
counting exponent. The auxiliary scalar Lean source is an uncompiled
draft, not a formalization of this analytic theorem.

[Theorem and endpoint proof](../docs/research/D3-explicit-triple-cutoff.md)
· [Reviews](../docs/research/D3-triple-cutoff-reviews.md)
· [Handoff and reproduction](../docs/research/D3-triple-cutoff-handoff.md).

### D3.28 Exact derivative and scalar certificates (computed)

Plain statement: Two independent exact polynomial constructions agree
on 5,292 Hasse identities for r in {2,3,4,6}, B=1..6, every J=0..B,
k=0..6, monomials of degrees 0..4, one signed polynomial and zero.
Every coefficient is integral after r^(2k) normalization and every
degree obeys d+k(B-1). A separate Fraction producer and integer-pair
checker agree on all 13 scalar budget values, including both negative
error exponents in D3.27.

Proof idea: Compare a dense rational differential recurrence against
sparse shifted-binomial coefficient extraction. Independently compare
the scalar report by integer cross multiplication. Retained controls
show why weaker denominator normalizations fail. The 29 additional
active-subset rank regressions use exact elimination as supporting
diagnostics; the general rank theorem rests on D3.26. No computation
enumerates factorials up to the cutoff.

[Hasse certificate](../docs/data/D3-pade-hasse-verification.json)
· [Scalar certificate](../docs/data/D3-pade-triple-budget.json)
· [Reproduction](../docs/research/D3-triple-cutoff-handoff.md).

### D3.39 Scalar margins in the Padé budget

**Plain statement:** For rational numbers with $0.342n≤d≤0.343n$ and $b≤n/10000$,
the two linear expressions in the [budget lemma](../lean/Brocard/Approximation/PadeTripleBudget.lean)
are at most $-31n/20000$ and $-3n/5000$ respectively.

**Proof idea:** In the first expression replace $d$ and $b$ by their upper
bounds. In the second the coefficient of $d$ is negative, so use the lower
bound. Collect rational coefficients of $n$. The lemma supplies only these
margins and assumes the required bounds on the parameters.

**Lean:** `Brocard.PadeTriple.scalar_budget`.
