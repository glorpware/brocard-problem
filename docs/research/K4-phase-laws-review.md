# Independent review of the K4 factorial-phase proofs

**Verdict: PASS.** No mathematical correction is required for the reviewed
statements K4.1, K4.2, K4.3, and K4.5, with the hypotheses and limitations
given in the reviewed document.

Review date: 2026-12-09.

Reviewed document:
[K4-factorial-phase-laws.md](K4-factorial-phase-laws.md).

SHA-256 of the reviewed bytes:

    f2151a1b6ad35ccffced1e0d5b6fb482e86d42a85d958417fda041362a0e66a8

This is an independent AI mathematical review. The reviewer did not write or
modify the reviewed proof. The reviewer separately wrote the companion
adjacent-correlation note, which is not assessed by this report. This is a
review of written mathematics and source compatibility, not a Lean build,
axiom audit, human review, or certification of the K4.4 finite computations.

## 1. Statements covered

| Claim | Scope checked | Decision |
|---|---|---|
| K4.1 | Fixed relative tolerance, all real fixed bases \(b>1\), endpoint conventions, saturation | Pass |
| K4.2 | Normalized interval discrepancy \(O_b(N^{-1/3})\), via a reusable curvature lemma | Pass |
| K4.3 | Qualitative joint distribution for two fixed bases with irrational logarithm ratio | Pass |
| K4.5 | A tolerance \(c n^{-\alpha}\) varying with the individual factorial index, including its main term, error, and range | Pass |

The base, and the parameters \(c,\alpha\) where present, are fixed before
taking \(N\to\infty\). The dependence of the constants on these parameters is
necessary and is retained in the document. No abc hypothesis is used.

## 2. Source verification

The following inputs were independently checked against the primary sources:

