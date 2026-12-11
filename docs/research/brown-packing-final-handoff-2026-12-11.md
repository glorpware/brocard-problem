# Final handoff: Brown index counting

Date: 2026-12-11. Dedicated branch:
research/chatgpt-brown-packing-20261210-review2.

## 1. Final mathematical state

**Independently reviewed written deductions (C5.20--C5.25).**
The initial verified research commit
6519db78269952e8c950922b4236dbd10d629089 establishes
\[
B(X)=O((1+\log X)^3)
\]
and the same cubic-log bound for every fixed \(P\in\mathbb Z[X]\) of
degree at least two, fixed nonzero integer s, and integer witnesses
to \(P(x)=s n!\). These are registered as derived after the two fresh
AI hostile reviews of that initial run. The counting theorems are
not formally verified or asserted published. The original published
benchmark checked in that run was Bui--Pratt--Zaharescu,
Theorem 1.1 and Remark 1.4, DOI 10.1016/j.aim.2023.109021.

**Final strengthened statements, written proof candidates.**
The continuations are author-checked, not newly independently
refereed or formalized. They use no abc, GRH or announced hypothesis.
The final manuscript is
[Symmetric gap packing and multiplicity-layer counting](../../branches/C-brown-symmetric-gap-packing.md).

Let \(a=\log2+\frac12\log3\). For the unrestricted Brown count,
\[
 B(X)\le \frac{\pi^2}{12a^2}(\log X)^3+O((1+\log X)^2).
\]
The coefficient is approximately 0.5327927838355025. This halves
the preceding continuation's coefficient, matches the independent
r3 leading coefficient, and strengthens its stated remainder
from order \((1+\log X)^{5/2}\) to quadratic logarithm.

For fixed P with a repeated root and at least one simple root,
write d for the degree and r for the number of distinct complex
roots. With multiplicities \(m_\alpha\) of those distinct roots,
put \(d_k=\sum_{\alpha:m_\alpha\mid k}m_\alpha\) and let
\(\eta>0\) be the periodic mean of \(1/d_k-1/d\).
Then
\[
 \limsup_{X\to\infty}
 \frac{B_{P,s}(X)(\log\log X)^2}{(\log X)^3}
 \le \frac{\pi^2(r-1)}{24d^2\eta^2}.
\]
If P has no simple roots, a terminal prime of factorial valuation
one excludes all sufficiently large n, as already established by
the earlier argument. No uniformity for varying P,s is asserted.

For the exact doubled-Pell quartic \(n!=4t^2(t-1)(t+1)\),
the parameters are \(d=4,r=3,\eta=1/8\), giving
\[
 B_{\rm dbl}(X)\le (\pi^2/3+o(1))
               \frac{(\log X)^3}{(\log\log X)^2}.
\]
This reduces coefficient 16 from the previous stable-band proof
to about 3.289868133696453, a factor \(\pi^2/48\).
The order of growth is already stronger than the original
cubic-log bound. The exact upper-square Brown subclass is
counted, not arbitrary Pell multiples or near-solutions.

The symmetric gap proof has an exact finite precursor.
For rows of squared norm at most M, distinct-row inner products
at most \(E+b|i-j|\), and a common direction of squared mass W
in the weighted-sum sense of the manuscript, let \(w=W-E>0\).
For positions in [N,U] the number of rows satisfies
\[
 K\le \frac{\pi^2Mb}{8w^2}(U-N)+\frac{\pi^2 M}{4w}.
\]
This is a cluster-count/spacing constraint, not a single-index
exclusion. The nonnegative cosine taper has the optimal scalar
translation-integrated quotient for the given distance kernel;
no optimality of the entire arithmetic method is claimed.

## 2. What changed, and why the arguments are sound

The original count freezes the modulus \(N!/4\). The first
continuation integrates a one-sided kernel from that same
frozen anchor. The final proof instead places all rows in a
single Euclidean space indexed by prime-power layers, padded
by zeros beyond each factorial's own valuation. This is
necessary to compare different moduli by a genuine inner
product. The common support of two rows comes from the earlier
index, so the pair ceiling is proportional to their actual
factorial gap. In the log-squared coordinate, a fixed-width
symmetric window has a gap kernel \(c-|u-v|\), rather than
\(c-\max(u,v)\). This kernel is the exact Gram integral of two
step signs on an interval of length \(2c\). It may be negative;
the proof uses the squared integral, not a false pointwise
positivity assumption.

The old independently reviewed short-window count bounds the
number of active rows by \(O(\log N)\). This controls the
uniform error in the normalized gap and aligned projections,
allowing it to be absorbed into a fixed additive diagonal
budget. The weighted Cauchy--Schwarz step integrates over the
full support of every selected row, including anchors just
outside the target range. The resulting anchor integral has
a cubic main term and a quadratic-log error.

