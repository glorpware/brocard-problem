# Independent hostile review: power-weighted factorial phase laws

**Verdict: PASS.** No mathematical correction is required to the reviewed
version of [K4-weighted-sampling.md](K4-weighted-sampling.md). The written
arguments establish the proposed K4.15 and K4.16 statements, with the
quantifiers and limitations specified in that note.

This is an independent mathematical review of a written proof. It is not
a Lean verification or a numerical certification.

## 1. Reviewed object and procedure

- Review date: 2026-12-09.
- Reviewed file: docs/research/K4-weighted-sampling.md.
- Exact SHA256 of the reviewed bytes:
  a6af2ec97e4c7013a2ae3f258b9561d80232b085b0369c4a1c798c662137bacb.
- Starting branch commit recorded by the source:
  8c917711c72549c8e9c4e9da50c7b905cdc10032.
- Scope: all statements and proofs in Sections 1–6, including fixed
  negative exponents, the summable regime, the uniform interval
  \(3/4\le s\le5/4\), and every real sequence \(s_N\to1\).

I checked the normalization, summation by parts, complex-power integrals,
Fourier signs, topology of the limiting laws, total-variation convention,
and order of quantifiers independently. In particular, I did not infer
uniformity in \(s\) from a fixed-\(s\) estimate.

The analytic dependency is the already reviewed fixed-character estimate
and exact residual identity in Section 3 of
[K4-adjacent-correlations.md](K4-adjacent-correlations.md). Its
[independent review](K4-correlations-review.md) records the source checks
for the second-derivative and trigamma inputs. The new note correctly
retains their dependence on the fixed base, block length, and Fourier
vector. No stronger uniform analytic input is assumed.

## 2. Fixed real exponents below one

### Normalization, including negative exponents

The source's formula (2.5),
\[
 W_s(N)=\frac{N^{1-s}}{1-s}+O_s(1+N^{-s}),
\]
is valid for every fixed \(s<1\). For \(0\le s<1\), the integrand
\(x^{-s}\) decreases, and the sum–integral error is bounded. For \(s<0\),
it increases, and the error has size \(O_s(N^{-s})\). The latter is
smaller than the main term by a factor \(O_s(1/N)\). Thus negative
weights do not invalidate the normalization argument.

The exact Abel identity (2.6) has the correct sign and both endpoints.
Taking its modulus introduces \(|s|\), so its use does not require the
weights to decrease. Inserting \(S_h(x)=O_{b,r,h}(\sqrt x)\) gives the
following verified unnormalized bounds when \(A\ne0\):

| Fixed exponent | Bound for the weighted numerator |
|---|---|
| \(s<1/2\) | \(O_{b,r,h,s}(N^{1/2-s})\) |
| \(s=1/2\) | \(O_{b,r,h}(1+\log N)\) |
| \(1/2<s<1\) | \(O_{b,r,h,s}(1)\) |

Dividing by \(W_s(N)\) gives precisely (2.7)–(2.8). The constants are
allowed to depend on \(s\), and this dependence is not subsequently
used as though it were uniform.

### The line \(A=0\)

The exact factorial ratio identity (1.8) gives a phase remainder of
size at most \(D_h/(Ln)\), including the small indices. Therefore
\(a_h(n)=n^{it_B}+O_{b,r,h}(1/n)\) is a valid all-index estimate.

The complex sum–integral inequality (2.9) includes the final term
\(f(N)\). For \(f(x)=x^{-s+it_B}\), its derivative has modulus
\(|-s+it_B|x^{-s-1}\), so the stated errors are correct. Both the
factorial-phase remainder and this integral comparison contribute:

- \(O_{b,r,h,s}(N^{-s})\) if \(s<0\);
- \(O_{b,r,h}(1+\log N)\) if \(s=0\);
- \(O_{b,r,h,s}(1)\) if \(0<s<1\).

The lower endpoint in the integral (2.10) is retained. The denominator
\(1-s+it_B\) cannot vanish when \(s<1\), even if \(B=0\). Normalization
therefore gives (2.11)–(2.12), including the displayed \(O_s(N^{-1})\)
error for every fixed negative \(s\).

### Identification and completeness of the laws

The proposed density \((1-s)t^{-s}\) integrates to one on \((0,1)\).
Its Fourier moment is
\[
 (1-s)\int_0^1t^{-s+it_B}\,dt
                 =\frac{1-s}{1-s+it_B}.
\]
This matches the sign and factor in (2.11). Uniformity of the
independent \(U\) annihilates exactly the characters with \(A\ne0\).
Trigonometric approximation then gives weak convergence along every
convergent horizon phase.

