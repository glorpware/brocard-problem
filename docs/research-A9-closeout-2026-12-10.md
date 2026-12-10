# A9 research closeout — 2026-12-10

Branch: research/A9-square-cofactor-packing. Original base:
0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d. Last research commit before this
closeout: aa8f1ebffc861415e0d2dc15ffeb6822cee06be1, tree
ad8b35258cf464811a84c46b0ef4e675432d095f. This handover finalizes the
exploration and archives the available evidence; it does not assert a
solution of the Brocard–Ramanujan conjecture. No merge into main is requested
or performed. The working hypothesis for conditional results is the ordinary
integer abc conjecture as defined by Brocard.AbcBound, not an effective abc
bound, GRH, a stronger conjecture, or a numerical constant.

## Research history

| Commit | Contribution |
| --- | --- |
| 3797ebe954bb23d2031cab99043f813aa7c53c4d | Pell normalization, LCM/totient packing, uniform eventual two-point theorem and dual cofactor scan |
| 3b489e25bd5d518ea6c6e3fa10db59e44122d8af | Targeted Lean checks and explicit incomplete full-project gate |
| 5772310ed09848864048efe367df44e901d8b32c | Mixed-exponent restrictions, perfect-power cofactors and maximal-order obstruction |
| 2d0521c8cf0d9be5bc971baa5471a851281d6f58 | Local squareclass distributions, Eisenstein tests and class-number obstruction |
| aa8f1ebffc861415e0d2dc15ffeb6822cee06be1 | Principal-ideal regulator packing, class relations, valuation absorption and regulator threshold scan |

The remote comparison with the original base returned five commits, all
ahead of that base, and 50 changed files before the closing commit.
The closeout adds no mathematical claim and does not change any verification
status. The pre-closeout registry contains 694 claims repository-wide.
A9.13–A9.37 are the 25 new claims, A9.12 is a completed and reviewed
replacement of the earlier heuristic, and A9.8 has restored finite
computation evidence. Among A9.12–A9.37 there are seven derived claims,
five computed claims and fourteen heuristic claims. Seven of these claims
have registered Lean files, all in draft state.

## Main conclusions

Write F=n!=D_n Y_n^2 with D_n squarefree, and R_n=rad(F). Let
alpha=x_1+y_1 sqrt(D_n)>1 be the positive integer-coordinate norm-one Pell
generator. A positive square-cofactor representation F=s^2(x^2-1) has
s|Y_n and x+y sqrt(D_n)=alpha^k, with y=Y_n/s. In particular the
admissible indices are precisely the k>=1 for which y_k divides Y_n.

### Reviewed written results

- A9.12–A9.15, A9.17: exact Pell normalization, divisor classification
  at a Brown index, strong-divisibility LCM packing over arbitrary
  divisor-closed index sets, and the unconditional multiplicity bound

      limsup M(n)/sqrt(log n) <= sqrt(2*zeta(2)*zeta(3)/(zeta(6)*log 2))
                             = 2.3681287722...

  where M(n) counts positive square-cofactor representations. In general
  the admissible divisor-closed set need not consist of all divisors of
  one integer. This distinction is essential to the packing argument.

- A9.16, A9.19 (abc): uniformly for all sufficiently large n, every
  positive cofactor representation has Pell index at most two, hence
  M(n)<=2. The only admissible-index sets in this range are empty,
  {1}, and {1,2}. The pointwise criterion using an integer
  B>=max(1,K_(1/100)) is 2^100 D_n^150 >= B^100 R_n^101.
  No numerical B or tail cutoff follows from ordinary abc. Each
  representation forces s>(n!)^(1/2-eta) eventually for every fixed
  eta>0. This is a restriction on representations, not eventual
  nonexistence when s may vary.

Proofs: [square-cofactor packing](../branches/A-square-cofactor-packing.md)
and [independent AI reviews](reviews/A9-square-cofactor-review.md).

### Later written arguments (unreviewed)

The following have complete written proof attempts and self-checks but
no independent hostile-referee pass. They remain heuristic in the
repository's evidence taxonomy, even where the algebraic certificates
or finite diagnostic computations passed.

- A9.20–A9.23 (abc): for n!=a^q(b^j-1), a>=1,b>=2,q,j>=2,
  the proposed uniform tail leaves only (q,j) in
  {(2,2),(3,2),(4,2),(5,2),(6,2),(2,3),(2,4),(3,4)}. Perfect
  fourth-or-higher-power square cofactors are excluded eventually;
  a cube cofactor requires fundamental Pell index one. This concerns
  the tail only: 10!=240^2(2^6-1) is a finite exception.
