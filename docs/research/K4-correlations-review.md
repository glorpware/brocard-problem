# Hostile referee review: K4 adjacent correlations

**Result: passed.** No mathematical correction is required for the reviewed
version of the proposed K4.6, K4.7, and K4.9 statements.

- Reviewed on: 2026-12-09.
- Reviewer: OpenAI ChatGPT, independent agent
  `/root/k4_feasibility_referee`; not the author of the reviewed note.
- Reviewed file: `docs/research/K4-adjacent-correlations.md`.
- Reviewed SHA256:
  `a619ff1b2b02df7fe2c145ca1700e3fae39e5daf2a8331e46a874671b721bb49`.
- Scope: the complete written arguments, definitions, boundary cases, Fourier
  signs, fixed-parameter quantifiers, stated source dependence, and the final
  Xu attribution. This review does not certify a Lean implementation or any
  finite computation claim.

The statements are unconditional. They need no abc hypothesis. The review
supports `derived` status for precisely the stated results, provided this
record is attached in the registry. It does not support a stronger error rate
for discontinuous event counts, a growing block length, or a Brocard exclusion.

## 1. Fourier reduction and the phase of the horizon

I independently recomputed the factorial-ratio expansion. For a fixed integer
vector \(h=(h_0,\ldots,h_{r-1})\),

\[
 \sum_jh_j\log_b((n+j)!)
 =A\log_b(n!)+B\log_b n+R_h(n),
 \quad A=\sum_jh_j,\quad B=\sum_jjh_j,
\]

with \(R_h(n)=O_{b,r,h}(1/n)\). The coefficient \(B\) and the indexing
of the inner factorial ratios in (11) and (14) are correct. In particular,
the difference character \((-1,1)\) equals \(\log_b(n+1)\), with leading
term \(\log_b n\); replacing \(n+1\) by \(n\) contributes only the
stated summable logarithmic error.

When \(A\ne0\), the bound on the rational second-derivative correction is
\(C_h/x^2\), and the cutoff \(x\ge4C_h/|A|\) gives both inequalities in
(13). The derivative is continuous and cannot change sign once its absolute
value has the positive lower bound in (13). The second derivative theorem
therefore applies on every dyadic subinterval. Its comparison factor is
fixed, and summing the square-root bounds gives \(O(\sqrt N)\), without
an extra logarithmic factor. The fixed omitted initial segment is harmless.

When \(A=0\), the error from replacing \(e(R_h(n))\) by one is
\(O(1/n)\). The sum--integral comparison in (16) is valid: the integrated
derivative has size \(|t|\log(N+1)\), and changing the upper endpoint from
\(N+1\) to \(N\) costs at most one. Thus

\[
 F_h(N)=\frac{e(B\log_b N)}{1+2\pi iB/\log b}
       +O_{b,r,h}(\log(N+1)/N)
\]

has the correct sign and constant. The \(B=0\) case is included. This
calculation independently determines the positive rotation of the limiting
increment law; no rotation convention from an external paper is being
silently imported.

## 2. Complete cluster-law classification

The proposed random-variable law has Fourier moment zero for \(A\ne0\),
and

\[
 e(B\tau)\int_0^1t^{2\pi iB/\log b}\,dt
 =\frac{e(B\tau)}{1+2\pi iB/\log b}
\]

for \(A=0\). The integral converges absolutely despite the missing value
at \(t=0\). Fourier convergence, uniform approximation of continuous
functions, and unit total mass establish weak convergence for every fixed
block length. No frequency-uniform bound is needed in this passage.

The construction \(N_k=\lceil b^{k+s}\rceil\) realizes every circle phase
for every real \(b>1\). Any repetitions when \(b\) is close to one are
irrelevant: the sequence tends to infinity and is eventually strictly
increasing. For a proposed weak cluster measure, first take a subsequence
converging to that measure and then extract a convergent horizon phase.
The further subsequence has both the same weak limit and the asserted
\(\mu_\tau^{(r)}\) limit. This proves completeness of the cluster set.

For \(r\ge2\), the \((-1,1,0,\ldots,0)\) moment is nonzero and
distinguishes all circle phases. Consequently the nonexistence of a single
weak limit follows, rather than merely a failure of uniform distribution.
For \(r=1\), every law is uniform, as stated.

I checked the wrapped density independently:

\[
 \sum_{k=1}^{\infty}(\log b)b^{s-k}
   =\frac{(\log b)b^s}{b-1}\qquad(0<s<1).
\]

Its Fourier moments agree with the denominator above. Its jump-point value
does not affect the measure. Positivity on the circle proves full support
on the image of \(\Phi_r\). The first two coordinates recover its two
parameters, and the equations in (23) describe exactly that image. For
\(r\ge3\), the support is a proper two-dimensional subtorus. The finite
second difference is nonzero but tends to zero, so the text correctly treats
this as a limiting constraint.

## 3. Proximity events and discontinuous tests

The reflection in the arc endpoints of (27) is correct. If an integer
exponent witnessing arc membership is negative, replacing it by zero does
decrease the distance to \(n!\ge1\); hence the restriction to nonnegative
exponents does not spoil the equivalence. Zero tolerance, saturation at
\((b-1)/(b+1)\), and wrapped arcs are treated correctly.

