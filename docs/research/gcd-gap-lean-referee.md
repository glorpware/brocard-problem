# Independent mathematical review of the J8 research

**Date:** 2026-12-09.

**Reviewer:** the Lean-feasibility subagent.

**Scope:** independent hostile review of the written J8.3–J8.6 arguments in
[the consolidated branch](../../branches/J-gcd-gap-frontier.md),
[the rounding and radical proof](gcd-gap-rounding-proof.md), and
[the exact-gcd construction](gcd-gap-construction.md).

**Verdict:** accepted as written mathematical proofs, with the conditional
and unconditional scopes described below. No mathematical correction is
required. This is an AI referee report, not human review or Lean verification
of the asymptotic arguments.

The reviewer authored the formal source for J8.1 and J8.2. This report is
therefore **not an independent referee review of those authored proofs**.
Their kernel verification and English-to-Lean statement review are separate
evidence. In particular, Lean checking the two lower bounds does not check
the attainment, radical rigidity, or optimization arguments reviewed here.

## 1. J8.3: uniform rounding construction

The valuation-rounding error is bounded by a sum over distinct factorial
primes, independently of the chosen parameter. For fixed k,

\[
0\le\gamma\log F-k\log h<k\log R_n=o(\log F)
\]

holds uniformly for every real gamma in [0,1]. The strict upper inequality
also holds at gamma = 0 once n >= 2, because R_n > 1.

A prime q in (n/2,n] has factorial valuation one and exponent zero in h for
every allowed gamma. Hence Y = F/h^k >= q > n/2. This proves both the
non-power property needed for strict rounding and the uniform divergence of
the quotient root. In particular, the lower rounded base remains positive,
including at gamma = 1. For fixed k, the relative rounding error is bounded
by Y^(-1/k), which tends uniformly to zero. This argument does not assert
uniformity for k growing with n.

Factoring a difference of kth powers gives the stated upper estimates. The
factor h has the correct exponent because h^k Y^((k-1)/k) = h F^(1-1/k).
The upper-side factor 2^(k-1) is valid since the next integer above the root
is at most twice the root. These are finite unconditional bounds.

The actual gcd may exceed h^k. The proof does not silently replace it by the
prescribed divisor: S = h^k divides g, and the uniform abc lower bound gives

\[
0\le \frac{\log g-\log S}{\log F}
\le k\eta+\frac{k\log(k2^{k-1})}{\log F}
\]

for each fixed eta > 0 and all sufficiently large n. Sending n to infinity
before eta to zero gives the asserted uniform convergence. The finite
extra-gcd estimate is also algebraically correct: setting G = g/S,
T = F/S and c = 1-a+1/k leaves

\[
G^c\le k2^{k-1}K^aR_n T^{1-a}.
\]

This use of H >= F requires a-1/k > 0, supplied by the stated choice
0 < epsilon < 1 and k >= 2. There is no uniform numerical bound on K.

## 2. J8.4: every point in the region, with exact gcd

The exact-gcd construction is unconditional. Its endpoint adjustment is
essential and works: c_n = k log(n R_n^2)/log F tends to zero, and
theta_n = min(gamma,1-c_n) still tends to gamma while ensuring
y = F^(1/k)/h >= n R_n^2. This leaves room on both sides for a progression
of spacing R_n even when gamma = 1.

For the displacement B, direct division by y gives

\[
\frac By=\frac{R_n}{y}+\frac{F^{\delta-1}}n
\le\frac{1}{nR_n}+\frac1n.
\]

Thus B/y tends to zero even at delta = 1. The specified floor and ceiling
produce positive integers t_- and t_+, each congruent to one modulo R_n,
on the required strict sides of y. For n >= 6, the proof's bounds place
both within [y/2,3y/2]. The signs are enforced by displacement and do not
depend on y being nonintegral.

Since every prime dividing F divides R_n, gcd(F,t_±) = 1. Therefore

\[
\gcd(F,h^kt_\pm^k)=h^k.
\]

