# Independent hostile reviews of the explicit triple cutoff

Date: 2026-12-10. These are independent AI reviews, not human review or
Lean verification. The author was `/root`; neither referee edited the
proof or registered claims.

## Reviewed object

`docs/research/D3-explicit-triple-cutoff.md` at commit
`88cfaa21785673e87fd16213036c268ace0ad530` has SHA-256
`bccac140674eb262f4816dd90fb03a88f4b1136b4fb9da5b2daf1d0f80f71b17`.
This exact authored snapshot is retained in Git. Subsequent edits to
its status notice and evidence links do not alter its mathematics.

## Referee A: `/root/survey_pade` — PASS

Model: GPT-6 Astra Pro, separate agent context. Initially inspected the
pre-existing D3 material and primary literature, then acted as hostile
referee of the finite argument. It subsequently reviewed the complete
new exponent-64 theorem and its window corollary.

Accepted scope:

- The full D3.11 weighted integer-box construction for
  1<=m<t(d+1), and the five-function specialization
  t=5, m=3d, X=C^2 T^d, H=r^(2d) C^3 T^d.
- The finite lemma in Section 2 of the reviewed object, including
  composite r, inactive components, s=1, the selected-point quantifiers
  for h>=1, the exact Hasse denominator, and the Wronskian rank bound.
- The exact factorial-square reduction, every scalar estimate in
  Sections 3–4, the exponent-64 endpoint, and the explicit window corollary.

The referee checked that the box proof never requires m>=t-1; that
restriction enters only in the later subtraction of the Wronskian's
origin order. For five functions the exact collision surplus is
C^(d+10) T^(9d)>1. It therefore explicitly authorized a PASS record
for D3.11 within the construction-and-specialization scope.

The principal rank check was that multiplicity a permits rank restoration
by row a+s-1 even after inactive columns are removed. The denominator
check was that r^(2k) A_(i,k) is integral of degree d+k(B-1); adding
the Cauchy cost n^k produces d+KB, with no omitted factorial or extra
derivative factor.

Three precision clarifications were requested and incorporated before
the hashed review snapshot: state h>=1 explicitly; take the Wronskian
product over active indices; and replace a column whose combination
coefficient is nonzero. These were not mathematical failures.

The referee independently confirmed:

| Quantity | Exact value or margin |
| --- | --- |
| Height bound | 12398599/51840000 |
| Margin below 6/25 | 43001/51840000 |
| Prefactor margin below 29/20 | 7/1000 |
| Decay margin above 35/12 | 1/720 |
| First final error exponent | -31n/20000 |
| Second final error exponent | -3n/5000 |

No invalid inference or counterexample was found. The review excludes
the separate asymptotic q-optimization commentary, D3.12–D3.13,
the asymptotic portions of D3.17, and the full-module height hypothesis.

The literature review also identified Berend–Osgood's 1992 Lemma 2:
qualitative fixed-window exclusion predates this work. The proof note
now describes the contribution as an explicit quantitative cutoff and
an improvement to the repository's candidate, without a priority claim.

## Referee B: `/root/survey_padic` — PASS

Model: GPT-6 Astra Pro, separate agent context. This agent initially
surveyed an unrelated p-adic topic. It was then assigned the complete
new proof for a fresh hostile review and stated that it did not rely
on Referee A's verdict. It supplied the exact reviewed SHA-256 above.

Accepted scope: theorem (1), the finite approximation lemma as stated,
the factorial-square reduction, all floor and ceiling estimates and
parameter dependencies in the exponent-64 endpoint, and the explicit
window corollary.

The referee independently rederived:

1. The integer coefficients after r^2 scaling and the strict box count,
   including the bound on the sum R through the factor C.
2. Independence at the largest branch point, normalized Wronskian
   integrality, subtraction of m-s+1 at the origin, and the full-rank
   derivative argument after inactive components are removed.
3. Both denominator costs, r^(2K) and n^(d+K(B-1)), and the exact
   Cauchy estimate required to produce a nonzero integer below one.
4. The factorial identity giving E<=n^(B+1)/x and the positivity
   condition on every approximation vector.
5. The implications of n>=(16B)^(64B), including d>=90000,
   A>0, m/delta<=16B, and every displayed rational margin.

Its separate exact rational calculation reproduced the height sum and
both final negative exponents. It found no invalid step or boundary
counterexample. It explicitly limited the result to prescribed triples
and windows, without an isolated-index exclusion or finiteness theorem.

This second review does not independently certify bibliographic priority,
the software implementation, or Lean compilation.

## Claim-status consequences

- D3.11: `derived`, on Referee A's explicit construction/specialization pass.
- D3.26: `derived`, the finite inequality, passed by both referees.
- D3.27: `derived`, the exponent-64 theorem and window corollary, passed by both.
- D3.20: `derived` as the weaker exponent-96 consequence of D3.27.
- D3.28: `computed`, supported by the separately retained two-method
  coefficient and budget experiments; it is not established by these reviews.

D3.12–D3.13, the full D3.17, D3.19 and D3.25 retain their prior
statuses. No claim is marked `formalized` by this branch. The helper
Lean source remains explicitly uncompiled.
