# Lean structural proof drafts — 14 December 2026

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> The [claim guide](../../branches/W-structural-drafts.md) identifies
> all nine arguments and the uncompiled declarations. The sequel gives
> [the sharp eight-term result](../../branches/W-eight-successors.md)
> and [arbitrary spans](../../branches/W-long-successors.md).

This note records the first batch. See the
[second batch](2026-12-14-lean-structural-drafts-2.md) for further statements
and the later refactoring of three wrappers to canonical repository proofs.

## Status

- Branch: `feat/lean-structural-lemmas`.
- Base: `b8e880e8832e69f9c555d469284b6b92043a58f6` on `main`.
- Deliverable: three standalone Lean modules containing **24 public theorems,
  one private supporting theorem, and two definitions**.
- Verification status: **draft; not compiled or kernel-checked**.
  The owner explicitly requested proof sources without compilation.
- Assumptions: all new statements are unconditional. They use neither abc
  nor an announced external theorem.

The sources stay in `lean/drafts/`, outside the generated `Brocard.lean`
import root and registered audit inputs. No claim is promoted to
`formalized`. The registry, generated indexes, existing source modules,
and toolchain pins are unchanged.

## Exact persistence of the least root

Source: [LeastRootLifting.lean](../../lean/drafts/LeastRootLifting.lean).
Namespace: `Brocard.RootTransport.LiftingDraft`. Nine public theorems.

This uses [R3.1](../../lean/Brocard/Models/LeastRoot.lean) and
[R3.6](../../lean/Brocard/Models/LeastRootMonotone.lean). The exact persistence
criterion, plateau height formula, and solution bridge already have
canonical proofs in [R3.7](../../lean/Brocard/Models/PlateauCriterion.lean),
[R3.8](../../lean/Brocard/Models/PlateauQuotient.lean), and
[R3.3](../../lean/Brocard/Models/BrownHeightOne.lean), respectively.
The second batch refactors the corresponding draft wrappers to reuse those
proofs directly; these three statements are not new mathematical results.

For M>0, let r(M) be the first positive integer such that
M divides r(M)(r(M)+1), and let h(M)=r(M)(r(M)+1)/M. The main statement is:

> For M>0 and a>0, r(Ma)=r(M) if and only if a divides h(M).

If the first root persists, Ma divides Mh(M), and cancellation gives the
criterion. Conversely, the criterion makes r(M) a root modulo Ma.
Minimality and the existing monotonicity theorem give equality.

The other statements establish:

- Strict increase of the root exactly when a does not divide h(M).
- The inequality h(M) <= a h(Ma), with equality when the root persists.
- Strict root increase for a>=2 after an exact consecutive product.
- Root preservation and height one after the canonical enlargement M h(M).
- Uniqueness: the multiplier that preserves the root and ends at height one
  must equal h(M).
- For n>=2 and an explicit identity n!=4M with M>0, existence of a witness
  for the existing `Brocard.IsSolution n m` is equivalent to h(M)=1.

The declarations are `first_eq_iff_dvd_height`,
`first_lt_iff_not_dvd_height`, `height_le_mul_lifted_height`,
`mul_lifted_height_eq_of_dvd`, `first_lt_of_hit`, `first_mul_height`,
`height_mul_height`, `terminal_multiplier_iff`, and
`solution_exists_iff_height_one`.

The factorial split is an explicit input. These statements do not assert
height one at any new factorial index.

## Separation of reflected radii

Source: [ReflectedRadiusSeparation.lean](../../lean/drafts/ReflectedRadiusSeparation.lean).
Namespace: `Brocard.PrimeJets.Draft.RadiusSeparation`.
Seven public theorems and two definitions.