- A9.22, A9.28, A9.30: the maximal-order unit obstruction, exact
  continued-quotient Eisenstein tests, and conditional class-number
  transfer. At large admissible n, a half-integral norm-one generator
  outside Z[sqrt(D_n)] is impossible. For D_n congruent to 5 modulo 8
  this requires Eisenstein status. Along an unbounded admissible
  sequence, Reg(K_n)<=n/k+o(n) and log h_n/n -> log(2)/2, where
  h_n is the ordinary maximal-order ideal class number.
- A9.25–A9.26, A9.31 (unconditional): the local 2-adic squareclass
  count in every translated interval of H indices differs from H/8
  by at most 12 sqrt(H). The exponent 1/2 is sharp for D_n=5 mod8.
  For each fixed odd prime p, the four classes have marginal
  frequencies H/4+O_p(H^max(1/2,log(p-2)/log p)). No joint independence
  or asymptotic Eisenstein density is claimed.
- A9.32–A9.33: the pointwise unconditional regulator packing inequality
  for any non-conjugation-invariant principal integral ideal of norm M
  in a real quadratic field of discriminant Delta is

      2 Reg + floor(v^2/2) log M >= v log(Delta/4),   v>=2 integer.

  A multiple-independent-relation extension is recorded. Under abc,
  on any unbounded admissible sequence with Pell index k in {1,2},
  every nonzero split-prime class relation has weighted l1 length at
  least (c_k-o(1))n, with c_1=(5 log 2-2)/12 and
  c_2=(3 log 2-1)/4. The constants are sharp in the relaxed
  one-relation scalar distance model only, not asserted sharp in
  actual number fields.
- A9.34–A9.35, A9.37: a radical-deficit budget and scalar margins
  for the regulator inequality. Under abc, writing
  E=y/product_{p|y,p not dividing D_n} p yields
  log E/n <= log(2)/2+o(1). Odd cofactors must absorb
  v_p(s)=n/(2(p-1))+o(n) for every fixed odd prime p.
  Odd cofactors at doubled Pell index require D_n=7 mod8 in the tail.

Proofs and limits: [mixed powers](../branches/A-mixed-power-cofactors.md),
[local squareclasses and class numbers](../branches/A-local-squareclasses.md),
[regulator relations](../branches/A-regulator-class-relations.md).

## Completed computational evidence

| Claim | Exact scope and outcome | Evidence |
| --- | --- | --- |
| A9.8, A9.18 | 4<=n<=5000: 16 representations on 14 indices; last n=27, maximum multiplicity two (n=7,10); direct square-divisor prefix through 50 | [square-cofactor](evidence/A9-square-cofactor/README.md) |
| A9.24 | 4<=n<=30: 23 mixed-power tuples with a,b,q,j>=2; a=1 gives three pure-power pairs with q arbitrary | [mixed-powers](evidence/A9-mixed-powers/README.md) |
| A9.27 | 10,485,760 ordered local-state comparisons at ten fixed primes, n=0..2^20-1; exact Fourier checks | [local-squareclasses](evidence/A9-local-squareclasses/README.md) |
| A9.29 | Complete for D_n=5 mod8 through n=85: two Eisenstein indices 37,41 among eleven eligible; ten additional eligible indices unresolved in capped trial to 150 | [Eisenstein data](evidence/A9-local-squareclasses/eisenstein_150.json) |
| A9.36 | 2<=n<=1000: 15,984 exact maximal-order fundamental-unit threshold decisions; Reg>13 log R_n throughout 42..1000 and >16 log R_n throughout 44..1000 | [regulator-relations](evidence/A9-regulator-relations/README.md) |

All computed results retain their finite scope and the disclosed
independence limitations. A9.37 also records 1,306,332 exact inequality
stress tests in 182 small real quadratic fields; these are diagnostics,
not independent proof of the general analytic statement.

## Closeout verification (2026-12-10)

- The GitHub branch head and full recursive tree were read back before the
  closeout. The original base, five research commits, proof sources,
  registered Lean sources, datasets, scripts and logs were present.
- The complete registry (694 claims) was checked with a separate
  connector-side SQL-row parser. Unique IDs, references to parents and
  dependencies, status prerequisites, referenced branch/Lean paths,
  top-level digest labels and relevant digest-size limits passed. The
  project renderer's index, import root and audit root were reproduced
  byte-for-byte. A9.13–A9.37 section headings and the required Lean/derived
  translations were checked against their files. This is a source-level
  check, not execution of the Python repository checker or a Lean build.