The horizons \(\lceil b^{k+q}\rceil\) attain every circle phase. Conversely,
circle compactness identifies every possible weak cluster law. These two
directions establish the claimed complete family, including phase zero
where a particular representative could otherwise be misleading.

For \(r\ge2\), the character \((-1,1,0,\ldots,0)\) distinguishes all
phases, because its coefficient in (2.14) is nonzero. Thus absence of a
global weak limit is proved. For any two different positions \(j,k\),
the nonzero difference-character moment in (2.15) disproves independence,
while the conditional translation of \(U\) proves that each marginal
is uniform. These claims are mutually consistent. For \(r=1\), the
phase dependence disappears and the global limit is uniform.

**Result:** all fixed-\(s<1\) claims pass, including negative \(s\) and
the cases \(A=B=0\) with a nonzero Fourier vector.

## 3. The critical exponent and the summable regime

At \(s=1\), the limiting character is
\({\bf1}_{A=B=0}\), the correct character of progression Haar measure.
For distinct coordinate positions, the two equations
\(p+q=0\) and \(jp+kq=0\) force \(p=q=0\). This verifies pairwise
independence. For \(r\ge3\), the second-difference relation rules out
mutual independence of the whole block.

For fixed \(s>1\), define
\[
 q_N=\frac{\sum_{n>N}n^{-s}}{\zeta(s)}.
\]
On the index space the infinite probability measure is the mixture of
its conditional law on \(n\le N\), with weight \(1-q_N\), and its
conditional tail law, with weight \(q_N\). Its distance from the first
conditional law, under the explicitly stated convention
\(\sup_E|\mu(E)-\nu(E)|\), is \(q_N\). Pushing forward to factorial
phases can only reduce the distance. Thus (2.4) has the correct factor;
there is no missing factor two and no unproved injectivity assumption
on the sequence of phase vectors.

The decreasing integral bound
\(\sum_{n>N}n^{-s}\le N^{1-s}/(s-1)\) is correct. The limit has total
mass one on a countable set, an atom of mass at least \(1/\zeta(s)\)
at the first block, and atomic marginals.

The claim about progression support for \(r\ge3\) also passes. At every
sufficiently large finite \(n\),
\[
 0<\log_b\frac{n+2}{n+1}<1.
\]
The first three coordinates therefore have nonzero second difference
on the circle, so that exact block is outside \(H_r\). Its positive
atomic weight proves that the limiting measure is not concentrated
on \(H_r\). The proof correctly uses exact finite blocks, rather than
replacing them by their limiting progression approximations.

**Result:** the \(s=1\) and \(s>1\) classifications, including the
total-variation and atomic-support assertions, pass.

## 4. Wrapped densities and proximity profiles

With \(a=1-s>0\), periodization of the density
\(aL\exp(aLy)\) on \(y<0\) gives
\[
 w_{b,s}(v)=\frac{aL\,b^{av}}{b^a-1}.
\]
Its integral is one and its positive-exponent Fourier moment is
\(a/(a+2\pi iB/L)\), as in (3.2). The sign agrees with the phase
\(\tau+\log_bT_s\).

For \(r\ge2\), the first two coordinates invert the progression map.
The positive bounded increment density therefore gives the stated
density relative to progression Haar measure and full support on
\(H_r\). No ambient full-dimensional density is asserted when
\(r\ge3\).

The event continuity argument is valid even for a singular block
law: each coordinate is uniform, so each fixed coordinate endpoint
has probability zero. This also covers singleton windows, whose
entire event has measure zero, and saturated windows.

I checked the signs of the arc midpoints and Fourier factors in
(3.7). The first coefficient is nonzero for both lengths strictly
between zero and one. Thus the profile is nonconstant and the
weighted natural frequency has no limit for fixed \(s<1\) in the
nondegenerate case. The factor \(a\) and the tail constant in (3.8)
are correct:
\[
 2\sum_{k>K}\frac1{\pi^2k^2}\frac{aL}{2\pi k}
                  \le\frac{aL}{2\pi^3K^2}.
\]
The source correctly treats this as Fourier truncation error only.

The convergence of the limiting profile as \(s\uparrow1\) in (3.9)
is not used to interchange the two limits \(s\) and \(N\).
The later uniform proof is needed and supplies that step.

**Result:** the wrapped-density and fixed-event assertions pass,
with their stated fixed-parameter scope.

## 5. Uniform estimates on \(3/4\le s\le5/4\)

