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

### D3.1 Q02 A smaller exponent for the Brown-index count

**Plain statement:** The number of Brown indices through $X$ is $O(X^{1/2})$, an exponent strictly below $12\sqrt2-16$.

**Proof idea:** C5.17 bounds the entire solution count by a constant times $(1+\log X)^3$. Since $(1+\log X)^3=o(X^{1/2})$ and $(33/2)^2<288=(12\sqrt2)^2$, the exponent $1/2$ satisfies the original numerical target. The Padé height problem below remains a separate question about that method. [Cubic-logarithmic count](C-brown-index-count.md)

**Original question.** Can specialization to $x^2-1$ improve the best exponent from the published
Padé argument? Bui, Pratt and Zaharescu's Theorem 1.1 gives $33/34$ for
general polynomials; Remark 1.4 already gives $12\sqrt2-16+\varepsilon$
for sufficiently small fixed $\varepsilon>0$. The meaningful target
is an exponent **strictly below** $12\sqrt2-16$. Section 8(1) discusses
explicit approximants, Taylor coefficients and Siegel's lemma as possible
directions. [Source inspected](https://arxiv.org/html/2204.08423v1#S8)
· [C5.1](C-analytic.md#c51-power-saving-bound-published).

**Research outcome, 2026-12-10.** D3.2 and D3.4–D3.10 give a local zero
bound, sharp degree-one interval thresholds, and a reduction of the
three-column determinant used in the counting argument. The remaining
obstacle for maximal-order forms is control of their coefficient heights.
These Padé results are unconditional. C5.17 subsequently settled D3.1 by the factorial divisibility argument. The Brocard classification remains open.

**Lean:** [`Brocard.Approximation.brown_half_exponent`](../lean/Brocard/Approximation/SubpowerCount.lean) checks the strict comparison of exponents. The supporting theorem `brown_count_subpower` proves little-o of every fixed positive power.

### D2.2 Divisibility between two solutions (heuristic)

If u² = n! + 1 and v² = (n+h)! + 1 and B = (n+1)⋯(n+h), then B·u² − v² = B − 1, so
gcd(u, v)² divides B − 1, and u, v are coprime when h ≤ 2.

### D3.2 A positive Wronskian (derived)

Plain statement: Put $Q_J(z)=\prod_{j=1}^J(1-jz)$ and
$f_J(z)=Q_J(z)^{-1/2}$, choosing the positive square root; $f_0=1$.
For integers $1\le A<B$, the Wronskian $W(1,f_A,f_B)$ is positive
on $z<1/B$. Every nontrivial real linear combination has at most two
zeros there, counted with multiplicity. The condition $A\ge1$ excludes
the duplicate constant function.

Proof idea: Put $x_j=j/(1-jz)$. These are positive and increasing in
$j$. In the normalized determinant the mixed term is a positive sum
of $x_ix_j(x_j-x_i)/4$ over $i\le A<j\le B$. The other term is
positive as well. Division by the first function and Rolle's theorem give
the zero count from nonvanishing of every initial Wronskian.
[Complete proof, §4](../docs/research/D3-local-wronskians-theory.md)

### D3.3 The sign does not extend (refuted)

For $1,z,f_3,zf_3$ the Wronskian is $3(f_3'')^2-2f_3'f_3'''$.
After division by $f_3^2$ it equals 12 at zero and $-157456/27$ at
$1/4$. Thus a global sign argument fails. D3.5 supplies a sharp local
replacement. The independent verifier reproduces both values.

### D3.4 An explicit local zero bound for every finite block basis (derived)

Plain statement: Take distinct nonnegative integers $J_1,\ldots,J_t$,
$t\ge1$, $B=\max J_i\ge1$, and integer $d\ge0$. Let $N=t(d+1)$,
$S=N(N-1)/2$, and set

$$
C=2d+B+(4B-2)\max(N-2,0),\qquad U=N!\big((B+1)!\thinspace C\big)^S.
$$

For **any ordering** of the functions $z^k f_{J_i}$, $0\le k\le d$,
each initial family of size $r$ has the following property on
$0<z\le1/(2\max(B,U))$: a nontrivial real linear combination has
at most $r-1$ zeros, counted with multiplicity. This is the extended
complete Chebyshev (ECT) property. In particular the full jet matrix at
$1/n$ is nonsingular for $n\ge2\max(B,U)$. Zero is excluded.

Proof idea: The largest branch point index in a purported dependence
would equate odd and even orders of vanishing. Clearing derivatives using
$2Q_B$ then gives a nonzero integer polynomial for each Wronskian.
Its coefficient norm is at most $U$. Remove any power of $z$ at the
origin before using the first nonzero coefficient to control the tail.
Rolle induction gives the zero count. The bound grows too quickly for
the variable degrees and offsets of the counting problem.
[Proof and explicit recurrence, §§2–3](../docs/research/D3-local-wronskians-theory.md)

### D3.5 Sharp reciprocal intervals for a degree-one pair of blocks (derived)

Plain statement: For integer $J\ge1$ consider $(1,z,f_J,zf_J)$.
Among integer denominators $n>J$, the ECT property on $[0,1/n]$
holds precisely when $n\ge n_0(J)$:

| $J$ | $n_0(J)$ |
|---|---:|
| 1, 2 | $J+1$ |
| 3 | 13 |
| 4, 5 | 7 |
| 6 | 8 |
| 7 | 9 |
| $J\ge8$ | $J+1$ |

For $J=1,2$ the property extends to the full $[0,1/J)$.
For every $J\ge3$ it fails somewhere on that full interval. Failure
on an interval does not assert that its reciprocal endpoint is itself a
zero.

Proof idea: With $S_r=\sum_{j\le J}x_j^r$, the fourth Wronskian divided
by $f_J^2$ is $(S_1^4+12S_2^2-16S_1S_3)/16$. At $J\ge12$ a harmonic
sum bounds $S_1/x_J$ below by $7/3$ throughout $[0,1/(J+1)]$.
Completing the square proves positivity. Nine polynomial certificates
for $3\le J\le11$ establish the remaining positive intervals. Negative
values at preceding regular endpoints prove sharpness for $3\le J\le7$.
At every $J\ge3$ the expression changes sign before its first pole.
[Proof, §5](../docs/research/D3-local-wronskians-theory.md)
· [Integer certificates](../docs/data/D3-degree-one-certificates.json)

### D3.6 Exact finite Padé and degree-one certificates (computed)

Plain statement: For every odd pair $1\le A<B\le9$ and every
$0\le d\le6$, the Taylor system in D3.8 has a one-dimensional kernel.
Each of the 70 primitive triples has three exact degree $d$ components,
order $3d+2$ at zero, reduced degree $2B-3$, and **no exceptional
integer $n>B$** for its minimal determinant $\Delta_B(1/n)$.
The nine degree-one certificates for $J=3,\ldots,11$ also reproduce
the translations and signs in D3.5.

Method: The generator solves rational Taylor equations via a differential
recurrence and forms integer polynomial determinants. An independent
program uses binomial Taylor convolution, rational determinants, rank
minors and polynomial interpolation checks. Each infinite reciprocal tail
uses a translated polynomial with nonnegative coefficients and positive
constant term; the finite prefix is checked exhaustively. The parameter
grid is finite. This is not a search for Brown pairs.
[Results and commands](../docs/research/D3-computation.md)
· [All 70 certificates](../docs/data/D3-pade-certificates.json)

### D3.7 Removing forced factors from the selected determinant (derived)

Plain statement: Let $1\le A<B\le M$, and choose three **nonzero**
integer polynomials $P_i$ of degree at most $d$. Put
$R=P_0+P_1 f_A+P_2 f_B$ and $m=\operatorname{ord} _ 0R\ge2$.
For the determinant $\Delta_M$ of the first three differential rows of
Bui–Pratt–Zaharescu, with $T=2Q_M$, one has

$$
\Delta_M=Q_B(Q_M/Q_B)^3 z^{m-2}E,\qquad
0\ne E\in\mathbf Z[z],\qquad \deg E\le3d+2B-1-m.
$$

At distinct nonzero points where $Q_M$ is nonzero, the sum of their
determinant orders is at most this degree. At a regular point with actual
order $a$, derivative rows through order $a+2$ have rank three.

Proof idea: Normalize the three Wronskian columns by $1,f_A,f_B$.
At each pole the three logarithmic residues take only two possible
values, $0,-1/2$. The triple-pole term is a determinant with repeated
columns, so $Q_B^2$ clears the poles. A column sum introduces
$R,R',R''$ and supplies $z^{m-2}$. The degree bound follows at infinity.
[Complete proof, §§2–3](../docs/research/D3-pade-determinant.md)

### D3.8 A degree-independent exception bound at maximal Taylor order (derived)

Plain statement: A nonzero triple of degree at most $d$ with
$m\ge3d+2$ always exists. If $d\ge B-1$, every such triple has all
components nonzero. For each one the residual degree is at most
$2B-3$, independently of $d$. Hence at most $2B-3$ nonzero regular
points can be exceptional, counted with multiplicity, and derivative
rows through order $2B-1$ have rank three at **every nonzero regular
point**. For $\Delta_M$ regular means $Q_M(\alpha)\ne0$.

Proof idea: There are $3d+3$ coefficients and $3d+2$ homogeneous Taylor
constraints. A two-term form has order at most $2d+B$ by a two-column
Wronskian, forcing all components to occur when $d\ge B-1$.
Then apply D3.7. The dimension-count construction does not provide the
coefficient heights required for an improved counting exponent.
[Proof and height comparison, §§4–5](../docs/research/D3-pade-determinant.md)

### D3.9 Without the origin condition, arbitrary regular zeros are possible (derived)

Plain statement: Given rational $0<\alpha<1/B$ and $d\ge2$, some
three nonzero integer polynomials of degrees at most $d$ and with
constant polynomial gcd give determinant order at least $d-1$ at
$\alpha$ for the minimal determinant, and for every $M\ge B$ with
$Q_M(\alpha)\ne0$.

Proof idea: Before clearing denominators take $P_0=P_1=1$ and truncate
$f_B(\alpha)/f_B(z)$ through degree $d$ at $\alpha$ for $P_2$.
The third function is constant up to order $d$, forcing the claimed
Wronskian zero. This construction lacks the high order at the origin
used by D3.8. A full-basis Wronskian cannot replace that hypothesis.
[Proof, §6](../docs/research/D3-pade-determinant.md)

### D3.10 Arithmetic of exceptional denominators (derived)

Plain statement: If all $P_i$ have the same exact degree $d$ with
leading coefficients $c_i$, then
$\mathcal N=8Q_B^2 W(P_0,P_1f_A,P_2f_B)/(f_A f_B)$ has degree
$3d+2B-3$ and leading coefficient
$C=-AB(B-A)(B!)^2c_0c_1c_2$.
If $a_n=\operatorname{ord} _ {1/n}\mathcal N$ then
$\prod_{n>B} n^{a_n}$ divides $|C|$. In particular any prime above
$B$ dividing an exceptional denominator must divide a $c_i$.

Proof idea: The leading determinant at infinity is a Vandermonde
determinant in $d,d-A/2,d-B/2$. The product of the primitive polynomial
factors $(nz-1)^{a_n}$ divides $\mathcal N$ over the integers. Compare
leading coefficients. This explains why the residual degree in all
70 exact examples attains the bound, without requiring any reciprocal
zero. [Proof and qualifications](../docs/research/D3-arithmetic-exceptions.md)

## Verification and remaining work

The written arguments received separate AI referee reviews:
[D3.2, D3.4–D3.5 and D3.10](../docs/research/D3-local-referee.md)
and [D3.7–D3.9](../docs/research/D3-determinant-referee.md).
No human review is recorded. The [standalone Lean source](../lean/PadeLocalCertificates.lean)
checks seven integer auxiliary statements, including the $J=3,4$
reciprocal polynomial translations and positivity and the cleared moment
identity. [Compiler and axiom output](../docs/data/D3-lean-audit.txt).
The unrestricted analytic arguments have written proofs, not complete
Lean formalizations.

The remaining question is simultaneous control of the Taylor order and the
height of the **same** triple. The published construction with order
$\lfloor(3-\varepsilon)d\rfloor$ gives a residual degree bounded by
$\varepsilon d+2B$ when its components are nonzero. The maximal-order
construction removes the dependence on $d$ from the exception count, but
the generic height estimate is too large for the published application.
Neither a better solution-count exponent nor an additional Brown-pair
exclusion follows from this research.

## Follow-up research — 2026-12-10 (D3.11–D3.16)

**Evidence boundary:** D3.11's construction and five-function specialization have now passed an independent AI hostile-referee review and are `derived`. The downstream analytic statements remain written proof candidates; D3.1 remains a conjecture in the registry. The exact finite matrix experiment is `computed`. No abc input and no new full Lean build or repository test replay.

### D3.11 Weighted integer box (derived)

Plain statement: For five functions with degree at most d and m=3d Taylor constraints, put T=2r²B and C=5(d+1)2^B+1. There is a nonzero integral vector of order ≥3d with all component and remainder Taylor coefficients bounded by H T^v, H=r^(2d) C³ T^d. More generally, the stated weighted-box inequality gives the corresponding construction for every 1≤m<t(d+1).

Proof idea: Count degree-weighted integer input boxes against the integer row ranges. The five-function input/output surplus is C^(d+10) T^(9d)>1. Rescaling preserves integral coefficients. The construction and specialization passed an independent AI review; the separate asymptotic optimization discussion and counting deductions were not included.
[Proof or computation](../docs/research/D3-weighted-five-function-count.md#2-integrality-and-a-degree-weighted-box-d311).
· [Review scope](../docs/research/D3-triple-cutoff-reviews.md).

### D3.12 Uniform Brocard interval count (proof candidate; heuristic)

The written proof gives O(H^(5/6)) Brocard indices in any interval (Y,Y+H], uniformly in Y. Five even-offset solutions with a fixed pattern have at most 1000B occurrences per N/100 window, B=β_4−1≤N^(1/6). The height and derivative-denominator inequalities have strict slack even at the endpoint. Disjoint blocks of nine indices give cost O(H/M+M^5), M=floor(H^(1/6)). This is not yet a reviewed improvement to the published bound.
[Proof or computation](../docs/research/D3-weighted-five-function-count.md).

### D3.13 General polynomial-factorial interval count (proof candidate) (heuristic)

For fixed P∈Z[x] of degree r≥2 and nonzero integer s, the same written argument targets O_{P,s}(H^(5/6)) in all intervals. The normalized polynomial has no x^(r−1) term; integrality uses scaling by r², grouping uses 4r+1 indices. The proof retains KB+K in its evaluation budget.
[Proof or computation](../docs/research/D3-weighted-five-function-count.md#4-prescribed-five-index-patterns-d312-and-d313).

### D3.14 Multicolumn Wronskian reduction (heuristic)

At a branch point with a and b columns in the two residue classes, the normalized pole order is at most ab. The reduced polynomial degree is bounded by the sum of component degrees plus ℓ−S, ℓ=Σ_{i<j}(J_j−J_i), S=s(s−1)/2. Subtract the imposed Taylor order minus s−1. For five maximal-order nonzero blocks the residual bound is 6B−10. For equal exact degrees, a Vandermonde calculation gives the leading coefficient and prime-support restriction on reciprocal zeros.
[Proof or computation](../docs/research/D3-multicolumn-minors.md).

### D3.15 Cofactor arithmetic (heuristic)

Full-row-rank scaled Taylor matrices have primitive kernel given by signed maximal minors divided by their gcd. Modular rank drops detect primes in that gcd, but higher valuations are needed for primitive coordinates. Odd-prime valuations survive rescaling; Frobenius gives a finite-polynomial shortcut to truncated series for p≥m.
[Proof or computation](../docs/research/D3-multicolumn-minors.md#3-scaled-taylor-minors-d315).

### D3.16 Exact leading-prime experiment (computed)

Across 135 odd-index triples (B≤11,d≤8), two exact Taylor and kernel methods agree. 130 have a leading prime >B, 126 have one >3d+2+B; 1485 modular rank checks agree with gcd divisibility. A=1,B=3,d=2 gives a primitive leading coefficient 58761=9·6529, so universal B-smoothness is false. These are finite observations, not asymptotic statements.
[Proof or computation](../docs/research/D3-multicolumn-minors.md#4-exact-finite-experiment-and-smoothness-obstruction-d316).

The prior run's conclusion that the maximal-order degree reduction alone does not improve the counting exponent remains correct. The new route uses relaxed order with a different height construction. The standalone [draft Lean scalar lemmas](../lean/PadeWeightedBudgetDraft.lean) are uncompiled, and do not verify the analytic argument. The next step is an independent hostile referee for the full weighted proof, then formalization and a sharper pattern/rank mechanism beyond the 5/6 budget.


## D3.17–25 — near-maximal pointwise bounds and full approximant modules

Continuation of D3.11–16 (2026-12-10). The earlier $5/6$ proof candidate was
rechecked but not independently refereed. The new analytic arguments other
than the subsequently reviewed D3.20 are **heuristic** pending independent
review; D3.24 is a bounded exact
computation. No standing conjectural input is used.

### D3.17–18 Near-maximal evaluation and occurrence bounds (heuristic)

Subtract the imposed origin order from the Wronskian degree; use exact Hasse
denominator degree $d+K(B-1)$. The pointwise threshold is
$B\log(2r^2B)\le c\log n$, with $c<(t/b-1)^2/(4\binom t2)$,
$b=1+1/\mu$, under the stated denominator threshold. In subpower spans
the occurrence bound improves from $O(B)$ to $O(B\log B/\log N)$,
without an additive one.
[Proof candidates](../docs/research/D3-near-maximal-rank.md).

### D3.19–20 Logarithmic clusters and fixed-gap triple cutoff (mixed status)

For fixed $t\ge3$, exclude same-parity clusters of $t$ Brown indices
within $c\log n/\log\log n$ for $c<(t-2)^2/(8t(t-1))$, at sufficiently
large $n$. The conservative explicit triple cutoff is $n\ge(16B)^{96B}$,
where the largest even backward gap is $B+1$.
[Proof candidates](../docs/research/D3-near-maximal-rank.md#4-logarithmic-clusters-and-an-explicit-three-index-cutoff-d31920).

D3.19 remains `heuristic`. D3.20 is now `derived` as a consequence of
the stronger independently reviewed exponent-64 theorem D3.27.
See [the finite theorem, explicit proof and evidence](D-pade-triple-cutoff.md).

### D3.21–22 Interval envelopes and near-power error savings (heuristic)

Optimize three-, four- and five-function bounds over interval scales;
derive quantitative error-dependent savings, including near squares and
higher-degree lacunary polynomials. General global $5/6$ candidate unchanged.
[Proof candidates](../docs/research/D3-scale-and-error-counts.md).

### D3.23–24 Full approximant modules and exact weighted lattices

D3.23 (heuristic): a balanced rational basis has determinant $cw^m$ and
full rank at every nonzero point. D3.24 (computed): canonical primitive
integer bases, 100/100 degree and determinant certificates, 0/100 all
rows within the one-vector threshold. Saturated weighted lattice plus
exact LLL: 50/50 full-module short families on a smaller grid, both
generation certificates pass.
[Module note](../docs/research/D3-approximant-modules.md) ·
[Summary](../docs/data/D3-module-experiment-summary.json) ·
[Canonical output](../docs/data/D3-module-basis.json) ·
[Weighted output](../docs/data/D3-short-lattice.json) ·
[Scalar budgets](../docs/data/D3-budget-checks.json).

### D3.25 Conditional derivative-free counting (heuristic)

A new uniform short-module height hypothesis would remove differentiation,
giving $O_\varepsilon(N^{4/5+\varepsilon})$ with five functions and
$O_\varepsilon(N^\varepsilon)$ if available for every fixed number of
functions. The height hypothesis itself is not proved.
[Precise hypothesis](../docs/research/D3-approximant-modules.md#6-strong-conditional-consequence-and-the-precise-height-target-d325).

The key open task is no longer polynomial rank or degree balance but control
of a complete short generating family, or the relevant last successive
minimum of the saturated weighted Taylor lattice. The finite computations
are not asymptotic evidence of a theorem.

## Research handoff

The exploration has been closed out on its dedicated branch, with full
retained experiment outputs, a verification inventory, and explicit limits.
No claim was promoted solely on the basis of the final author self-audit.
See [D3 final handoff](../docs/research/D3-final-handoff.md).