- The stored cofactor and mixed-power solution tuples were substituted
  into the exact equations. The two cofactor result tables agree.
  The seven nontrivial binary Fourier vector recurrences were rechecked
  through t=28; all ten local squareclass frequency vectors were
  recomputed by prime stripping over the full 2^20 prefix, agreeing with
  the stored counts. The Eisenstein eligibility lists and exact integer
  kernels, agreement of the two recorded classifications and unresolved
  step-cap labels were checked through 150. This is not a replay of the
  full continued-fraction period computations.
- The full regulator CSV was checked for row continuity, recorded
  two-method trace/sign agreement, in-range trace threshold inequalities,
  counts, last indices and iteration totals. These checks do not
  independently certify the out-of-range zero masks; completeness rests
  on the prior dual scan and its proof. The cut-sum values and the
  arithmetic stress-test count were also checked, not the full stress
  test replayed.
- Two surviving local preliminary regulator CSVs were archived as
  regulator_100_8.csv and regulator_1000_8.csv. Their classifications and
  in-range traces agree with the low eight bits of the final 16-threshold
  run. Their original bytes and hashes are preserved; they are
  supplementary evidence, not new or independent mathematical results.

[Registry and artifact manifest](evidence/A9-closeout/registry-and-artifacts.json)
and [numeric read-back checks](evidence/A9-closeout/numeric-readback.json)
record the specific scopes. The manifest inventories the pre-closeout
research blobs plus the two archived local CSVs; it deliberately does not
claim to contain its own hash or the closing commit's hash.

### Formal verification scope and blockers

The first research run recorded 77 passing Python tests, lint/format and
strict mypy for its two new Python files, a successful project checker,
individual compilation of four new Lean modules with -DautoImplicit=false,
and a targeted axiom audit of six new declarations and four existing
dependencies (only propext, Classical.choice, Quot.sound). These are
historical results at the first research commits, not new checks of the
final branch. The full pinned Lean project build, registered-claim audit
and all-declaration audit did not complete in the first run. Later scalar
Lean sources A9.23, A9.31 and A9.37 are uncompiled drafts. The first
research run's independent AI reviews cover the specified earlier claims,
not later claims. No human proof review is asserted.

The closing environment has Python 3.13.5 and g++, but no Lean or Lake,
no accessible original checkout or parent workspace instruction files,
and direct GitHub Git transport fails DNS resolution. GitHub's connector
can read and publish repository objects. There are no recorded commit
statuses or push workflow runs at the pre-closeout research head.
A complete project build, the full test/lint/mypy/checker suite at the
closing head, and an independent mathematical referee are therefore not
claimed. There is no local Git working tree on which to assert a
git-status result. All available local research output was reconciled
with the remote files or archived. The seven new registered Lean sources
remain draft; no verification status was promoted or silently weakened.

## Open questions and handover priorities

1. The fundamental Pell denominator obstruction is still the decisive
   one: a positive cofactor exists iff y_1(D_n)|Y_n. The reviewed
   cap of two does not exclude index one. The strong finite evidence
   is not an asymptotic exclusion.
2. A sufficient unconditional arithmetic target is Reg(K_n)/n -> infinity.
   Under abc it would exclude all sufficiently large positive cofactors,
   not merely the doubled case. A sufficient route to that regulator
   bound would be a nonzero split class-group relation of weight o(n)
   at every sufficiently large factorial index. This route is a
   proposed target, not a demonstrated existence result, not a
   necessary condition for regulator growth, and not a generic-field
   theorem transferable automatically to the factorial sequence.
   Splitting information alone produces no principal relation; ramified
   principal ideals are excluded from the packing hypothesis, and
   the D=142 counterexample explains why. A relation of length o(n)
   would be much stronger than what naive class-number pigeonholing
   yields, so generic heuristics do not fill the gap.
3. Establishing the exact Brown classification would also require a
   bridge from finite verification to the tail. Ordinary abc supplies
   eventual finiteness but no numerical K_epsilon or cutoff. The
   stronger regulator scans cannot on their own make that bridge.
4. First verification priority for a new session: review A9.20–A9.37
   independently (in particular uniform moving-exponent estimates,
   CF completeness in both orders, and the conjugation hypotheses of
   A9.32), then run the pinned full Lean and Python gates. Compare the
   English statements to Lean before promotion. The scalar lemmas
   do not encode the full analytic conclusions. The original project's
   evidence requirements remain binding.

To reproduce the recorded research use each evidence README. For the
repository gate, with the pinned Python and Lean environments installed:

    python3 scripts/restore_db.py
    PYTHONPATH=src python3 -m pytest
    python3 -I scripts/check.py
    cd lean
    lake build
    lake env lean Audit.lean
    lake env lean AuditAll.lean

Consult the existing review and verification records before promoting
any claim. The exploration is closed for this run, with the open
mathematical and formal-verification tasks explicitly preserved.