The dependency is [SignedReflection.lean, U1.11](../../lean/Brocard/Modular/SignedReflection.lean).
This supplies the two-radius argument proposed in
[question 4 of the formalization notebook](lean-ideas.md#4-how-far-apart-must-two-candidate-radii-be-at-the-same-prime).

Let L_r=(2r-1)!!, including L_0=1. Fix an integer sign epsilon with
epsilon^2=1, and define D_r=L_r^2-epsilon*4^r. Let M_(r,d) be the product
of (2r+2t-1) for t=1,...,d. The exact identity is

> D_(r+d)-M_(r,d)^2 D_r
> = epsilon*4^r*(M_(r,d)^2-4^d).

At an odd prime p, both epsilon and 4 are units modulo p^j. Consequently,
common divisibility of the two defects by p^j implies
p^j divides M_(r,d)^2-4^d. For d>0, the block is odd and 2^d is even.
The existing odd-difference theorem then gives

> p^j <= M_(r,d)+2^d.

For d=1 or d=2, that right side is smaller than p^2 whenever
p>2(r+d)+1. Both defects cannot vanish modulo p^2 under this condition.

The effective sign must remain fixed between the radii. The existing
`centralConstant r e` includes (-1)^r, so fixing e alone at arbitrary
radii would not express the same hypothesis. The adapter theorem makes
the distinction explicit.

The definitions are `oddBlock` and `radiusDefect`. The theorems are
`oddProduct_add`, `oddBlock_odd`, `radiusDefect_centralConstant`,
`radiusDefect_transfer`, `common_radius_dvd`, `common_radius_bound`,
and `no_nearby_radius_square_lifts`.

This is a local restriction on a necessary test. It supplies neither the
initial factorial congruence nor the harmonic-sum condition and does not
exclude every additional Brocard index.

## Six consecutive factorial successors

Source: [FactorialSuccessorTransport.lean](../../lean/drafts/FactorialSuccessorTransport.lean).
Namespace: `Brocard.FactorialSuccessorTransportDraft`.
Eight public theorems and one private supporting theorem.

The dependencies are the existing
[W1.1 gcd transport](../../lean/Brocard/Side/FactorialSuccessorGcd.lean),
[W1.3 gap-two formula](../../lean/Brocard/Side/FactorialSuccessorGapTwo.lean),
and [W1.4 five-term theorem](../../lean/Brocard/Side/FactorialSuccessorTriple.lean).

The new main statement strengthens span four to span five:

> If 0 <= i < j < k <= i+5, then
> gcd(gcd(i!+1,j!+1),k!+1)=1.

This concerns the common divisor of three successors; it does not assert
that every pair is coprime.

Three factorial steps give the cubic
P(n)=(n+1)(n+2)(n+3)-1=n^3+6n^2+11n+5. For a divisor of n!+1, recurrence
at n+3 is equivalent to divisibility of P(n). After the adjacent cases,
the only possible successive gaps are (2,2), (2,3), and (3,2). W1.4
already handles (2,2).

For (2,3), set Q(n)=n^2+3n+1. The identities

> (n+9)Q(n)+(19n+50)=P(n+2),
>
> (19n+7)(19n+50)+11=361Q(n)

force a common divisor to divide 11 and 19n+50. A nontrivial divisor is
therefore 11. The existing factorial-successor bound gives n+5<11, while

> 7(19n+50)=11(12n+31)+(n+9)

forces 11 to divide n+9. Hence n=2, contradicting 11 dividing 2!+1=3.

For (3,2), set R(n)=n^2+9n+19. Now

> nR(n)+(19n+62)=P(n)+3R(n),
>
> (19n+109)(19n+62)+101=361R(n).

The only possible nontrivial divisor is 101. Also n+5<101, and

> 16(19n+62)=101(3n+9)+(n+83)

forces n=18. This contradicts 18!+1 being congruent to 27 modulo 101.
The source closes these fixed arithmetic goals with `norm_num`; the
tactics have not been executed.

The case i=0 is handled separately, including the equality 0!=1!.
The public declarations are `gcd_gap_three`, `dvd_gap_three_iff`,
`obstruction_gaps_two_three`, `obstruction_gaps_three_two`,
`eq_one_of_dvd_gaps_two_three`, `eq_one_of_dvd_gaps_three_two`,
`six_term_overlap`, and `six_term_gcd_eq_one`.
The private helper is `dvd_quadratic_of_gap_two`.

## Review and remaining verification

Independent static source review found no definite mathematical or Lean
source defect in the three modules. The root review also checked the
direct gcd corollary against the existing `gcd_gap_two_triple` pattern.
This assessment does not constitute successful elaboration.

The review checked hypotheses, positivity, fixed-sign dependence, the
zero-index boundary, polynomial identities, finite arithmetic, imports,
and reused declarations. Relevant cancellation and prime-divisor APIs
were inspected in Lean `v4.24.0` and the pinned Mathlib revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. Source checks cover proof
placeholders, added axioms, unsafe declarations, native decision
procedures, conflict markers, whitespace, and declaration counts.

No Lean, Lake, build, kernel-check, or axiom-audit command was run.
No dependency was installed or compiled. The first remaining verification
step is elaboration and kernel checking with the pinned toolchain, followed
by the project axiom audit. Registry integration must wait for that evidence.

Repository `AGENTS.md`, `README.md`, `ai/DIGEST.md`, `ai/P.md`,
the formalization notebook, current branches, and open pull requests were
inspected. The parent workspace instruction files referenced by
`AGENTS.md` were absent in this runner; no additional rules were inferred.

The Brocard conjecture remains unresolved. These sources add structural
lemmas and local constraints.