This identity remains valid when h and F/h^k share primes; no omitted
coprimality condition is needed. Factoring t^k-y^k yields the precise
two-sided constants in the note, so taking logarithms loses only O_k(1).
The comparison max(u,v) <= u+v <= 2 max(u,v) proves the logarithmic
exponent of B, including when the excess gap exponent is zero. All three
limits therefore hold simultaneously for every fixed pair in the closed
region and for both signs.

The converse uses abc. Taking the limit for each fixed a < 1 before
letting a increase to one correctly removes the unspecified abc constant.
The bounds 1 <= g <= F and 1 <= D < F eventually supply the other sides
of the region. The proof is about convergent pairs or convergent
subsequences, not convergence of arbitrary exponent pairs.

## 3. J8.5: loss of distinct prime factors

The two capacity bounds are exact: the entire part of m supported above n,
raised to k, divides X/g, and the corresponding part of D divides D/g.
Thus each radical deficit in the statement is nonnegative. Adding the
two capacity logarithms and subtracting the normalized abc lower bound
gives precisely

\[
\log D+\frac1k\log X
-(1+1/k-a)\log g-a\log H+a\log C+\log R_n.
\]

There is no missing factor of k or g. After division by log F, the
limit superior is bounded for each fixed a; sending a to one gives the
claimed excess sigma. This step needs no uniform bound on the constants
as a varies.

The single-occurrence bound is also valid pointwise. For each capacity U,
one has r <= ell <= U and r^2 <= ell s <= U s, hence
log(U/s) <= 2 log(U/r). Apply this separately to
U = (X/g)^(1/k) and U = D/g. Consequently the sum of the two new deficits
is at most twice the old sum. At sigma = 0 all nonnegative deficits vanish
on the log F scale, yielding the individual radical and single-occurrence
exponents. The full parts ell have the same exponents by squeezing.

Subtracting their logarithms from log m and log D gives the stated
small-prime masses gamma/k and gamma. The small-prime contribution to
an unrestricted radical is at most log R_n = o(log F). Dividing by
log D is legitimate because its limiting exponent is at least 1-1/k > 0.
The displayed radical-quality ratio therefore has the correct denominator
k-1+gamma. At gamma = 1 a zero logarithmic exponent does not assert
boundedness or absence of large primes; the text explicitly preserves
this distinction.

## 4. J8.6: minimizing under an exact radical constraint

The lower bound applies to every positive gap, without an assumption that
the selected power is already near F. Choose 1/k < a < 1 and b = a-1/k.
The normalized abc inequality gives H^b <= A g^b r_n(D).
The divisibility g r_n(D) | D is exact because g is supported at primes
at most n and r_n(D) is supported strictly above n. Since 0 < b < 1,

\[
F^b\le H^b\le A D^b\operatorname{rad}(D)^{1-b}
\le A D^{b+(1-b)\rho}.
\]

For n >= 2 the logarithmic rearrangement is valid. It gives the claimed
lower limit by fixing a first and then sending a to one. No assumption
about convergence or compactness of a minimizing sequence is needed.

The upper bound handles the exact finite constraint with necessary slack.
For every 0 < rho' < rho, the boundary construction has radical-quality
ratio tending to rho', so rad(D) <= D^rho actually holds eventually.
Taking rho' upward to rho proves the matching upper limit and supplies
eventual nonemptiness on both sides. This also covers rho = 1. At rho = 0
the exact inequality forces D = 1, so excluding that endpoint is necessary.

The example k = 2, rho = 1/2 correctly has gap exponent 2/3. A radical
budget of this kind does not imply that D is powerful: 48 has radical 6
and a prime of exponent one. Thus there is no conflict with the earlier
minimum exponent one for powerful shifts.

## 5. Editorial corrections and evidence limits

The initial consolidated draft contained a stray plus sign immediately
after the definition of the rounded integer root. The reviewer requested
its removal. The reviewer also requested that the finite logarithmic
inequality in J8.6 explicitly state n >= 2, so log(n!) > 0. These are
editorial qualifications, not changes to the asymptotic theorems.

The finite computations in J8.7 are appropriate checks of the integer
construction; agreement at finitely many inputs cannot verify abc, the
asymptotic limits, or an effective threshold. This referee report does not
independently certify every experiment output. Its mathematical acceptance
does not claim literature priority and does not imply a solution of the
unit-shift Brocard classification.
