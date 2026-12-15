# Independent mathematical review of E6

Date: 2026-12-09. Reviewer: ChatGPT subagent hostile_math_review, started
with no authoring conversation history. The reviewer did not edit the proofs.

**Verdict: E6.1–E6.4 and E6.6 pass.** No invalid inference was found.
The arguments are unconditional. This review checked the written proofs,
relevant source statements, auxiliary Lean scope, and initial rational group
calculations. It did not independently repeat Mordell–Weil saturation or
review the entire finite computation.

## E6.1 — Passed, with the stated database dependency

Doubling at each root $0,6,-6$ has the correct signs. Nontorsion rules out
infinity and two-torsion at a nonzero multiple, so all three root differences
are positive rational squares.

The converse half has nonzero denominator by positivity. In the notation
of the proof,

$$
(a+c+d)(S-a^2)-T=acd,
$$

so the displayed point $V$ doubles to $(a^2/b^2,acd/b^3)$.
For $(a,b,c,d)=(5,2,1,7)$, $V=(18,72)$ and $2V=-Q$. This agrees
with uniqueness up to the sign of the ordinate.

The [LMFDB curve page](https://www.lmfdb.org/EllipticCurve/Q/576/c/3)
records the exact model, full group, and generators used in the proof.
The [underlying data](https://www.lmfdb.org/EllipticCurve/Q/data/576.c3)
records rank bounds $[1,1]$, and the
[reliability page](https://www.lmfdb.org/EllipticCurve/Q/Reliability)
supports the stated provenance. Direct addition confirms $G+(0,0)=P$,
so $2E(\mathbb Q)=\mathbb ZQ$. The parity and recurrence-primitivity
arguments are valid.

Rank one and the existence of $G$ alone would not establish a full
generator. The proof correctly uses, and discloses, the stronger database
input.

## E6.2 — Passed

[Nowroozi–Siksek, Proposition 5 and its following paragraph](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13135)
give strong divisibility and exact valuation lifting at odd primes,
and at $2$ when $a_1$ is even. Here $a_1=0$; this statement does not
require good reduction.

Independent rational addition confirms $b_1=2$, $b_2=140$,
$b_3=2639802$, and $v_3(b_3)=1$. These suffice for the bad-prime
ranks. At good primes the rational two-torsion is intact and the
doubling image has cardinality $\operatorname{card}E(\mathbb F_p)/4$. The lcm formula
follows with the correct treatment of zero required valuation.
No step assumes every initial valuation is one.

## E6.3 — Passed

The coprimality of $\rho_p$ and its accompanying $p$-power justifies
combining their separate divisibilities into $n!$. The absorption
lemma $m\le n/2\Rightarrow m\mid n!/\mathcal P(n)$ is valid prime
by prime. Hasse supplies the rank bound for $p\ge7$, and the separate
calculation at $5$ is sufficient. The bad primes contribute exactly
the stated extra factor $3$. The sufficient condition for equality
is correct.

The asymptotic upper estimate uses the prime number theorem; the
exact divisibility statements do not.

## E6.4 — Passed

The explicit canonical-height normalization agrees with
[Milne, IV Theorem 4.7 and Proposition 4.9](https://www.jmilne.org/math/Books/ectext6.pdf).
The bounded error is uniform over all positive multiples.

The proof correctly sums distinct mandatory prime-power divisors.
Negative individual lower bounds only weaken the sum. The floor
inequality supplies the truncated factorial mass, and choosing
$m=\lfloor n^{1/3}\rfloor$ makes the valuation-loss estimate $O(n)$,
while leaving $\frac13n\log n-O(n)$ in the main term.

Every admissible tuple has index $jR_n$. The uniform height error gives
$\log H_{\min}=\kappa R_n^2+O(1)$ and the claimed eventual minimum.
For every fixed $\varepsilon>0$, the onset in the exponential lower
bound may depend on $\varepsilon$; the proof does not assert otherwise.

## E6.6 — Passed

[Nowroozi–Siksek, Theorem 3](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13135)
has all its hypotheses met: the model is integral, $Q$ is nontorsion
and nonintegral, the discriminant is positive, and $x(Q)>6$ places it
in the real identity component. The theorem is uniform over the
perfect-power exponents. Its proof bounds prime exponents before
using fixed-exponent finiteness.

Completeness of the orbit transfers the conclusion to all primitive
tuples, and every fixed denominator admits only finitely many
factorial divisors. No numerical exception list or effective cutoff
is obtained.

## Formal scope and amendments

No mathematical corrections were required. The optional explicit
ordinate identity was added to improve sign transparency.

The standalone Lean file proves auxiliary algebra and lcm assembly.
It does not formalize the complete elliptic, local-lifting, or
height arguments. This distinction and the external full-group
dependency must remain visible.

The final publication-summary check passed for the README and audit. It
caught one omitted bound in the short `ai/E6.md` summary of the lcm:
the prime range is $5\le p\le n$, not all primes at least five. The digest
was corrected; the full report and implementation already stated the
finite range correctly.