- [NIST DLMF 5.15.1](https://dlmf.nist.gov/5.15.E1) supplies the exact
  positive trigamma series used in Lemma 2.1.
- [Montgomery--Vaughan, Multiplicative Number Theory II](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf),
  Theorem 16.7, printed p. 8 (PDF page 18), has the derivative hypotheses and
  parameter dependence stated in (1.2), including the negative-derivative
  version by conjugation. Theorem F.3, printed p. 396 (PDF page 406), gives
  the arc-uniform Erdős--Turán inequality in (1.3). Theorem F.5, printed
  p. 405 (PDF page 415), provides the required torus Weyl criterion.
- Theorems 1 and 3 of
  [Diaconis's original article](https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/197/benford/Diaconis_DistrLeadingDigitsAndUnifDistrMod1.pdf)
  were visually checked on printed pp. 74--75. They support the stated
  historical context. The new proof does not depend on importing a
  general-base conclusion from Diaconis.

The manuscript explicitly states the external estimates it uses. The
applications do not omit a monotonicity requirement: the inspected second
derivative theorem requires the displayed two-sided derivative bounds, and
does not impose a separate monotonicity hypothesis.

## 3. Curvature and discrepancy audit

### Exact curvature bound

The sum--integral comparison in Lemma 2.1 is valid. In particular,
\[
 \sum_{k\ge0}(x+1+k)^{-2}
     \le (x+1)^{-2}+(x+1)^{-1}
     \le x^{-1}.
\]
The last comparison reduces to
\((x+1)^2-x(x+2)=1\ge0\). The lower bound follows by integrating the
positive decreasing summand. Positivity of \(\log b\) is used correctly.

### Uniform exponential-sum lemma

In Lemma 2.2, on a dyadic block of scale \(M\), the phase \(hF\) has
curvature between \(hc_1/(2M)\) and \(hc_2/M\). The comparison factor
\(2c_2/c_1\) is fixed. The resulting block bound
\[
 O\bigl(\sqrt{hM}+\sqrt{M/h}\bigr)
\]
therefore has a constant independent of \(h,M,N\). The geometric dyadic
sum has order \(\sqrt N\), with no additional logarithmic factor.

The fixed initial segment caused by \(x_0\) is harmless even when its values
are assigned arbitrarily. Its exponential-sum contribution is bounded by
its length, uniformly in \(h\); this is absorbed in (2.3). The estimate
remains valid when \(h\) is large, even where it ceases to improve the
trivial bound.

Substitution into Erdős--Turán gives precisely
\[
 O\left(H^{-1}+\sqrt{H/N}+N^{-1/2}\right),
\]
using a convergent \(h^{-3/2}\) sum and an \(O(\sqrt H)\)
\(h^{-1/2}\) sum. The choice \(H=\lfloor N^{1/3}\rfloor\) is valid for
all \(N\ge2\) and yields the asserted normalized discrepancy.

### Endpoint and fractional-part consequences

The proof does not assume that there are no repeated phase values or exact
integer hits. Shrinking an enclosing arc gives the singleton bound (2.7).
Changing open or closed endpoints changes a count by at most the
corresponding endpoint counts, so the same order of error survives.

Integrating the uniformly controlled interval counts gives (2.8).
The identity
\(\{F(n)\}=\int_0^1{\bf1}_{\{F(n)\}>t}\,dt\) is exact, including
\(\{F(n)\}=0\). Thus the use of a discontinuous fractional-part function
introduces no unaddressed assumption.

## 4. Fixed-window audit

For \(0\le d<1\), taking logarithms of the positive window is valid.
The signs and order of both endpoints in (3.4) and (3.5) are correct.

Allowing all integer exponents during the circle reduction does not change
the original event with nonnegative exponents. The upper endpoint in (3.4)
is nonnegative; any interval containing a negative integer and having that
upper endpoint also contains zero.

The projected interval is one closed circle arc when its length is less
than one, a singleton when \(d=0\), and the entire circle when its length is
at least one. The transition at
\[
                  d=(b-1)/(b+1)
\]
is exact, including equality. In particular, the argument does not add
overlapping arcs as if they were disjoint. The case \(d\ge1\) is
independently covered by exponent zero.

Uniformity of the error over \(0\le d<1\) follows from the uniform
arc discrepancy and uniform endpoint bound. This includes \(d=0\);
the stronger finite-equality observation for integer bases is correct but
is not required for the theorem.

## 5. Moving-window audit

This is the most substantial inference checked in the review. A discrepancy
bound for a fixed arc cannot simply be substituted into a sequence of
different arcs without further work. The document instead uses a valid
endpoint-phase argument.

### Derivatives and the cutoff

Writing \(u=cx^{-\alpha}\), independent differentiation gives
\[
 u'=-\alpha u/x,\qquad
 u''=\alpha(\alpha+1)u/x^2,
\]
and hence exactly (4.6):
\[
 (\log_b(1+su))''
   =\frac{s\alpha u(\alpha+1+su)}
           {x^2(1+su)^2\log b}.
\]
This identity was also corroborated symbolically for \(s=-1\) and \(s=1\);
in each case the simplified difference was zero. The written derivative
calculation, rather than that symbolic check, is the mathematical
justification.

The bound (4.7) follows from \(u\le1/2\). The second inequality in
(4.8) makes its magnitude at most \(1/(4x\log b)\).
Combined with the factorial curvature, this proves both inequalities in
(4.9). Such a fixed integer \(n_0\) exists for every fixed
\(b>1,c>0,\alpha>0\), since the quantities used to define it are monotone
in the required directions.

The first condition in (4.8) makes the interval width strictly less than
one, because \(\tau_b/2<\tau_b\). It also gives
\((1-u(n))n!\ge n!/2\ge1\) for \(n\ge n_0\ge2\).
Thus the interval contains at most one nonnegative integer, and its integer
count is precisely the event indicator. Any initial indices with
\(cn^{-\alpha}\ge1\) are excluded from the logarithmic formula and included
only in a finite count, as required.

### Counting and the main error

The integer-count identity (4.10) is correct for all real \(L\le U\).
The lower-endpoint integer correction is essential and is included.
It covers, in particular, a degenerate integer interval and equality at
either endpoint.

Both endpoint phases satisfy the same curvature hypothesis. Their
fractional-part sums are individually the common main term
\((N-n_0+1)/2\) plus \(O(N^{2/3})\). Subtracting them cancels those
main terms. The lower-endpoint hits also have size \(O(N^{2/3})\) by
the singleton bound. Consequently (4.2) follows with one
\(O_{b,c,\alpha}(N^{2/3})\) error. No independence of the two phases
is assumed or needed.

### Parameter range and asymptotics

The Taylor expansion has a uniform cubic remainder on \(0\le u\le1/2\).
For \(0<\alpha<1/3\), the two contributions to the error are exactly
of the stated orders \(N^{2/3}\) and \(N^{1-3\alpha}\).
Both are \(o(N^{1-\alpha})\); this proves the claimed leading constant
and asymptotic.

For \(1/3\le\alpha<1\), the cubic-remainder sum is bounded or logarithmic.
Equation (4.12) is valid but no longer implies an asymptotic, as the
document states. The descriptions at \(\alpha=1\) and \(\alpha>1\)
refer only to the width sum; no finiteness conclusion is drawn from an
error larger than that sum.

For the one-sided windows, the same count identity applies. Their logarithms
have a quadratic remainder, whose sum is still
\(o(N^{1-\alpha})\) in the stated range. Exact equality at \(n!\)
is controlled by the singleton estimate and does not change the leading
constant. Thus (4.13) and its lower-side counterpart pass as well.

## 6. Two-base audit and scope

For a nonzero integer frequency pair, the coefficient
\[
        \beta=h_1/\log b_1+h_2/\log b_2
\]
can vanish only if the logarithm ratio is rational. The algebra and the
equivalence with a common positive integer power are correct for real
bases greater than one.

For each fixed nonzero \(\beta\), the same curvature argument proves
the exponential-sum estimate in (5.2), with its necessary dependence on
\(\beta\). The torus Weyl criterion therefore applies. Products of closed
circle arcs are continuity sets for uniform torus measure; singleton and
saturated arcs are handled correctly.

The document does not incorrectly promote this qualitative result to a
uniform joint discrepancy bound. It explicitly notes small mixed
frequencies, does not assert joint shrinking-target asymptotics, and does
not infer joint independence of three bases from pairwise absence of common
powers. It also distinguishes cross-base frequencies at one index from
independence between different factorial indices.

The final limitations concerning a \(1/n!\) relative window, varying square
bases, and unions over unbounded base sets are correct. None of the four
reviewed statements implies the Brocard classification.

## 7. Disposition

No failed inference, missing hypothesis affecting the stated conclusions,
or required proof correction was found in the hashed version.

This report supplies an independent written-proof review for the four
identified statements. It supports their promotion to **derived** once the
repository records the review and the proof's sources and dependencies.
It does not support a **formalized** status or a **computed** status.

Changes to mathematical hypotheses, formulas, or proof arguments after the
reviewed hash require further review. A later header-only change recording
this review should be identified explicitly as such rather than treated as
a new mathematical proof version.