The use of weak convergence for products of arc indicators is justified
even for the singular block law: each coordinate is uniform, so every
coordinate boundary has measure zero. A singleton coordinate makes the
whole event a null set. A saturated coordinate contributes the whole circle.
Thus (32) applies to all of the stated boundary cases.

The continuity argument for \(P_{b,\mathbf d}^{(r)}(\tau)\) also works.
The change in the product of indicators is bounded by the sum of changes
in its factors. Integrating over the uniform first coordinate bounds each
factor by the measure of the symmetric difference of an arc and its small
translate. The bound tends to zero, uniformly in the second parameter.
Compactness then proves the moving-law statement (33); it is appropriately
stated without an unsupported quantitative rate.

## 4. Convolution, Fourier signs, and nonconstancy

For \(C(v)=\int\mathbf1_I(u)\mathbf1_J(u+v)\,du\), I obtain

\[
 \widehat C(k)=\widehat{\mathbf1_I}(-k)
                    \widehat{\mathbf1_J}(k).
\]

The signs of both midpoint factors in (38) therefore agree with (37).
Taking the moment of \(e(kV_\tau)\) introduces the factor
\(e(k\tau)/(1+2\pi ik/\log b)\), also with the stated sign. The overlap
coefficients are absolutely summable, so the Fourier representation and
term-by-term integration are justified.

The two-sided real series tail is bounded by

\[
 2\sum_{k>K}\frac{1}{\pi^2k^2}
           \frac{\log b}{2\pi k}
 \le\frac{\log b}{2\pi^3K^2}.
\]

Thus (39) has the correct factor of two and power of \(K\). The text
correctly separates this analytic truncation bound from numerical rounding.
The overlap formula (41) also works when \(\ell>1/2\), when both pieces
can contribute; omitting the second piece in that range would be an error,
but it has not been omitted here.

For two strictly nontrivial arcs, the first Fourier coefficient (44) is
nonzero, because both sine factors are positive. Absolute convergence makes
Fourier uniqueness applicable, establishing nonconstancy. Every horizon
phase is accessible, so the cluster set of pair frequencies is exactly the
continuous image of the circle. Its interval description and positive length
in (42) follow. The phase average in (43) is not confused with natural density.
The degenerate tolerance cases correctly fall outside the nonconvergence
theorem.

## 5. Logarithmic weights

The summation-by-parts identity (47) has the correct endpoints. The
\(O(\sqrt m)\) partial-sum bound leaves the convergent majorant
\(\sum m^{-3/2}\), so the weighted Fourier sum is bounded when
\(A\ne0\).

For \(A=0\), the weighted remainder in (48) is absolutely summable.
If \(B\ne0\), the main integral of \(x^{it_B-1}\) is bounded by
\(2/|t_B|\), and its derivative is integrable in absolute value on
\([1,\infty)\). If \(B=0\), the main sum is exactly the harmonic sum.
This gives an error \(O_{b,r,h}(1/H_N)\) at every fixed Fourier vector
and the correct limiting conditions \(A=B=0\).

The character calculation (50) proves pairwise independence for every two
distinct positions. It remains valid when their index difference is not
one; the associated map can be a many-to-one covering while still carrying
uniform probability to uniform probability. The nontrivial second-difference
constraint precludes mutual independence for three or more coordinates.
The passage to fixed arc events again uses the valid null-boundary argument.

## 6. Source checks and numerical sanity checks

The curvature identity was checked against NIST DLMF 5.15.1. The exponential
estimate used in the proof agrees with the independently inspected
Montgomery--Vaughan second derivative theorem (Theorem 16.7, printed p. 8
of the author-hosted *Multiplicative Number Theory II* manuscript). The
review does not depend on a stronger uniform version of that estimate.

The Cai--Hildebrand--Li and Xu paragraphs supply prior-work context. The
note derives its own full block moments, so its conclusions do not depend
on importing a quantitative Xu rate or inferring a block law from a
one-dimensional theorem. No novelty claim is made.

As checks on the Fourier conventions, I independently compared the exact
adjacent character \(e(\log_2(n+1))\) through \(N=100000\) with its
predicted moving moment; the difference was about \(1.36\times10^{-5}\).
I also compared direct overlap-density quadrature with the series (38) for
unequal tolerances in bases two and three, including an arc longer than
one half. They agreed to better than \(6\times10^{-10}\). These ordinary
floating-point checks are sanity checks only: the passed verdict rests on
the written argument above, and they are not certified finite-range evidence
for a `computed` claim.

## 7. Verdict boundaries

No invalid inference was found in the complete proof at the recorded hash.
There are no required corrections. The following restrictions are material
and must remain attached to the claims:

- The base, block length, tolerances, and each Fourier vector are fixed.
- The law for uniform starting indices has phase-dependent subsequential
  limits; its mean over phases is not a natural-density limit.
- The logarithmic law gives pairwise, not full block, independence.
- The Fourier error rates have not been transferred to arbitrary
  discontinuous tests or numerical finite-horizon predictions.
- No assertion about Brocard solutions, effective unit-shift exclusion, or
  machine verification follows from these results.

Later mathematical changes to the reviewed note require corresponding
review of the changes. A subsequent status annotation alone does not alter
the proof reviewed here, but the SHA256 above identifies the exact text that
received this verdict.
