# Independent review of K4.12–K4.14: several bases and joint discrepancy

**Verdict: passed.** No mathematical correction is required for the reviewed
version of K4.12, K4.13, or K4.14.

- Reviewed on: 2026-12-09.
- Reviewer: OpenAI ChatGPT, independent agent `/root/branch_audit`; not the
  author of the reviewed note.
- Reviewed source: [K4-multiple-bases.md](K4-multiple-bases.md).
- Reviewed SHA-256:
  `3e72f6bfd740c509dc956bb378763336b2e2475ab13dc2b4f6ca1f1b613499fc`.
- Scope: the entire written argument, including the explicit constants,
  integer cutoffs, Fourier multiplicities, subgroup identification, endpoint
  conventions, fixed-parameter quantifiers, and examples.

This review supports `derived` status for precisely the stated claims.
K4.12 and K4.13 are unconditional. K4.14 is an implication from the explicit
Diophantine lower bound (6.1), with the stated unconditional real-base
example. None of these claims uses abc. This review does not certify a Lean
implementation, a numerical count, or a stronger quantitative theorem than
the one written in the reviewed source.

## 1. Inspected analytic inputs and the constant 40

I inspected [Arias de Reyna, arXiv:2407.02094v1, Lemma 5](https://arxiv.org/html/2407.02094v1),
including its hypotheses and proof. Its second-derivative estimate is the
one stated in (2.3): a positive lower bound and upper bound for the second
derivative, an interval of length at least one, and the explicit coefficient

\[
 A=\frac2{\sqrt\pi}\left(1+\sqrt{1+3\pi/8}\right)<3.
\]

I also inspected Theorem E.4 and Theorem F.10 in the
[author-hosted Montgomery–Vaughan manuscript](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf),
including the displayed formulas on printed pages 363 and 410–411. The
degree, mean-error, pointwise-majorant, and product-minorant statements
used in the note agree with those inputs. The trigamma input is
[DLMF 5.15.1](https://dlmf.nist.gov/5.15#E1); its application to
\(\log\Gamma(x+1)\) and the elementary integral comparisons in (2.2)
give the displayed positive curvature bounds.

For Lemma 2.1, I independently checked every dyadic endpoint. The blocks
\(M<n\le\min(2M,N)\), with \(M\) a power of two below \(N\), partition
\(2,\ldots,N\) without overlaps. Every nonempty block has integer length
at least one. On its real interval, \(x+1\le2M+1\le3M\), so the lower
curvature parameter \(t/(3M)\) is valid; the upper parameter \(t/M\) is
also valid. Complex conjugation correctly handles negative \(\beta\).

The resulting block bound is

\[
 3\sqrt{3M/t}\,(t+2)
 \le6\sqrt3\bigl(\sqrt{tM}+\sqrt{M/t}\bigr).
\]

The dyadic geometric series produces the multiplier
\(6\sqrt3/(1-2^{-1/2})\), without a factor \(\log N\). Adding the
\(n=1\) term costs at most \(1/2\) in this multiplier because
\(\sqrt{tN}+\sqrt{N/t}\ge2\). The safe constant 40 can be verified
without rounded numerical arithmetic: \(\sqrt3<7/4\) and
\(2^{-1/2}<5/7\) give

\[
 \frac{6\sqrt3}{1-2^{-1/2}}+\frac12
 <\frac{147}{4}+\frac12<40.
\]

The case \(N=1\) is immediate. Thus the bound is valid for every nonzero
real coefficient, including very small coefficients for which the displayed
estimate is only a trivial upper bound. This uniform dependence is sufficient
for the growing Fourier cutoffs used later.

## 2. K4.12: the exact subgroup and its Haar probability

The theorem fixes a finite integer \(r\ge1\) and bases \(b_i>1\). Its
relation lattice concerns the reciprocals \(a_i=1/\log b_i\), not the
logarithms themselves. Clearing denominators in a rational basis gives
\(a=M\gamma\), with an integer matrix of rank \(q\) and a vector of
rationally independent real numbers. At every nonzero integer frequency
\(k\), the coefficient \(k\cdot\gamma\) is nonzero, so Lemma 2.1 and
the multidimensional Weyl criterion establish uniform distribution on
\(\mathbb T^q\).

The equality \(\Lambda_a=\ker_{\mathbb Z}(M^{\mathsf T})\) follows
from precisely that rational independence. I checked the image argument
separately: Smith normal form uses invertible integer changes of coordinates
on the two tori; every nonzero diagonal entry acts surjectively on a circle.
Consequently the image is, in those coordinates,
\(\mathbb T^q\times\{0\}^{r-q}\). Its annihilating characters are
exactly the transformed integer kernel. This proves that the image equals
the stated \(H_a\), is connected, and has dimension \(q\). There is no
unaccounted finite component.

The pushforward of uniform probability is invariant under every translation
in that image, because such a translation has a lift to \(\mathbb T^q\).
It is therefore Haar probability. The resulting independence criterion is
correct: the limit is full product uniform measure exactly when the
reciprocal logarithms are rationally independent. For a relation character,
the empirical Fourier moment is exactly one at every finite \(N\); for
every other fixed character it is \(O_{h,a}(N^{-1/2})\).

The passage to arc boxes is valid even when the joint Haar measure is
singular in the ambient torus. Each row of \(M\) is nonzero because
\(a_i>0\), so each individual coordinate has uniform marginal. Every
coordinate boundary hyperplane therefore has Haar measure zero. This also
handles singleton, empty, full-circle, and closed-endpoint cases. The
relative-proximity arc has the correct reflected endpoints. For factorials
\(n!\ge1\), any negative integer exponent witnessing proximity can be
replaced by exponent zero without increasing the distance, as required by
the nonnegative-exponent convention.

The three-real-base example is also correct. The reciprocal vector
\((1,\sqrt2,1+\sqrt2)\) has an exact three-coordinate relation and no
two-coordinate relation. Its limit is \((U,V,U+V)\), with uniform
independent \(U,V\). The stated triple probability is the triangle area
\(\tfrac12(1/4)^2=1/32\), whereas the product of the three marginal
probabilities is \(1/64\). The note properly confines this example to
the specified real bases and draws no conclusion about reciprocal-log
independence for the integer triple \(2,3,5\).

## 3. The finite box inequality and endpoint conventions

For Theorem E.4, the degree is at most \(H\), the one-sided integral
errors equal \(\delta=1/(H+1)\), and the majorant is nonnegative.
The triangle inequality for Fourier coefficients gives

\[
 |\widehat T^\pm(k)|\le\frac1{\pi|k|}+\delta
 \le\frac2{|k|}\quad(0<|k|\le H),
\]

with the zero coefficient at most two in absolute value. The constants for
empty and full arcs meet the same requirements.

I expanded the two-coordinate minorant independently. With
\(U_i=u_i+d_i\), \(L_i=u_i-v_i\), and all \(d_i,v_i\ge0\), it equals

\[
 u_1u_2-d_1d_2-v_1U_2-v_2U_1\le u_1u_2.
\]

Its constant coefficient is
\(\ell_1\ell_2-\delta(\ell_1+\ell_2)-3\delta^2\); the majorant's
constant coefficient is
\(\ell_1\ell_2+\delta(\ell_1+\ell_2)+\delta^2\). Both errors are
bounded by \(5\delta\). Each separated product has coefficient at most
\(4/r(h)\), so the three-term minorant has coefficient at most
\(12/r(h)\). This verifies both constants in (4.2).

The Fourier sum includes the full signed square of frequencies and both
axes. Its weight is exactly

\[
 W_H=\left(1+2\sum_{k=1}^H\frac1k\right)^2-1.
\]

No additional factor of two is needed in the subsequent bounds. For a
finite sample, endpoints can be moved toward a prescribed arc from the
appropriate sides so that inclusion or exclusion of boundary sample points
is correct and the lengths converge. Singleton arcs are obtained by
decreasing closed arcs. The same bound survives these limits, so its use
for all recorded endpoint conventions adds no error term.

## 4. K4.13: elementary separation and logarithmic rate

The hypothesis is multiplicative independence of two fixed integer bases
at least two. For a nonzero frequency in the square of radius \(H\), the
constructed integers \(A,B\) are distinct and no larger than
\(Q^H\), where \(Q=b_1b_2\). Direct integration gives

\[
 |\log(A/B)|\ge\frac{|A-B|}{\max(A,B)}\ge Q^{-H}.
\]

Division by \(L_1L_2>0\), together with the elementary upper triangle
bound, gives exactly (5.4). This does not assume an effective theorem on
linear forms in logarithms. Multiplying the exponential-sum constant 40
by the box-inequality constant 12 gives 480 in (5.1). All positive integer
\(N,H\) are covered, and taking the minimum with one is valid.

For \(N\ge Q^2\), the proposed integer cutoff
\(H=\lfloor\log N/(2\log Q)\rfloor\) is at least one and satisfies

\[
 \frac5{H+1}\le\frac{10\log Q}{\log N},\qquad
 Q^{H/2}\le N^{1/4}.
\]

The remaining term is bounded by a constant depending on the two bases
times \((1+\log\log N)^2\) times
\(\sqrt{\log N/N}+N^{-1/4}\); it is \(o(1/\log N)\).
The small-\(N\) range is retained through the original finite estimate.
Thus the asymptotic rate and the completely explicit finite bound have
the stated scopes.

The proximity corollary includes zero tolerance, saturation, and closed
endpoints. For \(d\ge1\), exponent zero always works because
\(n!-1\le n!\). Uniformity in the two arc choices permits a single pair
chosen at each horizon. The note correctly does not infer a theorem for
independently changing tolerances at every index from that uniformity.

## 5. K4.14: hypothesis, cutoff, and logarithmic exponent

The lower bound (6.1) is quantified over every nonzero integer frequency,
with specified \(c>0\), \(\kappa\ge1\), and fixed real bases greater
than one. It excludes exact resonance. At frequencies at most \(H\), it
gives \(|\beta_h|\ge cH^{-\kappa}\). The inequality
\(H^{1/2}\le H^{\kappa/2}\) then proves (6.2) with the recorded
\(B_*\). This reasoning uses all the stated restrictions on \(c\) and
\(\kappa\).

I checked the explicit threshold and logarithmic powers in (6.3). With
\(p=\kappa+2\), \(L=\log(2N)\), and
\(t=(N/L^4)^{1/p}\), the inequality \(N\ge L^4\) holds for
\(N\ge10000\): it holds at 10000 because \(\log20000<10\), and
\(N/(\log(2N))^4\) is increasing thereafter. Hence
\(H=\lfloor t\rfloor\ge1\). Also \(H+1>t\), \(H\le t\le N\),
and

\[
 W_H\le(3+2\log H)^2\le25L^2.
\]

The constants and exponents therefore combine as

\[
 480\cdot25=12000,\qquad
 N^{-1/2}t^{\kappa/2}L^2=N^{-1/p}L^{4/p}.
\]

Adding the first term \(5/t\) gives precisely
\((5+12000B_*)N^{-1/(\kappa+2)}(\log(2N))^{4/(\kappa+2)}\).
The finite bound, cutoff, and displayed power of the logarithm are correct.

For the example \((e,\exp(1/\sqrt2))\), the integer norm
\(h_1^2-2h_2^2\) is nonzero for every nonzero integer vector. Its
absolute value is at least one, while the conjugate factor is at most
\((1+\sqrt2)\|h\|_\infty\). This proves the claimed hypothesis with
\(c=(1+\sqrt2)^{-1}\), \(\kappa=1\), and gives the stated
unconditional rate for that particular real-base pair. The source does
not claim to have established those constants, or an analogous polynomial
lower bound, for the integer pair \(2,3\).

## 6. Verdict boundaries

No invalid implication, quantifier change, endpoint omission, or numerical
constant error was found at the recorded hash. There are no required
corrections. The following limits are part of the passed result:

- The number of bases and their values are fixed before the limiting
  statements; no uniform rate over all real-base families is asserted.
- Pairwise independence does not establish independence of a larger
  family. The criterion remains rational independence of reciprocal
  logarithms.
- The polynomial rate retains its explicit Diophantine hypothesis.
- Fixed-box discrepancy does not alone give an index-varying tolerance
  theorem.
- These results provide no exclusion of Brocard solutions and contain no
  claim of research novelty or machine verification.

Subsequent mathematical changes require a corresponding review. A status
annotation alone does not change the arguments, but the SHA-256 above
identifies the exact full text reviewed here.