For polynomials the new common Euclidean space uses centered
root-label vectors with multiplicity weights and zero-padded
prime-power layers. Unique simple-root lifting of the
underlying distinct factors supplies pair divisibility.
The diagonal norm is bounded by the height of the squarefree
radical, yielding \((r-1)\log(n!)/d+O_{P,s}(n)\), rather than
the coarser \((d-1)\log(n!)/d\). At primes with exact factorial
valuation k constant across a shell, labels whose multiplicity
does not divide k are unavailable. The restricted centroid
minus the full centroid is a common direction of squared mass
\(1/d_k-1/d\) per valuation layer.

Use wider integer shells of diameter asymptotic to
\(N(\log\log N)^2/\log N\). Disjoint stable bands of primes
greater than \(\sqrt{N+H}\) give total common mass
\((\eta+o(1))N\log\log N\), still dominating the entire
linear bad-prime loss. The classical unconditional prime
number theorem with error term is sufficient. The primary
publisher text of Johnston--Yang, Corollary 1.2,
DOI 10.1016/j.jmaa.2023.127460, was rechecked in this session;
we use only the qualitative classical Chebyshev error form.
The symmetric finite lemma counts the full shell. Exact
integer steps \(N'=N+H+1\), clipped at the final shell, and
the potential \((\log N)^3/(\log\log N)^2\) give the final
limsup coefficient.

The audit checks the sign and zero-padding choices, the
common direction even when some available slots are unused,
the actual factor degrees, bad-prime mass, empty families,
nonzero witness differences, positive denominators, and the
last integer block. The independent alternative calculation
for each stable band and the earlier proofs are preserved;
no earlier proof file or review receipt is overwritten.

## 3. Source and branch coordination

The original requested checkpoint 9ff7d030f19f49ae6f45a0e32c4eeac1e6b4a495
was unavailable in the initial run. The authorized fallback
was main 1b9187c444631a7887f18b80a284ffe490832830. No ancestry
to the missing checkpoint is asserted. The initial proof and
its exact source provenance are retained in
[brown-packing-handoff-2026-12-10.md](brown-packing-handoff-2026-12-10.md).
The first continuation was committed at
5c6bbe13bd2a76f18595ad8d374b1b3c29bcd778, tree
a899cb9b6f0298914510c52eb1c8c4288f79f6f7. That was the live
dedicated ref at the start of this final continuation, and
is the exact parent of the final change.

All live branch heads were listed again. Relevant inspected
parallel continuations:
- r2 at fb4cb04c43ca25823d79d5507b01c120f4fb5070:
  projective count with a moving second coordinate;
- r3 at 4e4b8d920ebc69671c33008bf418aad49f874723:
  gap-sensitive Brown coefficient, nonsplit polynomial counts,
  growing isolated-neighbor squareclass exclusions and an
  exact-Pell coefficient detection-gap obstruction;
- r4 at 059e22bc2425b3e0a7e0e3942df4ca973af9d8e1:
  independently developed repeated-root stable-valuation count
  and internal/external character sieve;
- unsuffixed at 8fd75043e968cec1a9997d425253ea92f82d19dd:
  variable-modulus positive-definite window kernel, coefficient
  \(8/(9a^2)\) with quadratic-log remainder;
- exact-Pell side branch at 9bb66d2abdf7efccccdabe74ffc4e4f6a35cdc68:
  external class-number conductor criteria and the remaining
  unbounded outside-coefficient-divisor question.

Their changed-file lists and relevant notes were inspected. The
new manuscript attributes and cross-checks the overlapping
results, and does not duplicate their claim IDs or merge their
branches. These comparisons are not a fresh hostile referee
review of the final manuscript. The full original provenance,
both earlier continuation notes and this final note are
retained on the same research ref. Main and all other refs
are left alone. There is no literature-priority assertion.

## 4. Verification and reproducibility

Initial milestone 6519db7...:
the recorded project checker passed with zero errors and warnings;
52 focused tooling tests passed; the independent arithmetic
and packing replays agreed on 5,545 ordered root pairs and 3,165
packing ceilings. Two fresh referees passed C5.20--C5.25.
The earlier record also identifies the partial-checkout and
Lean-toolchain blockers. Those results are not rerun or
represented as verification of the final commit.

First continuation 5c6bbe13bd2a...:
the retained report records 540 exact integration comparisons,
3,351 stable-valuation windows, 113,009 selected prime-band
occurrences, 26,856 endpoint checks and 900 multiplicity
collision trials. Normal and optimized replay outputs matched.
See [first continuation handoff](brown-weighted-window-handoff-2026-12-11.md).

Final continuation:
the newly executed standard-library replay completed normally
and under Python -O, with byte-identical JSON. Source compilation
with py_compile succeeded; AST inspection found no assert
statements, so optimization cannot remove its verification
conditions. Python 3.13.5 was used.

| Check | Actual result |
| --- | --- |
| Weighted signed sliding integral vs direct pair integral | 224 exact rational cases, including 112 nonconstant-q cases and 72 cases with negative synthetic coefficients |
| Negative-kernel control | passed, gap 3/2 at c=1; off-diagonal terms negative but integrated quadratic form positive |
| Centered label Gram formula | 67 ordered label pairs |
| Restricted common-direction formula | 326 eligible labels, 8 empty-label cases, 918 weighted projections |
| Padded layers vs closed min-depth formula; same-label valuation bound | 4,500 exact arithmetic pairs |
| Radical-factor diagonal | 2,134 exact factor-diagonal checks, x from -60 to 60 excluding roots; primes 2,3,5,7,11, two bad-prime shape pairs skipped |
| Nested factorial root controls | 12 distinct-index signed pairs; direct search through 100 used only to recover 4,5,7 for the controls |
| Normal and optimized Python output | byte-identical |
| Python source compilation and no-removable-assert check | passed |

The two integration calculations and the layer calculation use
separate arithmetic formulas inside one program, not independently
authored programs. The step tapers are rational finite surrogates
for the analytic cosine argument. Negative coefficients are
allowed in the integral identity tests, not in the arithmetic
entrywise-inequality step of the theorem. No new finite Brocard
frontier, analytic PNT estimate, or asymptotic theorem is
established by these finite checks alone.

Reproduction from the repository root:

    python3 -I scripts/analytic/brown_symmetric_packing_replay.py
    python3 -O -I scripts/analytic/brown_symmetric_packing_replay.py

Compare the output with
[the retained JSON](../data/brown-symmetric-packing-replay.json).
Tested source SHA-256:
af1ee54f9ff49fdfb78e53441d1872140d8ce615121babf8cda0fe6efa324b03.
Tested JSON SHA-256:
96ace13374b22e12fe9474be400acb79020252e2493360e102901fb6da2c826a.
Git object hashes:
55f7f6e6b9b1e412cf48b4c11787761bfe3f1f26 and
acc2afdd630086fad2be2176bc17776d931dc377 respectively.
The authenticated GitHub integration returned these exact blob
hashes on upload.

## 5. Status, blockers and remaining problem

This final session had writable GitHub Git-data operations.
Shell Git could not resolve github.com even for ls-remote.
There is no full authenticated project checkout, owner workspace
or workspace checker, no available Lean/Lake binaries, and no
callable independent researcher/subagent tool. AGENTS.md was
read at the live base. The owner-workspace parent rules could
not be read. The project checker, full project tests, linter,
pinned Lean build and axiom audit were not run for this final
commit. The new scalar Lean source
lean/BrownSymmetricPackingDraft.lean is an uncompiled standalone
draft, outside the generated import/audit lists. It is not a
formalization of either theorem.

No new claim IDs or status promotions are made. The claims
register, generated INDEX.md, digests and Lean import/audit
roots remain unchanged since the initial reviewed commit.
README.md gains only a link and explicitly provisional summary
of the final handoff. This preserves project evidence discipline:
the final deductions await independent hostile mathematical
review, then registration through the project tooling and any
applicable formal verification.

The strongest independently AI-reviewed unrestricted result
remains the cubic-log order. The new smaller leading
coefficient and the repeated-root log-log saving are supported
by complete written proof candidates, not by a new independent
pass. Neither unconditional finiteness nor a classification
of all Brown indices is obtained.

The obstruction is sharp at one row: a common-direction packing
inequality reduces to a permissible bound on that row's own
norm. Even an infinite exponentially sparse set is compatible
with the counting order. The repeated-root surplus is zero for
the unrestricted polynomial \(x^2-1\). On the integer Pell
order the exact condition remains that the first positive
norm-one unit has coefficient B=1. The n=10 coefficient 4301
example and external-conductor tests in the parallel side
research show why internal plateau tests alone cannot settle
it. A uniform pointwise obstruction using the simultaneous
exact factorial size and support, or a proved amplification
that forces enough Brown indices, is the remaining target.
Further leading-constant optimization alone does not close
that logical gap.

Final delivery is a nonforced expected-head update on the
existing dedicated ref, followed by GitHub commit/tree/ref
readback. This handoff is not a request to merge or publish.
