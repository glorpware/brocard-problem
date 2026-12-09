# Hostile referee review: quantitative adjacent-pair laws

**Result: passed.** The uniform rectangle estimate, the stated
horizon-dependent shrinking-window consequences, and the complete normalized
cluster interval follow from the hypotheses and primary analytic inputs
identified in the note. No required mathematical correction was found.

Reviewed on 2026-12-09 by OpenAI ChatGPT, independent agent
`/root/k4_feasibility_referee`. The reviewer did not author the note. The
review concerns written mathematics and source attribution; it is not a
Lean-kernel verification and uses no finite computation as proof of the
asymptotic statements.

## 1. Reviewed artifact and literature inputs

The reviewed file is `docs/research/K4-quantitative-pairs.md`, with SHA256

```text
a3830c12d95c93157bf992a75ef7c66cc3d4bba7579fafdeaa062845406bac27
```

The reviewer read the complete file, including its endpoint conventions,
small-window transition, cluster-set argument, and explicit limitations.
The proposed claims covered are K4.10 and K4.11 as mapped in its Section 8.

The required external statements were also independently inspected in
[NIST DLMF 5.15.1](https://dlmf.nist.gov/5.15#E1) and the
[Montgomery–Vaughan author-hosted manuscript](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf):
Theorem 16.7, printed p. 8; Theorem E.4, printed p. 363; and Theorem F.10,
printed pp. 410–411. The trigonometric coefficient bounds and product
minorant used in the draft are valid consequences of those inputs, with an
independent direct verification included in the draft.

## 2. Target measure and the resonant Fourier moments

The exact identity
\(x_{n+1}=x_n+\log_b(n+1)\) gives the phase
\((h+k)x_n+k\log_b(n+1)\). This fixes the positive sign of the horizon
phase. For the proposed target law
\((U,U+\tau+\log_b T)\), integration over \(U\) annihilates precisely the
frequencies with \(h+k\ne0\). On \(h=-k\), the remaining moment is

\[
 \frac{e(k\tau)}{1+2\pi i k/\log b}.
\]

The stated density is also correct. Periodizing the density
\((\log b)b^y\) on \(y<0\) yields
\(w_b(s)=(\log b)b^s/(b-1)\), for \(0\le s<1\). Consequently the joint
density is \(w_b(\{v-u-\tau\})\), with lower and upper bounds
\(m_b=(\log b)/(b-1)\) and \(M_b=b(\log b)/(b-1)\). Bounds on this
density are needed only almost everywhere; changing its value on a jump
line has no effect on any measure or integral in the proof.

The target is not the independent product law. The proof correctly retains
all resonant moments as part of the main term.

## 3. Uniform control of nonresonant frequencies

The derivative computation in (23) is correct, including the negative
second derivative of the logarithmic shift. At
\(x\ge\max(1,4|k|/|h+k|)\), the perturbing term has magnitude at most
one half of the stated lower bound for the trigamma term. Therefore the
curvature has the sign of \(A=h+k\) and lies between
\(|A|/(4Lx)\) and \(5|A|/(4Lx)\), where \(L=\log b\).

On each dyadic interval the curvature ratio is at most ten, independent
of \(h,k,N\). The second derivative theorem therefore gives the stated
uniform sum

\[
 O_b\!\left(\sqrt{|A|N}+\sqrt{N/|A|}
                         +1+\frac{|k|}{|A|}\right).
\]

The last term accounts for the complete frequency-dependent discarded
initial segment. If that cutoff lies beyond the observation horizon, the
same term covers the entire sum, with an absolute constant. Thus the
estimate has no unstated restriction relating the Fourier cutoff to \(N\).
Dyadic endpoint terms are absorbed within each block estimate, and the
geometric sum of square roots is \(O(\sqrt N)\), with no extra logarithm.

The reviewer specifically checked that the initial-index term was not
mistakenly treated as a frequency-independent constant before summation.
It is retained and summed in (37)–(38).

## 4. Resonant line and the shift by one factorial

On \(h=-k\), the sample moment is exactly
\(N^{-1}\sum_{n=1}^N(n+1)^{it_k}\). The comparison of
\(\sum n^{it}\) with \(\int_1^{N+1}x^{it}\,dx\) has error at most
\(|t|\log(N+1)\), by integrating the derivative magnitude \(|t|/x\).
Changing the integral's upper endpoint to \(N\) and removing its lower
endpoint costs at most two. The shift from \(n\) to \(n+1\) costs at most
another two.

The resulting bound
\([4+|t_k|\log(N+1)]/N\) is therefore valid for every frequency, including
frequencies growing with \(N\). The target horizon is \(\log_b N\), while
the last observed factorial is \((N+1)!\); the proof accounts correctly
for this distinction.

## 5. Rectangle approximation against a bounded density

The Selberg-polynomial coefficient estimate in (11) follows from the
one-sided \(L^1\) errors and is valid for both signs. The product minorant

\[
 Q^-=L_IU_J+U_IL_J-U_IU_J
\]

is valid even when the lower polynomials are negative. The expansion in
(14) proves this directly. In contrast, taking their product alone would
not suffice; the draft does not make that error.

The integral gap between the product majorant and minorant is at most
\(8/(H+1)\). Multiplication by the target density bound \(M\) therefore
controls either approximation error against that target. The remaining
term is a finite Fourier sum with coefficients bounded by
\(12/[r(h)r(k)]\). Its zero-frequency term vanishes because both measures
have mass one. This proves (9) with precisely its stated hypotheses.

The extension to full and empty arcs is immediate from constant
polynomials. Singletons follow from decreasing closed arcs, and open or
half-open arcs from increasing closed subarcs. Continuity of finite
measures preserves the uniform bounds; coordinates can be limited
successively if different endpoint approximations are required. Wrapped
arcs cause no additional factor.

## 6. Frequency summation and the logarithmic exponent

The improved logarithmic factor in the final estimate is justified by
keeping the dependence on \(|h+k|\) before summing. The elementary
inequality
\(\sqrt{|h+k|}\le\sqrt{|h|}+\sqrt{|k|}\) gives

\[
 \sum_{|h|,|k|\le H}
 \frac{\sqrt{|h+k|}}{r(h)r(k)}
 =O(\sqrt H\log(2H)).
\]

The inverse square-root term contributes at most
\(O(\log^2(2H)/\sqrt N)\), which is absorbed using
\(\log(2H)=O(\sqrt H)\). The discarded initial segments contribute
\(O_b(\log^2(2H)/N)\), because for each fixed \(h\) the nonzero values
of \(|h+k|\) have a harmonic sum bounded by twice the harmonic sum through
\(2H\). The resonant line contributes
\(O_b((1+\log(2N)\log(2H))/N)\).

These computations validate the complete cutoff estimate (33). Choosing
\(H\) of size \(N^{1/3}/(\log(2N))^{2/3}\) gives

\[
 D_N^{\mathrm{pair}}
 =O_b\!\left(N^{-1/3}(\log(2N))^{2/3}\right).
\]

The base is fixed throughout, and the implicit constant is not numerically
evaluated. The draft states these limitations accurately.

## 7. Shrinking windows and their quantifiers

The exact logarithmic window equivalence includes nonnegative integer
power exponents, equality endpoints, zero tolerance, and saturation. Its
application to a rectangular event is valid with independently chosen
exponents for the two factorials.

The target density lower bound gives
\(P_{b,d_0,d_1}(\tau)\ge m_b\ell(d_0)\ell(d_1)\). This is sufficient to
divide the uniform absolute discrepancy by the main term under condition
(48). For the common tolerance \(cN^{-\alpha}\), the area is of order
\(N^{-2\alpha}\), so the asserted relative asymptotic holds for
\(0<\alpha<1/6\). The more general condition
\(\alpha_0+\alpha_1<1/3\) for two positive power exponents is also correct.
The borderline equality is properly excluded by the logarithmic loss.

The tolerance is fixed across all starting indices at each horizon. The
draft repeatedly distinguishes this from a tolerance changing with the
summation index, and does not infer a theorem about the latter. For power
tolerances with a large coefficient, all asymptotic statements apply after
the tolerance has entered the declared nonsaturated range; no statement
about the finitely many earlier horizons is required.

## 8. Density jump and complete cluster interval

For two identical arcs the midpoint cancels, and the unwrapped difference
of their coordinates has triangular weight \(\ell-|y|\). This proves the
exact integral (53), also for a wrapped arc. Away from the density jump,
the derivative bound \(|w_b'|\le LM_b\) gives the uniform error
\(LM_b\ell/3\) claimed in (54).

Near the jump, the sign is important: for \(z<s=\theta/\ell\), the
argument \(\ell(z-s)\) is negative, so its periodic density tends to
\(M_b\); for \(z>s\), it tends to \(m_b\). The transition is therefore
the increasing function
\(m_b+(M_b-m_b)F_\triangle(s)\), with midpoint
\((m_b+M_b)/2\). The expansion is uniform for bounded \(s\), and the
draft correctly avoids a point-density approximation uniform across the
jump.

The full cluster-set assertion is valid for every sequence of shrinking
lengths satisfying the stated area condition. Fixed nonzero phase limits
are reached along \(N_j=\lceil b^{j+t}\rceil\), and their values fill
\((m_b,M_b)\). The lower and upper density bounds exclude any cluster
value outside \([m_b,M_b]\); boundedness and closedness of the cluster
set supply both endpoints. Along \(\lceil b^j\rceil\), the phase error is
\(O_b(1/N_j)\), which is negligible relative to the window length under
the assumed area condition, giving the midpoint limit.

Finally, multiplying by
\(\ell_N^2N^{2\alpha}\to4c^2/L^2\) gives exactly the interval in (60).
In particular there is no constant leading coefficient over all horizons,
although the relative approximation by the moving profile is valid.

## 9. Scope of the pass

The written proofs support K4.10 and K4.11 as explicitly stated, including
their finite-cutoff bounds, endpoint conventions, and window-size
hypotheses. They do not prove an optimal rate, an explicit finite-horizon
error constant, a theorem for tolerances varying within the sum, a growing
block-length result, or any new exclusion for the Brocard equation. The
draft makes none of those stronger claims.