This is the principal quantifier check for K4.16.

Let \(\delta=s-1\) and \(Y=\log N\). For all parameters in the stated
range, the decreasing positive integrand gives
\[
                W_s(N)=J_s(N)+\epsilon,\qquad 0\le\epsilon\le1.
\]
The formula for \(J_s(N)\) at \(\delta=0\) is the correct continuous
extension. The two normalization inequalities in Lemma 4.1 were
checked separately for both signs of \(\delta\). In particular,
\[
 \frac{N^{-\delta}+1}{J_s(N)}
  =|\delta|\frac{e^{|\delta|Y}+1}{e^{|\delta|Y}-1}
  \le|\delta|+\frac2Y
\]
when \(\delta\ne0\), and its value is \(2/Y\) when \(\delta=0\).
Replacing \(J_s(N)\) by the larger \(W_s(N)\) preserves the bounds.
This is an estimate uniform in both variables, not an asymptotic
expansion requiring \(|\delta|Y\) to be small.

For \(A\ne0\), Abel summation and \(s\ge3/4\) give
\[
 N^{1/2-s}\le1,\qquad
 \int_1^\infty x^{-s-1/2}\,dx
                      \le\int_1^\infty x^{-5/4}\,dx=4.
\]
With \(s\le5/4\), the resulting \(6C\) bound in Lemma 4.2 is correct
and independent of \(s,N\).

For \(A=0\), the complex sum–integral error is bounded using
\(\int_1^\infty x^{-7/4}\,dx=4/3\), while the exact factorial
remainder contributes at most its constant times \(7/3\). Both
estimates are uniform in \(s,N\); only the fixed Fourier vector and
base may affect their constants.

Theorem 5.1 then divides into three exhaustive cases:

| Character case | Verified comparison |
|---|---|
| \(A\ne0\) | A bounded numerator divided by \(W_s(N)\), compared with zero |
| \(A=B=0\) | \(W_s(N)+O_{b,r,h}(1)\), compared with the moment one |
| \(A=0,\ B\ne0\) | The explicit quotient in (5.2), whose denominator has modulus at least \(|t_B|>0\), compared with zero |

In the final case, Lemma 4.1 bounds the numerator after normalization
by a constant times \(|\delta|+1/Y\). In the second case the comparison
is with one, including for nonzero vectors such as \((1,-2,1)\).
Replacing that target by zero would be incorrect, but the reviewed
proof makes no such replacement.

**Result:** the exact uniform statement (5.1) passes. Its constant
may depend on \(b,r,h\), but not on \(s,N\) in the asserted rectangle
of parameters.

## 6. Every triangular sequence \(s_N\to1\)

Every such real sequence eventually lies in \([3/4,5/4]\).
Applying the established uniform estimate to each fixed Fourier
character gives convergence to \({\bf1}_{A=B=0}\) with error
\[
 O_{b,r,h}\left(|s_N-1|+\frac1{\log N}\right)\longrightarrow0.
\]
Finite trigonometric-polynomial approximation then proves weak
convergence to \(\mathcal H_r\). The proof places no restriction on
the sign, monotonicity, rate, or value of \((s_N-1)\log N\).
In particular, approaches from above with that product tending to
infinity are covered.

Formula (5.4) is also correct: for a fixed \(M\), its numerator is
at most \(M\) once \(s_N>0\), and Lemma 4.1 makes the normalized mass
tend to zero. This resolves the apparent conflict with fixed
\(s>1\) atomic limits. The fixed-exponent and triangular-exponent
statements have different orders of quantifiers.

Here \(s_N\) is one exponent applied to all indices within the
\(N\)-th weighted empirical measure. The source does not replace
those weights by \(n^{-s_n}\), which would be a different problem.

The fixed proximity-event limits in (5.5) follow from null
boundaries under progression Haar measure. Pairwise products
are justified, while products over three or more coordinates
are explicitly not asserted in general. No rate for discontinuous
events is inferred from a bound for each fixed Fourier character.

**Result:** Corollary 5.2 and all its stated fixed-event consequences
pass for any real \(s_N\to1\).

## 7. Final review decision and limits

No failed inference, missing endpoint contribution, or incorrect
quantifier was found. No mathematical source edit is requested.

The review supports derived written-proof status for the proposed
K4.15 and K4.16 at the exact reviewed hash. It does not extend the
claims to growing frequencies, growing blocks, a changing base,
shrinking event windows, or the Brocard unit-shift scale. The source
already states these limitations and does not claim an unrestricted
novel theorem or a completed formal verification.
